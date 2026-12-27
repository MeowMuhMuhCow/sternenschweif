# Lizenzen und Urheberrechtsnachweise – DSA 2: Sternenschweif (Browser-Edition)

Dieses Projekt (die **Browser-/WebAssembly-Portierung** von *Das Schwarze Auge: Sternenschweif*, CD-Fassung C1.02 de) steht unter der **GNU General Public License Version 3 (GPL v3)**. Der vollständige Lizenzhinweis liegt in den Dateien `Nativ/COPYING`, `Browser/dist/COPYING` und `Browser/pages/COPYING`.

---

## 1. Hauptprojekt & C/C++-Rekonstruktion (GPL v3)

- **Bright-Eyes** – C/C++-Rekonstruktion der Nordlandtrilogie (*DSA 1: Die Schicksalsklinge* & *DSA 2: Sternenschweif* CD-Version C1.02 de)
  - **Repository:** <https://github.com/shihan42/Bright-Eyes>
  - **Lizenz:** GNU General Public License Version 3 (GPL v3)
  - **Verwendung:** Grundlage der 301 dekompilierten C/C++-Segmente und Overlays (`SEG001`..`SEG045`, `OVL001`..`OVL268`) in `Nativ/src/`.

- **MobileEyes** (*DSA 1/2 Portierungs- und Browser-Architektur*)
  - **Autor:** Gero Ohrner (`Kerygma83`)
  - **Repository:** <https://github.com/Kerygma83/mobile-eyes>
  - **Lizenz:** GNU General Public License Version 3 (GPL v3)
  - **Verwendung:** Vorbild für die WebAssembly-/Browser-Einbettung (IndexedDB-Spieldatenhaltung, IDBFS-Spielstandssicherung, 4:3-Bühne).

---

## 2. Eingebundene Drittbibliotheken (GPL-v3-kompatibel)

### 2.1 `fflate` (`Browser/src_web/fflate.min.js`, `Browser/dist/fflate.min.js`)
- **Version:** 0.8.3
- **Autor:** Arjun Barrett (`101arrowz`)
- **Repository:** <https://github.com/101arrowz/fflate>
- **Lizenz:** MIT-Lizenz (vollständig GPL-v3-kompatibel)
- **Verwendung:** Entpacken von ZIP-Archiven bei der Spieldaten-Ablage sowie Packen/Entpacken beim Spielstand-Export und -Import im Browser.

### 2.2 `stb_vorbis` (`Nativ/third_party/stb_vorbis/stb_vorbis.c`)
- **Autor:** Sean Barrett
- **Repository:** <https://github.com/nothings/stb>
- **Lizenz:** Public Domain / MIT-Lizenz (Dual-licensed)
- **Verwendung:** Stückweises Streaming-Dekodieren (`stb_vorbis_open_memory` + `stb_vorbis_get_samples_short_interleaved`) der CD-Musikstücke (`MUSIC/Track02.ogg` … `Track22.ogg`) in den 2,0-Sekunden-Stereo-Ringpuffer.

### 2.3 Emscripten SDK & SDL2-Port (`-sUSE_SDL=2`)
- **Emscripten Runtime:** MIT-Lizenz / University of Illinois/NCSA Open Source License (<https://github.com/emscripten-core/emscripten>)
- **SDL2 (Simple DirectMedia Layer 2):** zlib-Lizenz (<https://www.libsdl.org/>)
- **Verwendung:** 320×200-VGA-Canvas-Ausgabe, Maus-/Tastatureingabe, WebAudio-Ausgabe (`want.samples = 4096`) und Dateisystem (`MEMFS` + `IDBFS`).

---

## 3. Hinweis zu den Original-Spieldaten

**Weder im Quellverzeichnis noch in `Browser/dist/` oder `Browser/pages/` sind urheberrechtlich geschützte Original-Spieldaten (`STAR.DAT`, `STARCD.DAT`, `SPEECH.DAT`, `SPEECHCD.DAT`, `FX.DAT`, `RAW.DAT`, `SCHWEIF.EXE`, `gamea.gog`, `.OGG`-Tracks usw.) enthalten.**
Alle Spieldateien werden vom Nutzer aus seiner eigenen legalen Installation (z. B. GOG *Realms of Arkania 2* oder Original-CD) ausschließlich lokal im eigenen Browser gelesen (IndexedDB `sternenschweif-spieldaten`) und niemals hochgeladen.
