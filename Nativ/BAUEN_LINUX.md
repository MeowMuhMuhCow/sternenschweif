# Linux-Port selbst bauen (Sternenschweif, 32 Bit)

Diese Anleitung gilt für einen frischen Klon des Repos `sternenschweif`. Der Linux-Port nutzt denselben Ordner `Nativ/` wie der Windows-Port (`Nativ/src/` ist bereits vorbereitet, `Nativ/platform/` enthält die Linux-Zweige) und dazu `Quelle/inc/` und `Analyse/Namen/namen.tsv` (für die C/C++-Brücken). Sternenschweif läuft nur als 32-Bit-Programm (feste 32-Bit-Objektgrößen im Datensegment). Spieldaten werden zum Bauen nicht gebraucht, nur zum Spielen (deutsche GOG-Fassung C1.02de).

## Voraussetzungen

| Was | Version / Hinweis |
| --- | --- |
| Linux x86_64 (auch WSL) | 32-Bit-Bau mit `-m32`. |
| Python | 3.10 oder neuer (`python3`). |
| GCC/G++ mit 32-Bit-Unterstützung | z. B. Debian/Ubuntu: `gcc-multilib g++-multilib`. Das Paket 1.0.1 wurde mit Ubuntu-GCC 15.2.0 (`15.2.0-16ubuntu1`, `gcc-15-multilib`, `g++-15-multilib`) gebaut. |
| SDL2 für i386 | z. B. `libsdl2-dev:i386` (Paket 1.0.1: SDL2 2.32.10 aus Ubuntu 26.04). |

## Bauen

Aus dem Repo-Ordner:

```bash
python3 Nativ/bauen_port.py alle_stufen --linux
```

- Übersetzt die 305 Einheiten (Spielmodule und Plattformschicht) in drei Fix-Stufen nach `Nativ/build/objs_linux*`, erzeugt mit `tools/generate_bridges.py --elf` die C/C++-Brücken und linkt nach `Nativ/build/`.
- Gelinkt wird mit festem Lader `/lib/ld-linux.so.2` und dem Suchpfad (RPATH) nur `$ORIGIN/lib`, also dem Ordner `lib/` neben dem Programm. Alle Linkschalter stehen in einer Antwortdatei (`build/link_linux_*.rsp`). Nach dem Linken bricht `bauen_port.py` ab, wenn Lader oder RPATH einen anderen Pfad enthalten (z. B. `/tmp/...` einer ausgepackten Toolchain).
- Objekte werden nur nach Dateizeit neu übersetzt. Für ein Paket deshalb in einem frischen Klon bzw. mit leerem `Nativ/build/` bauen. Nach `release/` wird nur mit `--release-kopieren` kopiert.

Ergebnis in `Nativ/build/`: `SCHWEIF_PORT_ORIG`, `SCHWEIF_PORT_WICHTIG`, `SCHWEIF_PORT_ALLES`, `SCHWEIF_PORT` (= ALLES).

## Paket schnüren

```bash
python3 Nativ/tools/paket_linux.py --bin-ordner Nativ/build --vorlage Nativ --ziel /tmp/schweif_paket --tar DSA2_Sternenschweif_Linux_x86.tar.gz
```

- Kopiert Startskripte, `LIESMICH_LINUX.txt`, diese Anleitung, `Probenlog/` und die vier Programme und sammelt die Bibliotheken ein: alles, was die Programme und `libSDL2` nach sich ziehen (SDL2, X11, Wayland, PulseAudio, ALSA, libstdc++, libgcc_s …, Dateiname = SONAME) nach `lib/`, die 32-Bit-glibc mit Lader nach `lib/glibc/`. Gesucht wird zuerst in einer ausgepackten Ubuntu-Toolchain (Ordner in `SCHICK_TOOLCHAIN` oder dort, wo der Compiler die 32-Bit-`libSDL2.so` findet), sonst in `/usr/lib/i386-linux-gnu` und `/usr/lib32`.
- `lib/glibc/` liegt absichtlich nicht im RPATH: Die Startskripte starten das Programm über `lib/glibc/ld-linux.so.2 --library-path lib/glibc:lib`. So braucht das Spiel keine 32-Bit-Pakete des Systems und läuft auch mit älterer System-glibc. Wer die System-glibc nutzen will: `SCHWEIF_SYSTEM_GLIBC=1` oder das Programm direkt starten (dann 32-Bit-glibc ab 2.38 nötig).
- Einzige Änderung an fremden Bibliotheken: der feste Suchpfad von `libpulse.so.0` (`…/pulseaudio`) wird auf `$ORIGIN` umgeschrieben.
- `lib/BIBLIOTHEKEN.txt` nennt Bibliothek, Ubuntu-Paket und Version, `lib/lizenzen/` enthält die Copyright-Dateien der Pakete.
- Das tar.gz ist reproduzierbar (Wurzelordner `release/`, Eigentümer 0/0, feste Zeit, sortiert).

## Prüfen

```bash
python3 Nativ/tools/pruefe_linux_paket.py start  --tar DSA2_Sternenschweif_Linux_x86.tar.gz --spiel KOPIE_DES_SPIELORDNERS --aus /tmp/p1
python3 Nativ/tools/pruefe_linux_paket.py ldd    --tar DSA2_Sternenschweif_Linux_x86.tar.gz --system-glibc ORDNER_MIT_32BIT_GLIBC --aus /tmp/p2
python3 Nativ/tools/pruefe_linux_paket.py rechte --tar DSA2_Sternenschweif_Linux_x86.tar.gz --orig-exe SCHWEIF.EXE --aus /tmp/p3
```

Die Prüfungen laufen in einer bubblewrap-Sandbox (`bwrap`): `/tmp`, `/home`, `/mnt` leer, Umgebung geleert, Paket frisch entpackt, Spielordner schreibgeschützt. Ohne Schalter hat die Sandbox (wie ein frisches 64-Bit-System) gar keine 32-Bit-Bibliotheken; mit `--system-glibc ORDNER` bekommt sie eine 32-Bit-glibc wie nach `apt install libc6-i386`. `start` startet jede Fassung über das Startskript und direkt mit einem kurzen Replay, `replays` spielt Replays aus `tests/`, `rechte` prüft die Programme gegen jedes 64-Byte-Fenster der Original-`SCHWEIF.EXE` (Soll: 0).

## Bytegleichheit

Zwei frische Bauten mit derselben Toolchain sind bytegleich. Mit dem GCC und SDL2 der eigenen Distribution entsteht ein Programm mit anderen Bytes, aber gleichem Verhalten.
