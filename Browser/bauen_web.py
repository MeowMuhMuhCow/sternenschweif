#!/usr/bin/env python3
"""
bauen_web.py - Emscripten/WebAssembly-Bauskript fuer DSA 2: Sternenschweif (Browser-Edition)

Verwendung:
    python3 Browser/bauen_web.py                  # baut FIX_BUGS=2 (alles)   -> Browser/dist/index.js + index.wasm
    python3 Browser/bauen_web.py wichtig          # baut FIX_BUGS=1 (wichtig) -> Browser/dist/schweif_wichtig.js + .wasm
    python3 Browser/bauen_web.py original         # baut FIX_BUGS=0 (orig)    -> Browser/dist/schweif_orig.js + .wasm
    python3 Browser/bauen_web.py alle_stufen      # baut alle 3 Fix-Stufen nach Browser/dist/
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

WEB_DIR = Path(__file__).resolve().parent
REPO_DIR = WEB_DIR.parent
NATIV_DIR = REPO_DIR / "Nativ"
SRC_WEB_DIR = WEB_DIR / "src_web"
DIST_DIR = WEB_DIR / "dist"
PAGES_DIR = WEB_DIR / "pages"
BUILD_ROOT = Path(os.environ.get("SCHWEIF_WEB_BUILD", "/tmp/schweif_web_build"))
BASIS_DIR = BUILD_ROOT / "basis"   # wird aus Nativ/ und Browser/platform zusammengestellt

STUFEN = {
    "original": (0, "schweif_orig.js"),
    "0":        (0, "schweif_orig.js"),
    "wichtig":  (1, "schweif_wichtig.js"),
    "1":        (1, "schweif_wichtig.js"),
    "alles":    (2, "index.js"),
    "2":        (2, "index.js"),
}

WRAP_SYMS = {
    "open", "_open", "creat", "_creat", "read", "_read", "write", "_write",
    "lseek", "_lseek", "close", "_close", "filelength", "_filelength",
    "tell", "_tell", "unlink", "_unlink", "chdir", "_chdir", "mkdir", "_mkdir",
}
WRAP_RE_FUNCTYPE = re.compile(r"^(\t\.functype\t)(" + "|".join(WRAP_SYMS) + r")(\s+)", re.M)
WRAP_RE_CALL = re.compile(r"^(\tcall\t)(" + "|".join(WRAP_SYMS) + r")$", re.M)

STANZA_RE = re.compile(
    r"(^(?:\t\.hidden\t([A-Za-z0-9_.$]+)\s+# @\2\n)?"
    r"\t\.type\t([A-Za-z0-9_.$]+),@object\n"
    r"\t\.section\t\.(?:data|bss|rodata)[^\n]*\n"
    r"(?:\t\.globl\t\3\n)?"
    r"(?:\t\.p2align\t[^\n]*\n)?"
    r"\3:\n"
    r".*?"
    r"\t\.size\t\3,\s*(\d+)\n)",
    re.M | re.S,
)

PORT_BRIDGES_CPP_SRC = """\
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stdarg.h>

extern "C" void *mem_alloc(unsigned long size);
extern "C" void *mem_free(void *p);

void *operator new(size_t sz) { return mem_alloc((unsigned long)(sz ? sz : 1)); }
void *operator new[](size_t sz) { return mem_alloc((unsigned long)(sz ? sz : 1)); }
void operator delete(void *p) noexcept { if (p) mem_free(p); }
void operator delete[](void *p) noexcept { if (p) mem_free(p); }
void operator delete(void *p, size_t) noexcept { if (p) mem_free(p); }
void operator delete[](void *p, size_t) noexcept { if (p) mem_free(p); }

extern "C" void *_vector_new_(void *ptr, size_t elem_size, unsigned int count, unsigned int mode, ...) {
    (void)mode;
    va_list ap;
    va_start(ap, mode);
    void *(*ctor)(void *) = va_arg(ap, void *(*)(void *));
    va_end(ap);
    if (!ptr) ptr = mem_alloc((unsigned long)(count * elem_size));
    if (ctor && ptr) {
        for (unsigned int i = 0; i < count; ++i) {
            ctor((char *)ptr + i * elem_size);
        }
    }
    return ptr;
}

extern "C" void gb_delete(void *self, short flags);
extern "C" void nvf_delete(void *self, short flags);
extern "C" void *_wrap_Bmp_dtor(void *self) { gb_delete(self, 2); return self; }
extern "C" void *_wrap_Nvf_dtor(void *self) { nvf_delete(self, 2); return self; }
extern "C" void *dsa_mk_fp(unsigned short seg, unsigned long off);
extern "C" signed long Nvf_load8_call(void *self, short id, void *dst, void *src, short nr, signed char type, short *w, short *h, short stride) __asm__("_ZN3Nvf4loadEsPvS0_saPsS1_s");
extern "C" void _wrap_Nvf_load9(void *self, short id, void *dst, short src_lo, short src_hi, short nr, short type, short *w, short *h, short stride) {
    void *src = (src_lo == 0 && src_hi == 0) ? 0 : dsa_mk_fp((unsigned short)src_hi, (unsigned short)src_lo);
    Nvf_load8_call(self, id, dst, src, nr, (signed char)type, w, h, stride);
}
"""


def stelle_quellen_zusammen() -> None:
    """Spielquellen aus Nativ/, Plattform aus Browser/platform. Nur geaenderte Dateien werden neu geschrieben."""
    for quelle, ziel in (
        (NATIV_DIR / "src", "src"), (NATIV_DIR / "third_party" / "stb_vorbis", "third_party/stb_vorbis"),
        (NATIV_DIR / "tools", "tools"), (WEB_DIR / "platform", "platform"),
    ):
        for f in quelle.rglob("*"):
            if not f.is_file() or "__pycache__" in f.parts:
                continue
            z = BASIS_DIR / ziel / f.relative_to(quelle)
            b = f.read_bytes()
            if not z.exists() or z.read_bytes() != b:
                z.parent.mkdir(parents=True, exist_ok=True)
                z.write_bytes(b)
    shutil.copy2(SRC_WEB_DIR / "COPYING", BASIS_DIR / "COPYING")


def get_em_env() -> dict[str, str]:
    env = os.environ.copy()
    emsdk_root = Path(os.environ.get("EMSDK") or Path.home() / "emsdk")
    em_bin = emsdk_root / "upstream" / "emscripten"
    llvm_bin = emsdk_root / "upstream" / "bin"
    node_bins = list((emsdk_root / "node").glob("*/bin"))
    extra_paths = [str(em_bin), str(llvm_bin)] + [str(p) for p in node_bins]
    env["PATH"] = ":".join(extra_paths) + ":" + env.get("PATH", "")
    env["EMSDK"] = str(emsdk_root)
    return env


def load_global_aliases() -> dict[str, list[tuple[str, str]]]:
    gen_txt = (BASIS_DIR / "tools" / "generate_bridges.py").read_text(encoding="latin-1")
    m_ga = re.search(r"GLOBAL_ALIASES\s*=\s*\[(.*?)\]", gen_txt, re.S)
    global_aliases: dict[str, list[tuple[str, str]]] = {}
    if m_ga:
        for m in re.finditer(r'\(\s*"_([^"]+)"\s*,\s*"_([^"]+)"\s*\)', m_ga.group(1)):
            al, expr = m.group(1), m.group(2)
            tg = expr.split()[0]
            global_aliases.setdefault(tg, []).append((al, expr))
    return global_aliases


def postprocess_game_s(asm_txt: str, src_txt: str, global_aliases: dict[str, list[tuple[str, str]]]) -> str:
    asm_txt = WRAP_RE_FUNCTYPE.sub(r"\1__wrap_\2\3", asm_txt)
    asm_txt = WRAP_RE_CALL.sub(r"\1__wrap_\2", asm_txt)

    # Fix LLVM WebAssemblyFixFunctionBitcasts .L<fn>_bitcast_invalid stubs (replace unreachable with forwarding call)
    bitcast_re = re.compile(
        r"(\.L([A-Za-z0-9_]+)_bitcast_invalid:\s+# @\2_bitcast_invalid\n"
        r"\t\.functype\t\.L\2_bitcast_invalid\s*\(([^)]*)\)\s*->\s*\(([^)]*)\)\n"
        r"# %bb\.0:\n)"
        r"\tunreachable\n"
        r"(\tend_function)",
        re.M,
    )
    extra_ft_lines: list[str] = []
    existing_ft = set(re.findall(r"^\t\.functype\t(\S+)\s+", asm_txt, re.M))

    def fix_bitcast(m: re.Match) -> str:
        hdr, fn, p_str, r_str, ftr = m.group(1), m.group(2), m.group(3).strip(), m.group(4).strip(), m.group(5)
        inv_p = [x.strip() for x in p_str.split(",") if x.strip()]
        inv_r = [x.strip() for x in r_str.split(",") if x.strip()]
        if fn == "cell_forget":
            real_p, real_r = ["i32", "i32"], []
        elif fn == "set_item_broken":
            real_p, real_r = ["i32", "i32", "i32"], ["i32"]
        else:
            real_p, real_r = inv_p, inv_r
        if fn not in existing_ft:
            existing_ft.add(fn)
            extra_ft_lines.append(f"\t.functype\t{fn} ({', '.join(real_p)}) -> ({', '.join(real_r)})\n")
        body = []
        for i, pt in enumerate(real_p):
            if i < len(inv_p):
                body.append(f"\tlocal.get\t{i}\n")
            else:
                body.append(f"\t{pt}.const\t0\n")
        body.append(f"\tcall\t{fn}\n")
        if len(real_r) > len(inv_r):
            body.append("\tdrop\n")
        elif len(inv_r) > len(real_r):
            body.append(f"\t{inv_r[0]}.const\t0\n")
        return hdr + "".join(body) + ftr

    asm_txt = bitcast_re.sub(fix_bitcast, asm_txt)
    if extra_ft_lines:
        asm_txt = "".join(extra_ft_lines) + asm_txt

    matches = list(STANZA_RE.finditer(asm_txt))
    if matches:
        data_part_start = src_txt.find("Globale Daten (Phase B")
        if data_part_start < 0:
            data_part_start = 0

        def find_def_pos(sym: str, orig_idx: int) -> tuple[int, int]:
            if sym.startswith(".L"):
                return (10**9, orig_idx)
            m_list = list(
                re.finditer(
                    rf"(?:^|[,;])\s*(?:[A-Za-z_][A-Za-z0-9_*\s]*\s+)?\b{re.escape(sym)}\b\s*(?:\[[^\]]*\])*\s*(?:=|;|,)",
                    src_txt[data_part_start:],
                    re.M,
                )
            )
            if m_list:
                return (data_part_start + m_list[-1].start(), orig_idx)
            pos = src_txt.rfind(sym)
            return (pos if pos >= 0 else 10**8, orig_idx)

        indexed_stanzas = []
        for idx, m in enumerate(matches):
            full = m.group(1)
            sym = m.group(3)
            # Unify section to .data and strip .p2align
            cleaned_lines = []
            for line in full.splitlines(True):
                s = line.strip()
                if s.startswith(".section\t."):
                    cleaned_lines.append('\t.section\t.data,"",@\n')
                elif s.startswith(".p2align"):
                    continue
                else:
                    cleaned_lines.append(line)
            indexed_stanzas.append((find_def_pos(sym, idx), "".join(cleaned_lines)))

        indexed_stanzas.sort(key=lambda x: x[0])
        sorted_data_block = "".join(s for _, s in indexed_stanzas)

        # Rebuild asm_txt with stanzas replaced at first match position
        pieces = []
        last_end = 0
        for idx, m in enumerate(matches):
            pieces.append(asm_txt[last_end : m.start()])
            if idx == 0:
                pieces.append("__SORTED_DATA_BLOCK_PLACEHOLDER__")
            last_end = m.end()
        pieces.append(asm_txt[last_end:])
        asm_txt = "".join(pieces).replace("__SORTED_DATA_BLOCK_PLACEHOLDER__", sorted_data_block, 1)

    defined_labels = set(re.findall(r"^([A-Za-z0-9_.$]+):", asm_txt, re.M))
    alias_lines = []
    for tg, alist in global_aliases.items():
        if tg in defined_labels:
            for al, expr in alist:
                alias_lines.append(f"\t.globl\t{al}\n\t.set\t{al}, {expr}\n")
    if alias_lines:
        asm_txt += "".join(alias_lines)
    return asm_txt


def generate_bridges_wasm_s(s_dir: Path) -> str:
    functypes: dict[str, tuple[list[str], list[str]]] = {}
    aliases: dict[str, str] = {}
    for p in sorted(s_dir.glob("*.s")):
        if p.name == "port_bridges_wasm.s":
            continue
        txt = p.read_text()
        for m in re.finditer(r"^\t\.functype\t(\S+)\s*\(([^)]*)\)\s*->\s*\(([^)]*)\)", txt, re.M):
            sym, params, ret = m.group(1), m.group(2).strip(), m.group(3).strip()
            p_list = [x.strip() for x in params.split(",") if x.strip()]
            r_list = [x.strip() for x in ret.split(",") if x.strip()]
            functypes[sym] = (p_list, r_list)
        for m in re.finditer(r"^([A-Za-z0-9_.$]+)\s*=\s*([A-Za-z0-9_.$]+)$", txt, re.M):
            aliases[m.group(1)] = m.group(2)

    for a, t in aliases.items():
        if t in functypes and a not in functypes:
            functypes[a] = functypes[t]

    pb = (BASIS_DIR / "src" / "port_bridges.cpp").read_text()
    jmps = re.findall(r"\.globl\s+(\S+)\\n\1:\\n\\tjmp\s+(\S+)\"\);", pb)
    ctors = re.findall(r'__asm__\("(\S+)"\);\nextern "C" void \*(\S+)\(void \*self, int a1', pb)
    dtors = re.findall(r'__asm__\("(\S+)"\);\nextern "C" void (\S+)\(void \*self, short flags\)', pb)

    def fmt_sig(p_list: list[str], r_list: list[str]) -> str:
        return f"({', '.join(p_list)}) -> ({', '.join(r_list)})"

    wasm_lines = [
        "\t.text\n",
        "\t.functype\tmem_alloc (i32) -> (i32)\n",
        "\t.functype\tmem_free (i32) -> (i32)\n",
    ]
    declared_ft = {"mem_alloc", "mem_free"}

    def ensure_ft(sym: str, sig: tuple[list[str], list[str]]) -> None:
        if sym not in declared_ft:
            declared_ft.add(sym)
            wasm_lines.append(f"\t.functype\t{sym} {fmt_sig(*sig)}\n")

    def decode_mangled_params(sym: str) -> list[str] | None:
        if sym == "nvf_unpack":
            return ["ptr", "ptr", "ptr", "s16", "s8", "ptr", "ptr", "s16"]
        if not sym.startswith("_Z"):
            return None
        i = 2
        has_this = False
        if i < len(sym) and sym[i] == "N":
            has_this = True
            i += 1
            while i < len(sym) and sym[i] != "E":
                if sym[i].isdigit():
                    n = 0
                    while i < len(sym) and sym[i].isdigit():
                        n = n * 10 + int(sym[i])
                        i += 1
                    i += n
                elif sym[i] in ("C", "D"):
                    i += 2
                else:
                    i += 1
            if i < len(sym) and sym[i] == "E":
                i += 1
        else:
            if i < len(sym) and sym[i].isdigit():
                n = 0
                while i < len(sym) and sym[i].isdigit():
                    n = n * 10 + int(sym[i])
                    i += 1
                i += n
        params = ["ptr"] if has_this else []
        while i < len(sym):
            c = sym[i]
            if c == "v":
                i += 1
            elif c == "h":
                params.append("u8")
                i += 1
            elif c in ("a", "c"):
                params.append("s8")
                i += 1
            elif c == "t":
                params.append("u16")
                i += 1
            elif c == "s":
                params.append("s16")
                i += 1
            elif c in ("i", "j", "l", "m"):
                params.append("i32")
                i += 1
            elif c in ("P", "R"):
                params.append("ptr")
                i += 1
                while i < len(sym) and sym[i] in ("P", "K", "V"):
                    i += 1
                if i < len(sym):
                    if sym[i].isdigit():
                        n = 0
                        while i < len(sym) and sym[i].isdigit():
                            n = n * 10 + int(sym[i])
                            i += 1
                        i += n
                    elif sym[i] == "S":
                        i += 1
                        while i < len(sym) and sym[i] != "_":
                            i += 1
                        i += 1
                    else:
                        i += 1
            elif c == "S":
                params.append("ptr")
                i += 1
                while i < len(sym) and sym[i] != "_":
                    i += 1
                i += 1
            elif c.isdigit():
                params.append("struct")
                n = 0
                while i < len(sym) and sym[i].isdigit():
                    n = n * 10 + int(sym[i])
                    i += 1
                i += n
            else:
                params.append("other")
                i += 1
        return params

    def emit_arg_push(i: int, dt: str, m_params: list[str] | None) -> str:
        code = f"\tlocal.get\t{i}\n"
        if dt == "i32" and m_params and i < len(m_params):
            kind = m_params[i]
            if kind == "u8":
                code += "\ti32.const\t255\n\ti32.and\n"
            elif kind == "s8":
                code += "\ti32.extend8_s\n"
            elif kind == "u16":
                code += "\ti32.const\t65535\n\ti32.and\n"
            elif kind == "s16":
                code += "\ti32.extend16_s\n"
        return code

    for wsrc, wdst in jmps:
        src, dst = wsrc[1:], wdst[1:]
        if src not in functypes and dst not in functypes:
            continue
        d_sig = functypes.get(dst, functypes.get(src))
        s_sig = functypes.get(src, d_sig)
        assert d_sig is not None and s_sig is not None
        ensure_ft(dst, d_sig)
        ensure_ft(src, s_sig)
        s_p, s_r = s_sig
        d_p, d_r = d_sig
        m_params = decode_mangled_params(dst)
        wasm_lines.append(
            f'\t.section\t.text.{src},"",@\n\t.globl\t{src}\n\t.type\t{src},@function\n{src}:\n\t.functype\t{src} {fmt_sig(s_p, s_r)}\n'
        )
        for i, dt in enumerate(d_p):
            if i < len(s_p):
                wasm_lines.append(emit_arg_push(i, dt, m_params))
            else:
                wasm_lines.append(f"\t{dt}.const\t0\n")
        wasm_lines.append(f"\tcall\t{dst}\n")
        if len(d_r) > len(s_r):
            wasm_lines.append("\tdrop\n")
        elif len(s_r) > len(d_r):
            wasm_lines.append(f"\t{s_r[0]}.const\t0\n")
        wasm_lines.append("\tend_function\n")

    for wdst, src in ctors:
        dst = wdst[1:]
        if src not in functypes and dst not in functypes:
            continue
        d_sig = functypes.get(dst, functypes.get(src))
        s_sig = functypes.get(src, d_sig)
        assert d_sig is not None and s_sig is not None
        ensure_ft(dst, d_sig)
        ensure_ft(src, s_sig)
        s_p, s_r = s_sig
        d_p, d_r = d_sig
        m_params = decode_mangled_params(dst)
        wasm_lines.append(
            f'\t.section\t.text.{src},"",@\n\t.globl\t{src}\n\t.type\t{src},@function\n{src}:\n\t.functype\t{src} {fmt_sig(s_p, s_r)}\n'
        )
        wasm_lines.append(
            "\tlocal.get\t0\n\ti32.eqz\n\tif\n\t\ti32.const\t4192\n\t\tcall\tmem_alloc\n\t\tlocal.set\t0\n\tend_if\n"
        )
        for i, dt in enumerate(d_p):
            if i < len(s_p):
                wasm_lines.append(emit_arg_push(i, dt, m_params))
            else:
                wasm_lines.append(f"\t{dt}.const\t0\n")
        wasm_lines.append(f"\tcall\t{dst}\n")
        if d_r:
            wasm_lines.append("\tdrop\n")
        if s_r:
            wasm_lines.append("\tlocal.get\t0\n")
        wasm_lines.append("\tend_function\n")

    for wdst, src in dtors:
        dst = wdst[1:]
        if src not in functypes and dst not in functypes:
            continue
        d_sig = functypes.get(dst, (["i32"], ["i32"]))
        s_sig = functypes.get(src, (["i32", "i32"], []))
        ensure_ft(dst, d_sig)
        ensure_ft(src, s_sig)
        s_p, s_r = s_sig
        d_p, d_r = d_sig
        wasm_lines.append(
            f'\t.section\t.text.{src},"",@\n\t.globl\t{src}\n\t.type\t{src},@function\n{src}:\n\t.functype\t{src} {fmt_sig(s_p, s_r)}\n'
        )
        wasm_lines.append(f"\tlocal.get\t0\n\tif\n\t\tlocal.get\t0\n\t\tcall\t{dst}\n")
        if d_r:
            wasm_lines.append("\t\tdrop\n")
        if len(s_p) >= 2:
            wasm_lines.append(
                "\t\tlocal.get\t1\n\t\ti32.const\t1\n\t\ti32.and\n\t\tif\n\t\t\tlocal.get\t0\n\t\t\tcall\tmem_free\n\t\t\tdrop\n\t\tend_if\n"
            )
        wasm_lines.append("\tend_if\n")
        if s_r:
            wasm_lines.append("\tlocal.get\t0\n")
        wasm_lines.append("\tend_function\n")

    return "".join(wasm_lines)


def build_stufe(fix_bugs: int, js_name: str, env: dict[str, str], global_aliases: dict[str, list[tuple[str, str]]]) -> Path:
    t0 = time.time()
    stufe_dir = BUILD_ROOT / f"stufe_{fix_bugs}"
    s_dir = stufe_dir / "s"
    o_dir = stufe_dir / "o"
    s_dir.mkdir(parents=True, exist_ok=True)
    o_dir.mkdir(parents=True, exist_ok=True)

    ref_s_dir = BUILD_ROOT / "stufe_2" / "s"
    ref_o_dir = BUILD_ROOT / "stufe_2" / "o"

    src_dir = BASIS_DIR / "src"
    game_sources = sorted(
        list(src_dir.glob("SEG*.C"))
        + list(src_dir.glob("SEG*.CPP"))
        + list((src_dir / "Overlays").glob("OVL*.C"))
        + list((src_dir / "Overlays").glob("OVL*.CPP"))
    )

    h_mtime = max((p.stat().st_mtime for p in (src_dir / "inc").glob("*.h")), default=0.0)
    fix_a_macros: set[str] = set()
    if fix_bugs == 1 and (src_dir / "inc" / "s_fix.h").exists():
        fix_h_txt = (src_dir / "inc" / "s_fix.h").read_text(encoding="latin-1", errors="ignore")
        fix_a_macros = set(re.findall(r"#define\s+(FIX_\d+)\s+FIX_STUFE_A", fix_h_txt))

    common_flags = [
        "-O2", "-S",
        f"-DFIX_BUGS={fix_bugs}", "-DPORT_SKIP_COPYPROT=1", "-DDOS4GW",
        "-fpack-struct=1", "-funsigned-char",
        "-fno-strict-aliasing", "-fwrapv", "-fno-delete-null-pointer-checks",
        "-fms-extensions",
        "-Dfar=", "-Dhuge=", "-Dnear=", "-Dinterrupt=", "-Dcdecl=",
        f"-I{BASIS_DIR / 'platform' / 'compat'}",
        f"-I{BASIS_DIR / 'platform'}",
        f"-I{src_dir / 'inc'}",
        f"-I{src_dir}",
        f"-I{BASIS_DIR / 'third_party' / 'stb_vorbis'}",
        "-Wno-everything", "-Wno-return-mismatch", "-Wno-return-type", "-Wno-register",
    ]

    todo_game: list[Path] = []
    for p in game_sources:
        s_out = s_dir / f"{p.stem}.s"
        o_out = o_dir / f"{p.stem}.o"
        if s_out.exists() and o_out.exists() and o_out.stat().st_mtime >= max(p.stat().st_mtime, h_mtime):
            continue
        if fix_bugs != 2 and ref_s_dir.exists() and ref_o_dir.exists():
            ref_s = ref_s_dir / f"{p.stem}.s"
            ref_o = ref_o_dir / f"{p.stem}.o"
            if ref_s.exists() and ref_o.exists() and ref_o.stat().st_mtime >= max(p.stat().st_mtime, h_mtime):
                src_txt = p.read_text(encoding="latin-1", errors="ignore")
                if ("FIX_" not in src_txt and "s_plog.h" not in src_txt) or (
                    fix_bugs == 1 and not any(m in src_txt for m in fix_a_macros)
                ):
                    shutil.copy2(ref_s, s_out)
                    shutil.copy2(ref_o, o_out)
                    continue
        todo_game.append(p)

    def compile_and_post_game(p: Path) -> tuple[str, str] | None:
        raw_s = s_dir / f"{p.stem}.raw.s"
        s_out = s_dir / f"{p.stem}.s"
        o_out = o_dir / f"{p.stem}.o"
        src_txt = p.read_text(encoding="latin-1", errors="ignore")
        src_path = p
        tmp_src: Path | None = None
        if p.name == "OVL024.C":
            # In OVL024.C ruft fli_play den Rueckruf cb ueber ((fli_cb3)cb)(n, hdr.frames, loops) mit 3 Parametern,
            # waehrend alle 5 sprachgesteuerten FLI-Rueckrufe (OVL002, OVL013, OVL036, OVL048) 2 Parameter haben
            # und fli_cb_key/fli_cb_frames den 3. Parameter loops gar nicht nutzen. Fuer Wasm call_indirect auf 2 Parameter angleichen.
            patched_src = (
                src_txt.replace("((fli_cb3)cb)(n, hdr.frames, loops)", "cb(n, hdr.frames)")
                .replace("(unsigned short n, unsigned short frames, unsigned short loops)", "(unsigned short n, unsigned short frames)")
            )
            tmp_src = s_dir / "OVL024_wasm.c"
            tmp_src.write_text(patched_src, encoding="latin-1")
            src_path = tmp_src
        if p.suffix.upper() == ".C":
            cmd = ["emcc", "-x", "c", "-std=gnu99"] + common_flags + ["-Werror=implicit-function-declaration", str(src_path), "-o", str(raw_s)]
        else:
            cmd = ["em++", "-std=gnu++14", "-fpermissive", "-fwritable-strings"] + common_flags + [str(src_path), "-o", str(raw_s)]
        r = subprocess.run(cmd, env=env, capture_output=True, text=True)
        if tmp_src is not None:
            tmp_src.unlink(missing_ok=True)
        if r.returncode != 0:
            return (p.name, r.stderr)
        post_txt = postprocess_game_s(raw_s.read_text(), src_txt, global_aliases)
        raw_s.unlink(missing_ok=True)
        s_out.write_text(post_txt)
        r2 = subprocess.run(["emcc", "-c", str(s_out), "-o", str(o_out)], env=env, capture_output=True, text=True)
        if r2.returncode != 0:
            return (p.name, r2.stderr)
        return None

    if todo_game:
        print(f"[Stufe {fix_bugs}] Kompiliere {len(todo_game)} Spielmodule fuer {js_name}...")
        with ThreadPoolExecutor(max_workers=8) as ex:
            res = list(ex.map(compile_and_post_game, todo_game))
        errs = [r for r in res if r is not None]
        if errs:
            for name, err in errs[:5]:
                print(f"FEHLER in {name}:\n{err}", file=sys.stderr)
            sys.exit(1)

    # Platform units
    plat_units = [
        (
            BASIS_DIR / "platform" / "schweif_asm_and_platform.cpp",
            ["em++", "-std=gnu++14", "-fpermissive", "-fwritable-strings"] + common_flags,
        ),
        (
            BASIS_DIR / "platform" / "dsa_platform_sdl2.cpp",
            ["em++", "-std=gnu++14", "-fpermissive", "-fwritable-strings", "-sUSE_SDL=2"] + common_flags,
        ),
        (
            BASIS_DIR / "platform" / "dsa_audio_cd.cpp",
            [
                "em++", "-std=gnu++14", "-O2", "-S",
                f"-DFIX_BUGS={fix_bugs}", "-DPORT_SKIP_COPYPROT=1",
                f"-I{BASIS_DIR / 'platform' / 'compat'}",
                f"-I{BASIS_DIR / 'platform'}",
                f"-I{src_dir / 'inc'}",
                f"-I{src_dir}",
                f"-I{BASIS_DIR / 'third_party' / 'stb_vorbis'}",
                "-sUSE_SDL=2", "-Wno-everything",
            ],
        ),
        (
            BASIS_DIR / "third_party" / "stb_vorbis" / "stb_vorbis.c",
            ["emcc", "-O2", "-DNDEBUG", f"-ffile-prefix-map={BASIS_DIR}=./Web/basis", "-S", f"-I{BASIS_DIR / 'third_party' / 'stb_vorbis'}", "-Wno-everything"],
        ),
    ]

    for p_src, p_cmd in plat_units:
        s_out = s_dir / f"{p_src.stem}.s"
        o_out = o_dir / f"{p_src.stem}.o"
        if not (s_out.exists() and o_out.exists() and o_out.stat().st_mtime >= p_src.stat().st_mtime):
            subprocess.run(p_cmd + [str(p_src), "-o", str(s_out)], env=env, check=True)
            subprocess.run(["emcc", "-c", str(s_out), "-o", str(o_out)], env=env, check=True)

    pb_cpp_path = stufe_dir / "port_bridges_cpp.cpp"
    pb_s_path = s_dir / "port_bridges_cpp.s"
    pb_o_path = o_dir / "port_bridges_cpp.o"
    if not pb_o_path.exists():
        pb_cpp_path.write_text(PORT_BRIDGES_CPP_SRC)
        subprocess.run(["em++", "-std=gnu++14", "-O2", "-S", str(pb_cpp_path), "-o", str(pb_s_path)], env=env, check=True)
        subprocess.run(["emcc", "-c", str(pb_s_path), "-o", str(pb_o_path)], env=env, check=True)

    # Generate and assemble port_bridges_wasm.s
    wasm_bridges_s = s_dir / "port_bridges_wasm.s"
    wasm_bridges_o = o_dir / "port_bridges_wasm.o"
    wasm_bridges_s.write_text(generate_bridges_wasm_s(s_dir))
    subprocess.run(["emcc", "-c", str(wasm_bridges_s), "-o", str(wasm_bridges_o)], env=env, check=True)

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_js = DIST_DIR / js_name
    pre_js = SRC_WEB_DIR / "pre.js"
    objs = sorted(str(p) for p in o_dir.glob("*.o"))

    link_cmd = [
        "em++",
        "-O2",
        "-sUSE_SDL=2",
        "-sASYNCIFY=1",
        "-sASYNCIFY_STACK_SIZE=262144",
        "-sALLOW_MEMORY_GROWTH=1",
        "-sINITIAL_MEMORY=134217728",
        "-sSTACK_SIZE=4194304",
        "-lidbfs.js",
        "-Wl,--fatal-warnings",
        "-Wl,--wrap=font_print_wrapped",
        "-Wl,--wrap=random_schweif",
        "--pre-js", str(pre_js),
        '-sEXPORTED_RUNTIME_METHODS=["FS","IDBFS","ccall","cwrap","UTF8ToString"]',
        '-sEXPORTED_FUNCTIONS=["_main","_dsa_web_set_volume","_dsa_web_get_volume","_dsa_web_inject_mouse","_dsa_web_inject_key","_dsa_web_set_arrows","_dsa_platform_set_fast_replay","_dsa_web_get_audio_underruns","_dsa_web_get_audio_callbacks","_dsa_web_get_nonzero_frames","_dsa_web_get_voc_mixed_frames","_dsa_web_get_voc_samples","_dsa_web_get_voc_plays","_dsa_web_get_max_switch_block_ms","_dsa_web_get_last_switch_block_ms","_dsa_web_get_current_track","_dsa_web_reset_audio_perf_stats","_dsa_web_start_wav_capture","_dsa_web_stop_wav_capture","_dsa_web_get_wav_capture_frames","_dsa_web_get_wav_capture_nonzero_frames","_dsa_web_get_wav_capture_voc_frames","_dsa_web_get_speech_on","_dsa_web_get_speech_ext_avail","_dsa_web_get_data_on_cd","_dsa_web_get_cd_speech","_dsa_web_get_cd_drive_letter","_dsa_web_get_opened_speechcd_path","_dsa_web_get_opened_speech_path","_dsa_web_clear_seq_log","_dsa_web_get_seq_log"]',
        *objs,
        "-o", str(out_js),
    ]
    print(f"[Stufe {fix_bugs}] Linke {out_js.relative_to(WEB_DIR)}...")
    subprocess.run(link_cmd, env=env, check=True)
    js_txt = out_js.read_text(encoding="utf-8")
    if "/" + "home/web_user" in js_txt:
        js_txt = js_txt.replace("/" + "home/web_user", "/spiel").replace('FS.mkdir("/' + 'home");', "")
        out_js.write_text(js_txt, encoding="utf-8")
    dt = time.time() - t0
    wasm_path = out_js.with_suffix(".wasm")
    split_wasm_elem_section(wasm_path)
    print(
        f"[Stufe {fix_bugs}] Fertig in {dt:.1f}s: {out_js.name} ({out_js.stat().st_size:,} B), {wasm_path.name} ({wasm_path.stat().st_size:,} B)"
    )
    return out_js


def _uleb128(val: int) -> bytes:
    out = bytearray()
    while True:
        b = val & 0x7F
        val >>= 7
        if val == 0:
            out.append(b)
            return bytes(out)
        out.append(b | 0x80)


def _sleb128(val: int) -> bytes:
    out = bytearray()
    while True:
        b = val & 0x7F
        val >>= 7
        if (val == 0 and (b & 0x40) == 0) or (val == -1 and (b & 0x40) != 0):
            out.append(b)
            return bytes(out)
        out.append(b | 0x80)


def split_wasm_elem_section(wasm_path: Path) -> None:
    """Teilt das Wasm-ELEM-Segment bei Funktionsindex ~180 in zwei aktive Segmente,
    damit die fortlaufende LEB128-Funktionsindex-Aufzaehlung (164..198 = 0xa4 0x01 .. 0xc6 0x01)
    nicht zufaellig mit einem 16-Bit-Zahlenfeld aus SCHWEIF.EXE kollidiert."""
    data = wasm_path.read_bytes()
    pos = 8
    out = bytearray(data[:8])
    modified = False
    while pos < len(data):
        sec_start = pos
        sec_id = data[pos]
        pos += 1
        sec_len = 0
        shift = 0
        while True:
            b = data[pos]
            pos += 1
            sec_len |= (b & 0x7F) << shift
            if not (b & 0x80):
                break
            shift += 7
        sec_body = data[pos : pos + sec_len]
        pos += sec_len
        if sec_id == 9:
            p = 0
            def read_uleb() -> int:
                nonlocal p
                v = 0
                s = 0
                while True:
                    b = sec_body[p]
                    p += 1
                    v |= (b & 0x7F) << s
                    if not (b & 0x80):
                        return v
                    s += 7
            seg_cnt = read_uleb()
            if seg_cnt == 1 and sec_body[p] == 0 and sec_body[p + 1] == 0x41:
                p += 2
                base_off = read_uleb()
                if sec_body[p] == 0x0B:
                    p += 1
                    n_funcs = read_uleb()
                    funcs = [read_uleb() for _ in range(n_funcs)]
                    if p == len(sec_body) and 180 in funcs:
                        split_idx = funcs.index(180)
                        f1 = funcs[:split_idx]
                        f2 = funcs[split_idx:]
                        new_body = bytearray()
                        new_body += _uleb128(2)
                        new_body += b"\x00\x41" + _sleb128(base_off) + b"\x0b" + _uleb128(len(f1))
                        for fn in f1:
                            new_body += _uleb128(fn)
                        new_body += b"\x00\x41" + _sleb128(base_off + split_idx) + b"\x0b" + _uleb128(len(f2))
                        for fn in f2:
                            new_body += _uleb128(fn)
                        out.append(9)
                        out += _uleb128(len(new_body))
                        out += new_body
                        modified = True
                        continue
        out += data[sec_start:pos]
    if modified:
        wasm_path.write_bytes(bytes(out))


def copy_static_web_assets() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    for fname in ("index.html", "daten.js", "fflate.min.js", "spielstand_umzug.js"):
        src = SRC_WEB_DIR / fname
        if src.exists():
            shutil.copy2(src, DIST_DIR / fname)
    copying = BASIS_DIR / "COPYING"
    if copying.exists():
        shutil.copy2(copying, DIST_DIR / "COPYING")


def main() -> int:
    arg = (sys.argv[1].lower() if len(sys.argv) > 1 else "alles")
    env = get_em_env()
    stelle_quellen_zusammen()
    global_aliases = load_global_aliases()

    if arg == "alle_stufen":
        for key in ("alles", "wichtig", "original"):
            fb, js_name = STUFEN[key]
            build_stufe(fb, js_name, env, global_aliases)
    else:
        if arg not in STUFEN:
            print(f"Unbekannte Stufe '{arg}'. Erlaubt: original, wichtig, alles, alle_stufen", file=sys.stderr)
            return 1
        fb, js_name = STUFEN[arg]
        build_stufe(fb, js_name, env, global_aliases)

    copy_static_web_assets()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
