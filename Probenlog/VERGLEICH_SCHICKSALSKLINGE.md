# Probenlog im Vergleich mit Schicksalsklinge

Nachtrag 31.12.2026 für 1.10. Bei Kämpfen in Dungeons nennt Sternenschweif zusätzlich Dungeon, Feld (x,y) und jede Gegnergruppe mit Anzahl (O022, 9/39). Teil 1 zeigt an dieser Stelle weiter nur Kampfname und Gegnerzahl.

Nachtrag 28.12.2026 für 1.9. Sternenschweif protokolliert auch die Ansteckung mit Schlachtfeldfieber nach dem Kampf (O080, 9/9) sowie Beginn und Ende seiner Wirkung (O081, 9/22 mit Ereignis 10 und 11). Bei einem gelungenen Nahkampftalent nennt 8/1 zusätzlich Attacke oder Parade.

Nachtrag 20.12.2026 für 1.8. In der Schicksalsklinge zeigt seg035.c die verteilten AP im Spiel. Sternenschweif protokolliert in O143 bei der Verteilung die Kampfnummer, die gerundete Summe, die Zahl der Empfänger und den Einzelbetrag als 9/38 im Filter Kampf.

Vergleich und Stellenindex vom 19.12.2026. Links steht Schicksalsklinge 1.5s, rechts Sternenschweif 1.6 und 1.7. Die Zahl vor dem Schrägstrich ist die CSV-Art, die dahinter ihr Untertyp. S bezeichnet eine Datei segNNN.c, O ein Overlay. Die Übersicht folgt den Schreibern und ihren Hilfsfunktionen. Der Stellenindex darunter nennt die Zeilen der Aufrufe einschließlich der Hilfsfunktionen. Die ursprünglichen Spiele haben keine Probenlog-Zeilen der Art 2.

| Typ | Schicksalsklinge | Sternenschweif vorher | Nachher | Grund |
|---|---|---|---|---|
| 1 | Eigenschaft S002 | O076 | gleich | W20 und Ergebnis |
| 3 | Dreifachprobe S002 | O076 | gleich | Auch vorzeitig beendete Proben |
| 4 | Talent und Fernkampf S103 | O076 | gleich | Je nach Talent mit Folgezeile 3 oder eigenem W20 |
| 5 | Heldenzauber S098 | O091 | auch Blitz und Spurlos in ALLES | Die zwei neuen Proben laufen über dieselbe Routine |
| 6 | Attacke S042, S043 | O158–161 | gleich | Einschließlich freier Gegenschläge, Richtung 3 und 4 |
| 7 | Parade S042, S043 | O158–161 | gleich | Held, Gegner und Kampf unter Gegnern |
| 8/1, 2 | Talent und Zauber S050 | O086, O087 | seit 1.9 mit Attacke oder Parade | Steigerungswurf mit altem Wert |
| 8/3, 4 | Positive und negative Eigenschaften S050 | O086, O087 | gleich | Einschließlich der drei W20 |
| 8/5, 6 | LE und AE-Tausch S050, Sonderfall S095 | O086, O087 | gleich | Harikas eigener Aufstieg existiert hier nicht |
| 9/1 | Gegnerzahl mit oder ohne Obergrenze S032 | O022 nur mit Grenze | 9/1 mit Grenze, 9/31 ohne | ID und Listenzahl auch für Ereigniskämpfe |
| 9/2 | Nachtlager S051 | O072 | zusätzlich 9/33, 36 | Angriff, Wache und Segen, danach Besuch oder Kampf |
| 9/3 | Dungeonlager S052 | 9/2 mit Lagerart 2 | zusätzlich 9/34 | Gemeinsamer Lagercode, eigene Schwelle und Gegnertabelle |
| 9/4 | Reisebegegnung S094 | O215 nur Treffer | jeder ausgeführte W200, in TEST W10 | Wegpunkt statt Tageswurf, Sperren ausgewiesen |
| 9/5 | Reisekampf S094 | O212 nur Tabellenwahl | 9/12, 32, 33 | Kein getrennter Tages-W100. Gefahr ab 20, Hinterhalt und Wegereignisse haben eigene Bedingungen |
| 9/6 | Totenschiff S063 | fehlt | entfällt | Keine solche Zufallsbegegnung auf der Schiffsreise O183 |
| 9/7 | Krakenmolch S063 | fehlt | entfällt | Kein entsprechender Seeangriff in O183 |
| 9/8 | Piraten S063 | fehlt | entfällt | Kein Piratenwurf der Schiffspassage in O183 |
| 9/9 | Ansteckung S047, S119 | O074, O200 | seit 1.9 auch O080 | Krankheit, W100, Grenze und Ergebnis |
| 9/10 | Gardianum S099 | O233 | zusätzlich 9/35 | Hier persönlicher Schild, dort Gruppenwert |
| 9/11 | Grube und Sturz im Dunkeln S075, S076 | 9/24 O200 | gleich | Bei der Grube in O268 gibt es keinen Wurf über die Anzahl Stürzender wie in Teil 1. Schaden je Held |
| 9/12 | Begegnung und Kampfwurf S117 | O212 | W60 mit Ergebnis, dazu 9/33 | Gelände und Gegnerzahl bestimmen das Ergebnis, kein zusätzlicher W100 gegen 33 |
| 9/13 | Olvir oder Treborn S094 | fehlt | entfällt, andere Besucher 9/33, 36 | Keine entsprechende Monatsfrist für diese beiden Personen. Eigene Besucherauswahl O067 |
| 9/14 | Schlaf S049 | O074 | gleich | LE, AE und zusätzliche Rastboni |
| 9/15 | Wundfieber S103 | O006 | gleich | Nach fehlgeschlagener Heilung |
| 9/16 | Zauberschaden S098, S102 | O233, O194 | dazu Wirkung 9/35 | Schutz und Restschaden im Kampffilter |
| 9/17 | Held trifft S041 | O079 | gleich | Waffe, Würfel, Zuschläge, Rüstung und Schaden |
| 9/18 | Gegner trifft S041, S043 | O192 | gleich | Auch Fernkampf und Ausweichen |
| 9/19 | Tür aufbrechen S047 | O108 | gleich | Einzelne KK statt der Gruppenrechnung aus Teil 1 |
| 9/20 | Erdrutsch S111 | fehlt | entfällt | Strecke Ottarje–Orvil mit Seilberechnung fehlt. Sonst Ereignisschaden 9/24 |
| 9/21 | Krakenmolch-Ablauf S117 | fehlt | entfällt | Ohne Seeangriff kein Tentakel- oder Befreiungswurf |
| 9/22 | Verlauf 1 bis 9 S119 | O081 | seit 1.9 auch 10 und 11 | Tagesfolgen bis Genesung, Verschlimmerung oder Tod |
| 9/23 | Göttergunst S002, S061, S062, S069, S070, S077, S080, S082, S084, S087, S110, S112 | 16 Overlays | gleich | Anlass und Alt-/Neuwert je Gott, andere Orte und Anlässe |
| 10 | Gegnerzauber S102 | O192 und 9/16 | zusätzlich 9/35 O194 | Probe und Ziel sowie Wirkung, AE und ggf. Schild |

Die Filter **Kampf** (Attacke, Parade, Gegnerzauber und Schaden), **Ereignisse** (auch Kampfaufbau, Reise, Lager und Dungeon) und die Aufstiegsanzeige behalten ihre Zuordnung. Als Referenz dienen die beiden LIESMICH-Dateien, die Python- und PowerShell-Ausgaben, die eigenständigen HTML-Anzeigen und die eingebetteten Anzeigen in Web/src_web/index.html. Das Linux-Fenster verwendet den Python-Übersetzer. Würfelgrößen, Grenzen, Namen und Folgen stammen jeweils aus dem eigenen Spiel.

Zusätzlich hat Sternenschweif 9/24 bis 30 für Gruppenschaden, Tempelwunder, Herbergsdieb, Patzerfolgen, Weg, Ebene und Kampfklang. Bei 9/33 stehen die Anlässe 1 bis 11 für Wildnisbesuch, Wegbesuch, Hinterhalt, Stadtereignis, Geheimtürverdacht, Dungeonüberfall, wiederkehrenden Wegkampf, Höhle, Gruppenauswahl in Dungeon 7, Alarm und Gruppenauswahl in Dungeon 8. 9/37 fasst die drei Gegnerzahlen auf dem Feld zusammen. Die Anzeigen würfeln nie selbst.

## Stellenindex

### Schicksalsklinge

| Datei | Schreiber und Aufrufe nach Quellzeile |
|---|---|
| seg002.c | `fix_probenlog_zahl` 5195, 5215, 5216, 5217, 5218, 5219, 5225 · `fix_probenlog` 5203, 5247, 5283, 5362 · `fix_plog_gunst` 5236, 5258 |
| seg032.c | `fix_probenlog` 1157 |
| seg041.c | `fix_plog_dice` 273, 687 · `fix_probenlog` 639, 789 |
| seg042.c | `fix_probenlog` 361, 399, 404, 534 |
| seg043.c | `fix_plog_enemy_ranged` 51, 655, 677 · `fix_probenlog` 76, 296, 397 |
| seg047.c | `fix_probenlog` 269, 364 |
| seg049.c | `fix_probenlog` 834 |
| seg050.c | `fix_stufenlog` 130, 229, 299, 401, 482, 632, 790, 835 · `fix_probenlog` 136, 697 |
| seg051.c | `fix_probenlog` 371 |
| seg052.c | `fix_probenlog` 247 |
| seg061.c | `fix_plog_gunst` 286, 298 |
| seg062.c | `fix_plog_gunst` 81 |
| seg063.c | `fix_probenlog` 688, 700, 709 |
| seg069.c | `fix_plog_gunst` 33, 81 |
| seg070.c | `fix_plog_gunst` 287 |
| seg075.c | `fix_probenlog` 1577, 1603 |
| seg076.c | `fix_probenlog` 459 |
| seg077.c | `fix_plog_gunst` 162 |
| seg080.c | `fix_plog_gunst` 450 |
| seg082.c | `fix_plog_gunst` 406 |
| seg084.c | `fix_plog_gunst` 385 |
| seg087.c | `fix_plog_gunst` 98 |
| seg094.c | `fix_probenlog` 366, 391, 401, 673, 683, 710 |
| seg095.c | `fix_probenlog` 157 |
| seg098.c | `fix_probenlog` 175, 744 |
| seg099.c | `fix_probenlog` 214 |
| seg102.c | `fix_probenlog_mschaden` 52, 82, 893 · `fix_probenlog` 74, 207 · `fix_probenlog_mspell` 205, 434, 495 |
| seg103.c | `fix_probenlog` 231, 288, 575 |
| seg110.c | `fix_plog_gunst` 722 |
| seg111.c | `fix_plog_erdrutsch` 109, 175, 213, 225 · `fix_probenlog` 131 |
| seg112.c | `fix_plog_gunst` 269, 291 |
| seg117.c | `fix_probenlog` 672, 693, 884, 982 |
| seg119.c | `fix_plog_krank` 59, 119, 133, 162, 232, 276, 281, 317, 355, 366, 414, 441, 487, 506, 523, 579, 639, 673, 693, 711, 744, 794, 837, 867 · `fix_probenlog` 70, 84 · `fix_plog_anst` 74, 212, 398, 623, 818 |

### Sternenschweif

| Datei | Schreiber und Aufrufe nach Quellzeile |
|---|---|
| OVL000.CPP | `plog_gunst` 47, 309, 331, 422 · `probenlog` 54 |
| OVL001.C | `plog_gunst` 47, 619, 636 · `probenlog` 54 |
| OVL002.C | `plog_gunst` 61, 259 · `probenlog` 68 |
| OVL006.CPP | `probenlog` 501 |
| OVL007.C | `plog_gunst` 40, 349, 359 · `probenlog` 47 |
| OVL014.CPP | `probenlog` 311 |
| OVL022.CPP | `probenlog` 82, 89, 103 |
| OVL031.CPP | `plog_gunst` 44, 649, 663, 675 · `probenlog` 51 |
| OVL033.CPP | `plog_gunst` 36, 73 · `probenlog` 43, 89 |
| OVL044.CPP | `plog_gunst` 35, 196 · `probenlog` 42 |
| OVL046.CPP | `PLOG_CHANCE` 247 |
| OVL064.CPP | `plog_gunst` 41, 306, 318, 372 · `probenlog` 48 |
| OVL065.CPP | `plog_gunst` 53, 270 · `probenlog` 60 |
| OVL067.CPP | `PLOG_CHANCE` 85, 223 · `probenlog` 238 |
| OVL072.CPP | `probenlog` 266, 550 |
| OVL074.CPP | `probenlog` 249, 367 |
| OVL076.CPP | `probenlog` 224, 260, 352, 372 |
| OVL079.CPP | `probenlog` 388 |
| OVL080.CPP | `probenlog` 154 |
| OVL081.CPP | `plog_verlauf` 36, 69, 78, 114, 117, 138, 143, 184, 187, 204, 229, 249, 274, 293, 299, 309, 326, 342, 378, 389, 436 · `probenlog` 41 |
| OVL086.CPP | `stufenlog` 51, 181, 195, 281, 309 · `probenlog` 57, 232, 259 |
| OVL087.CPP | `stufenlog` 35, 139, 317 · `talentlog` 45, 181, 195, 252 · `probenlog` 41, 50 |
| OVL091.CPP | `probenlog` 293 |
| OVL108.CPP | `probenlog` 242 |
| OVL113.CPP | `plog_gunst` 53, 246, 259, 269, 346, 359, 369 · `probenlog` 60 |
| OVL114.CPP | `PLOG_CHANCE` 310, 531 |
| OVL115.CPP | `PLOG_CHANCE` 314 |
| OVL116.CPP | `PLOG_CHANCE` 279 |
| OVL118.CPP | `plog_gunst` 52, 285 · `probenlog` 59 |
| OVL119.CPP | `PLOG_CHANCE` 72, 103 |
| OVL120.CPP | `PLOG_CHANCE` 336 |
| OVL121.CPP | `PLOG_CHANCE` 378 |
| OVL122.CPP | `PLOG_CHANCE` 252, 321, 500 |
| OVL123.CPP | `PLOG_CHANCE` 145, 348, 395 |
| OVL124.CPP | `PLOG_CHANCE` 118, 358 |
| OVL131.CPP | `PLOG_CHANCE` 281 |
| OVL144.CPP | `probenlog` 519 |
| OVL158.CPP | `probenlog` 83, 98, 114, 168, 190 |
| OVL159.CPP | `probenlog` 252, 267, 283, 330, 346 |
| OVL160.CPP | `probenlog` 68, 82, 139, 154 |
| OVL161.CPP | `probenlog` 275, 290, 303, 340, 355 |
| OVL164.CPP | `plog_gunst` 40, 124, 136, 193, 205, 216, 229 · `probenlog` 47 |
| OVL178.CPP | `probenlog` 368 |
| OVL192.CPP | `probenlog` 361, 413, 464, 504 |
| OVL194.CPP | `plog_mschaden` 38, 354, 364, 404, 413 · `probenlog` 45, 186 |
| OVL200.CPP | `plog_krank` 44, 203, 219 · `probenlog` 54, 66 · `plog_gruppenschaden` 60, 281, 302 |
| OVL212.CPP | `PLOG_CHANCE` 110 · `probenlog` 351 |
| OVL215.CPP | `plog_wegwurf` 78, 272 · `probenlog` 93, 156, 365 |
| OVL233.CPP | `probenlog` 182, 198, 414 |
| OVL239.CPP | `plog_gunst` 45, 541, 559, 574, 601, 617 · `probenlog` 52 |
| OVL261.CPP | `plog_gunst` 53, 462 · `probenlog` 60 · `PLOG_CHANCE` 243 |
| OVL262.CPP | `plog_gunst` 48, 126, 147, 159 · `probenlog` 55 |
| OVL264.CPP | `pl_dng264` 46, 53, 209 · `PLOG_CHANCE` 49 |
| OVL266.C | `pl_dng266` 28, 35, 52, 56, 58, 59, 61, 62, 63, 93, 97, 99, 103, 105, 106, 107, 217, 221, 223, 224, 226, 244, 248, 250, 254, 256, 257, 258 · `PLOG_CHANCE` 31 · `probenlog` 70, 114, 233, 265 |
| OVL267.CPP | `pl_dng267` 45, 52, 161, 184 · `PLOG_CHANCE` 48 · `plog_gunst` 58, 486, 500 · `probenlog` 65 |
| OVL268.CPP | `pl_dng268` 36, 43, 117, 121, 123, 127, 129, 130, 131, 147, 151, 153, 157, 159, 160, 161, 397, 401, 403, 407, 409, 410, 411, 457, 461, 463, 467, 469, 470, 471, 487, 491, 493, 497, 499, 500, 501 · `PLOG_CHANCE` 39 · `probenlog` 138, 168, 195, 218, 245, 271, 297, 323, 349, 375, 418, 448, 478, 508 |

