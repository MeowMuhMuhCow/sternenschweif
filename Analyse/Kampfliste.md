# Kampfliste – Sternenschweif (Auszug aus FIGHT.LST)

> **Hinweis:** Diese Liste wurde von einer KI aus dem rekonstruierten Quelltext und der Datei FIGHT.LST erstellt. „Im Code“ ist das, was das Programm tatsächlich rechnet. „Deutung der KI“ ist die Auslegung der KI und kann falsch sein. Wer im Spiel etwas anderes beobachtet oder es genauer weiß: bitte im Crystals-DSA-Forum melden.
>
> **Stand:** Bugfix-Fassung 1.5 (11.12.2026) zur deutschen GOG-Fassung C1.02. Alle Angaben gelten für das Originalverhalten. Wo ein Fix des Patches etwas ändert, steht die Fix-Nummer dabei, mit Stufe W (in WICHTIG und ALLES) oder A (nur in ALLES); Liste aller Fixes: `BUGFIXES.md`.

- **Grundlage:** `FIGHT.LST` (Archivdatei 0x8e in STAR.DAT, 171 Kampfsätze zu je 216 Bytes), Gegnernamen aus `MONNAMES.LTX`, Gegnerstufen aus `MONSTER.DAT`, Wegtabelle `SECTION.DAT` (262 Wege), dazu jeder Aufruf von `start_fight()` im Quelltext `Quelle/` (128 Aufrufe in 64 Funktionen) sowie die Tabellen für Zufallsbegegnungen, Lagerüberfälle und Verfolger.
- **Koordinaten:** Dungeonfelder als (x, y) wie auf der Karte im Spiel, 0,0 links oben; im Code steht ein Feld als `(x << 8) | y`. Bis Fassung 1.9 standen x und y hier vertauscht. Wege und Orte der Reisekarte mit der Nummer aus der Wegtabelle. Die Ortsnamen sind nur dort sicher, wo der Code den Ort einer Stadt bzw. einem Dorf zuordnet (Städte, Dörfer, Flusshäfen); für Wegpunkte steht in Klammern der nächste benannte Ort auf jeder Seite (gezählt in Wegstücken) – das ist eine Orientierungshilfe, keine Angabe aus dem Spiel.
- **Prüfstand:** Jede Angabe wurde gegen die genannte Codestelle nachgelesen („Status: im Code geprüft“). „Im Spiel bestätigt“ setzen wir erst, wenn Spieler es im Spiel nachgeprüft haben.

## Inhaltsverzeichnis

1. [Wie ein Kampf startet](#1-wie-ein-kampf-startet)
2. [Zufallsbegegnungen unterwegs](#2-zufallsbegegnungen-unterwegs)
3. [Nächtliche Überfälle im Wildlager](#3-nächtliche-überfälle-im-wildlager)
4. [Verfolger, Büttel, Waldschrat](#4-verfolger-büttel-waldschrat)
5. [Übersicht aller 171 Kämpfe](#5-übersicht-aller-171-kämpfe)
6. [Alle Kämpfe im Detail](#6-alle-kämpfe-im-detail)
7. [Kämpfe ohne FIGHT.LST](#7-kämpfe-ohne-fightlst)
8. [Auffälligkeiten und mögliche Originalfehler](#8-auffälligkeiten-und-mögliche-originalfehler)

---

## 1. Wie ein Kampf startet

- **Im Code:**
  - Jeder Kampf beginnt mit `start_fight(Nummer, Seite)` (`Quelle/Overlays/OVL018.CPP:start_fight`). Nummern 0–170 sind Sätze aus FIGHT.LST (`Quelle/Overlays/OVL023.CPP:fight_read_rec`). Nummern ab 171 (0xab–0xb1) stellt das Spiel aus Gegnergruppen zusammen (Dungeons, Lager im Dungeon; `Quelle/Overlays/OVL140.CPP`), 0x493 und 0x495 sind zwei Sonderkämpfe. Diese stehen nicht in FIGHT.LST (Abschnitt 7).
  - **Gegnerzahl:** Vor manchen Kämpfen setzt der Code eine Höchstzahl (`g_fight_max_enemies`). Dann bleiben nur die **ersten** Plätze der Aufstellung, der Rest wird gelöscht (`Quelle/Overlays/OVL022.CPP`). Bei gemischten Kämpfen entscheidet also die Reihenfolge in FIGHT.LST, welche Gegner kommen. In den Tabellen stehen alle Plätze.
  - **Ergebnis:** 0 = gewonnen, 1 = geflohen, 2 = Gruppe tot bzw. verloren. Viele Wegereignisse löschen ihren Merker nur nach einem Sieg; dann kommt der Kampf nach einer Flucht beim nächsten Durchqueren wieder.
  - **Wegereignisse:** Jeder Weg hat in der Wegtabelle einen Merker. Werte 1–49: Ereignis bei halber Strecke; ab 50: bei 1/30 und bei 29/30 der Strecke; 0: kein Ereignis (`Quelle/Overlays/OVL215.CPP:travel_route`, `Quelle/Overlays/OVL211.C:tevent_run`). Die Ereignisfunktion `tevent_NNN` gehört zu Weg NNN. Viele Ereignisse unterscheiden die Richtung (`o->from` = Ort, von dem der Weg ausging) und nehmen dann den Kampf `…_1`/`…_3` bzw. `…_2`/`…_4`.
  - **Visibili (Fix 377, W):** Sind alle lebenden Helden unsichtbar, fällt mit Fix jeder Kampf aus; im Original nicht.
- **Status:** im Code geprüft, im Spiel unbestätigt

## 2. Zufallsbegegnungen unterwegs

- **Im Code** (`Quelle/Overlays/OVL215.CPP:travel_route`, `Quelle/Overlays/OVL212.CPP:travel_encounter`, `encounter_level`):
  - Nur auf Landwegen **ohne Wegereignis** (Merker 0 – auch Wege, deren einmaliges Ereignis schon erledigt ist) und nur im Gelände Steppe (0), Wald (1), Flussau (2) und Bergtal (5). Im Sumpf, Gebirge und auf dem Wasser gibt es keine.
  - Je Kartenschritt (ein Wegpunkt) eine Chance von 1/200. Dann W60 nach der Tabelle unten. Manche Bereiche haben keinen Kampf.
  - **Begegnungsstufe** 1–4 aus der Richtung, in der der Weg den Startort verlässt (Richtung 0/1 → 1, 2/3 → 3, 4/5 → 2, 6/7 → 4). Bei „halbiert“ wird daraus (Stufe + 1) / 2, also 1 oder 2. Die Tabelle `g_encounter_enemies` (43 Einträge) liefert dann den Kampf.
  - **Steppe, Fix 8 (W):** Im Original lautet der zweite Bereich „W60 < 5 und ≤ 15“ statt „> 5“. Darum ergeben W60 1–4 RF64 (statt RF66), W60 5 RF66 und W60 6–15 gar keinen Kampf. Mit Fix wie in der Tabelle.

| Gelände | W60 | Kampf (Stufe 1 / 2 / 3 / 4) | Gegnerzahl |
|---|---|---|---|
| Steppe | 1–5 | RF66_1 (145) / RF66_1 (145) / RF66_2 (146) / RF66_2 (146) | W4+1 |
| Steppe | 6–15 | RF64_1 (143) / RF64_1 (143) / RF64_2 (144) / RF64_2 (144) | W4+2 |
| Steppe | 16–20 | RF11_1 (102) / RF11_2 (103) / RF11_3 (104) / RF11_4 (105) | Betrag(W10 − W9)+2 |
| Steppe | 21–25 | RF52_1 (147) / RF52_1 (147) / RF52_2 (148) / RF52_2 (148) | W4+3 |
| Steppe | 26–30 | RF61_1 (134) / RF61_1 (134) / RF61_2 (135) / RF61_2 (135) | W3 |
| Steppe | 31–35 | RF57_1 (121) / RF57_1 (121) / RF57_2 (120) / RF57_2 (120) | W3+1 |
| Steppe | 36–40 | RF56_1 (114) / RF56_1 (114) / RF56_2 (115) / RF56_2 (115) | Betrag(W5 − W4) |
| Steppe | 41–45 | RF67 (138), alle Stufen | W(Gruppengröße − 1), mindestens 1 |
| Steppe | 46–60 | RF63_1 (139) / RF63_1 (139) / RF63_2 (140) / RF63_2 (140) | W9+1 |
| Wald | 1–10 | RF66_1 (145) / RF66_1 (145) / RF66_2 (146) / RF66_2 (146) | W5+2 |
| Wald | 11–15 | RF62_1 (136) / RF62_1 (136) / RF62_2 (137) / RF62_2 (137) | W4+1 |
| Wald | 16–20 | RF65_1 (141) / RF65_1 (141) / RF65_2 (142) / RF65_2 (142) | W7+1 |
| Wald | 21–25 | RF11_1 (102) / RF11_2 (103) / RF11_3 (104) / RF11_4 (105) | Betrag(W8 − W7)+3 |
| Wald | 26–30 | RF52_1 (147) / RF52_1 (147) / RF52_2 (148) / RF52_2 (148) | W4+2 |
| Wald | 31–35 | RF51_1 (107) / RF51_1 (107) / RF51_2 (106) / RF51_2 (106) | W3+1 |
| Wald | 36–45 | RF54_1 (113) / RF54_1 (113) / RF54_2 (112) / RF54_2 (112) | W3+2 |
| Wald | 46–50 | RF55_1 (119) / RF55_1 (119) / RF55_2 (118) / RF55_2 (118) | W6 |
| Wald | 51–60 | RF53_1 (108) / RF53_2 (109) / RF53_3 (110) / RF53_4 (111) | Betrag(W7 − W6) |
| Flussau | 1–3 | RF62_1 (136) / RF62_1 (136) / RF62_2 (137) / RF62_2 (137) | W3+2 |
| Flussau | 4–6 | RF60_1 (126) / RF60_1 (126) / RF60_2 (127) / RF60_2 (127) | W3+3 |
| Flussau | 7–10 | RF59_1 (101) / RF59_1 (101) / RF59_2 (100) / RF59_2 (100) | W4 |
| Flussau | 11–15 | RF64_1 (143) / RF64_1 (143) / RF64_2 (144) / RF64_2 (144) | W6+2 |
| Flussau | 16–20 | RF11_1 (102) / RF11_2 (103) / RF11_3 (104) / RF11_4 (105) | Betrag(W8 − W7)+4 |
| Flussau | 21–25 | RF52_1 (147) / RF52_1 (147) / RF52_2 (148) / RF52_2 (148) | W6+2 |
| Flussau | 26–35 | RF57_1 (121) / RF57_2 (120) / RF57_3 (123) / RF57_4 (122) | W4+1 |
| Flussau | 36–50 | RF53_1 (108) / RF53_2 (109) / RF53_3 (110) / RF53_4 (111) | W5+2 |
| Flussau | 51–60 | RF63_1 (139) / RF63_1 (139) / RF63_2 (140) / RF63_2 (140) | W6+3 |
| Bergtal | 1–15 | RF66_1 (145) / RF66_1 (145) / RF66_2 (146) / RF66_2 (146) | W4+2 |
| Bergtal | 16–20 | RF52_1 (147) / RF52_1 (147) / RF52_2 (148) / RF52_2 (148) | W6+1 |
| Bergtal | 21–25 | RF59_1 (101) / RF59_2 (100) / RF52_1 (147) / RF52_2 (148) | W3+1 |
| Bergtal | 26–30 | RF56_1 (114) / RF56_2 (115) / RF56_3 (116) / RF56_4 (117) | W4 |
| Bergtal | 31–35 | RF57_1 (121) / RF57_1 (121) / RF57_2 (120) / RF57_2 (120) | W4 |
| Bergtal | 36–40 | RF58_1 (124) / RF58_1 (124) / RF58_2 (125) / RF58_2 (125) | W2+2 |
| Bergtal | 41–55 | RF67 (138), alle Stufen | W(Gruppengröße − 1), mindestens 1 |
| Bergtal | 56–60 | RF61_1 (134) / RF61_1 (134) / RF61_2 (135) / RF61_2 (135) | W4+1 |

- **Deutung der KI:** Die Chance auf mindestens einen Würfelwurf je Weg ist 1 − (199/200)^n bei n Wegpunkten, z. B. etwa 10 % bei 20 und 26 % bei 60 Wegpunkten; davon führt nur ein Teil der W60-Bereiche zu einem Kampf. Im Bergtal führen „W60 21–25“ bei Stufe 3 und 4 auf Goblins (RF52) statt Oger (RF59), weil der Tabellenindex dort nicht halbiert wird – vermutlich ein Versehen (siehe Abschnitt 8).
- **Status:** im Code geprüft, im Spiel unbestätigt

## 3. Nächtliche Überfälle im Wildlager

- **Im Code** (`Quelle/Overlays/OVL072.CPP:camp_rest`, `Quelle/Overlays/OVL067.CPP:camp_encounter`):
  - Nur beim Rasten in der Wildnis (Lager unterwegs). Je Rast zu 25 % (keine Wachen eingeteilt) bzw. 15 % (mit Wachen) ein Überfall während einer der drei Wachen; nicht, solange das Travia-Wunder wirkt. Dann zu 30 % ein Besucher (Streuner, Gaukler, Druide oder Jäger je nach Weg) oder nur ein Geräusch, sonst ein Kampf.
  - Die Zeile hängt vom **Gelände des letzten Weges** ab (`g_camp_weather` ist entgegen seinem Namen das Feld `terrain` des Reiseobjekts, ds:c0fb + 0xcf). Im Gelände Fluss/Boot (6) und Fähre (7) gibt es keinen Kampf (keine Zeile, Gegnerzahl bleibt 0).
  - Die Spalte wählt W5; Gegnerzahl = Tabellenwert − W(Tabellenwert) × Faktor (ganzzahlig, 0 = kein Kampf).

| Gelände des letzten Weges | Faktor | Kämpfe (Tabellenwert) |
|---|---|---|
| Steppe | 6/7 | RFIGHT03 (Nr. 7, 6), RFIGHT61 (Nr. 13, 17), RFIGHT07 (Nr. 20, 6), RFIGHT12 (Nr. 28, 8), RFIGHT06 (Nr. 16, 6) |
| Wald, Flussau oder Sumpf | 4/5 | RFIGHT01 (Nr. 5, 4), RFIGHT02 (Nr. 6, 8), RFIGHT05 (Nr. 18, 10), RFIGHT10 (Nr. 25, 8), RFIGHT04 (Nr. 14, 6) |
| Gebirge oder Bergtal | 5/6 | RFIGHT13 (Nr. 37, 8), RFIGHT09 (Nr. 39, 5), RFIGHT14 (Nr. 33, 5), RFIGHT08 (Nr. 22, 6), RFIGHT15 (Nr. 35, 5) |

- **Lager im Dungeon:** Dort kommt der Überfall aus einer eigenen Tabelle je Dungeon (`g_camp_encounters`, `camp_night_encounter`) und wird als zusammengestellter Kampf 0xab gestartet, nicht aus FIGHT.LST. Alle Gegner je Dungeon: `Dungeonkaempfe.md`. **In der Stadt** gibt es beim Lagern keinen Kampf, sondern höchstens einen Diebstahl.
- **Fixe:** Fix 191 (W) und Fix 193 (W) betreffen die Wachen bzw. Entscheidungen im Lager, nicht die Auswahl der Kämpfe.
- **Status:** im Code geprüft, im Spiel unbestätigt

## 4. Verfolger, Büttel, Waldschrat

- **Verfolger (FST225_1 bis _8):** Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4 (`Quelle/Overlays/OVL212.CPP:ambush_fight`, `Quelle/Overlays/OVL215.CPP:travel_route`). Zuordnung Stufe → Kampf: 1 → FST225_2, 2 → FST225_1, 3 → FST225_4, 4 → FST225_3, 5 → FST225_6, 6 → FST225_5, 7 → FST225_8, 8 → FST225_7. Außerdem lauern sie fest an Weg 225.
- **Büttel aus Gashok (FST008_1 bis _4):** Büttel stellen die Gruppe (im Code guide_offer). Nur nach einem Sieg im Gashoker Kampf CITYLOTH: der Merker steht dann auf 3 und sinkt täglich, ab 1 kommt die Begegnung, höchstens 5-mal im Spiel. Gegnerzahl 4 (AP-Summe der Gruppe unter 25) sonst 8. Antwort 1 umkehren, 2 kämpfen, sonst Festnahme in Gashok. Sieg: Wegereignis dieses Weges aus. Welche Wege, steht bei den vier Kämpfen. (`Quelle/Overlays/OVL164.CPP:guide_offer`, Merker `g_guide_avail` aus `Quelle/Overlays/OVL166.CPP` und `Quelle/Overlays/OVL005.CPP`)
- **Waldschrat (FST089_2, FST089_3):** Ein Held mit Axt (Waffenart Äxte bzw. Gegenstand 11, 16, 33 oder 258 in der Hand) wird nach vorn getauscht; ohne einen solchen Helden kein Kampf. Nach dem ersten Auftreten folgt der Waldschrat der Gruppe: auf jedem Waldweg bei 1/4 der Strecke erneut, bis er besiegt ist (`Quelle/Overlays/OVL164.CPP:armed_hero_fight`).
- **Status:** im Code geprüft, im Spiel unbestätigt

## 5. Übersicht aller 171 Kämpfe

| Nr. | Kennung | Gegner | Ausgelöst |
|---:|---|---|---|
| 0 | [FST004](#kampf-0) | 8× Ork (St. 1), 4× Ork (St. 3) | nirgends |
| 1 | [FST004_2](#kampf-1) | 10× Ork (St. 1), 2× Ork (St. 3) | Weg 5 |
| 2 | [FST004_3](#kampf-2) | 10× Ork (St. 1), 2× Ork (St. 3) | Weg 4 |
| 3 | [FST043](#kampf-3) | 1× Säbelzahntiger (St. 1) | Weg 43 |
| 4 | [FST072](#kampf-4) | 3× Goblin (St. 3) | nirgends |
| 5 | [RFIGHT01](#kampf-5) | 4× Waldschrat (St. 1) | Wildlager Wald, Flussau oder Sumpf |
| 6 | [RFIGHT02](#kampf-6) | 2× Räuber (St. 8), 2× Räuber (St. 6), 4× Räuber (St. 5) | Wildlager Wald, Flussau oder Sumpf |
| 7 | [RFIGHT03](#kampf-7) | 6× Waldlöwe (St. 1) | Wildlager Steppe |
| 8 | [RFIGHT11](#kampf-8) | 17× Goblin (St. 1) | nirgends |
| 9 | [FST110](#kampf-9) | 2× Höhlenspinne (St. 3), 5× Höhlenspinne (St. 2) | Weg 110 (nie) |
| 10 | [RFIGHT51](#kampf-10) | 4× Waldschrat (St. 1) | nirgends |
| 11 | [RFIGHT52](#kampf-11) | 2× Oger (St. 1), 1× Ork (St. 3), 6× Ork (St. 1) | nirgends |
| 12 | [RFIGHT53](#kampf-12) | 6× Waldlöwe (St. 1) | nirgends |
| 13 | [RFIGHT61](#kampf-13) | 17× Goblin (St. 1) | Wildlager Steppe |
| 14 | [RFIGHT04](#kampf-14) | 6× Waldspinne (St. 1) | Wildlager Wald, Flussau oder Sumpf |
| 15 | [RFIGHT54](#kampf-15) | 6× Waldspinne (St. 1) | nirgends |
| 16 | [RFIGHT06](#kampf-16) | 10× Schröter (groß) (St. 1) | Wildlager Steppe |
| 17 | [RFIGHT56](#kampf-17) | 10× Schröter (groß) (St. 1) | nirgends |
| 18 | [RFIGHT05](#kampf-18) | 10× Schröter (groß) (St. 1) | Wildlager Wald, Flussau oder Sumpf |
| 19 | [RFIGHT55](#kampf-19) | 10× Schröter (groß) (St. 1) | nirgends |
| 20 | [RFIGHT07](#kampf-20) | 6× Säbelzahntiger (St. 1) | Wildlager Steppe |
| 21 | [RFIGHT57](#kampf-21) | 6× Säbelzahntiger (St. 1) | nirgends |
| 22 | [RFIGHT08](#kampf-22) | 3× Säbelzahntiger (St. 1), 3× Waldlöwe (St. 1) | Wildlager Gebirge oder Bergtal |
| 23 | [RFIGHT58](#kampf-23) | 3× Säbelzahntiger (St. 1), 3× Waldlöwe (St. 1) | nirgends |
| 24 | [RFIGHT59](#kampf-24) | 5× Oger (St. 1) | nirgends |
| 25 | [RFIGHT10](#kampf-25) | 2× Oger (St. 1), 1× Ork (St. 3), 5× Ork (St. 1) | Wildlager Wald, Flussau oder Sumpf |
| 26 | [RFIGHT60](#kampf-26) | 2× Oger (St. 1), 5× Ork (St. 1), 1× Ork (St. 3) | nirgends |
| 27 | [FST008_1](#kampf-27) | 8× Büttel (St. 3) | Büttel (Gashok) |
| 28 | [RFIGHT12](#kampf-28) | 2× Oger (St. 1), 1× Ork (St. 3), 5× Ork (St. 1) | Wildlager Steppe |
| 29 | [RFIGHT62](#kampf-29) | 2× Oger (St. 1), 1× Ork (St. 3), 5× Ork (St. 1) | nirgends |
| 30 | [FST008_2](#kampf-30) | 8× Büttel (St. 3) | Büttel (Gashok) |
| 31 | [FST008_3](#kampf-31) | 8× Büttel (St. 3) | Büttel (Gashok) |
| 32 | [FST037](#kampf-32) | 1× Ritter (St. 14), 4× Ritter (St. 12) | Weg 37 |
| 33 | [RFIGHT14](#kampf-33) | 5× Harpyie (St. 1) | Wildlager Gebirge oder Bergtal |
| 34 | [RFIGHT64](#kampf-34) | 5× Harpyie (St. 1) | nirgends |
| 35 | [RFIGHT15](#kampf-35) | 5× Harpyie (St. 1) | Wildlager Gebirge oder Bergtal |
| 36 | [RFIGHT65](#kampf-36) | 5× Harpyie (St. 1) | nirgends |
| 37 | [RFIGHT13](#kampf-37) | 2× Oger (St. 1), 1× Ork (St. 3), 5× Ork (St. 1) | Wildlager Gebirge oder Bergtal |
| 38 | [RFIGHT63](#kampf-38) | 2× Oger (St. 1), 1× Ork (St. 3), 5× Ork (St. 1) | nirgends |
| 39 | [RFIGHT09](#kampf-39) | 5× Oger (St. 1) | Wildlager Gebirge oder Bergtal |
| 40 | [FST089](#kampf-40) | 1× Waldschrat (St. 1) | nirgends |
| 41 | [FST024](#kampf-41) | 16× Kampfmagier (St. 14), 4× Streuner (St. 12) | Karte Ort 41 und Ort 100 |
| 42 | [FST097](#kampf-42) | 5× Aventurier (St. 3) | Weg 97 |
| 43 | [FST008_4](#kampf-43) | 8× Büttel (St. 3) | Büttel (Gashok) |
| 44 | [FST006_3](#kampf-44) | 3× Waldlöwe (St. 1) | Weg 6 |
| 45 | [FST006_4](#kampf-45) | 3× Waldlöwe (St. 1) | Weg 6 |
| 46 | [FST007_4](#kampf-46) | 2× Elf (St. 4) | Weg 7 |
| 47 | [FST022_3](#kampf-47) | 6× Goblin (St. 3) | Weg 22; Weg 72 |
| 48 | [FST022_4](#kampf-48) | 6× Goblin (St. 3) | Weg 22; Weg 72 |
| 49 | [FST048_2](#kampf-49) | 2× Orkveteran (St. 12), 16× Ork (St. 10) | Weg 48 |
| 50 | [FST048_1](#kampf-50) | 2× Orkveteran (St. 12), 16× Ork (St. 10) | Weg 48 |
| 51 | [FST089_2](#kampf-51) | 1× Waldschrat (St. 1) | Weg 89; Weg 117; Waldwege (Verfolgung) |
| 52 | [FST089_3](#kampf-52) | 1× Waldschrat (St. 1) | Weg 89; Weg 117; Waldwege (Verfolgung) |
| 53 | [FST099_3](#kampf-53) | 3× Räuber (St. 5), 1× Räuber (St. 8), 1× Räuber (St. 6) | Weg 99 |
| 54 | [FST099_4](#kampf-54) | 4× Räuber (St. 5), 1× Räuber (St. 8) | Weg 99 |
| 55 | [FST100_1](#kampf-55) | 2× Säbelzahntiger (St. 1) | Weg 100; Weg 168; Weg 202; Weg 213; Weg 221 (nie); Weg 244 (nie); Weg 254 (nie) |
| 56 | [FST100_2](#kampf-56) | 2× Säbelzahntiger (St. 1) | Weg 100; Weg 168; Weg 202; Weg 213; Weg 221 (nie); Weg 244 (nie); Weg 254 (nie) |
| 57 | [FST100_3](#kampf-57) | 2× Säbelzahntiger (St. 1) | Weg 230; Weg 247 (nie) |
| 58 | [FST100_4](#kampf-58) | 2× Säbelzahntiger (St. 1) | Weg 230; Weg 247 (nie) |
| 59 | [FST119_1](#kampf-59) | 1× Aventurier (St. 3) | Weg 119 |
| 60 | [FST119_2](#kampf-60) | 1× Aventurier (St. 3) | Weg 119 |
| 61 | [FST126_1](#kampf-61) | 1× Berglöwe (St. 1) | Weg 126 |
| 62 | [FST126_2](#kampf-62) | 1× Berglöwe (St. 1) | Weg 126 |
| 63 | [FST128_1](#kampf-63) | 3× Harpyie (St. 1) | Weg 129 |
| 64 | [FST128_2](#kampf-64) | 3× Harpyie (St. 1) | Weg 129 |
| 65 | [FST128_3](#kampf-65) | 3× Harpyie (St. 1) | Weg 128; Weg 133 |
| 66 | [FST128_4](#kampf-66) | 3× Harpyie (St. 1) | Weg 128; Weg 133 |
| 67 | [FST144_3](#kampf-67) | 3× Aventurier (St. 3) | Weg 144 |
| 68 | [FST144_4](#kampf-68) | 3× Aventurier (St. 3) | Weg 144 |
| 69 | [FST152_3](#kampf-69) | 4× Ork (St. 5), 1× Orkveteran (St. 11), 1× Kampfhund (St. 3) | Weg 152 |
| 70 | [FST152_4](#kampf-70) | 4× Ork (St. 5), 1× Orkveteran (St. 11), 1× Kampfhund (St. 3) | Weg 152 |
| 71 | [FST166_3](#kampf-71) | 1× Ork (St. 10), 2× Ork (St. 1) | Weg 166 |
| 72 | [FST166_4](#kampf-72) | 1× Ork (St. 10), 2× Ork (St. 1) | Weg 166 |
| 73 | [FST186_3](#kampf-73) | 6× Grimwolf (St. 3) | Weg 186; Weg 187 (nie) |
| 74 | [FST186_4](#kampf-74) | 6× Grimwolf (St. 3) | Weg 186; Weg 187 |
| 75 | [FST187_3](#kampf-75) | 6× Grimwolf (St. 3) | nirgends |
| 76 | [FST187_4](#kampf-76) | 6× Grimwolf (St. 3) | nirgends |
| 77 | [FST193](#kampf-77) | 8× Krieger (St. 5) | Weg 193 |
| 78 | [FST163_2](#kampf-78) | 3× Kampfhund (St. 3), 3× Ork (St. 3) | Weg 163 |
| 79 | [FST163_1](#kampf-79) | 3× Ork (St. 3), 3× Kampfhund (St. 3) | Weg 163 |
| 80 | [FST020_1](#kampf-80) | 10× Ork (St. 3) | Zufall an Weg 35, 42, 170, 177, 190, 253; Weg 138 (nie) |
| 81 | [FST020_2](#kampf-81) | 9× Ork (St. 3), 1× Ork (St. 1) | Zufall an Weg 35, 42, 170, 177, 190, 195, 253; Weg 138 (nie) |
| 82 | [FST020_3](#kampf-82) | 10× Ork (St. 3) | Zufall an Weg 20, 53, 103, 105, 154, 205, 211, 229 |
| 83 | [FST020_4](#kampf-83) | 10× Ork (St. 3) | Zufall an Weg 20, 53, 103, 105, 154, 205, 211, 229 |
| 84 | [FST200_4](#kampf-84) | 10× Wolf (St. 4) | Weg 200 |
| 85 | [FST200_3](#kampf-85) | 10× Wolf (St. 4) | Weg 200 |
| 86 | [FST217_3](#kampf-86) | 5× Grimwolf (St. 3) | Weg 217; Weg 245 |
| 87 | [FST217_4](#kampf-87) | 5× Grimwolf (St. 3) | Weg 217; Weg 245 |
| 88 | [FST250_4](#kampf-88) | 2× Ork (St. 3), 2× Ork (St. 5), 4× Kampfhund (St. 3) | Weg 250 (nie) |
| 89 | [FST250_3](#kampf-89) | 2× Ork (St. 5), 2× Ork (St. 3), 4× Kampfhund (St. 3) | Weg 250 |
| 90 | [FST225_3](#kampf-90) | 1× Druide (St. 3), 1× Thorwaler (St. 6), 2× Magier (St. 6), 1× Zwerg (St. 4), 2× Jäger (St. 10) | Verfolger; Weg 225 |
| 91 | [FST225_6](#kampf-91) | 2× Zwerg (St. 4), 2× Druide (St. 3), 1× Magier (St. 6), 1× Thorwaler (St. 6), 1× Jäger (St. 10) | Verfolger |
| 92 | [FST225_4](#kampf-92) | 1× Magier (St. 6), 1× Thorwaler (St. 6), 2× Druide (St. 3), 1× Krieger (St. 10), 2× Jäger (St. 10) | Verfolger; Weg 225 |
| 93 | [FST225_8](#kampf-93) | 2× Thorwaler (St. 6), 1× Druide (St. 3), 2× Zwerg (St. 4), 1× Magier (St. 6), 1× Jäger (St. 10) | Verfolger |
| 94 | [FRP197_1](#kampf-94) | 1× Räuberhauptmann (St. 8), 3× Räuber (St. 6), 1× Räuber (St. 8) | Bootsfahrt auf dem Svellt |
| 95 | [FST225_7](#kampf-95) | 1× Magier (St. 6), 1× Thorwaler (St. 6), 2× Druide (St. 3), 1× Zwerg (St. 4), 1× Krieger (St. 10), 1× Jäger (St. 10) | Verfolger |
| 96 | [FST225_1](#kampf-96) | 1× Druide (St. 3), 1× Zwerg (St. 4), 1× Krieger (St. 10), 2× Magier (St. 6), 2× Jäger (St. 10) | Verfolger |
| 97 | [FST225_2](#kampf-97) | 2× Druide (St. 3), 1× Magier (St. 6), 1× Zwerg (St. 4), 1× Thorwaler (St. 6), 2× Jäger (St. 10) | Verfolger |
| 98 | [FST225_5](#kampf-98) | 2× Magier (St. 6), 1× Zwerg (St. 4), 1× Druide (St. 3), 2× Thorwaler (St. 6), 1× Jäger (St. 10) | Verfolger |
| 99 | [RF09_1](#kampf-99) | 5× Oger (St. 1) | nirgends |
| 100 | [RF59_2](#kampf-100) | 5× Oger (St. 1) | Zufall Bergtal, Flussau |
| 101 | [RF59_1](#kampf-101) | 5× Oger (St. 1) | Zufall Bergtal, Flussau |
| 102 | [RF11_1](#kampf-102) | 17× Goblin (St. 1) | Zufall Flussau, Steppe, Wald |
| 103 | [RF11_2](#kampf-103) | 17× Goblin (St. 1) | Zufall Flussau, Steppe, Wald |
| 104 | [RF11_3](#kampf-104) | 17× Goblin (St. 1) | Zufall Flussau, Steppe, Wald |
| 105 | [RF11_4](#kampf-105) | 17× Goblin (St. 1) | Zufall Flussau, Steppe, Wald |
| 106 | [RF51_2](#kampf-106) | 4× Waldschrat (St. 1) | Zufall Wald |
| 107 | [RF51_1](#kampf-107) | 4× Waldschrat (St. 1) | Zufall Wald |
| 108 | [RF53_1](#kampf-108) | 6× Waldlöwe (St. 1) | Zufall Flussau, Wald |
| 109 | [RF53_2](#kampf-109) | 6× Waldlöwe (St. 1) | Zufall Flussau, Wald |
| 110 | [RF53_3](#kampf-110) | 6× Waldlöwe (St. 1) | Zufall Flussau, Wald |
| 111 | [RF53_4](#kampf-111) | 6× Waldlöwe (St. 1) | Zufall Flussau, Wald |
| 112 | [RF54_2](#kampf-112) | 6× Waldspinne (St. 1) | Zufall Wald |
| 113 | [RF54_1](#kampf-113) | 6× Waldspinne (St. 1) | Zufall Wald |
| 114 | [RF56_1](#kampf-114) | 10× Schröter (groß) (St. 1) | Zufall Bergtal, Steppe |
| 115 | [RF56_2](#kampf-115) | 10× Schröter (groß) (St. 1) | Zufall Bergtal, Steppe |
| 116 | [RF56_3](#kampf-116) | 10× Schröter (groß) (St. 1) | Zufall Bergtal |
| 117 | [RF56_4](#kampf-117) | 10× Schröter (groß) (St. 1) | Zufall Bergtal |
| 118 | [RF55_2](#kampf-118) | 10× Schröter (groß) (St. 1) | Zufall Wald |
| 119 | [RF55_1](#kampf-119) | 10× Schröter (groß) (St. 1) | Zufall Wald |
| 120 | [RF57_2](#kampf-120) | 6× Säbelzahntiger (St. 1) | Zufall Bergtal, Flussau, Steppe |
| 121 | [RF57_1](#kampf-121) | 6× Säbelzahntiger (St. 1) | Zufall Bergtal, Flussau, Steppe |
| 122 | [RF57_4](#kampf-122) | 6× Säbelzahntiger (St. 1) | Zufall Flussau |
| 123 | [RF57_3](#kampf-123) | 6× Säbelzahntiger (St. 1) | Zufall Flussau |
| 124 | [RF58_1](#kampf-124) | 3× Säbelzahntiger (St. 1), 3× Waldlöwe (St. 1) | Zufall Bergtal |
| 125 | [RF58_2](#kampf-125) | 3× Säbelzahntiger (St. 1), 3× Waldlöwe (St. 1) | Zufall Bergtal |
| 126 | [RF60_1](#kampf-126) | 2× Oger (St. 1), 5× Ork (St. 1), 1× Ork (St. 3) | Zufall Flussau |
| 127 | [RF60_2](#kampf-127) | 2× Oger (St. 1), 5× Ork (St. 1), 1× Ork (St. 3) | Zufall Flussau |
| 128 | [FRP83_2A](#kampf-128) | 20× Elfenveteran (St. 10) | Karte Ort 83 |
| 129 | [FRP83_2B](#kampf-129) | 20× Elfenveteran (St. 10) | Karte Ort 83 |
| 130 | [FST004_1](#kampf-130) | 8× Ork (St. 1), 4× Ork (St. 3) | Weg 30 |
| 131 | [FST000](#kampf-131) | 1× Ork (St. 2), 2× Orkveteran (St. 11), 2× Ork (St. 3) | Weg 0 |
| 132 | [FST179_1](#kampf-132) | 5× Wolf (St. 4) | Weg 179 |
| 133 | [FST179_2](#kampf-133) | 5× Wolf (St. 4) | Weg 179 |
| 134 | [RF61_1](#kampf-134) | 3× Kriegsoger (St. 13), 2× Ork (St. 1) | Zufall Bergtal, Steppe |
| 135 | [RF61_2](#kampf-135) | 2× Ork (St. 1), 3× Kriegsoger (St. 13) | Zufall Bergtal, Steppe |
| 136 | [RF62_1](#kampf-136) | 7× Kriegsoger (St. 13) | Zufall Flussau, Wald |
| 137 | [RF62_2](#kampf-137) | 7× Kriegsoger (St. 13) | Zufall Flussau, Wald |
| 138 | [RF67](#kampf-138) | 5× Harpyie (St. 1) | Zufall Bergtal, Steppe |
| 139 | [RF63_1](#kampf-139) | 20× Steppenhund (St. 1) | Zufall Flussau, Steppe |
| 140 | [RF63_2](#kampf-140) | 20× Steppenhund (St. 1) | Zufall Flussau, Steppe |
| 141 | [RF65_1](#kampf-141) | 10× Ork (St. 3) | Zufall Wald |
| 142 | [RF65_2](#kampf-142) | 10× Ork (St. 3) | Zufall Wald |
| 143 | [RF64_1](#kampf-143) | 10× Ork (St. 3) | Zufall Flussau, Steppe |
| 144 | [RF64_2](#kampf-144) | 10× Ork (St. 3) | Zufall Flussau, Steppe |
| 145 | [RF66_1](#kampf-145) | 1× Räuberhauptmann (St. 8), 9× Räuber (St. 8) | Zufall Bergtal, Steppe, Wald |
| 146 | [RF66_2](#kampf-146) | 9× Räuber (St. 8), 1× Räuberhauptmann (St. 8) | Zufall Bergtal, Steppe, Wald |
| 147 | [RF52_1](#kampf-147) | 10× Goblin (St. 3) | Zufall Bergtal, Flussau, Steppe, Wald |
| 148 | [RF52_2](#kampf-148) | 10× Goblin (St. 3) | Zufall Bergtal, Flussau, Steppe, Wald |
| 149 | [NORDTOR](#kampf-149) | 20× Ork (St. 10) | Lowangen |
| 150 | [SUEDTOR](#kampf-150) | 20× Ork (St. 10) | Lowangen |
| 151 | [GEB60_V](#kampf-151) | 1× Elfenveteran (St. 10), 2× Elf (St. 4), 1× Krieger (St. 5), 3× Streuner (St. 12) | Lowangen |
| 152 | [GEB60_U](#kampf-152) | 3× Elf (St. 4), 1× Krieger (St. 1), 3× Streuner (St. 1) | Lowangen |
| 153 | [FST149](#kampf-153) | 2× Säbelzahntiger (St. 1) | Weg 147, 148, 149, 151 (Lawine) |
| 154 | [GEB56](#kampf-154) | 1× Gardehauptmann (St. 9), 11× Gardist (St. 2) | Lowangen |
| 155 | [SUMPF12](#kampf-155) | 1× Sumpfrantze (St. 1) | Altsvellt-Sumpf |
| 156 | [SUMPF10](#kampf-156) | 20× Sumpfrantze (St. 1) | nirgends |
| 157 | [HOLDUP](#kampf-157) | 1× Bettler (St. 6), 7× Bettler (St. 2), 8× Aventurier (St. 3), 4× Aventurier (St. 1) | Lowangen |
| 158 | [PATROL](#kampf-158) | 1× Gardehauptmann (St. 9), 6× Gardist (St. 5) | Lowangen |
| 159 | [FST048_B](#kampf-159) | 4× Orkveteran (St. 12), 15× Ork (St. 5) | Weg 48 |
| 160 | [MARKTHALLE](#kampf-160) | 20× Bettler (St. 6) | Lowangen |
| 161 | [GEB52UNV](#kampf-161) | 1× Gardehauptmann (St. 9), 5× Gardist (St. 3) | Lowangen |
| 162 | [GEB52VER](#kampf-162) | 1× Gardehauptmann (St. 9), 5× Gardist (St. 5), 10× Gardist (St. 2) | Lowangen |
| 163 | [GEB59UNV](#kampf-163) | 2× Elf (St. 4), 1× Streuner (St. 12), 1× Edelmann (St. 8), 1× Kaufmann (St. 7) | Lowangen |
| 164 | [GEB59VOR](#kampf-164) | 2× Elf (St. 4), 1× Elfenveteran (St. 10), 3× Aventurier (St. 3), 3× Streuner (St. 12), 1× Kampfmagier (St. 14), 1× Kaufmann (St. 7), 1× Edelmann (St. 8), 1× Räuberhauptmann (St. 8), 1× Thorwaler (St. 6), 1× Magier (St. 6), 1× Zwergenveteran (St. 10) | Lowangen |
| 165 | [ALTAR](#kampf-165) | 1× Streuner (St. 12), 1× Priester (St. 9), 1× Priester (St. 2) | Phex-Tempel |
| 166 | [FALLE22_3](#kampf-166) | 2× Schröter (groß) (St. 1), 1× Orkveteran (St. 12), 4× Ork (St. 3), 1× Orkveteran (St. 11), 2× Ork (St. 5) | nirgends |
| 167 | [CITYLOTH](#kampf-167) | 1× Krieger (St. 10) | Gashok |
| 168 | [TRAP1](#kampf-168) | 5× Zwerg (untot) (St. 8) | Binge |
| 169 | [HEXE_FIGHT](#kampf-169) | 1× Hexe (St. 10), 1× Grimwolf (St. 3) | Altsvellt-Sumpf |
| 170 | [TROLL_FIGHT](#kampf-170) | 1× Troll (St. 1) | Gewölbe unter Tjolmar |

## 6. Alle Kämpfe im Detail

<a id="kampf-0"></a>
### 0. FST004

- **Nummer:** 0 (0x00) · **Kampffeld:** Szenario 4 · **Gegner:** 8× Ork (ID 2, Stufe 1); 4× Ork (ID 27, Stufe 3)
- **Beute:** 2× Säbel (3) · **Geld:** 17 S 12 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Aufstellung wie FST004_1 (Nr. 130), der an Weg 30 kommt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-1"></a>
### 1. FST004_2

- **Nummer:** 1 (0x01) · **Kampffeld:** Szenario 10 · **Gegner:** 10× Ork (ID 2, Stufe 1); 2× Ork (ID 27, Stufe 3)
- **Beute:** 2× Säbel (3) · **Geld:** 19 S 11 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 5 (Wegpunkt 35 – Wegpunkt 36; grob zwischen Hillhaus und Gashok), Wegereignis 5, aus Richtung Wegpunkt 36: jedes Mal kurz vor dem Ziel (29/30 der Strecke, travel_stage 2), wenn die Gruppe von Wegpunkt 36 kommt. Gegnerzahl aus einem gemeinsamen Zähler der Wege 4, 5 und 30: beim ersten Mal 2, jedes weitere Mal (auf einem der drei Wege) 2 mehr, höchstens 12 (es zählen die ersten Plätze der Aufstellung). Code: `Quelle/Overlays/OVL113.CPP:tevent_005`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-2"></a>
### 2. FST004_3

- **Nummer:** 2 (0x02) · **Kampffeld:** Szenario 16 · **Gegner:** 10× Ork (ID 2, Stufe 1); 2× Ork (ID 27, Stufe 3)
- **Beute:** 2× Säbel (3) · **Geld:** 15 S 31 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 4 (Wegpunkt 34 – Wegpunkt 35; grob zwischen Hillhaus und Gashok), Wegereignis 4, aus Richtung Wegpunkt 34: jedes Mal kurz vor dem Ziel (29/30), wenn die Gruppe von Wegpunkt 34 kommt. Gegnerzahl aus einem gemeinsamen Zähler der Wege 4, 5 und 30: beim ersten Mal 2, jedes weitere Mal (auf einem der drei Wege) 2 mehr, höchstens 12 (es zählen die ersten Plätze der Aufstellung). Code: `Quelle/Overlays/OVL113.CPP:tevent_004`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-3"></a>
### 3. FST043

- **Nummer:** 3 (0x03) · **Kampffeld:** Szenario 17 · **Gegner:** 1× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 43 (Yrramis – Wegpunkt 190; grob zwischen Yrramis und Nordhag), Wegereignis 43: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL115.CPP:tevent_043`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-4"></a>
### 4. FST072

- **Nummer:** 4 (0x04) · **Kampffeld:** Szenario 19 · **Gegner:** 3× Goblin (ID 25, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. der Name passt zu Weg 72; dort kommen aber FST022_3/_4 (Nr. 47/48).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-5"></a>
### 5. RFIGHT01

- **Nummer:** 5 (0x05) · **Kampffeld:** Szenario 20 · **Gegner:** 4× Waldschrat (ID 7, Stufe 1), davon 2 erst in späteren Runden
- **Beute:** 2× Knüppel (2) · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Wald, Flussau oder Sumpf: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 4 − W4 × 4/5 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-6"></a>
### 6. RFIGHT02

- **Nummer:** 6 (0x06) · **Kampffeld:** Szenario 21 · **Gegner:** 2× Räuber (ID 69, Stufe 8); 2× Räuber (ID 68, Stufe 6), davon 2 erst in späteren Runden; 4× Räuber (ID 67, Stufe 5), davon 2 erst in späteren Runden
- **Beute:** 2× Schwert (1), Kurzbogen (9), 4× Pfeil (10) · **Geld:** 1 D 21 S 73 H
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Wald, Flussau oder Sumpf: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 8 − W8 × 4/5 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-7"></a>
### 7. RFIGHT03

- **Nummer:** 7 (0x07) · **Kampffeld:** Szenario 22 · **Gegner:** 6× Waldlöwe (ID 75, Stufe 1), davon 4 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Steppe: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 6 − W6 × 6/7 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-8"></a>
### 8. RFIGHT11

- **Nummer:** 8 (0x08) · **Kampffeld:** Szenario 23 · **Gegner:** 17× Goblin (ID 3, Stufe 1)
- **Beute:** 5× Säbel (3) · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF11_1–4 aus der Zufallstabelle.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-9"></a>
### 9. FST110

- **Nummer:** 9 (0x09) · **Kampffeld:** Szenario 24 · **Gegner:** 2× Höhlenspinne (ID 39, Stufe 3); 5× Höhlenspinne (ID 38, Stufe 2)
- **Beute:** – · **Geld:** –
- **Im Code:** nur an toten oder unerreichbaren Stellen (praktisch nie)
  - **Reiseereignis** – Weg 110 (Wegpunkt 104 – Wegpunkt 192; Gegend Hiltorp), Wegereignis 110: Höhlenspinnen nach dem Einsturz des Zwergenstollens: nur wenn das Ereignis in der Wegmitte (travel_stage 0) mit Merker 60 läuft. Weg 110 hat aber Merker 50 und wird darum nur bei 1/30 und 29/30 der Strecke aufgerufen (travel_stage 1 bzw. 2); auch die vorausgehende Stollen-Szene (Merker 50 → 60) verlangt travel_stage 0. Im normalen Spiel daher unerreichbar. Code: `Quelle/Overlays/OVL119.CPP:tevent_110`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-10"></a>
### 10. RFIGHT51

- **Nummer:** 10 (0x0a) · **Kampffeld:** Szenario 25 · **Gegner:** 4× Waldschrat (ID 7, Stufe 1), davon 2 erst in späteren Runden
- **Beute:** 2× Knüppel (2) · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF51_1/_2 aus der Zufallstabelle.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-11"></a>
### 11. RFIGHT52

- **Nummer:** 11 (0x0b) · **Kampffeld:** Szenario 43 · **Gegner:** 2× Oger (ID 1, Stufe 1); 1× Ork (ID 27, Stufe 3); 6× Ork (ID 2, Stufe 1)
- **Beute:** 2× Knüppel (2), 3× Säbel (3) · **Geld:** 61 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-12"></a>
### 12. RFIGHT53

- **Nummer:** 12 (0x0c) · **Kampffeld:** Szenario 27 · **Gegner:** 6× Waldlöwe (ID 75, Stufe 1), davon 4 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF53_1/_2.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-13"></a>
### 13. RFIGHT61

- **Nummer:** 13 (0x0d) · **Kampffeld:** Szenario 28 · **Gegner:** 17× Goblin (ID 3, Stufe 1)
- **Beute:** 5× Säbel (3) · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Steppe: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 17 − W17 × 6/7 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-14"></a>
### 14. RFIGHT04

- **Nummer:** 14 (0x0e) · **Kampffeld:** Szenario 29 · **Gegner:** 6× Waldspinne (ID 10, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Wald, Flussau oder Sumpf: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 6 − W6 × 4/5 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-15"></a>
### 15. RFIGHT54

- **Nummer:** 15 (0x0f) · **Kampffeld:** Szenario 30 · **Gegner:** 6× Waldspinne (ID 10, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF54_1/_2.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-16"></a>
### 16. RFIGHT06

- **Nummer:** 16 (0x10) · **Kampffeld:** Szenario 31 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Steppe: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 6 − W6 × 6/7 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-17"></a>
### 17. RFIGHT56

- **Nummer:** 17 (0x11) · **Kampffeld:** Szenario 33 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF56_x.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-18"></a>
### 18. RFIGHT05

- **Nummer:** 18 (0x12) · **Kampffeld:** Szenario 31 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Wald, Flussau oder Sumpf: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 10 − W10 × 4/5 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-19"></a>
### 19. RFIGHT55

- **Nummer:** 19 (0x13) · **Kampffeld:** Szenario 34 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF55_x.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-20"></a>
### 20. RFIGHT07

- **Nummer:** 20 (0x14) · **Kampffeld:** Szenario 36 · **Gegner:** 6× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Steppe: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 6 − W6 × 6/7 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-21"></a>
### 21. RFIGHT57

- **Nummer:** 21 (0x15) · **Kampffeld:** Szenario 35 · **Gegner:** 6× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF57_x.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-22"></a>
### 22. RFIGHT08

- **Nummer:** 22 (0x16) · **Kampffeld:** Szenario 37 · **Gegner:** 3× Säbelzahntiger (ID 5, Stufe 1); 3× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Gebirge oder Bergtal: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 6 − W6 × 5/6 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-23"></a>
### 23. RFIGHT58

- **Nummer:** 23 (0x17) · **Kampffeld:** Szenario 38 · **Gegner:** 3× Säbelzahntiger (ID 5, Stufe 1); 3× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF58_x.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-24"></a>
### 24. RFIGHT59

- **Nummer:** 24 (0x18) · **Kampffeld:** Szenario 50 · **Gegner:** 5× Oger (ID 1, Stufe 1)
- **Beute:** 3× Knüppel (2) · **Geld:** 42 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF59_x.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-25"></a>
### 25. RFIGHT10

- **Nummer:** 25 (0x19) · **Kampffeld:** Szenario 40 · **Gegner:** 2× Oger (ID 1, Stufe 1); 1× Ork (ID 27, Stufe 3); 5× Ork (ID 2, Stufe 1)
- **Beute:** Knüppel (2), 2× Säbel (3) · **Geld:** 1 D 7 S 11 H
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Wald, Flussau oder Sumpf: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 8 − W8 × 4/5 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-26"></a>
### 26. RFIGHT60

- **Nummer:** 26 (0x1a) · **Kampffeld:** Szenario 41 · **Gegner:** 2× Oger (ID 1, Stufe 1); 5× Ork (ID 2, Stufe 1); 1× Ork (ID 27, Stufe 3)
- **Beute:** 2× Knüppel (2), 2× Säbel (3) · **Geld:** 16 S 21 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF60_x.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-27"></a>
### 27. FST008_1

- **Nummer:** 27 (0x1b) · **Kampffeld:** Szenario 7 · **Gegner:** 8× Büttel (ID 104, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Büttel** – Wege: Weg 9 (von Gashok (Ort 3) aus), Weg 137 (von Wegpunkt 38 aus, kurz vor dem Ziel, solange dort noch keine Büttel besiegt wurden), Weg 218 (von Sibra aus), Weg 239 (von Wegpunkt 198 aus): Büttel stellen die Gruppe (im Code guide_offer). Nur nach einem Sieg im Gashoker Kampf CITYLOTH: der Merker steht dann auf 3 und sinkt täglich, ab 1 kommt die Begegnung, höchstens 5-mal im Spiel. Gegnerzahl 4 (AP-Summe der Gruppe unter 25) sonst 8. Antwort 1 umkehren, 2 kämpfen, sonst Festnahme in Gashok. Sieg: Wegereignis dieses Weges aus. Code: `Quelle/Overlays/OVL164.CPP:guide_offer, Wegereignisse in OVL113–OVL124`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-28"></a>
### 28. RFIGHT12

- **Nummer:** 28 (0x1c) · **Kampffeld:** Szenario 42 · **Gegner:** 2× Oger (ID 1, Stufe 1); 1× Ork (ID 27, Stufe 3); 5× Ork (ID 2, Stufe 1)
- **Beute:** Knüppel (2), 2× Säbel (3) · **Geld:** 11 S 31 H
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Steppe: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 8 − W8 × 6/7 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-29"></a>
### 29. RFIGHT62

- **Nummer:** 29 (0x1d) · **Kampffeld:** Szenario 43 · **Gegner:** 2× Oger (ID 1, Stufe 1); 1× Ork (ID 27, Stufe 3); 5× Ork (ID 2, Stufe 1)
- **Beute:** 2× Knüppel (2), 3× Säbel (3) · **Geld:** 61 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-30"></a>
### 30. FST008_2

- **Nummer:** 30 (0x1e) · **Kampffeld:** Szenario 7 · **Gegner:** 8× Büttel (ID 104, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Büttel** – Wege: Weg 9 (von Wegpunkt 39 aus), Weg 138 (von Wegpunkt 122 aus, kurz vor dem Ziel), Weg 218 (von Wegpunkt 155 aus), Weg 239 (von Wegpunkt 183 aus): Büttel stellen die Gruppe (im Code guide_offer). Nur nach einem Sieg im Gashoker Kampf CITYLOTH: der Merker steht dann auf 3 und sinkt täglich, ab 1 kommt die Begegnung, höchstens 5-mal im Spiel. Gegnerzahl 4 (AP-Summe der Gruppe unter 25) sonst 8. Antwort 1 umkehren, 2 kämpfen, sonst Festnahme in Gashok. Sieg: Wegereignis dieses Weges aus. Code: `Quelle/Overlays/OVL164.CPP:guide_offer, Wegereignisse in OVL113–OVL124`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-31"></a>
### 31. FST008_3

- **Nummer:** 31 (0x1f) · **Kampffeld:** Szenario 8 · **Gegner:** 8× Büttel (ID 104, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Büttel** – Wege: Weg 8 (von Gashok (Ort 2) aus), Weg 19 (von Svellmia aus), Weg 23 (von Hilvalla aus), Weg 34 (von Wegpunkt 52 aus – TOT (Wegereignis 0)), Weg 38 (von Reichsend aus), Weg 46 (von Nordhag aus), Weg 54 (von Wegpunkt 68 aus), Weg 59 (von Wegpunkt 72 aus), Weg 61 (von Wegpunkt 74 aus), Weg 88 (von Wegpunkt 91 aus), Weg 134 (von Ort 119 aus, kurz vor dem Ziel, solange dort noch keine Büttel besiegt wurden), Weg 174 (von Wegpunkt 140 aus), Weg 191 (von Wegpunkt 72 aus), Weg 228 (von Sibra aus), Weg 251 (von Wegpunkt 191 aus): Büttel stellen die Gruppe (im Code guide_offer). Nur nach einem Sieg im Gashoker Kampf CITYLOTH: der Merker steht dann auf 3 und sinkt täglich, ab 1 kommt die Begegnung, höchstens 5-mal im Spiel. Gegnerzahl 4 (AP-Summe der Gruppe unter 25) sonst 8. Antwort 1 umkehren, 2 kämpfen, sonst Festnahme in Gashok. Sieg: Wegereignis dieses Weges aus. Code: `Quelle/Overlays/OVL164.CPP:guide_offer, Wegereignisse in OVL113–OVL124`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-32"></a>
### 32. FST037

- **Nummer:** 32 (0x20) · **Kampffeld:** Szenario 14 · **Gegner:** 1× Ritter (ID 102, Stufe 14); 4× Ritter (ID 103, Stufe 12)
- **Beute:** Morgenstern (20), Zweihänder (18), 2× Kriegshammer (101) · **Geld:** 12 D 18 S 32 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 37 (Gashok – Wegpunkt 55; grob zwischen Gashok und Reichsend), Wegereignis 37: Begegnung mit dem Baron von Meresfeld und seinen Reitern: der Merker steht anfangs auf 2, also beim ersten Durchqueren die Begegnung (sonst zählt er 1 → 6 und von vorn, bei 2 die Begegnung). Kampf (Zweikampf eines Kämpfers der Gruppe) nur bei der entsprechenden Antwortfolge; danach Merker 0 (einmalig). Bei halber Strecke. Code: `Quelle/Overlays/OVL115.CPP:tevent_037`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-33"></a>
### 33. RFIGHT14

- **Nummer:** 33 (0x21) · **Kampffeld:** Szenario 44 · **Gegner:** 5× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Gebirge oder Bergtal: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 5 − W5 × 5/6 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-34"></a>
### 34. RFIGHT64

- **Nummer:** 34 (0x22) · **Kampffeld:** Szenario 45 · **Gegner:** 5× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-35"></a>
### 35. RFIGHT15

- **Nummer:** 35 (0x23) · **Kampffeld:** Szenario 46 · **Gegner:** 5× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Gebirge oder Bergtal: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 5 − W5 × 5/6 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-36"></a>
### 36. RFIGHT65

- **Nummer:** 36 (0x24) · **Kampffeld:** Szenario 47 · **Gegner:** 5× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-37"></a>
### 37. RFIGHT13

- **Nummer:** 37 (0x25) · **Kampffeld:** Szenario 48 · **Gegner:** 2× Oger (ID 1, Stufe 1); 1× Ork (ID 27, Stufe 3); 5× Ork (ID 2, Stufe 1)
- **Beute:** Knüppel (2), 3× Säbel (3) · **Geld:** 91 H
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Gebirge oder Bergtal: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 8 − W8 × 5/6 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-38"></a>
### 38. RFIGHT63

- **Nummer:** 38 (0x26) · **Kampffeld:** Szenario 49 · **Gegner:** 2× Oger (ID 1, Stufe 1); 1× Ork (ID 27, Stufe 3); 5× Ork (ID 2, Stufe 1)
- **Beute:** 2× Knüppel (2), 2× Säbel (3) · **Geld:** 1 D 2 S 3 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-39"></a>
### 39. RFIGHT09

- **Nummer:** 39 (0x27) · **Kampffeld:** Szenario 39 · **Gegner:** 5× Oger (ID 1, Stufe 1)
- **Beute:** Dreschflegel (104), 2× Knüppel (2) · **Geld:** 11 S 4 H
- **Im Code:** ausgelöst
  - **Lager** – Wildlager unterwegs, letzter Weg im Gelände Gebirge oder Bergtal: Nächtlicher Überfall (je Rast 25 % ohne bzw. 15 % mit Wachen, davon 70 % Kampf statt Besucher oder Geräusch), dann 1 von 5 Kämpfen dieser Geländezeile (je 20 %). Gegnerzahl 5 − W5 × 5/6 (ganzzahlig; 0 = kein Kampf). Fix 191 (W), Fix 193 (W). Code: `Quelle/Overlays/OVL067.CPP:camp_encounter, Quelle/Overlays/OVL072.CPP:camp_rest`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-40"></a>
### 40. FST089

- **Nummer:** 40 (0x28) · **Kampffeld:** Szenario 51 · **Gegner:** 1× Waldschrat (ID 7, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. Waldschrat – der Code nimmt FST089_2/_3 (Nr. 51/52).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-41"></a>
### 41. FST024

- **Nummer:** 41 (0x29) · **Kampffeld:** Szenario 13 · **Gegner:** 16× Kampfmagier (ID 99, Stufe 14), davon 10 erst in späteren Runden; 4× Streuner (ID 101, Stufe 12)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Ort** – Reisekarte, Ortsereignis Ort 41 und Ort 100 (Schwarzmagier-Szene): Mit dem Salamanderstein (echt oder gefälscht), wenn der Tunnel bekannt und der Stein in Lowangen abgegeben ist und die Szene noch nicht erledigt ist: Schwarzmagier-Szene; geht sie zum Kampf über (Ergebnis > 0), dieser Kampf. Fix 180 (W), Fix 134 (W). Code: `Quelle/Overlays/OVL017.CPP:place_event_041, Quelle/Overlays/OVL017.CPP:place_event_100, Quelle/Overlays/OVL007.C:blackmage_scene`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-42"></a>
### 42. FST097

- **Nummer:** 42 (0x2a) · **Kampffeld:** Szenario 54 · **Gegner:** 5× Aventurier (ID 107, Stufe 3)
- **Beute:** 2× Schwert (1) · **Geld:** 8 S 31 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 97 (Wegpunkt 95 – Wegpunkt 192; Gegend Hiltorp), Wegereignis 97: Bauer mit gebrochenem Rad: bei der zweiten Antwort (Waffen abgelegt) Überfall; einmalig (Merker 0). Bei halber Strecke. Fix 93 (W). Code: `Quelle/Overlays/OVL118.CPP:tevent_097`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-43"></a>
### 43. FST008_4

- **Nummer:** 43 (0x2b) · **Kampffeld:** Szenario 8 · **Gegner:** 8× Büttel (ID 104, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Büttel** – Wege: Weg 8 (von Wegpunkt 38 aus), Weg 19 (von Wegpunkt 46 aus), Weg 23 (von Norhus aus), Weg 34 (von Wegpunkt 53 aus – TOT (Wegereignis 0)), Weg 38 (von Wegpunkt 55 aus), Weg 46 (von Wegpunkt 61 aus), Weg 54 (von Wegpunkt 69 aus), Weg 59 (von Svellmia aus), Weg 61 (von Wegpunkt 73 aus), Weg 88 (von Wegpunkt 88 aus), Weg 135 (von Wegpunkt 121 aus, kurz vor dem Ziel), Weg 174 (von Arsingen aus), Weg 191 (von Wegpunkt 153 aus), Weg 228 (von Wegpunkt 177 aus), Weg 251 (von Neulowangen aus): Büttel stellen die Gruppe (im Code guide_offer). Nur nach einem Sieg im Gashoker Kampf CITYLOTH: der Merker steht dann auf 3 und sinkt täglich, ab 1 kommt die Begegnung, höchstens 5-mal im Spiel. Gegnerzahl 4 (AP-Summe der Gruppe unter 25) sonst 8. Antwort 1 umkehren, 2 kämpfen, sonst Festnahme in Gashok. Sieg: Wegereignis dieses Weges aus. Code: `Quelle/Overlays/OVL164.CPP:guide_offer, Wegereignisse in OVL113–OVL124`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-44"></a>
### 44. FST006_3

- **Nummer:** 44 (0x2c) · **Kampffeld:** Szenario 5 · **Gegner:** 3× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 6 (Wegpunkt 36 – Wegpunkt 37; grob zwischen Hillhaus und Gashok), Wegereignis 6, aus Richtung Wegpunkt 37: Halmar-Antilope: nur wenn die Gruppe das Tier ausweidet (Antwort „Ja“); 2 Löwen (bis 3 Helden) bzw. 3; einmalig (Merker zählt herunter). Bei halber Strecke. Code: `Quelle/Overlays/OVL113.CPP:tevent_006`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-45"></a>
### 45. FST006_4

- **Nummer:** 45 (0x2d) · **Kampffeld:** Szenario 5 · **Gegner:** 3× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 6 (Wegpunkt 36 – Wegpunkt 37; grob zwischen Hillhaus und Gashok), Wegereignis 6, aus Richtung Wegpunkt 36: wie oben, Gegenrichtung. Code: `Quelle/Overlays/OVL113.CPP:tevent_006`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-46"></a>
### 46. FST007_4

- **Nummer:** 46 (0x2e) · **Kampffeld:** Szenario 6 · **Gegner:** 2× Elf (ID 112, Stufe 4)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 7 (Wegpunkt 37 – Wegpunkt 38; grob zwischen Aumond und Gashok), Wegereignis 7, nur aus Richtung Wegpunkt 37: zwei Elfen mit Langbögen: Kampf nur, wenn die Gruppe zu den Waffen greift; einmalig. Bei halber Strecke. Code: `Quelle/Overlays/OVL113.CPP:tevent_007`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-47"></a>
### 47. FST022_3

- **Nummer:** 47 (0x2f) · **Kampffeld:** Szenario 62 · **Gegner:** 6× Goblin (ID 25, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 22 (Tiefhusen – Hilvalla), Wegereignis 22, aus Richtung Tiefhusen (Ort 13): jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL114.CPP:tevent_022`
  - **Reiseereignis** – Weg 72 (Wegpunkt 37 – Wegpunkt 79; grob zwischen Gashok und Aumond), Wegereignis 72, aus Richtung Wegpunkt 79: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL117.CPP:tevent_072`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-48"></a>
### 48. FST022_4

- **Nummer:** 48 (0x30) · **Kampffeld:** Szenario 62 · **Gegner:** 6× Goblin (ID 25, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 22 (Tiefhusen – Hilvalla), Wegereignis 22, aus Richtung Hilvalla: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL114.CPP:tevent_022`
  - **Reiseereignis** – Weg 72 (Wegpunkt 37 – Wegpunkt 79; grob zwischen Gashok und Aumond), Wegereignis 72, aus Richtung Wegpunkt 37: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL117.CPP:tevent_072`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-49"></a>
### 49. FST048_2

- **Nummer:** 49 (0x31) · **Kampffeld:** Szenario 18 · **Gegner:** 2× Orkveteran (ID 120, Stufe 12), davon 1 erst in späteren Runden; 16× Ork (ID 72, Stufe 10), davon 5 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 48 (Wegpunkt 62 – Wegpunkt 63; grob zwischen Yrramis und Arsingen), Wegereignis 48, aus Richtung Wegpunkt 63: Orktrupp (Glockengeklingel): Kampf nur, wenn die Gruppe sich beide Male nicht versteckt; einmalig. Bei halber Strecke. Code: `Quelle/Overlays/OVL115.CPP:tevent_048`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-50"></a>
### 50. FST048_1

- **Nummer:** 50 (0x32) · **Kampffeld:** Szenario 18 · **Gegner:** 2× Orkveteran (ID 120, Stufe 12); 16× Ork (ID 72, Stufe 10), davon 5 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 48 (Wegpunkt 62 – Wegpunkt 63; grob zwischen Yrramis und Arsingen), Wegereignis 48, aus Richtung Wegpunkt 62: Orktrupp (Glockengeklingel): Kampf nur, wenn die Gruppe sich beide Male nicht versteckt; einmalig. Bei halber Strecke. Code: `Quelle/Overlays/OVL115.CPP:tevent_048`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-51"></a>
### 51. FST089_2

- **Nummer:** 51 (0x33) · **Kampffeld:** Szenario 51 · **Gegner:** 1× Waldschrat (ID 7, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 89 (Wegpunkt 88 – Wegpunkt 93; grob zwischen Gashok und Hiltorp), Wegereignis 89: nicht von Wegpunkt 88 aus (Variante 2). Ein Held mit Axt (Waffenart Äxte bzw. Gegenstand 11, 16, 33 oder 258 in der Hand) wird nach vorn getauscht; ohne einen solchen Helden kein Kampf. Nach dem ersten Auftreten folgt der Waldschrat der Gruppe: auf jedem Waldweg bei 1/4 der Strecke erneut, bis er besiegt ist. Code: `Quelle/Overlays/OVL118.CPP:tevent_089, Quelle/Overlays/OVL164.CPP:armed_hero_fight`
  - **Reiseereignis** – Weg 117 (Wegpunkt 110 – Wegpunkt 111; grob zwischen Finsterkoppen und Nordhag), Wegereignis 117: von Wegpunkt 110 aus (Variante 4). Ein Held mit Axt (Waffenart Äxte bzw. Gegenstand 11, 16, 33 oder 258 in der Hand) wird nach vorn getauscht; ohne einen solchen Helden kein Kampf. Nach dem ersten Auftreten folgt der Waldschrat der Gruppe: auf jedem Waldweg bei 1/4 der Strecke erneut, bis er besiegt ist. Code: `Quelle/Overlays/OVL119.CPP:tevent_117`
  - **Reiseereignis** – jeder Waldweg (Gelände 1): nach einem nicht gewonnenen Waldschrat-Kampf, bei 1/4 der Strecke; Begegnungsstufe des Weges 2 oder 4. Code: `Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-52"></a>
### 52. FST089_3

- **Nummer:** 52 (0x34) · **Kampffeld:** Szenario 51 · **Gegner:** 1× Waldschrat (ID 7, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 89 (Wegpunkt 88 – Wegpunkt 93; grob zwischen Gashok und Hiltorp), Wegereignis 89: von Wegpunkt 88 aus (Variante 1). Ein Held mit Axt (Waffenart Äxte bzw. Gegenstand 11, 16, 33 oder 258 in der Hand) wird nach vorn getauscht; ohne einen solchen Helden kein Kampf. Nach dem ersten Auftreten folgt der Waldschrat der Gruppe: auf jedem Waldweg bei 1/4 der Strecke erneut, bis er besiegt ist. Code: `Quelle/Overlays/OVL118.CPP:tevent_089, Quelle/Overlays/OVL164.CPP:armed_hero_fight`
  - **Reiseereignis** – Weg 117 (Wegpunkt 110 – Wegpunkt 111; grob zwischen Finsterkoppen und Nordhag), Wegereignis 117: nicht von Wegpunkt 110 aus (Variante 3). Ein Held mit Axt (Waffenart Äxte bzw. Gegenstand 11, 16, 33 oder 258 in der Hand) wird nach vorn getauscht; ohne einen solchen Helden kein Kampf. Nach dem ersten Auftreten folgt der Waldschrat der Gruppe: auf jedem Waldweg bei 1/4 der Strecke erneut, bis er besiegt ist. Code: `Quelle/Overlays/OVL119.CPP:tevent_117`
  - **Reiseereignis** – jeder Waldweg (Gelände 1): nach einem nicht gewonnenen Waldschrat-Kampf, bei 1/4 der Strecke; Begegnungsstufe des Weges 1 oder 3. Code: `Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-53"></a>
### 53. FST099_3

- **Nummer:** 53 (0x35) · **Kampffeld:** Szenario 64 · **Gegner:** 3× Räuber (ID 67, Stufe 5); 1× Räuber (ID 69, Stufe 8); 1× Räuber (ID 68, Stufe 6)
- **Beute:** 2× Säbel (3) · **Geld:** 3 D 45 S 24 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 99 (Wegpunkt 98 – Wegpunkt 193; grob zwischen Lowangen und Hiltorp), Wegereignis 99, aus Richtung Wegpunkt 98: Steinschlag/Hinterhalt: Antwort 1 (kämpfen; auch bei Abbruch) → Kampf, Antwort 2 → umkehren. Danach liegt der Steinschlag im Weg (nächstes Mal freigraben), der Kampf kommt also einmal. Bei halber Strecke. Fix 222 (A). Code: `Quelle/Overlays/OVL118.CPP:tevent_099`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-54"></a>
### 54. FST099_4

- **Nummer:** 54 (0x36) · **Kampffeld:** Szenario 63 · **Gegner:** 4× Räuber (ID 67, Stufe 5); 1× Räuber (ID 69, Stufe 8)
- **Beute:** 2× Säbel (3) · **Geld:** 1 D 23 S 51 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 99 (Wegpunkt 98 – Wegpunkt 193; grob zwischen Lowangen und Hiltorp), Wegereignis 99, aus Richtung Wegpunkt 193: Steinschlag/Hinterhalt: Antwort 1 (kämpfen; auch bei Abbruch) → Kampf, Antwort 2 → umkehren. Danach liegt der Steinschlag im Weg (nächstes Mal freigraben), der Kampf kommt also einmal. Bei halber Strecke. Fix 222 (A). Code: `Quelle/Overlays/OVL118.CPP:tevent_099`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-55"></a>
### 55. FST100_1

- **Nummer:** 55 (0x37) · **Kampffeld:** Szenario 67 · **Gegner:** 2× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 100 (Wegpunkt 98 – Wegpunkt 99; grob zwischen Lowangen und Yrramis), Wegereignis 100, aus Richtung Wegpunkt 98: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL119.CPP:tevent_100`
  - **Reiseereignis** – Weg 168 (Wegpunkt 139 – Wegpunkt 141; Gegend Arsingen), Wegereignis 168, aus Richtung Wegpunkt 139: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht); bei halber Strecke. Code: `Quelle/Overlays/OVL122.CPP:tevent_168`
  - **Reiseereignis** – Weg 202 (Wegpunkt 158 – Wegpunkt 162; Gegend Arsingen), Wegereignis 202, aus Richtung Wegpunkt 158: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), nur 1 Gegner. Code: `Quelle/Overlays/OVL123.CPP:tevent_202`
  - **Reiseereignis** – Weg 213 (Wegpunkt 161 – Wegpunkt 169; Gegend Arsingen), Wegereignis 213, aus Richtung Wegpunkt 169: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), nur 1 Gegner. Code: `Quelle/Overlays/OVL123.CPP:tevent_213`
  - **Reiseereignis** – Weg 221 (Wegpunkt 163 – Wegpunkt 173; Gegend Sibra), Wegereignis 221: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL123.CPP:tevent_221`
  - **Reiseereignis** – Weg 244 (Wegpunkt 184 – Wegpunkt 186; grob zwischen Tiefhusen und Hilvalla), Wegereignis 244: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_244`
  - **Reiseereignis** – Weg 254 (Wegpunkt 76 – Wegpunkt 195; grob zwischen Hillhaus und Kvirasim), Wegereignis 254: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_254`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-56"></a>
### 56. FST100_2

- **Nummer:** 56 (0x38) · **Kampffeld:** Szenario 67 · **Gegner:** 2× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 100 (Wegpunkt 98 – Wegpunkt 99; grob zwischen Lowangen und Yrramis), Wegereignis 100, aus Richtung Wegpunkt 99: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL119.CPP:tevent_100`
  - **Reiseereignis** – Weg 168 (Wegpunkt 139 – Wegpunkt 141; Gegend Arsingen), Wegereignis 168, aus Richtung Wegpunkt 141: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht). Code: `Quelle/Overlays/OVL122.CPP:tevent_168`
  - **Reiseereignis** – Weg 202 (Wegpunkt 158 – Wegpunkt 162; Gegend Arsingen), Wegereignis 202, aus Richtung Wegpunkt 162: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), nur 1 Gegner. Code: `Quelle/Overlays/OVL123.CPP:tevent_202`
  - **Reiseereignis** – Weg 213 (Wegpunkt 161 – Wegpunkt 169; Gegend Arsingen), Wegereignis 213, aus Richtung Wegpunkt 161: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), nur 1 Gegner. Code: `Quelle/Overlays/OVL123.CPP:tevent_213`
  - **Reiseereignis** – Weg 221 (Wegpunkt 163 – Wegpunkt 173; Gegend Sibra), Wegereignis 221: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL123.CPP:tevent_221`
  - **Reiseereignis** – Weg 244 (Wegpunkt 184 – Wegpunkt 186; grob zwischen Tiefhusen und Hilvalla), Wegereignis 244: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_244`
  - **Reiseereignis** – Weg 254 (Wegpunkt 76 – Wegpunkt 195; grob zwischen Hillhaus und Kvirasim), Wegereignis 254: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_254`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-57"></a>
### 57. FST100_3

- **Nummer:** 57 (0x39) · **Kampffeld:** Szenario 66 · **Gegner:** 2× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 230 (Wegpunkt 178 – Wegpunkt 179; grob zwischen Sibra und Tiefhusen), Wegereignis 230, aus Richtung Wegpunkt 178: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 2 Gegner; bei halber Strecke. Code: `Quelle/Overlays/OVL124.CPP:tevent_230`
  - **Reiseereignis** – Weg 247 (Wegpunkt 186 – Wegpunkt 188; grob zwischen Tiefhusen und Hilvalla), Wegereignis 247: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_247`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-58"></a>
### 58. FST100_4

- **Nummer:** 58 (0x3a) · **Kampffeld:** Szenario 66 · **Gegner:** 2× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 230 (Wegpunkt 178 – Wegpunkt 179; grob zwischen Sibra und Tiefhusen), Wegereignis 230, aus Richtung Wegpunkt 179: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 2 Gegner. Code: `Quelle/Overlays/OVL124.CPP:tevent_230`
  - **Reiseereignis** – Weg 247 (Wegpunkt 186 – Wegpunkt 188; grob zwischen Tiefhusen und Hilvalla), Wegereignis 247: TOT: das Wegereignis dieses Weges steht in SECTION.DAT auf 0 und wird nirgends gesetzt – kommt im Spiel nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_247`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-59"></a>
### 59. FST119_1

- **Nummer:** 59 (0x3b) · **Kampffeld:** Szenario 53 · **Gegner:** 1× Aventurier (ID 107, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 119 (Wegpunkt 58 – Wegpunkt 112; Gegend Nordhag), Wegereignis 119, aus Richtung Wegpunkt 58: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL119.CPP:tevent_119`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-60"></a>
### 60. FST119_2

- **Nummer:** 60 (0x3c) · **Kampffeld:** Szenario 53 · **Gegner:** 1× Aventurier (ID 107, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 119 (Wegpunkt 58 – Wegpunkt 112; Gegend Nordhag), Wegereignis 119, aus Richtung Wegpunkt 112: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL119.CPP:tevent_119`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-61"></a>
### 61. FST126_1

- **Nummer:** 61 (0x3d) · **Kampffeld:** Szenario 55 · **Gegner:** 1× Berglöwe (ID 105, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 126 (Wegpunkt 90 – Wegpunkt 115; Gegend Reichsend), Wegereignis 126, aus Richtung Wegpunkt 90: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht); bei halber Strecke. Code: `Quelle/Overlays/OVL120.CPP:tevent_126`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-62"></a>
### 62. FST126_2

- **Nummer:** 62 (0x3e) · **Kampffeld:** Szenario 55 · **Gegner:** 1× Berglöwe (ID 105, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 126 (Wegpunkt 90 – Wegpunkt 115; Gegend Reichsend), Wegereignis 126, aus Richtung Wegpunkt 115: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht). Code: `Quelle/Overlays/OVL120.CPP:tevent_126`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-63"></a>
### 63. FST128_1

- **Nummer:** 63 (0x3f) · **Kampffeld:** Szenario 68 · **Gegner:** 3× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 129 (Wegpunkt 110 – Wegpunkt 117; grob zwischen Finsterkoppen und Reichsend), Wegereignis 129, aus Richtung Wegpunkt 117: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 3 Gegner; bei halber Strecke. Code: `Quelle/Overlays/OVL120.CPP:tevent_129`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-64"></a>
### 64. FST128_2

- **Nummer:** 64 (0x40) · **Kampffeld:** Szenario 68 · **Gegner:** 3× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 129 (Wegpunkt 110 – Wegpunkt 117; grob zwischen Finsterkoppen und Reichsend), Wegereignis 129, aus Richtung Wegpunkt 110: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 3 Gegner. Code: `Quelle/Overlays/OVL120.CPP:tevent_129`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-65"></a>
### 65. FST128_3

- **Nummer:** 65 (0x41) · **Kampffeld:** Szenario 69 · **Gegner:** 3× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 128 (Wegpunkt 116 – Wegpunkt 117; grob zwischen Reichsend und Finsterkoppen), Wegereignis 128, aus Richtung Wegpunkt 117: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 3 Gegner; bei halber Strecke. Code: `Quelle/Overlays/OVL120.CPP:tevent_128`
  - **Reiseereignis** – Weg 133 (Wegpunkt 117 – Wegpunkt 118; grob zwischen Finsterkoppen und Reichsend), Wegereignis 133, aus Richtung Wegpunkt 118: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 3 Gegner. Code: `Quelle/Overlays/OVL120.CPP:tevent_133`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-66"></a>
### 66. FST128_4

- **Nummer:** 66 (0x42) · **Kampffeld:** Szenario 69 · **Gegner:** 3× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 128 (Wegpunkt 116 – Wegpunkt 117; grob zwischen Reichsend und Finsterkoppen), Wegereignis 128, aus Richtung Wegpunkt 116: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 3 Gegner. Code: `Quelle/Overlays/OVL120.CPP:tevent_128`
  - **Reiseereignis** – Weg 133 (Wegpunkt 117 – Wegpunkt 118; grob zwischen Finsterkoppen und Reichsend), Wegereignis 133, aus Richtung Wegpunkt 117: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht), höchstens 3 Gegner. Code: `Quelle/Overlays/OVL120.CPP:tevent_133`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-67"></a>
### 67. FST144_3

- **Nummer:** 67 (0x43) · **Kampffeld:** Szenario 70 · **Gegner:** 3× Aventurier (ID 107, Stufe 3)
- **Beute:** – · **Geld:** 10 D 10 S 10 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 144 (Wegpunkt 123 – Wegpunkt 125; Gegend Rorkvell), Wegereignis 144, aus Richtung Wegpunkt 123: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL121.CPP:tevent_144`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-68"></a>
### 68. FST144_4

- **Nummer:** 68 (0x44) · **Kampffeld:** Szenario 70 · **Gegner:** 3× Aventurier (ID 107, Stufe 3)
- **Beute:** – · **Geld:** 10 D 4 S 51 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 144 (Wegpunkt 123 – Wegpunkt 125; Gegend Rorkvell), Wegereignis 144, aus Richtung Wegpunkt 125: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL121.CPP:tevent_144`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-69"></a>
### 69. FST152_3

- **Nummer:** 69 (0x45) · **Kampffeld:** Szenario 57 · **Gegner:** 4× Ork (ID 121, Stufe 5); 1× Orkveteran (ID 91, Stufe 11), davon 1 erst in späteren Runden; 1× Kampfhund (ID 108, Stufe 3), davon 1 erst in späteren Runden
- **Beute:** 4× Orkbogen (317) · **Geld:** 41 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 152 (Wegpunkt 126 – Wegpunkt 128; grob zwischen Rorkvell und Hilvalla), Wegereignis 152, aus Richtung Wegpunkt 126: Hängebrücke unter Beschuss: Antwort 2 (hinüberrennen) → Kampf, sonst umkehren; der Merker wird nie gelöscht, das Ereignis kommt bei jedem Durchqueren. Bei halber Strecke. Code: `Quelle/Overlays/OVL121.CPP:tevent_152`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-70"></a>
### 70. FST152_4

- **Nummer:** 70 (0x46) · **Kampffeld:** Szenario 57 · **Gegner:** 4× Ork (ID 121, Stufe 5); 1× Orkveteran (ID 91, Stufe 11), davon 1 erst in späteren Runden; 1× Kampfhund (ID 108, Stufe 3), davon 1 erst in späteren Runden
- **Beute:** 4× Orkbogen (317) · **Geld:** 2 S 5 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 152 (Wegpunkt 126 – Wegpunkt 128; grob zwischen Rorkvell und Hilvalla), Wegereignis 152, aus Richtung Wegpunkt 128: Hängebrücke unter Beschuss: Antwort 2 (hinüberrennen) → Kampf, sonst umkehren; der Merker wird nie gelöscht, das Ereignis kommt bei jedem Durchqueren. Bei halber Strecke. Code: `Quelle/Overlays/OVL121.CPP:tevent_152`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-71"></a>
### 71. FST166_3

- **Nummer:** 71 (0x47) · **Kampffeld:** Szenario 73 · **Gegner:** 1× Ork (ID 72, Stufe 10); 2× Ork (ID 2, Stufe 1)
- **Beute:** Säbel (3) · **Geld:** 1 D 12 S 3 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 166 (Wegpunkt 138 – Wegpunkt 139; grob zwischen Yrramis und Arsingen), Wegereignis 166, aus Richtung Wegpunkt 138: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL122.CPP:tevent_166`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-72"></a>
### 72. FST166_4

- **Nummer:** 72 (0x48) · **Kampffeld:** Szenario 73 · **Gegner:** 1× Ork (ID 72, Stufe 10); 2× Ork (ID 2, Stufe 1)
- **Beute:** Säbel (3) · **Geld:** 1 D 2 S 56 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 166 (Wegpunkt 138 – Wegpunkt 139; grob zwischen Yrramis und Arsingen), Wegereignis 166, aus Richtung Wegpunkt 139: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL122.CPP:tevent_166`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-73"></a>
### 73. FST186_3

- **Nummer:** 73 (0x49) · **Kampffeld:** Szenario 58 · **Gegner:** 6× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 186 (Wegpunkt 141 – Wegpunkt 144; Gegend Arsingen), Wegereignis 186, aus Richtung Wegpunkt 141: nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke. Code: `Quelle/Overlays/OVL122.CPP:tevent_186`
  - **Reiseereignis** – Weg 187 (Wegpunkt 63 – Wegpunkt 151; grob zwischen Yrramis und Arsingen), Wegereignis 187: wie Weg 186, aber dieser Zweig fragt Wegpunkt 141 ab, der an Weg 187 nicht liegt – kommt nie. Code: `Quelle/Overlays/OVL122.CPP:tevent_187`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-74"></a>
### 74. FST186_4

- **Nummer:** 74 (0x4a) · **Kampffeld:** Szenario 58 · **Gegner:** 6× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 186 (Wegpunkt 141 – Wegpunkt 144; Gegend Arsingen), Wegereignis 186, aus Richtung Wegpunkt 144: nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke. Code: `Quelle/Overlays/OVL122.CPP:tevent_186`
  - **Reiseereignis** – Weg 187 (Wegpunkt 63 – Wegpunkt 151; grob zwischen Yrramis und Arsingen), Wegereignis 187, beide Richtungen: nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke Weg 187 nimmt wegen des falschen Ortsvergleichs immer diesen Kampf (vermutlich gedacht: FST187_3/_4). Code: `Quelle/Overlays/OVL122.CPP:tevent_187`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-75"></a>
### 75. FST187_3

- **Nummer:** 75 (0x4b) · **Kampffeld:** Szenario 74 · **Gegner:** 6× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. vermutlich für Weg 187 gedacht; Weg 187 nimmt wegen eines Abschreibfehlers FST186_4.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-76"></a>
### 76. FST187_4

- **Nummer:** 76 (0x4c) · **Kampffeld:** Szenario 74 · **Gegner:** 6× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. vermutlich für Weg 187 gedacht (siehe Nr. 75).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-77"></a>
### 77. FST193

- **Nummer:** 77 (0x4d) · **Kampffeld:** Szenario 59 · **Gegner:** 8× Krieger (ID 109, Stufe 5)
- **Beute:** 8× Kettenhemd (80), 8× Schwert (1) · **Geld:** 35 S
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 193 (Sibra – Wegpunkt 154; Gegend Sibra), Wegereignis 193: Gelächter rauher Kehlen (Bewaffnete im Auftrag Sudran Alatzers): anschleichen (Schleichen-Probe +5 + 2 × RS-Bonus) und angreifen, oder entdeckt bzw. offen hinmarschiert → Kampf; weitergehen → kein Kampf. einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht). Bei halber Strecke. Code: `Quelle/Overlays/OVL123.CPP:tevent_193`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-78"></a>
### 78. FST163_2

- **Nummer:** 78 (0x4e) · **Kampffeld:** Szenario 72 · **Gegner:** 3× Kampfhund (ID 108, Stufe 3); 3× Ork (ID 27, Stufe 3)
- **Beute:** Peitsche (71) · **Geld:** 1 D 2 S 12 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 163 (Wegpunkt 135 – Wegpunkt 136; Gegend Yrramis), Wegereignis 163, aus Richtung Wegpunkt 135: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus); bei halber Strecke. Code: `Quelle/Overlays/OVL122.CPP:tevent_163`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-79"></a>
### 79. FST163_1

- **Nummer:** 79 (0x4f) · **Kampffeld:** Szenario 72 · **Gegner:** 3× Ork (ID 27, Stufe 3); 3× Kampfhund (ID 108, Stufe 3)
- **Beute:** 2× Peitsche (71) · **Geld:** 2 D 1 S 4 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 163 (Wegpunkt 135 – Wegpunkt 136; Gegend Yrramis), Wegereignis 163, aus Richtung Wegpunkt 136: jedes Mal, bis die Gruppe gewinnt (dann ist das Wegereignis aus). Code: `Quelle/Overlays/OVL122.CPP:tevent_163`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-80"></a>
### 80. FST020_1

- **Nummer:** 80 (0x50) · **Kampffeld:** Szenario 77 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** 2× Säbel (3) · **Geld:** 1 D 34 S 87 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Wege: Weg 35 von Wegpunkt 53; Weg 42 von Wegpunkt 58; Weg 170 von Yrramis; Weg 177 von Wegpunkt 145; Weg 190 von Wegpunkt 152; Weg 253 von Wegpunkt 194: Zufallsbegegnung am Weg (im Code random_encounter): beim ersten Mal W6+4 Gegner, danach bei jedem Durchqueren zu 50 % (W10 ≤ 5) W6+2 Gegner; die Gegnerzahl begrenzt die Aufstellung (erste Plätze). Bei halber Strecke. Code: `Quelle/Overlays/OVL164.CPP:random_encounter, Wegereignisse in OVL114–OVL124`
  - **Reiseereignis** – Weg 138 (Wegpunkt 120 – Wegpunkt 122; grob zwischen Altsvellt-Sumpf und Tiefhusen), Wegereignis 138: gleiche Zufallsbegegnung, aber nur in der Wegmitte (travel_stage 0); Weg 138 hat Merker 50 und wird nur bei 1/30 und 29/30 aufgerufen – dieser Zweig ist unerreichbar. Code: `Quelle/Overlays/OVL120.CPP:tevent_138`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-81"></a>
### 81. FST020_2

- **Nummer:** 81 (0x51) · **Kampffeld:** Szenario 77 · **Gegner:** 9× Ork (ID 27, Stufe 3); 1× Ork (ID 2, Stufe 1)
- **Beute:** 2× Säbel (3) · **Geld:** 23 S 128 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Wege: Weg 35 von Wegpunkt 54; Weg 42 von Nordhag; Weg 170 von Wegpunkt 136; Weg 177 von Wegpunkt 146; Weg 190 von Wegpunkt 153; Weg 195 beide Richtungen (Ortsvergleich mit Ort 46, der nicht an Weg 195 liegt); Weg 253 von Hilvalla: Zufallsbegegnung am Weg (im Code random_encounter): beim ersten Mal W6+4 Gegner, danach bei jedem Durchqueren zu 50 % (W10 ≤ 5) W6+2 Gegner; die Gegnerzahl begrenzt die Aufstellung (erste Plätze). Bei halber Strecke. Code: `Quelle/Overlays/OVL164.CPP:random_encounter, Wegereignisse in OVL114–OVL124`
  - **Reiseereignis** – Weg 138 (Wegpunkt 120 – Wegpunkt 122; grob zwischen Altsvellt-Sumpf und Tiefhusen), Wegereignis 138: gleiche Zufallsbegegnung, aber nur in der Wegmitte (travel_stage 0); Weg 138 hat Merker 50 und wird nur bei 1/30 und 29/30 aufgerufen – dieser Zweig ist unerreichbar. Code: `Quelle/Overlays/OVL120.CPP:tevent_138`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-82"></a>
### 82. FST020_3

- **Nummer:** 82 (0x52) · **Kampffeld:** Szenario 78 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** 3× Säbel (3) · **Geld:** 34 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Wege: Weg 20 von Wegpunkt 46; Weg 53 von Wegpunkt 67, nur beim ersten Mal; Weg 103 von Wegpunkt 101; Weg 105 von Wegpunkt 102; Weg 154 von Wegpunkt 129, nur beim ersten Mal; Weg 205 von Wegpunkt 164; Weg 211 von Wegpunkt 169; Weg 229 von Wegpunkt 177: Zufallsbegegnung am Weg (im Code random_encounter): beim ersten Mal W6+4 Gegner, danach bei jedem Durchqueren zu 50 % (W10 ≤ 5) W6+2 Gegner; die Gegnerzahl begrenzt die Aufstellung (erste Plätze). Bei halber Strecke. Code: `Quelle/Overlays/OVL164.CPP:random_encounter, Wegereignisse in OVL114–OVL124`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-83"></a>
### 83. FST020_4

- **Nummer:** 83 (0x53) · **Kampffeld:** Szenario 78 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** 3× Säbel (3) · **Geld:** 1 D 23 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Wege: Weg 20 von Wegpunkt 47; Weg 53 von Wegpunkt 68; ab dem zweiten Mal aus beiden Richtungen; Weg 103 von Wegpunkt 100; Weg 105 von Wegpunkt 99; Weg 154 von Wegpunkt 54; ab dem zweiten Mal aus beiden Richtungen; Weg 205 von Wegpunkt 165; Weg 211 von Wegpunkt 164; Weg 229 von Wegpunkt 178: Zufallsbegegnung am Weg (im Code random_encounter): beim ersten Mal W6+4 Gegner, danach bei jedem Durchqueren zu 50 % (W10 ≤ 5) W6+2 Gegner; die Gegnerzahl begrenzt die Aufstellung (erste Plätze). Bei halber Strecke. Code: `Quelle/Overlays/OVL164.CPP:random_encounter, Wegereignisse in OVL114–OVL124`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-84"></a>
### 84. FST200_4

- **Nummer:** 84 (0x54) · **Kampffeld:** Szenario 79 · **Gegner:** 10× Wolf (ID 111, Stufe 4)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 200 (Wegpunkt 159 – Wegpunkt 160; grob zwischen Arsingen und Sibra), Wegereignis 200, aus Richtung Wegpunkt 160: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht); bei halber Strecke. Code: `Quelle/Overlays/OVL123.CPP:tevent_200`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-85"></a>
### 85. FST200_3

- **Nummer:** 85 (0x55) · **Kampffeld:** Szenario 79 · **Gegner:** 10× Wolf (ID 111, Stufe 4)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 200 (Wegpunkt 159 – Wegpunkt 160; grob zwischen Arsingen und Sibra), Wegereignis 200, aus Richtung Wegpunkt 159: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht). Code: `Quelle/Overlays/OVL123.CPP:tevent_200`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-86"></a>
### 86. FST217_3

- **Nummer:** 86 (0x56) · **Kampffeld:** Szenario 60 · **Gegner:** 5× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 217 (Wegpunkt 162 – Wegpunkt 166; Gegend Arsingen), Wegereignis 217, aus Richtung Wegpunkt 162: höchstens 5 Gegner; nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke. Code: `Quelle/Overlays/OVL123.CPP:tevent_217`
  - **Reiseereignis** – Weg 245 (Wegpunkt 182 – Wegpunkt 186; Gegend Tiefhusen), Wegereignis 245, aus Richtung Wegpunkt 186: höchstens 8 Gegner; nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke. Code: `Quelle/Overlays/OVL124.CPP:tevent_245`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-87"></a>
### 87. FST217_4

- **Nummer:** 87 (0x57) · **Kampffeld:** Szenario 60 · **Gegner:** 5× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 217 (Wegpunkt 162 – Wegpunkt 166; Gegend Arsingen), Wegereignis 217, aus Richtung Wegpunkt 166: höchstens 5 Gegner; nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke. Code: `Quelle/Overlays/OVL123.CPP:tevent_217`
  - **Reiseereignis** – Weg 245 (Wegpunkt 182 – Wegpunkt 186; Gegend Tiefhusen), Wegereignis 245, aus Richtung Wegpunkt 182: höchstens 8 Gegner; nur im Winter (Firun, Tsa, Phex): der Merker zählt bei jedem Durchqueren im Winter 1 → 4 und von vorn; bei Stand 2 Kampf – danach bleibt der Merker auf 2, also kommt der Kampf bei jedem weiteren Durchqueren im Winter. Bei halber Strecke. Code: `Quelle/Overlays/OVL124.CPP:tevent_245`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-88"></a>
### 88. FST250_4

- **Nummer:** 88 (0x58) · **Kampffeld:** Szenario 80 · **Gegner:** 2× Ork (ID 27, Stufe 3); 2× Ork (ID 121, Stufe 5); 4× Kampfhund (ID 108, Stufe 3)
- **Beute:** 2× Säbel (3), Peitsche (71), 2× Orkbogen (317) · **Geld:** 1 D 1 S 1 H
- **Im Code:** nur an toten oder unerreichbaren Stellen (praktisch nie)
  - **Reiseereignis** – Weg 250 (Wegpunkt 59 – Wegpunkt 190; grob zwischen Nordhag und Yrramis), Wegereignis 250: dieser Zweig verlangt die Herkunft Wegpunkt 159, der an Weg 250 nicht liegt (Abschreibfehler aus Weg 200) – kommt nie. Code: `Quelle/Overlays/OVL124.CPP:tevent_250`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-89"></a>
### 89. FST250_3

- **Nummer:** 89 (0x59) · **Kampffeld:** Szenario 80 · **Gegner:** 2× Ork (ID 121, Stufe 5); 2× Ork (ID 27, Stufe 3); 4× Kampfhund (ID 108, Stufe 3)
- **Beute:** 3× Säbel (3), 2× Peitsche (71), 2× Orkbogen (317) · **Geld:** 4 S 31 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 250 (Wegpunkt 59 – Wegpunkt 190; grob zwischen Nordhag und Yrramis), Wegereignis 250, beide Richtungen: Ork-Hinterhalt: ohne „nach vorne sichern“ beschießen Orks erst die Gruppe (W6+4 − RS-Bonus LE für bis zu vier Helden), dann Kampf; mit Sichern gleich Kampf. Ereignis aus nach einem Sieg. Bei halber Strecke Wegen des falschen Ortsvergleichs immer diese Variante. Code: `Quelle/Overlays/OVL124.CPP:tevent_250`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-90"></a>
### 90. FST225_3

- **Nummer:** 90 (0x5a) · **Kampffeld:** Szenario 82 · **Gegner:** 1× Druide (ID 19, Stufe 3); 1× Thorwaler (ID 23, Stufe 6); 2× Magier (ID 47, Stufe 6); 1× Zwerg (ID 50, Stufe 4); 2× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 4): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
  - **Reiseereignis** – Weg 225 (Wegpunkt 174 – Wegpunkt 175; grob zwischen Sibra und Tiefhusen), Wegereignis 225, aus Richtung Wegpunkt 174: die Verfolger lauern hinter der nächsten Biegung: mit „nach vorne sichern“ ausweichen (umkehren) oder kämpfen, sonst sofort Kampf. Der Merker wird nie gelöscht – bei jedem Durchqueren. Bei halber Strecke. Code: `Quelle/Overlays/OVL124.CPP:tevent_225`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-91"></a>
### 91. FST225_6

- **Nummer:** 91 (0x5b) · **Kampffeld:** Szenario 85 · **Gegner:** 2× Zwerg (ID 50, Stufe 4); 2× Druide (ID 19, Stufe 3); 1× Magier (ID 47, Stufe 6); 1× Thorwaler (ID 23, Stufe 6); 1× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 1, zu 40 % um 4 erhöht): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-92"></a>
### 92. FST225_4

- **Nummer:** 92 (0x5c) · **Kampffeld:** Szenario 82 · **Gegner:** 1× Magier (ID 47, Stufe 6); 1× Thorwaler (ID 23, Stufe 6); 2× Druide (ID 19, Stufe 3); 1× Krieger (ID 44, Stufe 10); 2× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 3): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
  - **Reiseereignis** – Weg 225 (Wegpunkt 174 – Wegpunkt 175; grob zwischen Sibra und Tiefhusen), Wegereignis 225, aus Richtung Wegpunkt 175: wie oben, Gegenrichtung. Code: `Quelle/Overlays/OVL124.CPP:tevent_225`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-93"></a>
### 93. FST225_8

- **Nummer:** 93 (0x5d) · **Kampffeld:** Szenario 82 · **Gegner:** 2× Thorwaler (ID 23, Stufe 6); 1× Druide (ID 19, Stufe 3); 2× Zwerg (ID 50, Stufe 4); 1× Magier (ID 47, Stufe 6); 1× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 3, zu 40 % um 4 erhöht): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-94"></a>
### 94. FRP197_1

- **Nummer:** 94 (0x5e) · **Kampffeld:** Szenario 84 · **Gegner:** 1× Räuberhauptmann (ID 87, Stufe 8); 3× Räuber (ID 68, Stufe 6); 1× Räuber (ID 69, Stufe 8)
- **Beute:** 2× Schwert (1) · **Geld:** 4 D 12 S 40 H
- **Im Code:** ausgelöst
  - **Ort** – Bootsfahrt auf dem Svellt (Svellmia → Tiefhusen/Hilvalla/Norhus), Kartenort 197: Räuberbande am zweiten Halt der Bootsfahrt; einmalig (danach erledigt). Code: `Quelle/Overlays/OVL125.CPP:place_event_197`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-95"></a>
### 95. FST225_7

- **Nummer:** 95 (0x5f) · **Kampffeld:** Szenario 82 · **Gegner:** 1× Magier (ID 47, Stufe 6); 1× Thorwaler (ID 23, Stufe 6); 2× Druide (ID 19, Stufe 3); 1× Zwerg (ID 50, Stufe 4); 1× Krieger (ID 44, Stufe 10); 1× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 4, zu 40 % um 4 erhöht): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-96"></a>
### 96. FST225_1

- **Nummer:** 96 (0x60) · **Kampffeld:** Szenario 85 · **Gegner:** 1× Druide (ID 19, Stufe 3); 1× Zwerg (ID 50, Stufe 4); 1× Krieger (ID 44, Stufe 10); 2× Magier (ID 47, Stufe 6); 2× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 2): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-97"></a>
### 97. FST225_2

- **Nummer:** 97 (0x61) · **Kampffeld:** Szenario 85 · **Gegner:** 2× Druide (ID 19, Stufe 3); 1× Magier (ID 47, Stufe 6); 1× Zwerg (ID 50, Stufe 4); 1× Thorwaler (ID 23, Stufe 6); 2× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 1): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-98"></a>
### 98. FST225_5

- **Nummer:** 98 (0x62) · **Kampffeld:** Szenario 85 · **Gegner:** 2× Magier (ID 47, Stufe 6); 1× Zwerg (ID 50, Stufe 4); 1× Druide (ID 19, Stufe 3); 2× Thorwaler (ID 23, Stufe 6); 1× Jäger (ID 119, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Verfolger** – jeder Landweg (Begegnungsstufe 2, zu 40 % um 4 erhöht): Verfolger-Überfall: Nur mit dem Salamanderstein im Gepäck und nachdem die einmalige Szene gezeigt wurde (kommt mit dem Stein auf Weg 13, 52, 96, 134 oder 161; im Code show_once_anim), wächst je Weg ein Gefahrenwert (Wegtabelle, 0–9 je Weg). Ab 20 bei 1/3 der Strecke Überfall (höchstens 5-mal im Spiel), danach (Wert − 18) / 2. Variante = Begegnungsstufe des Weges (1–4 nach Richtung) bzw. zu 40 % Stufe + 4. Code: `Quelle/Overlays/OVL212.CPP:ambush_fight, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-99"></a>
### 99. RF09_1

- **Nummer:** 99 (0x63) · **Kampffeld:** Szenario 39 · **Gegner:** 5× Oger (ID 1, Stufe 1)
- **Beute:** Dreschflegel (104), 2× Knüppel (2) · **Geld:** 11 S 4 H
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. gleiche Gegner wie RF59_x und RFIGHT09.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-100"></a>
### 100. RF59_2

- **Nummer:** 100 (0x64) · **Kampffeld:** Szenario 50 · **Gegner:** 5× Oger (ID 1, Stufe 1)
- **Beute:** 3× Knüppel (2) · **Geld:** 42 H
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Flussau: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 7–10 (6,7 %), Gegnerzahl W4; Flussau, Begegnungsstufe 4: W60 7–10 (6,7 %), Gegnerzahl W4; Bergtal, Begegnungsstufe 2: W60 21–25 (8,3 %), Gegnerzahl W3+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-101"></a>
### 101. RF59_1

- **Nummer:** 101 (0x65) · **Kampffeld:** Szenario 50 · **Gegner:** 5× Oger (ID 1, Stufe 1)
- **Beute:** 3× Knüppel (2) · **Geld:** 42 H
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Flussau: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 7–10 (6,7 %), Gegnerzahl W4; Flussau, Begegnungsstufe 2: W60 7–10 (6,7 %), Gegnerzahl W4; Bergtal, Begegnungsstufe 1: W60 21–25 (8,3 %), Gegnerzahl W3+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-102"></a>
### 102. RF11_1

- **Nummer:** 102 (0x66) · **Kampffeld:** Szenario 23 · **Gegner:** 17× Goblin (ID 3, Stufe 1)
- **Beute:** 5× Säbel (3) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 16–20 (8,3 %), Gegnerzahl Betrag(W8 − W7)+4; Wald, Begegnungsstufe 1: W60 21–25 (8,3 %), Gegnerzahl Betrag(W8 − W7)+3; Steppe, Begegnungsstufe 1: W60 16–20 (8,3 %), Gegnerzahl Betrag(W10 − W9)+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-103"></a>
### 103. RF11_2

- **Nummer:** 103 (0x67) · **Kampffeld:** Szenario 23 · **Gegner:** 17× Goblin (ID 3, Stufe 1)
- **Beute:** 5× Säbel (3) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 2: W60 16–20 (8,3 %), Gegnerzahl Betrag(W8 − W7)+4; Wald, Begegnungsstufe 2: W60 21–25 (8,3 %), Gegnerzahl Betrag(W8 − W7)+3; Steppe, Begegnungsstufe 2: W60 16–20 (8,3 %), Gegnerzahl Betrag(W10 − W9)+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-104"></a>
### 104. RF11_3

- **Nummer:** 104 (0x68) · **Kampffeld:** Szenario 23 · **Gegner:** 17× Goblin (ID 3, Stufe 1)
- **Beute:** 5× Säbel (3) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 16–20 (8,3 %), Gegnerzahl Betrag(W8 − W7)+4; Wald, Begegnungsstufe 3: W60 21–25 (8,3 %), Gegnerzahl Betrag(W8 − W7)+3; Steppe, Begegnungsstufe 3: W60 16–20 (8,3 %), Gegnerzahl Betrag(W10 − W9)+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-105"></a>
### 105. RF11_4

- **Nummer:** 105 (0x69) · **Kampffeld:** Szenario 23 · **Gegner:** 17× Goblin (ID 3, Stufe 1)
- **Beute:** 5× Säbel (3) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 4: W60 16–20 (8,3 %), Gegnerzahl Betrag(W8 − W7)+4; Wald, Begegnungsstufe 4: W60 21–25 (8,3 %), Gegnerzahl Betrag(W8 − W7)+3; Steppe, Begegnungsstufe 4: W60 16–20 (8,3 %), Gegnerzahl Betrag(W10 − W9)+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-106"></a>
### 106. RF51_2

- **Nummer:** 106 (0x6a) · **Kampffeld:** Szenario 25 · **Gegner:** 4× Waldschrat (ID 7, Stufe 1), davon 2 erst in späteren Runden
- **Beute:** 2× Knüppel (2) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 3: W60 31–35 (8,3 %), Gegnerzahl W3+1; Wald, Begegnungsstufe 4: W60 31–35 (8,3 %), Gegnerzahl W3+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-107"></a>
### 107. RF51_1

- **Nummer:** 107 (0x6b) · **Kampffeld:** Szenario 25 · **Gegner:** 4× Waldschrat (ID 7, Stufe 1), davon 2 erst in späteren Runden
- **Beute:** 2× Knüppel (2) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 1: W60 31–35 (8,3 %), Gegnerzahl W3+1; Wald, Begegnungsstufe 2: W60 31–35 (8,3 %), Gegnerzahl W3+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-108"></a>
### 108. RF53_1

- **Nummer:** 108 (0x6c) · **Kampffeld:** Szenario 27 · **Gegner:** 6× Waldlöwe (ID 75, Stufe 1), davon 4 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 36–50 (25,0 %), Gegnerzahl W5+2; Wald, Begegnungsstufe 1: W60 51–60 (16,7 %), Gegnerzahl Betrag(W7 − W6). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-109"></a>
### 109. RF53_2

- **Nummer:** 109 (0x6d) · **Kampffeld:** Szenario 27 · **Gegner:** 6× Waldlöwe (ID 75, Stufe 1), davon 4 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 2: W60 36–50 (25,0 %), Gegnerzahl W5+2; Wald, Begegnungsstufe 2: W60 51–60 (16,7 %), Gegnerzahl Betrag(W7 − W6). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-110"></a>
### 110. RF53_3

- **Nummer:** 110 (0x6e) · **Kampffeld:** Szenario 86 · **Gegner:** 6× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 36–50 (25,0 %), Gegnerzahl W5+2; Wald, Begegnungsstufe 3: W60 51–60 (16,7 %), Gegnerzahl Betrag(W7 − W6). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-111"></a>
### 111. RF53_4

- **Nummer:** 111 (0x6f) · **Kampffeld:** Szenario 86 · **Gegner:** 6× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 4: W60 36–50 (25,0 %), Gegnerzahl W5+2; Wald, Begegnungsstufe 4: W60 51–60 (16,7 %), Gegnerzahl Betrag(W7 − W6). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-112"></a>
### 112. RF54_2

- **Nummer:** 112 (0x70) · **Kampffeld:** Szenario 30 · **Gegner:** 6× Waldspinne (ID 10, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 3: W60 36–45 (16,7 %), Gegnerzahl W3+2; Wald, Begegnungsstufe 4: W60 36–45 (16,7 %), Gegnerzahl W3+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-113"></a>
### 113. RF54_1

- **Nummer:** 113 (0x71) · **Kampffeld:** Szenario 30 · **Gegner:** 6× Waldspinne (ID 10, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 1: W60 36–45 (16,7 %), Gegnerzahl W3+2; Wald, Begegnungsstufe 2: W60 36–45 (16,7 %), Gegnerzahl W3+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-114"></a>
### 114. RF56_1

- **Nummer:** 114 (0x72) · **Kampffeld:** Szenario 33 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Steppe, Begegnungsstufe 1: W60 36–40 (8,3 %), Gegnerzahl Betrag(W5 − W4); Steppe, Begegnungsstufe 2: W60 36–40 (8,3 %), Gegnerzahl Betrag(W5 − W4); Bergtal, Begegnungsstufe 1: W60 26–30 (8,3 %), Gegnerzahl W4. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-115"></a>
### 115. RF56_2

- **Nummer:** 115 (0x73) · **Kampffeld:** Szenario 33 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Steppe, Begegnungsstufe 3: W60 36–40 (8,3 %), Gegnerzahl Betrag(W5 − W4); Steppe, Begegnungsstufe 4: W60 36–40 (8,3 %), Gegnerzahl Betrag(W5 − W4); Bergtal, Begegnungsstufe 2: W60 26–30 (8,3 %), Gegnerzahl W4. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-116"></a>
### 116. RF56_3

- **Nummer:** 116 (0x74) · **Kampffeld:** Szenario 33 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Bergtal, Begegnungsstufe 3: W60 26–30 (8,3 %), Gegnerzahl W4. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-117"></a>
### 117. RF56_4

- **Nummer:** 117 (0x75) · **Kampffeld:** Szenario 33 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Bergtal, Begegnungsstufe 4: W60 26–30 (8,3 %), Gegnerzahl W4. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-118"></a>
### 118. RF55_2

- **Nummer:** 118 (0x76) · **Kampffeld:** Szenario 34 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 3: W60 46–50 (8,3 %), Gegnerzahl W6; Wald, Begegnungsstufe 4: W60 46–50 (8,3 %), Gegnerzahl W6. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-119"></a>
### 119. RF55_1

- **Nummer:** 119 (0x77) · **Kampffeld:** Szenario 34 · **Gegner:** 10× Schröter (groß) (ID 11, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 1: W60 46–50 (8,3 %), Gegnerzahl W6; Wald, Begegnungsstufe 2: W60 46–50 (8,3 %), Gegnerzahl W6. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-120"></a>
### 120. RF57_2

- **Nummer:** 120 (0x78) · **Kampffeld:** Szenario 35 · **Gegner:** 6× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Flussau, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 2: W60 26–35 (16,7 %), Gegnerzahl W4+1; Steppe, Begegnungsstufe 3: W60 31–35 (8,3 %), Gegnerzahl W3+1; Steppe, Begegnungsstufe 4: W60 31–35 (8,3 %), Gegnerzahl W3+1; Bergtal, Begegnungsstufe 3: W60 31–35 (8,3 %), Gegnerzahl W4; Bergtal, Begegnungsstufe 4: W60 31–35 (8,3 %), Gegnerzahl W4. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-121"></a>
### 121. RF57_1

- **Nummer:** 121 (0x79) · **Kampffeld:** Szenario 35 · **Gegner:** 6× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Flussau, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 26–35 (16,7 %), Gegnerzahl W4+1; Steppe, Begegnungsstufe 1: W60 31–35 (8,3 %), Gegnerzahl W3+1; Steppe, Begegnungsstufe 2: W60 31–35 (8,3 %), Gegnerzahl W3+1; Bergtal, Begegnungsstufe 1: W60 31–35 (8,3 %), Gegnerzahl W4; Bergtal, Begegnungsstufe 2: W60 31–35 (8,3 %), Gegnerzahl W4. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-122"></a>
### 122. RF57_4

- **Nummer:** 122 (0x7a) · **Kampffeld:** Szenario 35 · **Gegner:** 6× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 4: W60 26–35 (16,7 %), Gegnerzahl W4+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-123"></a>
### 123. RF57_3

- **Nummer:** 123 (0x7b) · **Kampffeld:** Szenario 35 · **Gegner:** 6× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 26–35 (16,7 %), Gegnerzahl W4+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-124"></a>
### 124. RF58_1

- **Nummer:** 124 (0x7c) · **Kampffeld:** Szenario 38 · **Gegner:** 3× Säbelzahntiger (ID 5, Stufe 1); 3× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Bergtal, Begegnungsstufe 1: W60 36–40 (8,3 %), Gegnerzahl W2+2; Bergtal, Begegnungsstufe 2: W60 36–40 (8,3 %), Gegnerzahl W2+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-125"></a>
### 125. RF58_2

- **Nummer:** 125 (0x7d) · **Kampffeld:** Szenario 38 · **Gegner:** 3× Säbelzahntiger (ID 5, Stufe 1); 3× Waldlöwe (ID 75, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Bergtal, Begegnungsstufe 3: W60 36–40 (8,3 %), Gegnerzahl W2+2; Bergtal, Begegnungsstufe 4: W60 36–40 (8,3 %), Gegnerzahl W2+2. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-126"></a>
### 126. RF60_1

- **Nummer:** 126 (0x7e) · **Kampffeld:** Szenario 41 · **Gegner:** 2× Oger (ID 1, Stufe 1); 5× Ork (ID 2, Stufe 1); 1× Ork (ID 27, Stufe 3)
- **Beute:** 2× Knüppel (2), 2× Säbel (3) · **Geld:** 16 S 21 H
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 4–6 (5,0 %), Gegnerzahl W3+3; Flussau, Begegnungsstufe 2: W60 4–6 (5,0 %), Gegnerzahl W3+3. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-127"></a>
### 127. RF60_2

- **Nummer:** 127 (0x7f) · **Kampffeld:** Szenario 41 · **Gegner:** 2× Oger (ID 1, Stufe 1); 5× Ork (ID 2, Stufe 1); 1× Ork (ID 27, Stufe 3)
- **Beute:** 2× Knüppel (2), 2× Säbel (3) · **Geld:** 16 S 21 H
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 4–6 (5,0 %), Gegnerzahl W3+3; Flussau, Begegnungsstufe 4: W60 4–6 (5,0 %), Gegnerzahl W3+3. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-128"></a>
### 128. FRP83_2A

- **Nummer:** 128 (0x80) · **Kampffeld:** Szenario 87 · **Gegner:** 20× Elfenveteran (ID 113, Stufe 10), davon 15 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Ort** – Reisekarte, Ortsereignis Ort 83 (Bogenschützen im Blätterdach): ab der 3. Stufe des Beschusses „angreifen“ wählen (Bild-hoch-Taste bzw. rechte Maustaste); AP je Held ≤ 600. Code: `Quelle/Overlays/OVL017.CPP:place_event_083`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-129"></a>
### 129. FRP83_2B

- **Nummer:** 129 (0x81) · **Kampffeld:** Szenario 87 · **Gegner:** 20× Elfenveteran (ID 113, Stufe 10), davon 14 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Ort** – Reisekarte, Ortsereignis Ort 83: wie oben, AP je Held über 600. Code: `Quelle/Overlays/OVL017.CPP:place_event_083`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-130"></a>
### 130. FST004_1

- **Nummer:** 130 (0x82) · **Kampffeld:** Szenario 61 · **Gegner:** 8× Ork (ID 2, Stufe 1); 4× Ork (ID 27, Stufe 3)
- **Beute:** 2× Säbel (3) · **Geld:** 17 S 12 H
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 30 (Wegpunkt 35 – Wegpunkt 49; grob zwischen Hillhaus und Altsvellt-Sumpf), Wegereignis 30, aus Richtung Wegpunkt 49: jedes Mal kurz vor dem Ziel (29/30), wenn die Gruppe von Wegpunkt 49 kommt. Gegnerzahl aus einem gemeinsamen Zähler der Wege 4, 5 und 30: beim ersten Mal 2, jedes weitere Mal (auf einem der drei Wege) 2 mehr, höchstens 12 (es zählen die ersten Plätze der Aufstellung). Code: `Quelle/Overlays/OVL114.CPP:tevent_030`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-131"></a>
### 131. FST000

- **Nummer:** 131 (0x83) · **Kampffeld:** Szenario 88 · **Gegner:** 1× Ork (ID 26, Stufe 2); 2× Orkveteran (ID 91, Stufe 11); 2× Ork (ID 27, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 0 (Kvirasim – Wegpunkt 92; grob zwischen Kvirasim und Hillhaus), Wegereignis 0, von Kvirasim aus: Rondra-Geweihte gegen Orks: einmalig, kurz nach dem Aufbruch (1/30, travel_stage 1), nur wenn die Helden im Schnitt höchstens 100 AP haben; Kampf nur, wenn die Gruppe hilft. Code: `Quelle/Overlays/OVL113.CPP:tevent_000`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-132"></a>
### 132. FST179_1

- **Nummer:** 132 (0x84) · **Kampffeld:** Szenario 89 · **Gegner:** 5× Wolf (ID 111, Stufe 4)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 179 (Wegpunkt 147 – Wegpunkt 148; grob zwischen Arsingen und Yrramis), Wegereignis 179, aus Richtung Wegpunkt 147: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht); bei halber Strecke. Code: `Quelle/Overlays/OVL122.CPP:tevent_179`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-133"></a>
### 133. FST179_2

- **Nummer:** 133 (0x85) · **Kampffeld:** Szenario 89 · **Gegner:** 5× Wolf (ID 111, Stufe 4)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 179 (Wegpunkt 147 – Wegpunkt 148; grob zwischen Arsingen und Yrramis), Wegereignis 179, aus Richtung Wegpunkt 148: einmalig (danach ist das Wegereignis aus, egal wie der Kampf ausgeht). Code: `Quelle/Overlays/OVL122.CPP:tevent_179`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-134"></a>
### 134. RF61_1

- **Nummer:** 134 (0x86) · **Kampffeld:** Szenario 47 · **Gegner:** 3× Kriegsoger (ID 92, Stufe 13), davon 1 erst in späteren Runden; 2× Ork (ID 2, Stufe 1), davon 2 erst in späteren Runden
- **Beute:** 2× Kettenhemd (80), 2× Kriegshammer (101) · **Geld:** 1 H
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Steppe, Begegnungsstufe 1: W60 26–30 (8,3 %), Gegnerzahl W3; Steppe, Begegnungsstufe 2: W60 26–30 (8,3 %), Gegnerzahl W3; Bergtal, Begegnungsstufe 1: W60 56–60 (8,3 %), Gegnerzahl W4+1; Bergtal, Begegnungsstufe 2: W60 56–60 (8,3 %), Gegnerzahl W4+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-135"></a>
### 135. RF61_2

- **Nummer:** 135 (0x87) · **Kampffeld:** Szenario 47 · **Gegner:** 2× Ork (ID 2, Stufe 1), davon 2 erst in späteren Runden; 3× Kriegsoger (ID 92, Stufe 13), davon 1 erst in späteren Runden
- **Beute:** 2× Kettenhemd (80) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Steppe, Begegnungsstufe 3: W60 26–30 (8,3 %), Gegnerzahl W3; Steppe, Begegnungsstufe 4: W60 26–30 (8,3 %), Gegnerzahl W3; Bergtal, Begegnungsstufe 3: W60 56–60 (8,3 %), Gegnerzahl W4+1; Bergtal, Begegnungsstufe 4: W60 56–60 (8,3 %), Gegnerzahl W4+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-136"></a>
### 136. RF62_1

- **Nummer:** 136 (0x88) · **Kampffeld:** Szenario 34 · **Gegner:** 7× Kriegsoger (ID 92, Stufe 13), davon 4 erst in späteren Runden
- **Beute:** 2× Schuppenpanzer (54), 3× Kriegshammer (101) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 1–3 (5,0 %), Gegnerzahl W3+2; Flussau, Begegnungsstufe 2: W60 1–3 (5,0 %), Gegnerzahl W3+2; Wald, Begegnungsstufe 1: W60 11–15 (8,3 %), Gegnerzahl W4+1; Wald, Begegnungsstufe 2: W60 11–15 (8,3 %), Gegnerzahl W4+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-137"></a>
### 137. RF62_2

- **Nummer:** 137 (0x89) · **Kampffeld:** Szenario 34 · **Gegner:** 7× Kriegsoger (ID 92, Stufe 13), davon 4 erst in späteren Runden
- **Beute:** 2× Kettenhemd (80), 3× Kriegshammer (101) · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 1–3 (5,0 %), Gegnerzahl W3+2; Flussau, Begegnungsstufe 4: W60 1–3 (5,0 %), Gegnerzahl W3+2; Wald, Begegnungsstufe 3: W60 11–15 (8,3 %), Gegnerzahl W4+1; Wald, Begegnungsstufe 4: W60 11–15 (8,3 %), Gegnerzahl W4+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-138"></a>
### 138. RF67

- **Nummer:** 138 (0x8a) · **Kampffeld:** Szenario 45 · **Gegner:** 5× Harpyie (ID 9, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Steppe, Begegnungsstufe 1: W60 41–45 (8,3 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Steppe, Begegnungsstufe 2: W60 41–45 (8,3 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Steppe, Begegnungsstufe 3: W60 41–45 (8,3 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Steppe, Begegnungsstufe 4: W60 41–45 (8,3 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Bergtal, Begegnungsstufe 1: W60 41–55 (25,0 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Bergtal, Begegnungsstufe 2: W60 41–55 (25,0 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Bergtal, Begegnungsstufe 3: W60 41–55 (25,0 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1; Bergtal, Begegnungsstufe 4: W60 41–55 (25,0 %), Gegnerzahl W(Gruppengröße − 1), mindestens 1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-139"></a>
### 139. RF63_1

- **Nummer:** 139 (0x8b) · **Kampffeld:** Szenario 90 · **Gegner:** 20× Steppenhund (ID 71, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 51–60 (16,7 %), Gegnerzahl W6+3; Flussau, Begegnungsstufe 2: W60 51–60 (16,7 %), Gegnerzahl W6+3; Steppe, Begegnungsstufe 1: W60 46–60 (25,0 %), Gegnerzahl W9+1; Steppe, Begegnungsstufe 2: W60 46–60 (25,0 %), Gegnerzahl W9+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-140"></a>
### 140. RF63_2

- **Nummer:** 140 (0x8c) · **Kampffeld:** Szenario 90 · **Gegner:** 20× Steppenhund (ID 71, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 51–60 (16,7 %), Gegnerzahl W6+3; Flussau, Begegnungsstufe 4: W60 51–60 (16,7 %), Gegnerzahl W6+3; Steppe, Begegnungsstufe 3: W60 46–60 (25,0 %), Gegnerzahl W9+1; Steppe, Begegnungsstufe 4: W60 46–60 (25,0 %), Gegnerzahl W9+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-141"></a>
### 141. RF65_1

- **Nummer:** 141 (0x8d) · **Kampffeld:** Szenario 30 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 1: W60 16–20 (8,3 %), Gegnerzahl W7+1; Wald, Begegnungsstufe 2: W60 16–20 (8,3 %), Gegnerzahl W7+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-142"></a>
### 142. RF65_2

- **Nummer:** 142 (0x8e) · **Kampffeld:** Szenario 30 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 3: W60 16–20 (8,3 %), Gegnerzahl W7+1; Wald, Begegnungsstufe 4: W60 16–20 (8,3 %), Gegnerzahl W7+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-143"></a>
### 143. RF64_1

- **Nummer:** 143 (0x8f) · **Kampffeld:** Szenario 35 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 11–15 (8,3 %), Gegnerzahl W6+2; Flussau, Begegnungsstufe 2: W60 11–15 (8,3 %), Gegnerzahl W6+2; Steppe, Begegnungsstufe 1: W60 6–15 (16,7 %), Gegnerzahl W4+2; Steppe, Begegnungsstufe 2: W60 6–15 (16,7 %), Gegnerzahl W4+2. Fix 8 (W). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-144"></a>
### 144. RF64_2

- **Nummer:** 144 (0x90) · **Kampffeld:** Szenario 35 · **Gegner:** 10× Ork (ID 27, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Flussau, Steppe: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 11–15 (8,3 %), Gegnerzahl W6+2; Flussau, Begegnungsstufe 4: W60 11–15 (8,3 %), Gegnerzahl W6+2; Steppe, Begegnungsstufe 3: W60 6–15 (16,7 %), Gegnerzahl W4+2; Steppe, Begegnungsstufe 4: W60 6–15 (16,7 %), Gegnerzahl W4+2. Fix 8 (W). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-145"></a>
### 145. RF66_1

- **Nummer:** 145 (0x91) · **Kampffeld:** Szenario 50 · **Gegner:** 1× Räuberhauptmann (ID 87, Stufe 8); 9× Räuber (ID 69, Stufe 8)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 1: W60 1–10 (16,7 %), Gegnerzahl W5+2; Wald, Begegnungsstufe 2: W60 1–10 (16,7 %), Gegnerzahl W5+2; Steppe, Begegnungsstufe 1: W60 1–5 (8,3 %), Gegnerzahl W4+1; Steppe, Begegnungsstufe 2: W60 1–5 (8,3 %), Gegnerzahl W4+1; Bergtal, Begegnungsstufe 1: W60 1–15 (25,0 %), Gegnerzahl W4+2; Bergtal, Begegnungsstufe 2: W60 1–15 (25,0 %), Gegnerzahl W4+2. Fix 8 (W). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-146"></a>
### 146. RF66_2

- **Nummer:** 146 (0x92) · **Kampffeld:** Szenario 50 · **Gegner:** 9× Räuber (ID 69, Stufe 8); 1× Räuberhauptmann (ID 87, Stufe 8)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Wald, Begegnungsstufe 3: W60 1–10 (16,7 %), Gegnerzahl W5+2; Wald, Begegnungsstufe 4: W60 1–10 (16,7 %), Gegnerzahl W5+2; Steppe, Begegnungsstufe 3: W60 1–5 (8,3 %), Gegnerzahl W4+1; Steppe, Begegnungsstufe 4: W60 1–5 (8,3 %), Gegnerzahl W4+1; Bergtal, Begegnungsstufe 3: W60 1–15 (25,0 %), Gegnerzahl W4+2; Bergtal, Begegnungsstufe 4: W60 1–15 (25,0 %), Gegnerzahl W4+2. Fix 8 (W). Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-147"></a>
### 147. RF52_1

- **Nummer:** 147 (0x93) · **Kampffeld:** Szenario 26 · **Gegner:** 10× Goblin (ID 25, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Flussau, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 1: W60 21–25 (8,3 %), Gegnerzahl W6+2; Flussau, Begegnungsstufe 2: W60 21–25 (8,3 %), Gegnerzahl W6+2; Wald, Begegnungsstufe 1: W60 26–30 (8,3 %), Gegnerzahl W4+2; Wald, Begegnungsstufe 2: W60 26–30 (8,3 %), Gegnerzahl W4+2; Steppe, Begegnungsstufe 1: W60 21–25 (8,3 %), Gegnerzahl W4+3; Steppe, Begegnungsstufe 2: W60 21–25 (8,3 %), Gegnerzahl W4+3; Bergtal, Begegnungsstufe 1: W60 16–20 (8,3 %), Gegnerzahl W6+1; Bergtal, Begegnungsstufe 2: W60 16–20 (8,3 %), Gegnerzahl W6+1; Bergtal, Begegnungsstufe 3: W60 21–25 (8,3 %), Gegnerzahl W3+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-148"></a>
### 148. RF52_2

- **Nummer:** 148 (0x94) · **Kampffeld:** Szenario 26 · **Gegner:** 10× Goblin (ID 25, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Zufallsbegegnung** – Landwege ohne Wegereignis im Gelände Bergtal, Flussau, Steppe, Wald: je Kartenschritt 1/200, dann W60 nach Gelände und Begegnungsstufe: Flussau, Begegnungsstufe 3: W60 21–25 (8,3 %), Gegnerzahl W6+2; Flussau, Begegnungsstufe 4: W60 21–25 (8,3 %), Gegnerzahl W6+2; Wald, Begegnungsstufe 3: W60 26–30 (8,3 %), Gegnerzahl W4+2; Wald, Begegnungsstufe 4: W60 26–30 (8,3 %), Gegnerzahl W4+2; Steppe, Begegnungsstufe 3: W60 21–25 (8,3 %), Gegnerzahl W4+3; Steppe, Begegnungsstufe 4: W60 21–25 (8,3 %), Gegnerzahl W4+3; Bergtal, Begegnungsstufe 3: W60 16–20 (8,3 %), Gegnerzahl W6+1; Bergtal, Begegnungsstufe 4: W60 16–20 (8,3 %), Gegnerzahl W6+1; Bergtal, Begegnungsstufe 4: W60 21–25 (8,3 %), Gegnerzahl W3+1. Code: `Quelle/Overlays/OVL212.CPP:travel_encounter, Quelle/Overlays/OVL215.CPP:travel_route`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-149"></a>
### 149. NORDTOR

- **Nummer:** 149 (0x95) · **Kampffeld:** Szenario 91 · **Gegner:** 20× Ork (ID 72, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Stadttor 1 (Ereignisort 13), Gespräch LOW54 mit der Torwache: Gruppe besteht auf dem Öffnen des Tores (Gesprächszustand 6): Kampf gegen den Belagerungsposten der Orks vor dem Tor. Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x2b6), Quelle/Overlays/OVL013.CPP:talk_fight_95`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-150"></a>
### 150. SUEDTOR

- **Nummer:** 150 (0x96) · **Kampffeld:** Szenario 92 · **Gegner:** 20× Ork (ID 72, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Stadttor 2 (Ereignisort 14), Gespräch LOW54: wie Stadttor 1. Code: `Quelle/Overlays/OVL013.CPP:talk_fight_95`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-151"></a>
### 151. GEB60_V

- **Nummer:** 151 (0x97) · **Kampffeld:** Szenario 93 · **Gegner:** 1× Elfenveteran (ID 113, Stufe 10); 2× Elf (ID 112, Stufe 4); 1× Krieger (ID 109, Stufe 5); 3× Streuner (ID 101, Stufe 12)
- **Beute:** 2× Messer (4), 2× Säbel (3), Schwert (1), Tuzakmesser (114), 2× Goldschmuck (74), 3× Rapier (117) · **Geld:** 50 D
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Haus LOW60 (Ereignisort 19, Vindaria): Gesprächszustände 5 oder 6. Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x2bc), Quelle/Overlays/OVL013.CPP:talk_fight_97`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-152"></a>
### 152. GEB60_U

- **Nummer:** 152 (0x98) · **Kampffeld:** Szenario 93 · **Gegner:** 3× Elf (ID 112, Stufe 4); 1× Krieger (ID 40, Stufe 1); 3× Streuner (ID 15, Stufe 1)
- **Beute:** Tuzakmesser (114), 3× Rapier (117), Schwert (1), 2× Säbel (3), 2× Messer (4), 2× Goldschmuck (74) · **Geld:** 50 D
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Haus LOW60 (Ereignisort 19, Vindaria): Gesprächszustand 4 (gewaltsam eindringen). Code: `Quelle/Overlays/OVL013.CPP:talk_fight_97`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-153"></a>
### 153. FST149

- **Nummer:** 153 (0x99) · **Kampffeld:** Szenario 94 · **Gegner:** 2× Säbelzahntiger (ID 5, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Gebirgswege 147, 148, 149, 151 (Gegend Rorkvell): Erstes dieser Ereignisse: Lawine (nur Schaden, wenn jemand einen von acht besonderen Gegenständen trägt) und danach Steinschlag zum Freigraben; beim nächsten dieser Ereignisse auf einem anderen der vier Wege dieser Kampf; nicht, solange Weg 145 noch sein eigenes Ereignis hat. Bei halber Strecke. Fix 222 (A). Code: `Quelle/Overlays/OVL165.CPP:avalanche, Quelle/Overlays/OVL121.CPP:tevent_147/148/149/151`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-154"></a>
### 154. GEB56

- **Nummer:** 154 (0x9a) · **Kampffeld:** Szenario 95 · **Gegner:** 1× Gardehauptmann (ID 88, Stufe 9); 11× Gardist (ID 74, Stufe 2), davon 6 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Torhaus der Feste (Ereignisort 15): Antwort 1 (hinein): Kampf; verloren → Kerker. Code: `Quelle/Overlays/OVL031.CPP:Ev::fortress_gate`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-155"></a>
### 155. SUMPF12

- **Nummer:** 155 (0x9b) · **Kampffeld:** Szenario 97 · **Gegner:** 1× Sumpfrantze (ID 81, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Dungeon** – Altsvellt-Sumpf (Dungeon 4), Feld (30,8) oder (29,8): nur bei Eolan-Zustand 2; bis zum Sieg bei jedem Betreten. Code: `Quelle/Overlays/OVL195.CPP:dng04_handler`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-156"></a>
### 156. SUMPF10

- **Nummer:** 156 (0x9c) · **Kampffeld:** Szenario 98 · **Gegner:** 20× Sumpfrantze (ID 81, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. 20 Sumpfrantzen; die Sumpfrantzen-Kämpfe im Altsvellt-Sumpf werden ohne FIGHT.LST zusammengestellt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-157"></a>
### 157. HOLDUP

- **Nummer:** 157 (0x9d) · **Kampffeld:** Szenario 99 · **Gegner:** 1× Bettler (ID 90, Stufe 6); 7× Bettler (ID 89, Stufe 2); 8× Aventurier (ID 107, Stufe 3); 4× Aventurier (ID 106, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Straße (Gespräch L_STREET): Verfolger auf der Straße: zur Rede stellen bzw. umringt (Zustand 3); Gegnerzahl = Bandengröße g_street_thugs. Fix 184 (A). Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x2e4)`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-158"></a>
### 158. PATROL

- **Nummer:** 158 (0x9e) · **Kampffeld:** Szenario 99 · **Gegner:** 1× Gardehauptmann (ID 88, Stufe 9); 6× Gardist (ID 43, Stufe 5)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Straße (Gespräch L_STREET, Stadtwache): Zustand 8 (Wache widersetzen); Gegnerzahl = g_street_guards. Fix 184 (A). Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x2e4)`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-159"></a>
### 159. FST048_B

- **Nummer:** 159 (0x9f) · **Kampffeld:** Szenario 18 · **Gegner:** 4× Orkveteran (ID 120, Stufe 12); 15× Ork (ID 121, Stufe 5)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Reiseereignis** – Weg 48 (Wegpunkt 62 – Wegpunkt 63; grob zwischen Yrramis und Arsingen), Wegereignis 48: direkt nach einem gewonnenen ersten Orkkampf (FST048_1/_2) stürmen die nächsten Orks heran. Code: `Quelle/Overlays/OVL115.CPP:tevent_048`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-160"></a>
### 160. MARKTHALLE

- **Nummer:** 160 (0xa0) · **Kampffeld:** Szenario 100 · **Gegner:** 20× Bettler (ID 90, Stufe 6)
- **Beute:** 5× Messer (4), Dolch (14) · **Geld:** 1 H
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Markthalle (Ereignisort 5): Bettler fordern Proviant: Antwort 2 (nichts geben) → Kampf; danach sind die Bettler verscheucht. Fix 374 (W). Code: `Quelle/Overlays/OVL184.CPP:Ev::tribute`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-161"></a>
### 161. GEB52UNV

- **Nummer:** 161 (0xa1) · **Kampffeld:** Szenario 101 · **Gegner:** 1× Gardehauptmann (ID 88, Stufe 9); 5× Gardist (ID 41, Stufe 3)
- **Beute:** 4× Schwert (1), 2× Eisenhelm (43), 2× Lederzeug (84), 2× Topfhelm (77) · **Geld:** 1 D 44 S 12 H
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Einbruch ins Schauhaus (Ereignisort 11): tagsüber (7–19 Uhr) ertappt; danach Antwort 3 (wehren) → Kampf. Code: `Quelle/Overlays/OVL184.CPP:Ev::choice_49, Quelle/Overlays/OVL031.CPP:Ev::showhouse`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-162"></a>
### 162. GEB52VER

- **Nummer:** 162 (0xa2) · **Kampffeld:** Szenario 101 · **Gegner:** 1× Gardehauptmann (ID 88, Stufe 9); 5× Gardist (ID 43, Stufe 5); 10× Gardist (ID 74, Stufe 2)
- **Beute:** 6× Schwert (1), 4× Essgeschirr (88), Kettenhemd (80), 2× Lederharnisch (53) · **Geld:** 3 D 55 S 144 H
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Einbruch ins Schauhaus (Ereignisort 11): nachts mit 5 oder mehr Fehlpunkten (Schleichen) ertappt; Antwort 2 (wehren) → Kampf. Code: `Quelle/Overlays/OVL184.CPP:Ev::choice_56`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-163"></a>
### 163. GEB59UNV

- **Nummer:** 163 (0xa3) · **Kampffeld:** Szenario 102 · **Gegner:** 2× Elf (ID 112, Stufe 4); 1× Streuner (ID 101, Stufe 12); 1× Edelmann (ID 85, Stufe 8); 1× Kaufmann (ID 84, Stufe 7)
- **Beute:** 2× Schwert (1), 2× Langbogen (19) · **Geld:** 20 D 15 S 18 H
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Haus LOW59 (Ereignisort 18, Ailian): Gespräch Partner 1, Zustand 7. Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x2bb)`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-164"></a>
### 164. GEB59VOR

- **Nummer:** 164 (0xa4) · **Kampffeld:** Szenario 102 · **Gegner:** 2× Elf (ID 112, Stufe 4); 1× Elfenveteran (ID 113, Stufe 10); 3× Aventurier (ID 107, Stufe 3); 3× Streuner (ID 101, Stufe 12); 1× Kampfmagier (ID 99, Stufe 14); 1× Kaufmann (ID 84, Stufe 7); 1× Edelmann (ID 85, Stufe 8); 1× Räuberhauptmann (ID 87, Stufe 8); 1× Thorwaler (ID 23, Stufe 6); 1× Magier (ID 47, Stufe 6); 1× Zwergenveteran (ID 64, Stufe 10)
- **Beute:** 5× Schwert (1), 2× Kettenhemd (80), 2× Essgeschirr (88), 2× Messer (4), Kristallkugel (70), Edelsteine (250), 2× Langbogen (19), 2× Kukrisdolch (193), Skraja (134) · **Geld:** 14 D 158 S 1 H
- **Im Code:** ausgelöst
  - **Stadt** – Lowangen, Haus LOW59 (Ereignisort 18, Ailian): Gespräch Partner 2, Zustand 4; außerdem Ailian-Zustand 5 mit „Ja“. Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x2bb), Quelle/Overlays/OVL031.CPP:Ev::ailian`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-165"></a>
### 165. ALTAR

- **Nummer:** 165 (0xa5) · **Kampffeld:** Szenario 103 · **Gegner:** 1× Streuner (ID 101, Stufe 12); 1× Priester (ID 86, Stufe 9); 1× Priester (ID 57, Stufe 2)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Dungeon** – Phex-Tempel (Dungeon 5), Schlussszene: bei der ersten Auswahl Antwort 1 bzw. bei der zweiten Antwort 1 → Kampf am Altar. Code: `Quelle/Overlays/OVL007.C:phex_finale, Quelle/Overlays/OVL204.CPP`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-166"></a>
### 166. FALLE22_3

- **Nummer:** 166 (0xa6) · **Kampffeld:** Szenario 104 · **Gegner:** 2× Schröter (groß) (ID 11, Stufe 1); 1× Orkveteran (ID 120, Stufe 12), davon 1 erst in späteren Runden; 4× Ork (ID 27, Stufe 3), davon 4 erst in späteren Runden; 1× Orkveteran (ID 91, Stufe 11), davon 1 erst in späteren Runden; 2× Ork (ID 121, Stufe 5), davon 2 erst in späteren Runden
- **Beute:** – · **Geld:** –
- **Im Code:** nirgends ausgelöst – keine Stelle im Quelltext und keine Tabelle verweist auf diese Nummer. Falle mit Orks, Orkveteranen und Schrötern; die Orkfestung stellt ihre Kämpfe ohne FIGHT.LST zusammen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-167"></a>
### 167. CITYLOTH

- **Nummer:** 167 (0xa7) · **Kampffeld:** Szenario 105 · **Gegner:** 1× Krieger (ID 44, Stufe 10)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Stadt** – Gashok (Ereignisorte 1–4: Herausforderung, Revanche, Abendkampf): Kampf gegen den Gashoker Kämpfer; ein Sieg setzt den Büttel-Merker (siehe FST008_x). Fix 186 (W). Code: `Quelle/Overlays/OVL166.CPP:Sites::challenge/rematch/evening_fight`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-168"></a>
### 168. TRAP1

- **Nummer:** 168 (0xa8) · **Kampffeld:** Szenario 106 · **Gegner:** 5× Zwerg (untot) (ID 95, Stufe 8)
- **Beute:** 5× Kriegsbeil (135) · **Geld:** –
- **Im Code:** ausgelöst
  - **Dungeon** – Binge (Dungeon 11), Hebel (Ereignistyp 0x66, nicht der Hebel auf Feld (6,13)): Hebel umlegen: der Boden gibt nach, Schaden, dann Kampf. Code: `Quelle/Overlays/OVL062.CPP:dng11_lever_floor`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-169"></a>
### 169. HEXE_FIGHT

- **Nummer:** 169 (0xa9) · **Kampffeld:** Szenario 107 · **Gegner:** 1× Hexe (ID 122, Stufe 10); 1× Grimwolf (ID 36, Stufe 3)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Dungeon** – Altsvellt-Sumpf, Gespräch SWAMP (Partner 1, Turm des Zauberers): Gesprächszustand 9; gewonnen → Turm erledigt. Code: `Quelle/Overlays/OVL102.CPP (Dialog 0x12a)`
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="kampf-170"></a>
### 170. TROLL_FIGHT

- **Nummer:** 170 (0xaa) · **Kampffeld:** Szenario 108 · **Gegner:** 1× Troll (ID 78, Stufe 1)
- **Beute:** – · **Geld:** –
- **Im Code:** ausgelöst
  - **Dungeon** – Gewölbe unter Tjolmar (Dungeon 1), Feld (1,6): Troll auf der Truhe; bis zum Sieg bei jedem Betreten. Code: `Quelle/Overlays/OVL132.CPP:dng01_handler`
- **Status:** im Code geprüft, im Spiel unbestätigt

## 7. Kämpfe ohne FIGHT.LST

- **Im Code:** Die meisten Dungeonkämpfe stehen nicht in FIGHT.LST. Die Ereignisroutinen der Dungeons rufen `event_fight1/2/event_fight` (`Quelle/Overlays/OVL129.CPP`) mit bis zu drei Gegnergruppen (Gegner-ID, Anzahl) auf; das Spiel startet daraus Kampf 0xab mit einem Kampffeld aus der Umgebung. Insgesamt 146 solche Aufrufe (bis Fassung 1.9 stand hier 153, darin steckten doppelte Fassungen aus eigenen Fixes). Die Liste nach Feldern mit Bedingungen steht in `Dungeonkaempfe.md`:

| Dungeon | Aufrufe | Gegnerarten | Module |
|---|---:|---|---|
| Ingerimms Schmiede (Dungeon 16) | 1 | Golem (ID 98) | `Quelle/Overlays/OVL002.C` |
| Binge-Stollen (Dungeon 12) | 2 | Skelett (ID 116), Zwerg (untot) (ID 95) | `Quelle/Overlays/OVL063.CPP`, `Quelle/Overlays/OVL064.CPP` |
| Binge mit Feuerschlund (Dungeon 13) | 2 | Zombie (ID 115), Zwerg (untot) (ID 95), Gargoyle (ID 97), Gargoyle (ID 96) | `Quelle/Overlays/OVL065.CPP` |
| Keller des Namenlosen-Dieners (Dungeon 2) | 16 | Druide (ID 18), Kultist (ID 55), Kriegshund (ID 94), Kultist (ID 54), Druide (ID 19), Kultist (ID 53), Kultist (ID 56), Räuberhauptmann (ID 87), Säbelzahntiger (ID 5), Höhlenspinne (ID 39), Skelettkrieger (ID 93) | `Quelle/Overlays/OVL130.CPP` |
| Gewölbe des Namenlosen-Kults (Dungeon 3) | 15 | Feuergeist (ID 82), Skelettkrieger (ID 93), Skelett (ID 116), Zombie (ID 115), Zombie (ID 16), Heshthot (ID 17), Zauberer (ID 49), Magier (ID 46), Priester (ID 57), Priester (ID 58), Kultist (ID 56), Ritter (ID 103) | `Quelle/Overlays/OVL131.CPP` |
| Gewölbe unter Tjolmar (Dungeon 1) | 8 | Kultist (ID 54), Krieger (ID 100), Jäger (ID 119), Höhlenspinne (ID 38), Höhlenspinne (ID 39), Höhlenspinne (ID 37), Zwergenveteran (ID 64), Ghul (ID 79) | `Quelle/Overlays/OVL132.CPP` |
| Altsvellt-Sumpf (Dungeon 4) | 18 | Sumpfrantze (ID 81), Goblin (ID 25), Zombie (ID 16), Zombie (ID 115), Ork (ID 27), Ork (ID 72), Schlinger (ID 114) | `Quelle/Overlays/OVL195.CPP` |
| Phex-Tempel (Dungeon 5) | 18 | Skelettkrieger (ID 93), Priester (ID 58), Hohepriester (ID 59), Golem (ID 98), Mumie (ID 8), Mumie (ID 45), Priester (ID 57), Skelett (ID 33), Skelett (ID 116) | `Quelle/Overlays/OVL204.CPP` |
| Orkfestung, Ebene 1 (Dungeon 6) | 11 | Ork (ID 27), Kriegshund (ID 94), Orkveteran (ID 120), Ork (ID 2), Schröter (groß) (ID 11) | `Quelle/Overlays/OVL261.CPP`, `Quelle/Overlays/OVL262.CPP` |
| Orkgefängnis (Dungeon 7) | 30 | Kampfhund (ID 108), Höhlenspinne (ID 38), Höhlenspinne (ID 39), Ork (ID 2), Ork (ID 27), Ork (ID 72), Kriegshund (ID 94), Ork (ID 26), Oger (ID 1), Schröter (groß) (ID 11) | `Quelle/Overlays/OVL265.CPP`, `Quelle/Overlays/OVL266.C` |
| Orkfestung, Ebene 3 (Dungeon 8) | 25 | Ork (ID 27), Ork (ID 72), Zwerg (untot) (ID 95), Ork (ID 2), Kriegsoger (ID 92), Oger (ID 1), Orkveteran (ID 91) | `Quelle/Overlays/OVL267.CPP`, `Quelle/Overlays/OVL268.CPP` |

- Dazu kommen der Rastüberfall im Dungeon (Kampf 0xab aus `g_camp_encounters`), der Sonderkampf 0x493 im Gewölbe des Namenlosen-Kults (`Quelle/Overlays/OVL131.CPP:dng03_fights`, Arkandor mit eigener Zauberliste) und der Rätselkampf 0x495 im Turm des Zauberers im Altsvellt-Sumpf (`Quelle/Overlays/OVL195.CPP:dng04_handler`, `Quelle/Overlays/OVL021.CPP`).
- Feste FIGHT.LST-Kämpfe in Dungeons gibt es nur fünf: TROLL_FIGHT (Dungeon 1), SUMPF12 und HEXE_FIGHT (Altsvellt-Sumpf), ALTAR (Phex-Tempel), TRAP1 (Binge).
- Feld, Bedingung, Anzahl und Häufigkeit jedes dieser Kämpfe: `Dungeonkaempfe.md`.
- **Status:** im Code geprüft (Zählung), im Spiel unbestätigt

## 8. Auffälligkeiten und mögliche Originalfehler

Keiner dieser Punkte ist bisher als Fix im Patch; die Einschätzung „Fehler“ ist eine Deutung der KI.

- **Weg 187 nimmt die Kämpfe von Weg 186:** `tevent_187` fragt wie `tevent_186` die Herkunft Wegpunkt 141 ab, der an Weg 187 nicht liegt, und startet FST186_3/_4. Darum kommt auf Weg 187 immer FST186_4, und FST187_3/_4 (Nr. 75/76) werden nie benutzt. Vermutlich Abschreibfehler (`Quelle/Overlays/OVL122.CPP:tevent_187`).
- **Weg 250 fragt Wegpunkt 159 ab:** `tevent_250` vergleicht die Herkunft mit Ort 159 (gehört zu Weg 200). Darum kommt immer FST250_3, FST250_4 (Nr. 88) nie (`Quelle/Overlays/OVL124.CPP:tevent_250`).
- **Weg 110 und Weg 138 – Zweige in der Wegmitte unerreichbar:** Beide Wege haben Merker 50 (Aufruf bei 1/30 und 29/30), die Zweige verlangen aber `travel_stage == 0` (mittleres Drittel). Damit kommen die Stollen-Szene samt Höhlenspinnen-Kampf FST110 (Nr. 9) und die Zufallsbegegnung an Weg 138 im normalen Spiel nicht vor (`Quelle/Overlays/OVL119.CPP:tevent_110`, `Quelle/Overlays/OVL120.CPP:tevent_138`).
- **Vier Wegereignisse mit Merker 0:** Weg 221, 244, 247 und 254 haben in SECTION.DAT den Merker 0, und nichts setzt ihn. Ihre Kämpfe (FST100_x, nur ein Säbelzahntiger) kommen dort nie; die Wege haben dafür Zufallsbegegnungen. Ebenso das Büttel-Ereignis an Weg 34.
- **Falscher Ortsvergleich bei Zufallsbegegnungen am Weg:** Weg 53 (zweites Mal) und Weg 154 (zweites Mal) vergleichen mit einem Ort eines anderen Weges, Weg 195 in beiden Zweigen (Ort 46). Folge: dort immer dieselbe Variante (FST020_4 bzw. FST020_2) statt der Richtung entsprechend.
- **Bergtal, W60 21–25:** Der Index wird nicht halbiert; Stufe 3 und 4 landen auf RF52_1/_2 (Goblins) statt auf Ogern (RF59). Ob gewollt, ist unklar.
- **Winterkämpfe bleiben „hängen“:** Bei Weg 186, 187, 217 und 245 zählt der Merker im Winter 1 → 4; bei Stand 2 kommt der Kampf, danach wird nicht weitergezählt. Ab dann kommt der Kampf bei jedem Durchqueren im Winter. Der Modulkommentar spricht von einem Zyklus; der Code tut das nicht.
- **Hängebrücke (Weg 152) und Verfolger an Weg 225:** Diese Ereignisse löschen ihren Merker nie und kommen bei jedem Durchqueren.
- **Schwarzmagier:** `fight_result` liefert nur 0 oder 1; der Zweig „Kampf gewonnen“ (`r == 2`) in `place_event_041/100` wird nie erreicht. Teilweise behoben mit Fix 180 (W).
- **Lawine (FIGHT_SPIDERS):** Der Code nennt den Kampf nach der zweiten Lawine „Höhlenspinnen“; FIGHT.LST Nr. 153 (FST149) enthält aber zwei Säbelzahntiger. Das ist nur ein Fehler im Kommentar der Rekonstruktion, das Spiel zeigt die Tiger.
- **Status:** im Code geprüft, im Spiel unbestätigt

