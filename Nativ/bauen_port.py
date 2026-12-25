#!/usr/bin/env python3
"""
bauen_port.py - Gesamtbau-Skript fuer den nativen 32-Bit-Windows-Port (Etappe 1)
von DSA 2: Sternenschweif (CD-Version C1.02 de).

Verwendung:
    python3 Port/bauen_port.py                  # baut FIX_BUGS=2 (alles) -> SCHWEIF_PORT.EXE + SCHWEIF_PORT_ALLES.EXE
    python3 Port/bauen_port.py wichtig          # baut FIX_BUGS=1         -> SCHWEIF_PORT.EXE + SCHWEIF_PORT_WICHTIG.EXE
    python3 Port/bauen_port.py original         # baut FIX_BUGS=0         -> SCHWEIF_PORT.EXE + SCHWEIF_PORT_ORIG.EXE
    python3 Port/bauen_port.py alle_stufen      # baut alle 3 Stufen (ORIG, WICHTIG, ALLES + SCHWEIF_PORT.EXE)
    python3 Port/bauen_port.py alles -DFIX_0042=0 -DFIX_PROBENLOG=1 -DPORT_SKIP_COPYPROT=0

Linux (32 Bit, K117):
    python3 bauen_port.py alle_stufen --linux
    -> build/SCHWEIF_PORT_ORIG, _WICHTIG, _ALLES und SCHWEIF_PORT (= ALLES); Lader /lib/ld-linux.so.2, RPATH nur
       $ORIGIN/lib (wird nach dem Linken geprueft). Objekte in build/objs_linux* werden nur nach Dateizeit neu
       uebersetzt: fuer ein Paket in einem frischen Klon bzw. mit leerem build/ bauen. Nach release/ wird nur mit
       --release-kopieren kopiert. Paket: tools/paket_linux.py (BAUEN_LINUX.md).

Ablauf:
1. Fuehrt Port/tools/prepare_sources.py aus (kopiert Quelle/ nach Port/src/
   und wendet die nativen Port-Anpassungen an; Quelle/ bleibt 100 % unangetastet).
2. Kompiliert die 301 C/C++-Module des Spiels sowie die SDL2-Plattformschicht parallel mit
   32-Bit-MinGW-GCC (-m32 -mabi=sysv -fpack-struct=1 -funsigned-char).
3. Erzeugt ueber Port/tools/generate_bridges.py die C/C++-Symbolbruecken (port_bridges.cpp)
   und Daten-Aliase (data_aliases.ld) und linkt das native Windows-Executable nach Port/build/.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import glob
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

PORT_DIR = Path(__file__).resolve().parent
ROOT_DIR = PORT_DIR.parent


def _default_win_root() -> Path:
    if os.name == "nt":
        return Path(os.environ.get("SystemDrive", "C:") + "\\")
    parts = PORT_DIR.parts
    if len(parts) >= 3 and len(parts[2]) == 1:
        return Path("/") / parts[1] / parts[2]
    return Path("/tmp")


_WIN_ROOT = _default_win_root()
MINGW_BIN_WSL = os.environ.get(
    "SCHWEIF_MINGW_BIN",
    str(_WIN_ROOT / "Program Files (x86)" / "Embarcadero" / "Dev-Cpp" / "TDM-GCC-64" / "bin"),
)

STUFEN = {
    "original": (0, "SCHWEIF_PORT_ORIG.EXE"),
    "0":        (0, "SCHWEIF_PORT_ORIG.EXE"),
    "wichtig":  (1, "SCHWEIF_PORT_WICHTIG.EXE"),
    "1":        (1, "SCHWEIF_PORT_WICHTIG.EXE"),
    "alles":    (2, "SCHWEIF_PORT_ALLES.EXE"),
    "2":        (2, "SCHWEIF_PORT_ALLES.EXE"),
}

WRAP_FLAGS = [
    "-Wl,--wrap=_open", "-Wl,--wrap=open",
    "-Wl,--wrap=_creat", "-Wl,--wrap=creat",
    "-Wl,--wrap=_read", "-Wl,--wrap=read",
    "-Wl,--wrap=_write", "-Wl,--wrap=write",
    "-Wl,--wrap=_lseek", "-Wl,--wrap=lseek",
    "-Wl,--wrap=_close", "-Wl,--wrap=close",
    "-Wl,--wrap=_filelength", "-Wl,--wrap=filelength",
    "-Wl,--wrap=_tell", "-Wl,--wrap=tell",
    "-Wl,--wrap=_unlink", "-Wl,--wrap=unlink",
    "-Wl,--wrap=_chdir", "-Wl,--wrap=chdir",
    "-Wl,--wrap=_mkdir", "-Wl,--wrap=mkdir",
    "-Wl,--wrap=font_print_wrapped",
    "-Wl,--wrap=random_schweif",
]


def get_mingw_env() -> dict[str, str]:
    env = os.environ.copy()
    env["PATH"] = f"{MINGW_BIN_WSL}:{env.get('PATH', '')}"
    env["WSLENV"] = "PATH/l"
    return env


def strip_data_align(asm_path: Path, is_linux: bool = False) -> None:
    asm_txt = asm_path.read_text(encoding="latin-1")
    out_lines: list[str] = []
    in_data_or_bss = False
    for line in asm_txt.splitlines(True):
        s = line.strip()
        if is_linux and (s.startswith(".section\t.rodata") or s.startswith(".section .rodata") or s == ".rodata"):
            in_data_or_bss = False
            out_lines.append('\t.section\t.wrodata,"aw",@progbits\n')
            continue
        if s.startswith(".data") or s.startswith(".bss"):
            in_data_or_bss = True
        elif s.startswith(".text") or s.startswith(".section"):
            in_data_or_bss = False
        if in_data_or_bss and s.startswith(".align"):
            continue
        out_lines.append(line)
    asm_path.write_text("".join(out_lines), encoding="latin-1")


def compile_unit(cmd: list[str], env: dict[str, str], cwd: Path | None = None) -> tuple[int, str]:
    res = subprocess.run(
        cmd,
        cwd=str(cwd or ROOT_DIR),
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="latin-1",
        timeout=180,
    )
    return res.returncode, res.stdout


def patch_pe_rdata_writable(exe_path: Path) -> None:
    data = bytearray(exe_path.read_bytes())
    idx = data.find(b".rdata\x00\x00")
    if idx != -1:
        flags = int.from_bytes(data[idx + 36 : idx + 40], "little") | 0x80000000
        data[idx + 36 : idx + 40] = flags.to_bytes(4, "little")
        exe_path.write_bytes(data)
        time.sleep(0.3)


LINUX_LADER = {"-m32": "/lib/ld-linux.so.2", "-m64": "/lib64/ld-linux-x86-64.so.2"}
RELEASE_KOPIEREN = False  # --release-kopieren: Linux-Programme zusaetzlich nach release/


def toolchain_ordner() -> Path | None:
    """Wurzel einer ausgepackten Ubuntu-Toolchain oder None. SCHICK_TOOLCHAIN=ORDNER legt sie fest; sonst gilt der
    Ordner, in dem der Compiler (ggf. ein Wrapper in ~/.local/bin) die 32-Bit-libSDL2.so findet
    (<Wurzel>/usr/lib/i386-linux-gnu/libSDL2.so)."""
    if os.environ.get("SCHICK_TOOLCHAIN"):
        return Path(os.environ["SCHICK_TOOLCHAIN"])
    try:
        aus = subprocess.run(["g++", "-m32", "-print-file-name=libSDL2.so"], text=True, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, timeout=60).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None
    p = Path(os.path.normpath(aus)) if aus and os.path.isabs(aus) else None
    if p is None or not p.exists() or len(p.parents) < 4 or p.parents[3] == Path("/"):
        return None
    return p.parents[3]


def linux_rpath_link() -> list[str]:
    """Bibliotheksordner einer ausgepackten Toolchain (toolchain_ordner) fuer -rpath-link (nur fuer den Linker)."""
    tc = toolchain_ordner()
    if tc is None:
        return []
    return [str(tc / d) for d in ("usr/lib32", "usr/lib/i386-linux-gnu", "usr/lib/i386-linux-gnu/pulseaudio",
                                  "lib/i386-linux-gnu") if (tc / d).is_dir()]


def elf_lader_und_suchpfade(pfad: Path) -> tuple[str, list[str]]:
    """Programm-Interpreter (Lader) und alle RPATH/RUNPATH-Eintraege einer ELF-Datei (32 oder 64 Bit)."""
    import struct
    d = pfad.read_bytes()
    if d[:4] != b"\x7fELF":
        raise RuntimeError(f"{pfad.name} ist keine ELF-Datei.")
    b64 = d[4] == 2
    if b64:
        e_phoff = struct.unpack_from("<Q", d, 32)[0]
        e_phentsize, e_phnum = struct.unpack_from("<HH", d, 54)
    else:
        e_phoff = struct.unpack_from("<I", d, 28)[0]
        e_phentsize, e_phnum = struct.unpack_from("<HH", d, 42)
    lader, loads, dyn = "", [], None
    for i in range(e_phnum):
        o = e_phoff + i * e_phentsize
        if b64:
            p_type, _, p_offset, p_vaddr, _, p_filesz = struct.unpack_from("<IIQQQQ", d, o)
        else:
            p_type, p_offset, p_vaddr, _, p_filesz = struct.unpack_from("<IIIII", d, o)
        if p_type == 3:
            lader = d[p_offset:p_offset + p_filesz].split(b"\0")[0].decode("latin-1")
        elif p_type == 1:
            loads.append((p_vaddr, p_offset, p_filesz))
        elif p_type == 2:
            dyn = (p_offset, p_filesz)
    pfade: list[str] = []
    if dyn:
        fmt, gr = ("<qQ", 16) if b64 else ("<iI", 8)
        eintraege = [struct.unpack_from(fmt, d, dyn[0] + k) for k in range(0, dyn[1], gr)]
        strtab_va = next(v for t, v in eintraege if t == 5)
        strtab = next(off + strtab_va - va for va, off, sz in loads if va <= strtab_va < va + sz)
        for t, v in eintraege:
            if t in (15, 29):
                pfade += d[strtab + v:d.index(b"\0", strtab + v)].decode("latin-1").split(":")
    return lader, pfade


# K132 (Hinweis von Obi-Wahn): Diese Namen gehoeren nur dem Spiel. Blieben sie sichtbar, naehmen auch nachgeladene
# Bibliotheken (Mesa, LLVM) die Speicherverwaltung des Spiels und stuerzten ab.
NUR_LOKAL = "{ local: _Znw*; _Zna*; _Zdl*; _Zda*; _ZT*; _Unwind_*; __gxx_personality_sj0; __cyg_profile_func_*; };\n"


def pruefe_lokale_symbole(exe: Path) -> None:
    """Bricht ab, wenn das Programm new/delete oder C++-Typtabellen nach aussen anbietet."""
    aus = subprocess.run(["nm", "-D", "--defined-only", str(exe)], capture_output=True, text=True, check=True).stdout
    offen = [z.split()[-1] for z in aus.splitlines() if re.search(r" (_Zn[wa]|_Zd[la]|_ZT)", z)]
    if offen:
        raise SystemExit(f"FEHLER: {exe.name} exportiert {', '.join(offen)}")
    print(f"      Symbole: {exe.name} exportiert weder new/delete noch Typtabellen", flush=True)


def pruefe_elf_pfade(pfad: Path, arch_flag: str) -> None:
    """Abbruch, wenn das Programm einen anderen Lader als den Standardort oder einen Suchpfad ausser $ORIGIN enthaelt
    (z. B. /tmp/... einer ausgepackten Toolchain - so ein Programm startet auf keinem anderen Rechner)."""
    lader, pfade = elf_lader_und_suchpfade(pfad)
    soll = LINUX_LADER.get(arch_flag, LINUX_LADER["-m32"])
    fremd = [p for p in pfade if not p.startswith("$ORIGIN")]
    if lader != soll or fremd or not pfade:
        raise RuntimeError(f"{pfad.name}: Lader '{lader}' (Soll {soll}), Suchpfade {pfade} - nicht verteilbar.")
    print(f"      Pruefung: Lader {lader}, RPATH {':'.join(pfade)}")


def build_stufe(
    fix_bugs: int,
    exe_name: str,
    extra_defines: list[str],
    copy_to_default: bool,
    is_linux: bool = False,
    arch_flag: str = "-m32",
) -> Path:
    env = os.environ.copy() if is_linux else get_mingw_env()
    cc = "gcc" if is_linux else "gcc.exe"
    cxx = "g++" if is_linux else "g++.exe"
    if is_linux and exe_name.endswith(".EXE"):
        exe_name = exe_name[:-4]
    port_rel = PORT_DIR.relative_to(ROOT_DIR).as_posix()
    build_dir = PORT_DIR / "build"
    if is_linux:
        arch_tag = "_64" if arch_flag == "-m64" else ""
        ref_obj_dir = build_dir / f"objs_linux{arch_tag}"
        obj_dir = build_dir / (f"objs_linux{arch_tag}" if fix_bugs == 2 and not extra_defines else f"objs_linux{arch_tag}_fix{fix_bugs}")
    else:
        ref_obj_dir = build_dir / "objs"
        obj_dir = build_dir / ("objs" if fix_bugs == 2 and not extra_defines else f"objs_fix{fix_bugs}")
    obj_dir.mkdir(parents=True, exist_ok=True)

    def_flags = [f"-DFIX_BUGS={fix_bugs}", "-DPORT_SKIP_COPYPROT=1"] + extra_defines
    inc_flags = [
        f"-I{port_rel}/platform/compat",
        f"-I{port_rel}/platform",
        f"-I{port_rel}/src/inc",
        f"-I{port_rel}/src",
    ]
    if not is_linux:
        inc_flags += [
            f"-I{port_rel}/third_party/SDL2/include",
            f"-I{port_rel}/third_party/SDL2/include/SDL2",
        ]
    inc_flags.append(f"-I{port_rel}/third_party/stb_vorbis")
    common_flags = [
        arch_flag, "-mabi=sysv", "-O2", "-fno-toplevel-reorder",
        "-fno-zero-initialized-in-bss", "-fno-common",
        "-fno-aggressive-loop-optimizations", "-fno-strict-aliasing",
        "-fwrapv", "-fno-delete-null-pointer-checks",
        "-fpack-struct=1", "-funsigned-char", "-w",
        "-Dfar=", "-Dhuge=", "-Dnear=", "-Dinterrupt=", "-Dcdecl=",
    ]
    if is_linux:
        common_flags += ["-fno-pie", "-fno-pic", "-fpermissive", "-U_FORTIFY_SOURCE", "-D_FORTIFY_SOURCE=0"]

    src_dir = PORT_DIR / "src"
    game_sources = sorted(
        list(src_dir.glob("SEG*.C"))
        + list(src_dir.glob("SEG*.CPP"))
        + list((src_dir / "Overlays").glob("OVL*.C"))
        + list((src_dir / "Overlays").glob("OVL*.CPP"))
    )

    h_mtime = max((p.stat().st_mtime for p in (src_dir / "inc").glob("*.h")), default=0.0)
    fix_a_macros: set[str] = set()
    if fix_bugs == 1 and not extra_defines and (src_dir / "inc" / "s_fix.h").exists():
        import re
        fix_h_txt = (src_dir / "inc" / "s_fix.h").read_text(encoding="latin-1", errors="ignore")
        fix_a_macros = set(re.findall(r"#define\s+(FIX_\d+)\s+FIX_STUFE_A", fix_h_txt))

    c_game: list[Path] = []
    cpp_game: list[Path] = []
    for s_path in game_sources:
        stem = s_path.stem
        obj_path = obj_dir / f"{stem}.o"
        if obj_path.exists() and obj_path.stat().st_mtime >= max(s_path.stat().st_mtime, h_mtime):
            continue
        if obj_dir != ref_obj_dir and not extra_defines:
            ref_o = ref_obj_dir / f"{stem}.o"
            if ref_o.exists() and ref_o.stat().st_mtime >= max(s_path.stat().st_mtime, h_mtime):
                src_txt = s_path.read_text(encoding="latin-1", errors="ignore")
                if ("FIX_" not in src_txt and "s_plog.h" not in src_txt) or (fix_bugs == 1 and not any(m in src_txt for m in fix_a_macros)):
                    shutil.copy2(ref_o, obj_path)
                    continue
        if s_path.suffix.upper() == ".C":
            c_game.append(s_path)
        else:
            cpp_game.append(s_path)

    plat_sources = [
        (PORT_DIR / "platform" / "schweif_asm_and_platform.cpp", obj_dir / "schweif_asm_and_platform.o", True),
        (PORT_DIR / "platform" / "dsa_platform_sdl2.cpp", obj_dir / "dsa_platform_sdl2.o", True),
        (PORT_DIR / "third_party" / "stb_vorbis" / "stb_vorbis.c", obj_dir / "stb_vorbis.o", False),
        (PORT_DIR / "platform" / "dsa_audio_cd.cpp", obj_dir / "dsa_audio_cd.o", True),
    ]
    if not is_linux:
        plat_sources.insert(
            2,
            (PORT_DIR / "third_party" / "SDL2" / "sdl2_win32_provider.c", obj_dir / "sdl2_win32_provider.o", False),
        )
    plat_tasks: list[tuple[str, list[str]]] = []
    for p_src, p_obj, is_cpp in plat_sources:
        if p_obj.exists() and p_obj.stat().st_mtime >= p_src.stat().st_mtime:
            continue
        if obj_dir != ref_obj_dir and not extra_defines:
            ref_po = ref_obj_dir / p_obj.name
            if ref_po.exists() and ref_po.stat().st_mtime >= p_src.stat().st_mtime:
                shutil.copy2(ref_po, p_obj)
                continue
        rel_src = p_src.relative_to(ROOT_DIR).as_posix()
        rel_obj = p_obj.relative_to(ROOT_DIR).as_posix()
        # stb_vorbis, SDL/pthread und waveOut-Header duerfen nicht mit -fpack-struct=1 uebersetzt werden.
        no_pack_files = ("stb_vorbis.c", "dsa_audio_cd.cpp", "dsa_platform_sdl2.cpp", "schweif_asm_and_platform.cpp") if is_linux else ("stb_vorbis.c", "dsa_audio_cd.cpp")
        unit_flags = [f for f in common_flags if not (p_src.name in no_pack_files and f == "-fpack-struct=1")]
        if is_cpp:
            cmd = [cxx, "-fpermissive"] + unit_flags + def_flags + inc_flags + ["-c", rel_src, "-o", rel_obj]
        else:
            cmd = [cc, "-std=gnu99"] + unit_flags + inc_flags + ["-c", rel_src, "-o", rel_obj]
        plat_tasks.append((p_src.name, cmd))

    total_units = len(c_game) + len(cpp_game) + len(plat_tasks)
    if total_units > 0:
        print(f"[2/4] Kompiliere {total_units} Einheiten fuer FIX_BUGS={fix_bugs} ({exe_name}) im Batch-Modus...")
        inst_flags = ["-finstrument-functions", "-finstrument-functions-exclude-file-list=inc,include,compat"]
        obj_inc_flags = [
            "-I../../platform/compat",
            "-I../../platform",
            "-I../../src/inc",
            "-I../../src",
            "-I../../third_party/SDL2/include",
            "-I../../third_party/SDL2/include/SDL2",
        ]
        asm_files: list[Path] = []
        for is_cpp, file_list in ((False, c_game), (True, cpp_game)):
            for i in range(0, len(file_list), 50):
                chunk = file_list[i : i + 50]
                rel_srcs = [os.path.relpath(p, obj_dir).replace("\\", "/") for p in chunk]
                if not is_cpp:
                    cmd_s = [cc, "-x", "c", "-std=gnu99"] + inst_flags + common_flags + def_flags + obj_inc_flags + ["-S"] + rel_srcs
                else:
                    cmd_s = [cxx, "-fpermissive"] + inst_flags + common_flags + def_flags + obj_inc_flags + ["-S"] + rel_srcs
                rc, out = compile_unit(cmd_s, env, cwd=obj_dir)
                if rc != 0:
                    print(f"FEHLER beim Kompilieren:\n{out}", file=sys.stderr)
                    sys.exit(1)
                for p in chunk:
                    asm_p = obj_dir / f"{p.stem}.s"
                    strip_data_align(asm_p, is_linux=is_linux)
                    asm_files.append(asm_p)

        for i in range(0, len(asm_files), 50):
            chunk = asm_files[i : i + 50]
            s_names = [p.name for p in chunk]
            rc, out = compile_unit([cc, arch_flag, "-c"] + s_names, env, cwd=obj_dir)
            for p in chunk:
                try:
                    p.unlink()
                except OSError:
                    pass
            if rc != 0:
                print(f"FEHLER beim Assemblieren:\n{out}", file=sys.stderr)
                sys.exit(1)

        for name, cmd in plat_tasks:
            rc, out = compile_unit(cmd, env)
            if rc != 0:
                print(f"FEHLER in {name}:\n{out}", file=sys.stderr)
                sys.exit(1)
    else:
        print(f"[2/4] Alle Objektdateien fuer FIX_BUGS={fix_bugs} aktuell.")

    game_recompiled = bool(c_game or cpp_game)
    bridges_obj = obj_dir / "port_bridges.o"
    gen_script = PORT_DIR / "tools" / "generate_bridges.py"
    bridges_src = PORT_DIR / "src" / ("port_bridges_linux.cpp" if is_linux else "port_bridges.cpp")
    ld_aliases = build_dir / ("data_aliases_linux.ld" if is_linux else "data_aliases.ld")
    if game_recompiled or not bridges_obj.exists() or not bridges_src.exists() or gen_script.stat().st_mtime > bridges_obj.stat().st_mtime:
        print("[3/4] Erzeuge C/C++-Bruecken (generate_bridges.py)...")
        gen_cmd = [sys.executable, str(gen_script)]
        if is_linux:
            gen_cmd += [
                "--elf",
                f"--obj-dir={obj_dir}",
                f"--out-ld={ld_aliases}",
                f"--out-cpp={bridges_src}",
            ]
        subprocess.run(
            gen_cmd,
            cwd=str(ROOT_DIR),
            check=True,
            stdin=subprocess.DEVNULL,
            timeout=60,
        )
    ref_bridges_obj = ref_obj_dir / "port_bridges.o"
    if not bridges_obj.exists() and obj_dir != ref_obj_dir and ref_bridges_obj.exists() and ref_bridges_obj.stat().st_mtime >= bridges_src.stat().st_mtime:
        shutil.copy2(ref_bridges_obj, bridges_obj)
    if not bridges_obj.exists() or bridges_src.stat().st_mtime > bridges_obj.stat().st_mtime:
        rc, out = compile_unit(
            [cxx, "-fpermissive"]
            + common_flags
            + ["-c", bridges_src.relative_to(ROOT_DIR).as_posix(), "-o", bridges_obj.relative_to(ROOT_DIR).as_posix()],
            env,
        )
        if rc != 0:
            print(f"FEHLER in {bridges_src.name}:\n{out}", file=sys.stderr)
            sys.exit(1)
    else:
        print("[3/4] C/C++-Bruecken (port_bridges.o) aktuell.")

    out_exe = build_dir / exe_name
    objs = sorted(p.relative_to(ROOT_DIR).as_posix() for p in obj_dir.glob("*.o"))
    if is_linux:
        # K117: Lader fest am Standardort, Suchpfad (RPATH, gilt auch fuer die Abhaengigkeiten von libSDL2) nur lib/
        # neben dem Programm; Toolchain-Ordner nur in -rpath-link. Alle Schalter stehen in einer Antwortdatei: ein
        # Compiler-Wrapper, der bei "-m32" eigene Lader-/RPATH-Schalter anhaengt (ausgepackte Toolchain), sieht sie so nicht.
        rl = linux_rpath_link()
        lokal = build_dir / "nur_lokal.map"
        lokal.write_text(NUR_LOKAL, encoding="utf-8")
        link_args = (
            [arch_flag, "-no-pie", "-O2", "-Wl,--allow-multiple-definition",
             f"-Wl,--dynamic-linker={LINUX_LADER.get(arch_flag, LINUX_LADER['-m32'])}",
             "-Wl,--disable-new-dtags", "-Wl,-rpath,$ORIGIN/lib",
             f"-Wl,--version-script={lokal.relative_to(ROOT_DIR).as_posix()}"]
            + ([f"-Wl,-rpath-link,{':'.join(rl)}"] if rl else [])
            + WRAP_FLAGS
            + objs
            + [
                ld_aliases.relative_to(ROOT_DIR).as_posix(),
                "-lSDL2",
                "-lpthread",
                "-ldl",
                "-lm",
                "-o",
                out_exe.relative_to(ROOT_DIR).as_posix(),
            ]
        )
        rsp = build_dir / f"link_linux_{exe_name}.rsp"
        rsp.write_text("\n".join(link_args) + "\n", encoding="utf-8")
        link_cmd = [cxx, "@" + rsp.relative_to(ROOT_DIR).as_posix()]
    else:
        link_cmd = (
            [cxx, "-m32", "-mwindows", "-O2", "-Wl,-S", "-Wl,--allow-multiple-definition"]
            + WRAP_FLAGS
            + objs
            + [
                f"{port_rel}/build/data_aliases.ld",
                "-lwinmm",
                "-lgdi32",
                "-luser32",
                "-lshell32",
                "-o",
                out_exe.relative_to(ROOT_DIR).as_posix(),
            ]
        )
    print(f"[4/4] Linke {out_exe.relative_to(ROOT_DIR)}...")
    rc, out = compile_unit(link_cmd, env)
    if rc != 0:
        print(f"LINKER-FEHLER:\n{out}", file=sys.stderr)
        sys.exit(1)

    if is_linux:
        pruefe_elf_pfade(out_exe, arch_flag)
        pruefe_lokale_symbole(out_exe)
    if not is_linux:
        patch_pe_rdata_writable(out_exe)
        release_dirs = [PORT_DIR / "release"] + list(ROOT_DIR.parent.glob("*Schicksalsklinge*/Starter/release"))
        for rdir in release_dirs:
            if rdir.exists():
                shutil.copy2(out_exe, rdir / exe_name)
    elif RELEASE_KOPIEREN:
        rdir = PORT_DIR / "release"
        if rdir.exists():
            shutil.copy2(out_exe, rdir / exe_name)
    if copy_to_default:
        default_name = "SCHWEIF_PORT" if is_linux else "SCHWEIF_PORT.EXE"
        default_exe = build_dir / default_name
        if out_exe != default_exe:
            shutil.copy2(out_exe, default_exe)
            print(f"      Kopiert nach {default_exe.relative_to(ROOT_DIR)} ({default_exe.stat().st_size:,} Bytes)")
        if not is_linux:
            for rdir in release_dirs:
                if rdir.exists():
                    shutil.copy2(default_exe, rdir / default_name)
        elif RELEASE_KOPIEREN:
            rdir = PORT_DIR / "release"
            if rdir.exists():
                shutil.copy2(default_exe, rdir / default_name)
    return out_exe


def main() -> int:
    args = sys.argv[1:]
    stufe_arg = "alles"
    extra_defines: list[str] = []
    is_linux = False
    arch_flag = "-m32"
    global RELEASE_KOPIEREN
    for a in args:
        if a == "--linux":
            is_linux = True
        elif a == "--release-kopieren":
            RELEASE_KOPIEREN = True
        elif a.startswith("--arch="):
            arch_flag = a.split("=", 1)[1]
        elif a.startswith("-D"):
            extra_defines.append(a)
        elif a != "--prepare":
            stufe_arg = a.lower()

    prep_py = PORT_DIR / "tools" / "prepare_sources.py"
    schweif_h = PORT_DIR / "src" / "inc" / "schweif.h"
    if not schweif_h.exists() or "--prepare" in args or prep_py.stat().st_mtime > schweif_h.stat().st_mtime:
        print("[1/4] Bereite Quellen in Port/src/ vor...")
        subprocess.run(
            [sys.executable, str(PORT_DIR / "tools" / "prepare_sources.py")],
            cwd=str(ROOT_DIR),
            check=True,
            stdin=subprocess.DEVNULL,
            timeout=60,
        )
    else:
        print("[1/4] Port/src/ bereits vorbereitet (nutze --prepare zum Neuaufsetzen).")

    if stufe_arg == "alle_stufen":
        for key in ("alles", "wichtig", "original"):
            fb, exe_name = STUFEN[key]
            build_stufe(fb, exe_name, extra_defines, copy_to_default=(key == "alles"), is_linux=is_linux, arch_flag=arch_flag)
    else:
        if stufe_arg not in STUFEN:
            print(f"Unbekannte Stufe '{stufe_arg}'. Erlaubt: original (0), wichtig (1), alles (2), alle_stufen", file=sys.stderr)
            return 1
        fb, exe_name = STUFEN[stufe_arg]
        build_stufe(fb, exe_name, extra_defines, copy_to_default=True, is_linux=is_linux, arch_flag=arch_flag)

    print("Bau erfolgreich abgeschlossen.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
