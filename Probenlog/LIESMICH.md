# Probenlog – sehen, was das Spiel würfelt

Ab 1.10 nennt **Ereignisse** bei jedem Kampf im Dungeon den Namen des Dungeons, das Feld
und alle Gegnergruppen mit Anzahl, auch Nachzügler („ab Runde 5“). Beim Lagern steht der
Wurf für den Überfall mit der Grenze und der ersten Gegnergruppe. Felder stehen überall als
(x,y) wie auf der Karte im Spiel. Beim Nehmen der Kriegsaxt steht „(Frevel)“. Neu ist der
Untertyp 39 von Art 9 (Dungeon, x, y, dreimal Gegner, Anzahl und Runde). Alle Kämpfe je
Dungeon stehen in `Analyse/Dungeonkaempfe.md`. Das gilt auch in ORIGINAL MIT PROBENLOG.

Ab 1.9 zeigt **Ereignisse** das Schlachtfeldfieber vollständig: den Wurf nach
dem Kampf (W100, höchstens 4), wenn ein Held verletzt ist, den Beginn der Wirkung
(KK −5) und die Genesung (KK +5). Beim **Stufenanstieg** steht nach einem
gelungenen Nahkampftalent, ob Attacke oder Parade gestiegen ist. Beides gilt auch
in ORIGINAL MIT PROBENLOG, dort steigt immer die Attacke.

Ab 1.8 zeigt **Kampf** die nach dem Kampf verteilten Abenteuerpunkte.
Die Zeile enthält die Kampfnummer, die aufgerundete Summe, die Zahl der
Empfänger und die AP je Empfänger (Art 9, Typ 38). Tote und geflohene Helden
zählen nicht mit. Die Zeile erscheint nur bei einer Verteilung, auch in
ORIGINAL MIT PROBENLOG. Zusätzliche AP aus späteren Ereignissen gehören
nicht zur Kampfsumme. Nur TEST maximiert die gewürfelten Gegnerzahlen.
Feste Gruppen und die verfügbare Zahl in der Kampfliste bleiben maßgeblich.

Ab 1.7 zeigt **Ereignisse** jeden tatsächlich ausgeführten Begegnungswurf am Wegpunkt,
auch Fehlschläge und blockierte Treffer. In TEST ist es ein W10. Dazu kommen
Weggefahr, Hinterhalt, wiederholbare Wegkämpfe, Besuch im Wildnislager, die
Gegnerauswahl im Dungeonlager und Begegnungen in den Blutzinnen. Ein erfolgreicher
Gruppenwurf teilt zunächst nur Gegner zu. Ob ein Kampf beginnt, steht in der
anschließenden Summenzeile. Die Feldangabe ist das Feld als (x,y).
Jeder geladene Kampf bekommt eine Kennung, auch ohne ausgewürfelte Obergrenze.
Unter **Kampf** stehen die Wirkung des Gegnerzaubers, verbleibende AE und bei
Heldenzielen gegebenenfalls der persönliche Schild.

Die neuen Untertypen von Art 9 sind 31 (Kampf-ID und Gegnerzahl ohne Obergrenze),
32 (Weggefahr und Ergebnis), 33 (Anlass, Wurf, Seiten, Grenze, Erfolg, Kontext),
34 (Dungeon, W100, Gruppe, Ersatzwurf W4), 35 (Gegnerzauber, Ergebnis, AE, Schild,
Wirkungswert), 36 (Weg, Besucher) und 37 (Dungeon, Feld, drei Gruppengrößen).

Ab 1.6 zeigt der Filter **Ereignisse** beim Beginn eines Wegstücks die Reiseroute
und beim Laden einer Dungeonkarte deren Nummer. Jede Ebene hat ihre eigene Nummer
wie in BUGFIXES.md und Kampfliste.md. Auch nach dem Laden kann die Zeile wiederkehren.
Diese Einträge (Art 9, Typ 28 und 29) brauchen keinen Würfelwurf.

Im Filter **Kampf** steht bei Nr. 181 (ALLES und TEST) der für den getroffenen Helden
angeforderte Klang (Art 9, Typ 30). Die Zeile bestätigt die Auswahl, die Wiedergabe
hängt vom freien Tonkanal und den Klangeinstellungen ab. Bei Zauberschaden zeigt
das Log nun auch die Halbierung durch Feuerbann beim Ignifaxius eines Helden.

Zusatzfunktion der Bugfix-Fassung (WICHTIG, ALLES, TEST und ORIGINAL MIT PROBENLOG), ab Version 1.2; ab 1.5 so umfangreich wie in der Schicksalsklinge. Jede Probe, die das Spiel würfelt, erscheint
live in einem zweiten Fenster und wird in einer Datei mitgeschrieben. Das gilt auch für die versteckten Proben,
die man sonst nie sieht, etwa Gefahrensinn oder Sinnesschärfe an Fallen.

```
3. Rondra 17 Hal, 14:05 | ALRIK: Sinnesschärfe (Talentwert 4) → Probe auf KL/IN/IN (12/13/13), gesamt erleichtert um 4: 7, 15, 3 → gelungen, 17 Punkte übrig
```

## So geht's

| | Windows | Linux |
|---|---|---|
| Spielen mit Probenlog | `SCHWEIF_FIX_WICHTIG_MIT_PROBENLOG_STARTEN.bat` (bzw. `…_ALLES_…`) doppelklicken. Neben dem Spiel geht ein Fenster auf, in dem jede Probe erscheint | `bash Linux/starten.sh wichtig log` (bzw. `alles log`). Die Proben erscheinen im Terminal |
| Ohne Probenlog | wie bisher `SCHWEIF_FIX_WICHTIG_STARTEN.bat` | `bash Linux/starten.sh wichtig` |
| Hinterher ansehen | `Probenlog_Sternenschweif.html` im Browser öffnen und die Datei `PROBEN.CSV` hineinziehen: alle Proben als Tabelle, dazu Erfolgsquote je Held, Talent und Zauber. In Chrome/Edge kann die Seite auch live mitlesen | ebenso |

Die Datei liegt im Spielstand-Ordner der Fassung (`Build\Testspielstaende_Fix_Wichtig\PROBEN.CSV`, unter Linux
`Build/Linux_C_Fix_Wichtig/PROBEN.CSV`). Beim nächsten Start wandert sie nach `Build\Probenlogs`, mit Datum im Namen.

## Was drinsteht

| Probe | Angezeigt |
|---|---|
| Eigenschaftsprobe (MU, KL, KK …) | Eigenschaft, Wert, Zuschlag, der W20, Ergebnis |
| Talentprobe | Talent, Talentwert, Zuschlag, die drei Eigenschaften mit Werten, **jeder der drei W20**, Ergebnis mit Restpunkten |
| Fernkampf (Schuss- und Wurfwaffen) | Zielwert, W20, Treffer oder daneben |
| Zauberprobe | Zauber, Zauberfertigkeit, Zuschlag (mit Magieresistenz des Ziels), drei W20, Ergebnis |
| Kampf | jede Attacke und Parade, von Helden und Gegnern, mit W20 und AT- bzw. PA-Wert; ab 1.5 auch der freie Gegenschlag nach einem Patzer und die Patzerfolge (Wurf 2–12) |
| Schaden (ab 1.5) | jeder Treffer von Helden und Gegnern: Waffe bzw. Gegner, Würfel und Wurf, KK- bzw. Entfernungszuschlag und Fernkampfprobe, Zuschläge (gegen bestimmte Gegner, Saft Kraft Monstermacht, Gift, Ecliptifactus), beim kritischen Treffer der W10, Rüstung, Sonderfälle (versteinert, nur magisch verwundbar, Amulett gegen Untote, zerbrochene Waffe), Schaden am Ziel; Fernangriffe der Gegner mit Trefferwurf und Ausweichwurf – z. B. „Durin mit Streitkolben 1W6+4: Wurf 8, RS −3 → 5 SP auf Orkveteran“ |
| Zauber der Gegner (ab 1.5) | Gegner, Zauber, Ziel, die drei Eigenschaften mit Werten, Zuschlag (Magieresistenz), drei W20, Ergebnis; Zauberschaden von Helden und Gegnern mit Feuerbann/Schutzgegenstand und Gardianum; der Gardianum-Schild beim Zaubern |
| Ereignisse (ab 1.5) | gewürfelte Gegnerzahl eines Kampfes, Überfallwurf beim Lagern (Wildnis, Stadt, Dungeon; Schwelle in TEST 100 mit und ohne Wache, Travias Segen), Zufallsbegegnung auf Reisen (W200 je geprüftem Wegpunkt, in TEST W10) und Art der Begegnung (W60), Krankheitsprobe und Ansteckung, täglicher Krankheitsverlauf (Schaden, Dauer, Verschlimmerung, Todeswurf, Frost, Genesung), Wundfieber nach misslungener Wundheilung, Regeneration im Schlaf, Tür mit Gewalt öffnen, Göttergunst (Gott, alt, neu, Anlass), Schaden durch Fallen, Stürze und Steinschlag, Wunderwurf im Tempel, nächtlicher Dieb in der Herberge (Filter „Ereignisse“) |
| Stufenanstieg (ab 1.3) | jeder Steigerungswurf für Talente und Zauber (alter Wert, Wurf, gelungen oder nicht), die gesteigerte positive Eigenschaft, die drei W20 beim Senken der negativen Eigenschaft, der LE-Wurf (bei Zauberkundigen die Punkte für LE und AE) und beim Magier der AE-Tausch. Beim automatischen Steigern sieht man so erstmals, was passiert |

Steigerungswurf: Das Spiel würfelt hier nicht 2W6 bzw. 3W6, sondern eine gleichverteilte Zahl von 2 bis 12 (Wert unter 11)
bzw. 3 bis 18 (ab 11). Gelungen ist die Steigerung, wenn der Wurf über dem bisherigen Wert liegt.

Gut zu wissen: Sternenschweif würfelt (wie schon die Schicksalsklinge) Talent- und Zauberproben nicht nach der Tischregel (jeder Wurf gegen seine
Eigenschaft). Sie zählt die drei W20 samt Zuschlag zusammen und vergleicht die Summe mit der Summe der drei
Eigenschaften. Das Log zeigt genau das.

## Technik

Das Spiel schreibt nur, wenn `PROBEN.CSV` schon da ist. Die Startdatei legt sie an, ohne Datei läuft alles wie
bisher. In der Datei stehen nur Zahlen und der Heldenname, eine Zeile pro Probe. Daraus machen das Fenster
(`probenlog_fenster.ps1`, unter Linux `probenlog.py`) und die HTML-Seite den Klartext. Die Proben laufen dabei exakt
gleich ab, mit gleich vielen Würfen in derselben Reihenfolge. Das Spielstandformat ist unverändert, und die
Standard-EXE bleibt bytegleich mit dem Original.

Zeilenformat: `Art;Tag;Monat;Jahr;Minute des Tages;Name;Werte…` mit Art 1 Eigenschaftsprobe
(Eigenschaft, Wert, Zuschlag, W20, Ergebnis), 3 Dreifachprobe (3 Eigenschaften, 3 Werte, Zuschlag, 3 W20, Ergebnis),
4 Talent (Talent, Talentwert bzw. Zielwert, Zuschlag, Fernkampf ja/nein, W20, Ergebnis), 5 Zauber (Zauber, ZfW,
Zuschlag), 6 Attacke und 7 Parade (Wert, W20, Gegnertyp, Richtung), 8 Stufenanstieg (Typ, Nr., alter Wert, Wurf, Ergebnis; Typ 1
Talent mit sechstem Wert 1 Attacke/2 Parade bei gelungenem Nahkampftalent, 2 Zauber, 3 positive Eigenschaft +1, 4 negative Eigenschaft senken mit drei W20, 5 LE-Wurf, 6 AE-Tausch). Art 6 mit Richtung 3 bzw. 4 (ab 1.5) ist der freie Gegenschlag des Helden bzw. Gegners nach einem Patzer. Art 9 (ab 1.5) Ereignis, erster Wert = Typ: 1 Gegnerzahl (Kampf, Obergrenze, Gegner in der Kampfliste, davon im Kampf), 2 Lager (W100 oder 0, Schwelle, Travias Segen, Wache des Überfalls oder −1, Lagerart 0 Wildnis/1 Stadt/2 Dungeon, Stunden, vorgegeben), 4 Zufallsbegegnung am Wegpunkt (Wurf, Seiten, Begegnung ja/nein, Weg, Gelände, Stufe), 9 Krankheitsprobe/Ansteckung (Name: Held; Krankheit, W100, Schwelle, angesteckt), 10 Gardianum (AE, Zuwachs, Schild), 12 Art der Begegnung (Gelände, W60, Tabelleneintrag oder 99, Stufe, Gegnerzahl, Kampf), 14 Regeneration (Lager, W6 LE, W6 AE, Rastbonus, W10 Ruhe Körper, LE, AE), 15 Wundfieber (W20, Zustand vorher, neu), 16 Zauberschaden (Zauber, 0 Held/1 Gegner, Gegnerart, Zielart, Ziel, Schaden, Feuerbann/Schutz, Gardianum, Schaden am Ziel), 17 Helden-Treffer (Waffe, Art, W6-Zahl, Konstante, Wurf, KK/Entfernung, Fernkampfprobe, Gegnerart-Zuschlag, Saft Kraft, Gift, Ecliptifactus, RS, Sonderfall, Zielart, Ziel, Schaden, W10), 18 Gegner-Treffer (Gegnerart, Art 0 Nah/1 Schuss/2 Wurf, Würfelcode, Wurf, RS, Saft Kraft, Merker, Zielart, Ziel, Schaden; Fernkampf dazu Treffer-W20, AT, Ausweich-W20, Ausweichwert), 19 Tür aufbrechen (KK, nötig, gelungen, Versuch), 22 Krankheitsverlauf (Krankheit, Ereignis 1–9, dazu ab 1.9 10 Beginn und 11 Ende der Wirkung bei Schlachtfeldfieber, drei Werte), 23 Göttergunst (Gott, Anlass, alt und neu je als zwei 16-Bit-Zahlen), 24 Schaden durch ein Ereignis (Art, a, b, Wurf, RS, Schaden), 25 Wunderwurf (Gott, W100, Schwelle, Wunderwurf, Seiten), 26 Herbergsdieb (W100, Schwelle, ja/nein), 27 Patzerfolge (Wurf, 1 Attacke/2 Parade, 0 Held/1 Gegner, Gegnerart). Art 10 (ab 1.5) Gegnerzauber (Gegnerart, Zauber, Zielart, Zielgegner, 3 Eigenschaften, 3 Werte, Zuschlag, 3 W20, Ergebnis; Zielart −1 = ohne Probe, Rondra sperrt die Magie). Die Nummern der Typen entsprechen, soweit es die Stelle gibt, denen der Schicksalsklinge.
