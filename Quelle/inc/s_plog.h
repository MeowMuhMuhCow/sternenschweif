/* s_plog.h - Probenlog (Zusatzfunktion der Bugfix-Fassung, keine Fehlerbehebung; Schalter FIX_PROBENLOG in s_fix.h).
 *
 * Haengt je Probe eine Zahlenzeile an PROBEN.CSV im Spielordner an, aber nur, wenn die Datei schon da ist
 * (anlegen = Log an, loeschen = aus; die Startdatei ..._MIT_PROBENLOG legt sie an). Kein neuer Text im
 * Datensegment: der Dateiname entsteht Zeichen fuer Zeichen, geschrieben werden nur Zahlen und der Heldenname.
 * Zeile: Art;Tag;Monat;Jahr;Minute des Tages;Name;Wert1;...;WertN
 *   Art 1 Eigenschaftsprobe  (Eigenschaft, Wert, Zuschlag, W20, Ergebnis)
 *   Art 3 Dreifachprobe      (3 Eigenschaften, 3 Werte, Zuschlag, 3 W20 (0 = nicht mehr gewuerfelt), Ergebnis)
 *   Art 4 Talent             (Talent, Talentwert bzw. Zielwert, Zuschlag, 1 = Fernkampf, W20, Ergebnis);
 *                            bei 0 folgt die Dreifachprobe in der naechsten Zeile
 *   Art 5 Zauber             (Zauber, Zauberfertigkeit, Zuschlag mit MR); die Dreifachprobe folgt
 *   Art 6 Attacke, 7 Parade  (Wert, W20, Gegnerart (-1 = Held), Richtung 0 Held greift an, 1 Gegner greift Held an,
 *                            2 Gegner gegen Gegner)
 *   Art 8 Stufenanstieg      (Typ, Nr., alter Wert, Wurf, Ergebnis; Typ 1 Talent (bei gelungenem Nahkampftalent
 *                            ab 1.9 sechster Wert: 1 auf Attacke, 2 auf Parade), 2 Zauber, 3 positive Eigenschaft +1,
 *                            4 negative Eigenschaft senken mit 3 W20 (Nr., Wert, W20, W20, W20, Ergebnis), 5 LE-Wurf,
 *                            6 AE-Tausch des Magiers; Aufrufe in O086/O087)
 *   Art 6 Richtung 3/4       freier Gegenschlag nach einem Patzer des Angreifers (3 Held schlaegt zurueck, 4 Gegner)
 *                            (O158, O159, O161; ab 1.5)
 *   Art 9 Ereignis (ab 1.5, Name je nach Typ der betroffene Held oder leer; erster Wert = Typ):
 *     Typ 1  Gegnerzahl (Kampf, Obergrenze, Gegner in der Kampfliste, davon im Kampf)                       O022
 *     Typ 2  Ueberfallwurf beim Lagern (W100 bzw. 0, Schwelle, Travias Segen, Wache oder -1, Lagerart,
 *            Stunden, Ueberfall vorgegeben)                                                                O072
 *     Typ 4  Zufallsbegegnung am Wegpunkt (Wurf, Seiten, Begegnung ja/nein, Weg, Gelaende, Stufe) O215
 *     Typ 9  Krankheitsprobe/Ansteckung (Krankheit, W100, Schwelle, angesteckt)                       O074, O080, O200
 *     Typ 10 Gardianum-Schild (eingesetzte AE, Zuwachs, Schild gesamt)                                     O233
 *     Typ 12 Art der Zufallsbegegnung (Gelaende, W60, Tabelleneintrag oder 99, Stufe, Gegnerzahl, Kampf)     O212
 *     Typ 14 Regeneration im Schlaf (Lager, W6 LE, W6 AE, Rastbonus, W10 Ruhe Koerper, LE, AE)              O074
 *     Typ 15 Wundfieber nach misslungener Wundheilung (W20, Zustand vorher, neu begonnen)                   O006
 *     Typ 16 Zauberschaden (Zauber, 0 Held / 1 Gegner zaubert, Gegnerart, Zielart, Ziel, Schaden, Abzug
 *            Feuerbann/Schutz, Gardianum, Schaden am Ziel)                                                 O233, O194
 *     Typ 17 Schaden eines Helden-Treffers (18 Werte, siehe O079)                                          O079
 *     Typ 18 Schaden eines Gegner-Treffers (Nahkampf 11 Werte, Fernkampf mit Treffer-/Ausweichwurf 15)       O192
 *     Typ 19 Tuer/Schloss mit Gewalt (KK, noetig, gelungen, Versuch)                                       O108
 *     Typ 22 Krankheitsverlauf (Krankheit, Ereignis 1..11, drei Werte)                                     O081
 *     Typ 23 Goettergunst (Gott, Anlass, alt hoch/niedrig, neu hoch/niedrig)                                16 Overlays
 *     Typ 24 Schaden an der Gruppe durch ein Ereignis (Art 1 von..bis / 2 W+, a, b, Wurf, RS, Schaden)       O200
 *     Typ 25 Wunderwurf im Tempel (Gott, W100, Schwelle, Wunderwurf, Seiten)                                O033
 *     Typ 26 naechtlicher Dieb in der Herberge (W100, Schwelle, Dieb kommt)                                 O178
 *     Typ 27 Patzerfolge im Kampf (Wurf 2..12, 1 Attacke/2 Parade, 0 Held/1 Gegner patzt, Gegnerart)        O158..O161
 *     Typ 28 Reiseroute (Wegnummer)                                                                        O215
 *     Typ 29 Dungeon/Ebene (Kartennummer)                                                                 O014
 *     Typ 30 Heldentreffer (SP, angeforderte FX-Nummer)                                                    O144
 *     Typ 31 Kampf ohne Obergrenze (ID, Anzahl), 32 Weggefahr (Wert, Kampf), 33 Schwellenwurf (Anlass, Wurf,
 *            Seiten, Schwelle, Ergebnis, Kontext), 34 Dungeonlager (Karte, W100, Gruppe, W4),
 *            35 Gegnerzauber (Spruch, Ergebnis, AE, Schild, Wirkung), 36 Lagerbesucher (Weg, Art),
 *            37 Dungeonkampf (Karte, Feld, drei Gruppengroessen)
 *   Art 10 Gegnerzauber (Gegnerart, Zauber, Zielart, Zielgegner, 3 Eigenschaften, 3 Werte, Zuschlag, 3 W20,
 *          Ergebnis)                                                                                       O192
 * Klartext daraus machen Probenlog/probenlog_fenster.ps1, probenlog.py und Probenlog_Sternenschweif.html.
 *
 * Die Funktion ist static: jedes Overlay, das sie braucht, bekommt seine eigene Kopie (ein Aufruf in ein anderes
 * Overlay waere ein neuer Overlay-Einsprung, die bleiben unveraendert). */
#if FIX_PROBENLOG
#ifndef S_PLOG_H
#define S_PLOG_H
/* Nur bereits ausgewertete Werte uebergeben, nie einen Wuerfelaufruf. */
#define PLOG_CHANCE(kind,roll,sides,limit,hit,context) do { \
	signed short plw[7]; plw[0] = 33; plw[1] = (kind); plw[2] = (roll); \
	plw[3] = (sides); plw[4] = (limit); plw[5] = (hit); plw[6] = (context); \
	probenlog(9, (char far *)0, 7, plw); } while (0)
#include <io.h>
#include <stdio.h>
#include <fcntl.h>
#include <stdlib.h>
#include <string.h>

static char far *plog_zahl(char far *p, signed short v)
{
	itoa(v, p, 10);
	p += strlen(p);
	*p++ = ';';
	return p;
}

static void probenlog(signed short art, const char far *name, signed short n, const signed short far *w)
{
	char z[160];
	char far *p;
	signed short i;
	signed short fd;

	/* Das Spiel arbeitet im Unterordner DATA (Init::setdir), PROBEN.CSV liegt im Startordner: Pfad aus
	 * g_start_dir ("X:\" + Startpfad) bauen */
	for (i = 0; i < 100 && g_start_dir[i] != '\0'; i++)
		z[i] = g_start_dir[i];
	if (i == 0 || z[i - 1] != '\\')
		z[i++] = '\\';
	z[i++] = 'P'; z[i++] = 'R'; z[i++] = 'O'; z[i++] = 'B'; z[i++] = 'E'; z[i++] = 'N';
	z[i++] = '.'; z[i++] = 'C'; z[i++] = 'S'; z[i++] = 'V'; z[i] = '\0';
	if ((fd = open(z, O_BINARY | O_WRONLY)) == -1)
		return;
	p = plog_zahl(z, art);
	p = plog_zahl(p, (signed char)g_date_day);
	p = plog_zahl(p, (signed char)g_date_month);
	p = plog_zahl(p, (signed char)g_date_year);
	p = plog_zahl(p, (signed short)(g_daytime / TICKS_PER_MINUTE));
	for (i = 0; name != 0 && i < 16 && name[i] != '\0'; i++)
		*p++ = name[i];
	*p++ = ';';
	for (i = 0; i < n; i++)
		p = plog_zahl(p, w[i]);
	p[-1] = '\r';
	*p++ = '\n';
	lseek(fd, 0L, SEEK_END);
	write(fd, z, (unsigned)(p - z));
	close(fd);
}
#endif
#endif
