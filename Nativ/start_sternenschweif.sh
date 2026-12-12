#!/usr/bin/env bash
# ===========================================================================
# Startskript fuer Das Schwarze Auge: Sternenschweif (Nativer Linux/macOS-Port)
# ===========================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT_EXE_NAME="${PORT_EXE_NAME:-SCHWEIF_PORT}"
PROBENLOG="${PROBENLOG:-0}"

# Bibliotheken: siehe Abschnitt "Starten" am Ende (K117, Paket 1.0.1). Kein LD_LIBRARY_PATH, damit Python/Tk
# (Probenlog-Fenster) weiter die Bibliotheken des Systems nimmt.

if [[ "${1:-}" == "--probenlog" || "${1:-}" == "log" ]]; then
    PROBENLOG=1
    shift
fi

has_star_dat() {
    local d="$1"
    [[ -d "$d" ]] && find "$d" -maxdepth 2 \( -iname "STAR.DAT" -o -iname "SCHWEIF.EXE" \) -print -quit 2>/dev/null | grep -q .
}

SPIELPFAD="${SPIELPFAD:-}"
if [[ -n "${1:-}" ]] && has_star_dat "$1"; then
    SPIELPFAD="$(cd "$1" && pwd)"
    shift
fi

for sp_file in "$SCRIPT_DIR/SPIELPFAD.txt" "$SCRIPT_DIR/../SPIELPFAD.txt" "$PWD/SPIELPFAD.txt"; do
    if [[ -z "$SPIELPFAD" && -f "$sp_file" ]]; then
        CAND_FILE="$(tr -d '\r\n' < "$sp_file")"
        if [[ "$CAND_FILE" =~ ^([A-Za-z]):[\\/](.*)$ ]]; then
            DRV="$(echo "${BASH_REMATCH[1]}" | tr 'A-Z' 'a-z')"
            REL="${BASH_REMATCH[2]//\\//}"
            CAND_FILE="/mnt/$DRV/$REL"
        fi
        if [[ -n "$CAND_FILE" ]] && has_star_dat "$CAND_FILE"; then
            SPIELPFAD="$CAND_FILE"
            break
        fi
    fi
done

if [[ -z "$SPIELPFAD" ]] || ! has_star_dat "$SPIELPFAD"; then
    for cand in \
        "$SCRIPT_DIR" \
        "$SCRIPT_DIR/.." \
        "$HOME/GOG Games/Realms of Arkania 2" \
        "$HOME/GOG Games/Das Schwarze Auge - Sternenschweif" \
        "$HOME/GOG Games/Sternenschweif" \
        "$HOME/.local/share/Steam/steamapps/common/Realms of Arkania 2" \
        "$HOME/.local/share/Steam/steamapps/common/Realms of Arkania - Star Trail Classic" \
        "$HOME/Games/gog/realms-of-arkania-2" \
        "$HOME/Games/Heroic/Realms of Arkania 2" \
        "$HOME/.wine/drive_c/GOG Games/Realms of Arkania 2"; do
        if has_star_dat "$cand"; then
            SPIELPFAD="$(cd "$cand" && pwd)"
            break
        fi
    done
fi

if [[ -z "$SPIELPFAD" ]] || ! has_star_dat "$SPIELPFAD"; then
    echo "[FEHLER] Spielordner mit DATA/STAR.DAT bzw. SCHWEIF.EXE nicht gefunden." >&2
    echo "Bitte Pfad in $SCRIPT_DIR/SPIELPFAD.txt eintragen oder als ersten Parameter uebergeben:" >&2
    echo "  ./start_sternenschweif.sh \"/pfad/zu/Sternenschweif\"" >&2
    exit 1
fi

BASE_NAME="${PORT_EXE_NAME%.EXE}"
PORT_BIN=""
for bin in \
    "$SCRIPT_DIR/$BASE_NAME" \
    "$SCRIPT_DIR/build/$BASE_NAME" \
    "$SCRIPT_DIR/../build/$BASE_NAME" \
    "$SCRIPT_DIR/SCHWEIF_PORT" \
    "$SCRIPT_DIR/build/SCHWEIF_PORT" \
    "$SCRIPT_DIR/../build/SCHWEIF_PORT"; do
    if [[ -f "$bin" ]]; then
        PORT_BIN="$bin"
        break
    fi
done

if [[ -z "$PORT_BIN" ]]; then
    echo "[FEHLER] Port-Binary '$BASE_NAME' nicht gefunden." >&2
    exit 1
fi

LOG_DIR="$SPIELPFAD"
if ! touch "$SPIELPFAD/.schweif_wtest_$$" 2>/dev/null; then
    LOG_DIR="$(dirname "$PORT_BIN")/Spielstaende"
    mkdir -p "$LOG_DIR"
else
    rm -f "$SPIELPFAD/.schweif_wtest_$$"
fi

CSV_DATEI="$LOG_DIR/PROBEN.CSV"
if [[ -s "$CSV_DATEI" ]]; then
    mkdir -p "$SCRIPT_DIR/Probenlogs"
    TS="$(date -r "$CSV_DATEI" +%Y-%m-%d_%H-%M-%S 2>/dev/null || date +%Y-%m-%d_%H-%M-%S)"
    mv -f "$CSV_DATEI" "$SCRIPT_DIR/Probenlogs/PROBEN_${BASE_NAME}_${TS}.CSV"
fi
rm -f "$CSV_DATEI"

TAIL_PID=""
cleanup() {
    if [[ -n "$TAIL_PID" ]]; then
        kill "$TAIL_PID" 2>/dev/null || true
    fi
}
trap cleanup EXIT

if [[ "$PROBENLOG" == "1" ]]; then
    : > "$CSV_DATEI"
    if [[ "${DSA_NO_PROBENLOG_WINDOW:-0}" != "1" ]]; then
        if [[ -f "$SCRIPT_DIR/Probenlog/probenlog_fenster.py" ]]; then
            python3 "$SCRIPT_DIR/Probenlog/probenlog_fenster.py" "$CSV_DATEI" &
            TAIL_PID=$!
        elif [[ -f "$SCRIPT_DIR/Probenlog/probenlog.py" ]]; then
            python3 "$SCRIPT_DIR/Probenlog/probenlog.py" --live "$CSV_DATEI" &
            TAIL_PID=$!
        fi
    fi
fi

echo "Starte Sternenschweif ($BASE_NAME) mit Spieldaten aus: $SPIELPFAD"

# Starten (K117, Paket 1.0.1)
#   Standard: ueber den mitgelieferten Lader lib/glibc/ld-linux.so.2 mit der mitgelieferten C-Bibliothek
#   (glibc). So braucht das Spiel keine Pakete des Systems und laeuft auch mit aelterer System-glibc.
#   SCHWEIF_SYSTEM_GLIBC=1: stattdessen direkt starten (C-Bibliothek des Systems, mindestens glibc 2.38).
#   Alle uebrigen Bibliotheken (SDL2, X11, Wayland, PulseAudio, ALSA ...) kommen in beiden Faellen aus lib/.
LIB_DIR="$SCRIPT_DIR/lib"
LADER="$LIB_DIR/glibc/ld-linux.so.2"
# Fensterklasse fuer Taskleiste/Fensterverwaltung (sonst "ld-linux.so.2" beim Start ueber den Lader)
export SDL_VIDEO_X11_WMCLASS="${SDL_VIDEO_X11_WMCLASS:-$BASE_NAME}"
export SDL_VIDEO_WAYLAND_WMCLASS="${SDL_VIDEO_WAYLAND_WMCLASS:-$BASE_NAME}"
if [[ "${SCHWEIF_SYSTEM_GLIBC:-0}" != "1" && -f "$LADER" ]]; then
    [[ -x "$LADER" ]] || chmod +x "$LADER" 2>/dev/null || true
    "$LADER" --library-path "$LIB_DIR/glibc:$LIB_DIR" "$PORT_BIN" --gamedir "$SPIELPFAD" "$@"
    exit $?
fi
"$PORT_BIN" --gamedir "$SPIELPFAD" "$@"
