/* K132: alte CDs von Sternenschweif und Riva direkt aus CUE/BIN, ohne Einhaengen und ohne Auspacken.
 * Die CUE-Datei liest dsa_cue.h (K127, Schicksalsklinge). Hier kommen dazu: Suche im Spielordner, zwei CDs,
 * Datenspur, Lesen in kleinen Stuecken und die Pruefung der Titelnummern.
 * Kein std::string: Beide 32-Bit-Spiele haben ein eigenes delete, die Bibliothek aber ihr eigenes new. */
#pragma once
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef _WIN32
#include <dirent.h>
#include <strings.h>
#endif
#ifndef STRICMP
#ifdef _WIN32
#define STRICMP _stricmp
#else
#define STRICMP strcasecmp
#endif
#endif

namespace cdabbild {
struct Text {
    char s[1024];
    Text(const char *t = "") { setze(t, strlen(t)); }
    Text(const char *t, size_t n) { setze(t, n); }
    void setze(const char *t, size_t n) { if (n > sizeof(s) - 1) n = sizeof(s) - 1; memmove(s, t, n); s[n] = 0; }
    const char *c_str() const { return s; }
    size_t size() const { return strlen(s); }
    bool empty() const { return !s[0]; }
    char &operator[](size_t i) { return s[i]; }
    char *begin() { return s; }
    char *end() { return s + strlen(s); }
    size_t find_last_of(const char *zeichen) const {
        for (size_t i = strlen(s); i > 0; --i) if (strchr(zeichen, s[i - 1])) return i - 1;
        return (size_t)-1;
    }
    Text substr(size_t ab, size_t n) const { size_t l = strlen(s); if (ab > l) ab = l; return Text(s + ab, n > l - ab ? l - ab : n); }
    Text operator+(const Text &b) const { Text r(*this); size_t l = strlen(r.s); snprintf(r.s + l, sizeof(r.s) - l, "%s", b.s); return r; }
};
}
#define CDIMAGE_TEXT cdabbild::Text
#define CDIMAGE_SPUREN 99
#include "dsa_cue.h"

namespace cdabbild {
/* Was die Original-CD ausmacht: Kennung, eine Datei im Ordner DATA, letzte Spur, Laengen ab Spur 2 in CD-Frames. */
struct Vorlage { const char *kennung; const char *datei; int letzte; const int *laenge; };
struct Scheibe { Text daten; int cd, titel_ok; cdimage::Track spur[CDIMAGE_SPUREN + 1]; };
struct Strom { FILE *fp; int64_t ab, laenge, pos; };

static Scheibe g_scheibe[2];
static int g_anzahl = 0;

/* Datenspur: findet die Lage der Nutzdaten (MODE2/2352, MODE1/2352 oder ISO mit 2048) und liest Sektor 16. */
static bool daten_lage(FILE *fp, uint32_t *sektor, uint32_t *kopf, unsigned char *pvd) {
    static const uint32_t art[3][2] = { {2352, 24}, {2352, 16}, {2048, 0} };
    for (int i = 0; i < 3; ++i) {
        if (fseek(fp, (long)(16 * art[i][0] + art[i][1]), SEEK_SET) == 0 && fread(pvd, 1, 2048, fp) == 2048 &&
            memcmp(pvd, "\1CD001", 6) == 0) {
            *sektor = art[i][0];
            *kopf = art[i][1];
            return true;
        }
    }
    return false;
}

static uint32_t zahl(const unsigned char *p) { return p[0] | p[1] << 8 | p[2] << 16 | (uint32_t)p[3] << 24; }

/* Sucht einen Eintrag in einem ISO-Verzeichnis. */
static bool eintrag(FILE *fp, uint32_t sektor, uint32_t kopf, uint32_t *lba, uint32_t *len, const char *name) {
    unsigned char b[2048];
    size_t n = strlen(name);
    for (uint32_t s = 0; s < (*len + 2047) / 2048 && s < 64; ++s) {
        if (fseek(fp, (long)((*lba + s) * sektor + kopf), SEEK_SET) != 0 || fread(b, 1, 2048, fp) != 2048) return false;
        for (int p = 0; p < 2048 - 33 && b[p] >= 34 && p + b[p] <= 2048; p += b[p]) {
            if (b[p + 32] >= n && 33 + n <= b[p] && memcmp(b + p + 33, name, n) == 0 &&
                (b[p + 32] == n || b[p + 33 + n] == ';' || b[p + 33 + n] == '.')) {
                uint32_t l = zahl(b + p + 2), g = zahl(b + p + 10);
                *lba = l;
                *len = g;
                return true;
            }
        }
    }
    return false;
}

/* Nummer der CD (1 oder 2), 0 = keine CD dieses Spiels. */
static int welche_cd(const char *datei, const Vorlage *v, int anzahl) {
    unsigned char pvd[2048];
    uint32_t sektor, kopf;
    int cd = 0;
    FILE *fp = cdimage::open_read(datei);
    if (!fp) return 0;
    if (daten_lage(fp, &sektor, &kopf, pvd)) {
        for (int i = 0; i < anzahl && !cd; ++i)
            if (memcmp(pvd + 40, v[i].kennung, strlen(v[i].kennung)) == 0) cd = i + 1;
        if (!cd) {
            uint32_t lba = zahl(pvd + 158), len = zahl(pvd + 166);
            if (eintrag(fp, sektor, kopf, &lba, &len, "DATA") && eintrag(fp, sektor, kopf, &lba, &len, v[0].datei)) cd = 1;
        }
    }
    fclose(fp);
    return cd;
}

/* Ruft tu() fuer jede Datei des Ordners auf. */
static void ordner(const char *pfad, bool (*tu)(const char *ordner, const char *name, void *x), void *x) {
#ifdef _WIN32
    char muster[1100];
    WIN32_FIND_DATAA f;
    snprintf(muster, sizeof(muster), "%s\\*", pfad);
    HANDLE h = FindFirstFileA(muster, &f);
    if (h == INVALID_HANDLE_VALUE) return;
    do { if (tu(pfad, f.cFileName, x)) break; } while (FindNextFileA(h, &f));
    FindClose(h);
#else
    DIR *d = opendir(pfad);
    if (!d) return;
    while (struct dirent64 *e = readdir64(d)) if (tu(pfad, e->d_name, x)) break;
    closedir(d);
#endif
}

static bool gleicher_name(const char *ord, const char *name, void *x) {
    Text *t = (Text *)x;
    if (STRICMP(name, t->substr(t->find_last_of("/\\") + 1, 1024).c_str()) != 0) return false;
    *t = Text(ord) + "/" + name;
    return true;
}

/* Alte CUE-Dateien nennen die BIN oft in anderer Schreibweise oder mit fremdem Pfad. Dann neben der CUE suchen. */
static void datei_finden(Text *t, const Text &ord) {
    if (t->empty()) return;
    FILE *fp = cdimage::open_read(*t);
    if (fp) fclose(fp);
    else ordner(ord.c_str(), gleicher_name, t);
}

static int64_t spur_laenge(const cdimage::Track &t) {
    if (t.first < 0) return 0;
    if (t.end >= 0) return t.end - t.first;
    FILE *fp = cdimage::open_read(t.file);
    if (!fp) return 0;
    int64_t n = fseek(fp, 0, SEEK_END) == 0 ? (int64_t)ftell(fp) / 2352 - t.first : 0;
    fclose(fp);
    return n > 0 ? n : 0;
}

static bool lade(const char *cue, const Vorlage *v, int anzahl) {
    if (g_anzahl >= anzahl) return false;
    cdimage::init(cue);
    if (!cdimage::letzte) return false;
    Scheibe *s = &g_scheibe[g_anzahl];
    Text c(cue), ord = c.substr(0, c.find_last_of("/\\") + 1);
    if (ord.empty()) ord = ".";
    s->daten = cdimage::daten;
    datei_finden(&s->daten, ord);
    s->cd = s->daten.empty() ? 0 : welche_cd(s->daten.c_str(), v, anzahl);
    if (!s->cd) {
        fprintf(stderr, "[CD] %s: keine CD dieses Spiels.\n", cue);
        return false;
    }
    if (g_anzahl && g_scheibe[0].cd == s->cd) return false;
    const Vorlage *w = &v[s->cd - 1];
    Text alt, neu;
    int fremd = 0;
    for (int i = 0; i <= CDIMAGE_SPUREN; ++i) {
        s->spur[i] = cdimage::tracks[i];
        if (s->spur[i].first < 0) continue;
        if (strcmp(alt.c_str(), s->spur[i].file.c_str()) != 0) {
            alt = neu = s->spur[i].file;
            datei_finden(&neu, ord);
        }
        s->spur[i].file = neu;
        /* 225 Frames = 3 Sekunden Spielraum fuer die Pausen zwischen den Titeln */
        int64_t a = i <= w->letzte ? spur_laenge(s->spur[i]) - w->laenge[i - 2] : 9999;
        if (a < -225 || a > 225) ++fremd;
    }
    /* Alle Spuren da: Nummern wie auf der Original-CD. Sonst muss jede vorhandene Spur zu ihrer Nummer passen,
     * damit nie ein falscher Titel laeuft. */
    s->titel_ok = cdimage::letzte == w->letzte || !fremd;
    fprintf(stderr, "[CD] %s: CD %d, %d Spuren%s\n", cue, s->cd, cdimage::letzte,
            s->titel_ok ? "" : ", Titelnummern passen nicht zum Original, Musik bleibt aus");
    ++g_anzahl;
    return true;
}

struct Suche { const Vorlage *v; int anzahl; const char *ohne; };
static bool cue_datei(const char *ord, const char *name, void *x) {
    Suche *s = (Suche *)x;
    size_t n = strlen(name);
    if (n < 5 || STRICMP(name + n - 4, ".cue") != 0 || (s->ohne && STRICMP(name, s->ohne) == 0)) return false;
    lade((Text(ord) + "/" + name).c_str(), s->v, s->anzahl);
    return g_anzahl >= s->anzahl;
}

/* wahl: --cue= oder DSA_CUE. Ohne Angabe zaehlt die passende .cue im Spielordner. Die zweite CD von Sternenschweif
 * wird neben der ersten gesucht. */
static void init(const char *wahl, const char *spielordner, const Vorlage *v, int anzahl) {
    g_anzahl = 0;
    if (!wahl || !wahl[0]) wahl = getenv("DSA_CUE");
    Suche s = { v, anzahl, NULL };
    if (wahl && wahl[0]) {
        if (!lade(wahl, v, anzahl)) fprintf(stderr, "[CD] CUE-Datei nicht benutzbar: %s\n", wahl);
        if (g_anzahl && anzahl > 1) {
            Text w(wahl);
            size_t p = w.find_last_of("/\\") + 1;
            Text name = w.substr(p, 1024), ord = p ? w.substr(0, p) : Text(".");
            s.ohne = name.c_str();
            ordner(ord.c_str(), cue_datei, &s);
        }
        return;
    }
    ordner(spielordner && spielordner[0] ? spielordner : ".", cue_datei, &s);
}

static const char *daten(int cd) {
    for (int i = 0; i < g_anzahl; ++i) if (g_scheibe[i].cd == cd) return g_scheibe[i].daten.c_str();
    return NULL;
}

static bool oeffne(Strom *s, int cd, int nr) {
    s->fp = NULL;
    for (int i = 0; i < g_anzahl; ++i) {
        const Scheibe *c = &g_scheibe[i];
        if (c->cd != cd || !c->titel_ok || nr < 2 || nr > CDIMAGE_SPUREN || c->spur[nr].first < 0) continue;
        int64_t n = spur_laenge(c->spur[nr]);
        FILE *fp = n > 0 ? cdimage::open_read(c->spur[nr].file) : NULL;
        if (!fp) return false;
        s->ab = c->spur[nr].first * 2352;
        s->laenge = n * 588;
        s->pos = 0;
        if (fseek(fp, (long)s->ab, SEEK_SET) == 0) { s->fp = fp; return true; }
        fclose(fp);
    }
    return false;
}

static void schliesse(Strom *s) { if (s->fp) fclose(s->fp); s->fp = NULL; }

/* Liest Stereopaare und beginnt am Ende von vorn. Ergebnis kleiner als paare nur bei Lesefehler. */
static int lies(Strom *s, short *ziel, int paare) {
    int fertig = 0;
    while (s->fp && fertig < paare) {
        int64_t rest = s->laenge - s->pos;
        size_t n = (size_t)(rest < paare - fertig ? rest : paare - fertig);
        size_t got = n ? fread(ziel + fertig * 2, 4, n, s->fp) : 0;
        if (got < n && got == 0) break;
        fertig += (int)got;
        s->pos += (int64_t)got;
        if (s->pos >= s->laenge) {
            if (fseek(s->fp, (long)s->ab, SEEK_SET) != 0) break;
            s->pos = 0;
        }
    }
    return fertig;
}
} // namespace cdabbild
