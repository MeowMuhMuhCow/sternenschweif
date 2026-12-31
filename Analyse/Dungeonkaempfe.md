# Dungeon- und Stadtkämpfe – Sternenschweif

> **Hinweis:** Diese Liste wurde von einer KI aus dem rekonstruierten Quelltext erstellt. „Im Code“ ist das, was das Programm tatsächlich rechnet. Wer im Spiel etwas anderes beobachtet oder es genauer weiß: bitte im Crystals-DSA-Forum melden.
>
> **Stand:** Bugfix-Fassung 1.10 (31.12.2026) zur deutschen GOG-Fassung C1.02. Alle Angaben gelten für das Originalverhalten. Wo ein Fix des Patches etwas ändert, steht die Fix-Nummer dabei; Liste aller Fixes: `BUGFIXES.md`. Die Kämpfe aus FIGHT.LST (Reise, Wildnis, Städte) stehen in `Kampfliste.md`.

- **Koordinaten:** Felder als (x, y) wie auf der Karte im Spiel: x von links nach rechts, y von oben nach unten, (0,0) links oben. Im Code steht ein Feld als `(x << 8) | y`. Das Probenlog nennt dieselben Zahlen.
- **Entfernung:** ohne Zusatz stehen die Gegner 3 bis 6 Schritte entfernt, „weiter weg“ 6 bis 12, „fern“ ab 13. „ab Runde N“ heißt: Die Gruppe kommt erst in dieser Kampfrunde dazu.
- **Alarm, Tag, Nacht:** In der Orkfestung und im Gefängnis hängt die Besetzung davon ab. Tag ist 7 bis 19 Uhr.
- **bis zum Sieg:** Nach einer Flucht kommt der Kampf beim nächsten Betreten wieder. **einmal:** auch nach einer Flucht vorbei.
- **Prozentangaben je Gruppe:** Jede Gruppe wird für sich gewürfelt. Klappt keine, gibt es keinen Kampf.
- **Status:** im Code geprüft. Die Felder der Dungeons 1 bis 8, die ohne Zusatzbedingung auslösen, wurden außerdem im laufenden Spiel ausgelöst (Tag und Nacht); Gegner und Anzahl stimmten.

## 1. Welche Zufallskämpfe sind je Dungeon möglich?

„Beim Lagern“ nennt die möglichen Gegner eines Überfalls, „sonst“ alles, was außerhalb der Rast gewürfelt wird oder wiederkommt.

| Dungeon | Beim Lagern | Sonst |
|---|---|---|
| [1 Gewölbe unter Tjolmar](#dungeon-1) | Räuber; Kultist; Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | – |
| [2 Keller des Namenlosen-Dieners](#dungeon-2) | Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | Amulettkrieger auf vier Feldern: wiederkehrend, solange das Sonnenschloss zu ist |
| [3 Gewölbe des Namenlosen-Kults](#dungeon-3) | Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | – |
| [4 Altsvellt-Sumpf](#dungeon-4) | Sumpfrantze; Zombie; Ghul; Harpyie | fünf Felder mit Sumpfrantzen: Anzahl je 1–6 aus einem Vorrat von 20 |
| [5 Phex-Tempel](#dungeon-5) | Räuber + Streuner; Thorwaler; Priester; Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | – |
| [6 Orkfestung, Ebene 1](#dungeon-6) | Ork; Ork + Orkveteran; Ork + Kriegshund + Orkveteran; Ork + Kampfhund; Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | Latrine (22,29): 10 % je Betreten |
| [7 Orkgefängnis](#dungeon-7) | Ork; Ork + Orkveteran; Ork + Kriegshund + Orkveteran; Ork + Kampfhund; Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | Streife auf (3,14), (3,16), (3,23): nach jedem Sieg 2 Stunden Ruhe, dann wieder; Spinnennest (1,36): bei jedem Betreten, bis das Nest auf (2,37) zerstört ist; Höhle (24,26): 20 % je Rückkehr; auf sieben weiteren Feldern wird gewürfelt, ob jemand da ist |
| [8 Orkfestung, Ebene 3](#dungeon-8) | Ork; Ork + Orkveteran; Ork + Kriegshund + Orkveteran; Ork + Kampfhund; Skelette oder Orks, Großer Schröter, Höhlenspinnen, Säbelzahntiger (Ausweichwurf) | zwei Hallen (12,21) und (4,21): 5 %, wenn beim ersten Betreten jemand beim Schleichen patzt; auf sieben Feldern wird gewürfelt, ob jemand da ist |
| [9 Zwergensiedlung am Finsterkopp](#dungeon-9) | kein Überfall | – |
| [10 Zwergenbinge](#dungeon-10) | Höhlenspinne + Ork; Waldspinne; Großer Schröter | – |
| [11 Binge](#dungeon-11) | Höhlenspinne + Ork; Waldspinne; Großer Schröter | – |
| [12 Binge-Stollen](#dungeon-12) | Ghul | – |
| [13 Binge mit Feuerschlund](#dungeon-13) | Höhlenspinne + Ork; Waldspinne; Großer Schröter | – |
| [14 Binge mit Wasserbecken](#dungeon-14) | kein Überfall | – |
| [15 Binge, unter dem Wasserbecken](#dungeon-15) | kein Überfall | – |
| [16 Ingerimms Schmiede](#dungeon-16) | kein Überfall | – |
| Städte | kein Kampf, nur Diebstahl | siehe [Städte](#4-städte) |

## 2. Überfall beim Lagern

- **Im Code** (`Quelle/Overlays/OVL072.CPP:camp_night_encounter`, `camp_set_foes`):
  - Je Rast höchstens **ein** Überfall: 25 % ohne Wache, 15 % mit Wache. Mit Travias Segen keiner.
  - Dann entscheidet ein W100 nach der Tabelle des Dungeons, welche Gruppen kommen. Bis zu drei Gruppen zugleich.
  - Die Anzahl schwankt: Die erste Gruppe hat die Hälfte bis das Volle der Grundzahl, mindestens einen Gegner. Zweite und dritte Gruppe die Hälfte bis neun Zehntel. In den Tabellen steht das fertige Ergebnis „von–bis“.
  - Im Orkgefängnis (Dungeon 7) werden zweite und dritte Gruppe halbiert. Bleibt dabei nichts übrig, fällt die Gruppe weg.
  - **Ausweichwurf:** Bei manchen Ergebnissen (und in Dungeon 2 und 3 immer) würfelt das Spiel stattdessen einen W4 mit eigenen Gruppen. Er steht bei jedem Dungeon dabei, in dem er vorkommt.
  - In den Dungeons 9, 14, 15 und 16 gibt es keinen Überfall.

## 3. Die Dungeons

<a id="dungeon-1"></a>
### Dungeon 1: Gewölbe unter Tjolmar

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| Gewölbe-Eingang | 2× Zwergenveteran (ID 64) + 3× Jäger (ID 119, fern) | sofort beim ersten Betreten des Gewölbes (Merker `g_tjolmar_vault`) | einmal, auch nach Flucht | `OVL132.CPP:dng01_entry_fight` |
| (8,6), (8,7) | 1× Kultist (ID 54) + 1× Krieger (ID 100, fern, ab Runde 3) + 1× Jäger (ID 119, fern) | – | bis zum Sieg | `OVL132.CPP:dng01_handler` |
| (14,6), (14,7) | 1× Kultist (ID 54) + 1× Krieger (ID 100, fern, ab Runde 3) + 1× Jäger (ID 119, fern) | – | bis zum Sieg | `OVL132.CPP:dng01_handler` |
| (10,0), (10,3), (12,3) | 4× Krieger (ID 100) + 2× Jäger (ID 119, fern) | blaue Scheibe berühren, keiner der beiden Kämpfe auf (8,6)/(14,6) gewonnen | bis zum Sieg; der Sieg erledigt auch (8,6) und (14,6). Der Code hat hier einen zweiten Aufruf (2× Krieger, 1× Jäger) für „einer der beiden schon gewonnen“; er ist unerreichbar, weil die Abfrage davor beides ausschließt | `OVL132.CPP:dng01_blue_disc` |
| (17,17), (17,18), (17,19) | 3× Ghul (ID 79) | – | bis zum Sieg | `OVL132.CPP:dng01_ghouls` |
| (24,8), (25,8), (26,8), (25,7) | 4× Höhlenspinne (ID 38) + 3× Höhlenspinne (ID 39) + 4× Höhlenspinne (ID 39, fern, ab Runde 5) | – | bis zum Sieg | `OVL132.CPP:dng01_handler` |
| (1,1), (1,2), (2,1) | 3× Höhlenspinne (ID 37) + 2× Höhlenspinne (ID 39) | – | bis zum Sieg | `OVL132.CPP:dng01_handler` |
| (1,6) | 1× Troll (ID 78) | fester Kampf Nr. 170 (TROLL_FIGHT) | bis zum Sieg | `OVL132.CPP:dng01_handler` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–50 | 2–5× Räuber (ID 66), 1× Räuber (ID 69) |
| 51–90 | 3–6× Kultist (ID 54) |
| 91–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 2–3× Skelett (ID 116); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 2–3× Zombie (ID 115); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-2"></a>
### Dungeon 2: Keller des Namenlosen-Dieners

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (28,5) | 2× Druide (ID 18) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (8,2) | 1× Kultist (ID 55, weiter weg) + 2× Kriegshund (ID 94) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (4,2) | 2× Kultist (ID 54) + 1× Druide (ID 19, fern) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (2,11) | 2× Kultist (ID 54) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (7,13) | 2× Kultist (ID 53) + 1× Kultist (ID 55) + 1× Druide (ID 19, fern, ab Runde 3) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (4,28) | 6× Kultist (ID 55) + 3× Kultist (ID 56) + 1× Räuberhauptmann (ID 87, fern) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (11,23) | 2× Säbelzahntiger (ID 5) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (15,12) | 1× Säbelzahntiger (ID 5) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (15,28) | 1× Säbelzahntiger (ID 5) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (21,12) | 5× Höhlenspinne (ID 39) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (23,29) | 2× Kultist (ID 55, weiter weg) + 4× Kriegshund (ID 94) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (28,27) | 3× Kultist (ID 55) + 2× Kultist (ID 56) + 1× Räuberhauptmann (ID 87, fern) | – | bis zum Sieg | `OVL130.CPP:dng02_fights` |
| (19,14) | 1× Skelettkrieger (ID 93) | Amulettteil 1: nur solange seine Frist abgelaufen ist | wiederkehrend: der Sieg gibt das Amulettteil; nach 75 Doppelschritten ist es wieder weg und der Krieger steht wieder da, bis das Sonnenschloss offen ist | `OVL130.CPP:dng02_fights` |
| (30,13) | 1× Skelettkrieger (ID 93) | Amulettteil 2: nur solange seine Frist abgelaufen ist | wiederkehrend: der Sieg gibt das Amulettteil; nach 75 Doppelschritten ist es wieder weg und der Krieger steht wieder da, bis das Sonnenschloss offen ist | `OVL130.CPP:dng02_fights` |
| (22,23) | 1× Skelettkrieger (ID 93) | Amulettteil 3: nur solange seine Frist abgelaufen ist | wiederkehrend: der Sieg gibt das Amulettteil; nach 75 Doppelschritten ist es wieder weg und der Krieger steht wieder da, bis das Sonnenschloss offen ist | `OVL130.CPP:dng02_fights` |
| (30,23) | 1× Skelettkrieger (ID 93) | Amulettteil 4: nur solange seine Frist abgelaufen ist | wiederkehrend: der Sieg gibt das Amulettteil; nach 75 Doppelschritten ist es wieder weg und der Krieger steht wieder da, bis das Sonnenschloss offen ist | `OVL130.CPP:dng02_fights` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 2–3× Skelett (ID 116); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 2–3× Zombie (ID 115); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** Amulettkrieger auf vier Feldern: wiederkehrend, solange das Sonnenschloss zu ist.

<a id="dungeon-3"></a>
### Dungeon 3: Gewölbe des Namenlosen-Kults

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (23,29) | 3× Skelettkrieger (ID 93, weiter weg) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (25,28) | 6× Skelett (ID 116) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (21,25) | 2× Zombie (ID 115, weiter weg) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (4,29) | 2× Skelettkrieger (ID 93) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (27,21) | 3× Zombie (ID 115, fern) + 2× Skelett (ID 116) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (11,23) | 2× Skelettkrieger (ID 93) + 4× Skelett (ID 116) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (19,19) | 2× Zombie (ID 115) + 2× Zombie (ID 16) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (19,14) | 1× Heshthot (ID 17) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (8,12) | 1× Zauberer (ID 49) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (7,2) | 1× Magier (ID 46, fern) + 2× Priester (ID 57) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (7,4) | 1× Magier (ID 46, fern) + 2× Priester (ID 57) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (13,1) | 4× Priester (ID 58) + 2× Kultist (ID 56, fern) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (14,29) | 1× Ritter (ID 103) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (14,12) | 1× Zauberer (ID 49) | – | bis zum Sieg | `OVL131.CPP:dng03_fights` |
| (6,23) | 2× Feuergeist (ID 82) | falsches Losungswort | bei jedem falschen Wort, bis das Losungswort stimmt | `OVL131.CPP:dng03_handler` |
| (22,8), (24,8), (23,7), (23,9) | Arkandor (Sonderkampf 0x493 mit eigener Zauberliste) | Sonderkampf 0x493 (Endkampf, Arkandor) | bis zum Sieg | `OVL131.CPP:dng03_fights` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 2–3× Skelett (ID 116); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 2–3× Zombie (ID 115); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-4"></a>
### Dungeon 4: Altsvellt-Sumpf

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (39,27) | 1–6× Sumpfrantze (ID 81, weiter weg) | je bis zu 6 aus einem Vorrat von zusammen 20; ist er leer, kommt nichts mehr | bis zum Sieg oder bis der Vorrat leer ist; auch eine Flucht verbraucht den Vorrat | `OVL195.CPP:dng04_handler` |
| (20,19) | 1–6× Sumpfrantze (ID 81) | je bis zu 6 aus einem Vorrat von zusammen 20; ist er leer, kommt nichts mehr | bis zum Sieg oder bis der Vorrat leer ist; auch eine Flucht verbraucht den Vorrat | `OVL195.CPP:dng04_handler` |
| (39,1) | 1–6× Sumpfrantze (ID 81, weiter weg) | je bis zu 6 aus einem Vorrat von zusammen 20; ist er leer, kommt nichts mehr | bis zum Sieg oder bis der Vorrat leer ist; auch eine Flucht verbraucht den Vorrat | `OVL195.CPP:dng04_handler` |
| (4,5) | 1–6× Sumpfrantze (ID 81) | je bis zu 6 aus einem Vorrat von zusammen 20; ist er leer, kommt nichts mehr | bis zum Sieg oder bis der Vorrat leer ist; auch eine Flucht verbraucht den Vorrat | `OVL195.CPP:dng04_handler` |
| (14,22) | 1–6× Sumpfrantze (ID 81, weiter weg) | je bis zu 6 aus einem Vorrat von zusammen 20; ist er leer, kommt nichts mehr | bis zum Sieg oder bis der Vorrat leer ist; auch eine Flucht verbraucht den Vorrat | `OVL195.CPP:dng04_handler` |
| (1,9) | 3–8× Goblin (ID 25) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (4,13) | 3–8× Goblin (ID 25) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (18,25) | 3–8× Zombie (ID 16) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (45,14) | 2× Zombie (ID 115) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (9,25) | 3–8× Zombie (ID 16) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (32,12) | 3–6× Ork (ID 27, weiter weg) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (37,16) | 2× Ork (ID 72) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (4,19) | 3–6× Ork (ID 27, weiter weg) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (6,1) | 3–6× Ork (ID 27) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (20,2) | 3–8× Ork (ID 27, weiter weg) + 3–8× Goblin (ID 25) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (28,2) | 3–8× Ork (ID 27, weiter weg) + 3–8× Zombie (ID 16) | – | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (28,17), (28,16) | 1× Schlinger (ID 114) | Dorf schon besucht | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (42,23) | 2× Zombie (ID 115) | angeklickt (Ereignistyp 0x66) | bei jedem Anklicken | `OVL195.CPP:dng04_handler` |
| (30,8), (29,8) | 1× Sumpfrantze (ID 81) | fester Kampf Nr. 155 (SUMPF12), Eolan-Zustand 2 | bis zum Sieg | `OVL195.CPP:dng04_handler` |
| (1,27) | 1× Hexe (ID 122) + 1× Grimwolf (ID 36) | fester Kampf Nr. 169 (HEXE_FIGHT) im Gespräch | bis zum Sieg | `OVL102.CPP:talk_special` |
| (41,7) | Rätselkampf (Sonderkampf 0x495) | Rätselkampf 0x495 im offenen Turm des Zauberers | bis zum Sieg | `OVL195.CPP:dng04_handler` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–20 | 4–8× Sumpfrantze (ID 81) |
| 21–50 | 2–4× Zombie (ID 16), 2–3× Zombie (ID 115) |
| 51–70 | 2–4× Ghul (ID 79) |
| 71–100 | 2–5× Harpyie (ID 9) |

**Weitere Zufallskämpfe:** fünf Felder mit Sumpfrantzen: Anzahl je 1–6 aus einem Vorrat von 20.

<a id="dungeon-5"></a>
### Dungeon 5: Phex-Tempel

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (14,29) | 2× Mumie (ID 8) + 3× Mumie (ID 45, weiter weg, ab Runde 5) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (9,31) | 2× Mumie (ID 45) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (2,30) | 2× Mumie (ID 8) + 1× Mumie (ID 45) + 3× Mumie (ID 45, ab Runde 5) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (8,25), (7,25), (9,25) | 4× Priester (ID 58) + 2× Priester (ID 58, weiter weg) + 1× Hohepriester (ID 59, fern, ab Runde 5) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (8,25) | 4× Priester (ID 58) + 2× Priester (ID 58, weiter weg) + 1× Hohepriester (ID 59, weiter weg, ab Runde 5) | Truhe auf (8,25) anklicken, solange die Priester nicht besiegt sind | bis zum Sieg | `OVL204.CPP:dng05_handler` |
| (10,14) | 2× Priester (ID 57) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (10,10) | 2× Priester (ID 57) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (2,14) | 2× Skelett (ID 33) + 2× Mumie (ID 45) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (28,13) | 3× Priester (ID 57) + 1× Priester (ID 58) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (21,1) | 3× Priester (ID 57) + 3× Priester (ID 58) + 1× Hohepriester (ID 59, weiter weg) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (18,20) | 2× Skelett (ID 116) + 2× Mumie (ID 45) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (26,29) | 2× Skelett (ID 116) + 1× Skelettkrieger (ID 93) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (27,30) | 2× Skelett (ID 116) + 1× Skelettkrieger (ID 93) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (28,29) | 2× Skelett (ID 116) + 1× Skelettkrieger (ID 93) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (27,28) | 2× Skelett (ID 116) + 1× Skelettkrieger (ID 93) | – | bis zum Sieg | `OVL204.CPP:dng05_fights` |
| (11,18) | 4× Skelettkrieger (ID 93) | alte Schriftrolle nehmen: Gitter fällt | wird bis Sieg oder Flucht wiederholt | `OVL204.CPP:dng05_handler` |
| (3,10) | 4× Skelettkrieger (ID 93) | Skelette anklicken | bis zum Sieg, dann blauer Schlüssel | `OVL204.CPP:dng05_handler` |
| (16,14) | 4× Golem (ID 98) | Rätsel an der Steinplatte falsch beantwortet | bei jeder falschen Antwort | `OVL204.CPP:dng05_handler` |
| (26,3) | 1× Streuner (ID 101) + 1× Priester (ID 86) + 1× Priester (ID 57) | Schlussszene, fester Kampf Nr. 165 (ALTAR) | einmal | `OVL007.C:phex_finale` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–30 | 1–3× Räuber (ID 68), 1× Räuber (ID 69), 2–3× Streuner (ID 31) |
| 31–50 | 1–3× Thorwaler (ID 23) |
| 51–70 | 3–7× Priester (ID 58) |
| 71–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 2–3× Skelett (ID 116); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 2–3× Zombie (ID 115); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-6"></a>
### Dungeon 6: Orkfestung, Ebene 1

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (27,4), (28,4), (27,5), (28,5) | 1× Ork (ID 27) | mindestens eine Schleichen-Probe +2 misslingt | bis zum Sieg | `OVL261.CPP:dng06_handler` |
| (14,17) | 1× Ork (ID 27) | mindestens eine Schleichen-Probe +2 misslingt | bis zum Sieg (gemeinsamer Merker mit (14,16)) | `OVL261.CPP:dng06_handler` |
| (14,16) | 1× Ork (ID 27) | – | bis zum Sieg (gemeinsamer Merker mit (14,17)) | `OVL261.CPP:dng06_handler` |
| (22,29) | 1× Ork (ID 27) | Latrine: W100 ≤ 10 | bei jedem Betreten neu gewürfelt | `OVL261.CPP:dng06_handler` |
| (25,17), (26,17) | 4× Kriegshund (ID 94) | Kriegshunde anklicken, erste Antwort | bis zum Sieg | `OVL261.CPP:dng06_handler` |
| (29,2) | **Alarm:** 4× Orkveteran (ID 120, fern)<br>**sonst:** 1× Orkveteran (ID 120, fern) | – | bis zum Sieg | `OVL261.CPP:dng06_fights` |
| (21,3) | **Alarm:** 6× Ork (ID 2) + 2× Ork (ID 27) + 5× Ork (ID 27, ab Runde 5)<br>**Tag:** 2× Ork (ID 2) + 2× Ork (ID 27) + 4× Ork (ID 27, ab Runde 5)<br>**Nacht:** 1× Ork (ID 2) + 1× Ork (ID 27) + 5× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL261.CPP:dng06_fights` |
| (15,3) | **Alarm:** 5× Ork (ID 2) + 3× Ork (ID 27) + 6× Ork (ID 27, ab Runde 5)<br>**Tag:** 1× Ork (ID 2) + 3× Ork (ID 27) + 4× Ork (ID 27, ab Runde 5)<br>**Nacht:** 2× Ork (ID 2) + 1× Ork (ID 27) + 5× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL261.CPP:dng06_fights` |
| (4,2) | **Alarm:** 1× Ork (ID 2) + 4× Ork (ID 27) + 5× Ork (ID 27, ab Runde 5)<br>**sonst:** 1× Ork (ID 2) + 1× Ork (ID 27) + 3× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL261.CPP:dng06_fights` |
| (16,9) | **Alarm:** 5× Ork (ID 2) + 2× Ork (ID 27) + 5× Ork (ID 27, ab Runde 4)<br>**Tag:** 2× Ork (ID 2) + 2× Ork (ID 27) + 3× Ork (ID 27, ab Runde 4)<br>**Nacht:** 1× Ork (ID 2) + 1× Ork (ID 27) + 4× Ork (ID 27, ab Runde 4) | – | bis zum Sieg | `OVL261.CPP:dng06_fights` |
| Käferloch (8,20) | 2× Großer Schröter (ID 11) | Sinnesschärfe +6 misslingt, Falle scharf und nicht beide Schlüssel (266, 281) dabei | einmal, auch nach Flucht | `OVL262.CPP:dng06_beetle_pit` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–20 | 3–7× Ork (ID 2), 1–2× Ork (ID 72), 2–3× Ork (ID 27, ab Runde 8) |
| 21–40 | 2–5× Ork (ID 27), 1× Orkveteran (ID 91), 1–2× Ork (ID 72) |
| 41–60 | 2–5× Ork (ID 27), 2–3× Kriegshund (ID 94, ab Runde 3), 2–3× Orkveteran (ID 91, ab Runde 3) |
| 61–80 | 2–5× Ork (ID 27), 1–2× Ork (ID 72), 1–2× Kampfhund (ID 108) |
| 81–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 2–3× Skelett (ID 116); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 2–3× Zombie (ID 115); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** Latrine (22,29): 10 % je Betreten.

<a id="dungeon-7"></a>
### Dungeon 7: Orkgefängnis

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (22,6) | **Alarm:** 30 %: 2× Ork (ID 2) + 1× Ork (ID 27); 5 %: 1× Ork (ID 72)<br>**Tag:** 5 %: 1× Ork (ID 2); 5 %: 2× Ork (ID 27)<br>**Nacht:** 5 %: 1× Ork (ID 2); 10 %: 2× Ork (ID 27); 5 %: 2× Ork (ID 72) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL266.C:dng07_fights` |
| (13,5) | **Alarm:** 1× Ork (ID 2) + 1× Ork (ID 27) + 2× Kriegshund (ID 94)<br>**Tag:** 2× Ork (ID 26)<br>**Nacht:** 6× Ork (ID 2) + 3× Ork (ID 27) + 2× Kriegshund (ID 94) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (13,8), (13,13), (13,15), (13,25) | **Alarm:** 50 %: 2× Ork (ID 2) + 1× Ork (ID 26); 10 %: 2× Oger (ID 1)<br>**Tag:** 20 %: 1× Ork (ID 2) + 1× Ork (ID 26); 5 %: 2× Oger (ID 1)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 1× Ork (ID 26); 5 %: 1× Oger (ID 1) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL266.C:dng07_fights` |
| (16,11) | **Alarm:** 2× Ork (ID 72) + 2× Ork (ID 26) + 2× Ork (ID 27, weiter weg, ab Runde 3)<br>**Tag:** 2× Ork (ID 2) + 1× Ork (ID 72) + 2× Ork (ID 27, weiter weg, ab Runde 3)<br>**Nacht:** 1× Ork (ID 72) + 3× Ork (ID 26, ab Runde 4) + 2× Ork (ID 2, weiter weg, ab Runde 6) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (20,11) | **Alarm:** 2× Ork (ID 2) + 2× Ork (ID 26) + 3× Ork (ID 27, weiter weg, ab Runde 3)<br>**Tag:** 2× Ork (ID 2) + 1× Ork (ID 26) + 2× Ork (ID 27, weiter weg, ab Runde 3)<br>**Nacht:** 2× Ork (ID 27) + 2× Ork (ID 26, ab Runde 4) + 2× Ork (ID 2, weiter weg, ab Runde 6) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (18,15) | **Alarm:** 2× Ork (ID 2) + 2× Ork (ID 26) + 3× Ork (ID 27, weiter weg, ab Runde 3)<br>**Tag:** 2× Ork (ID 2) + 1× Ork (ID 26) + 2× Ork (ID 27, weiter weg, ab Runde 3)<br>**Nacht:** 2× Ork (ID 27) + 2× Ork (ID 26, ab Runde 4) + 2× Ork (ID 2, weiter weg, ab Runde 6) | – | bis zum Sieg; im Original folgt bei Alarm sofort noch der Kampf für Tag bzw. Nacht (Fix 12) | `OVL266.C:dng07_fights` |
| (27,22), (27,21), (27,20) | 2× Großer Schröter (ID 11) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (29,23), (30,23), (29,24), (29,25) | 2× Großer Schröter (ID 11) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (23,28), (24,28), (24,29) | 2× Großer Schröter (ID 11) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (10,13) | **Alarm:** 2× Ork (ID 26) + 2× Ork (ID 27) + 1× Ork (ID 72)<br>**sonst:** 2× Ork (ID 26) + 2× Ork (ID 27) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (5,15), (12,15) | **Alarm:** 50 %: 2× Ork (ID 26) + 1× Ork (ID 27); 10 %: 2× Oger (ID 1)<br>**Tag:** 5 %: 1× Ork (ID 26); 5 %: 2× Ork (ID 27)<br>**Nacht:** 50 %: 1× Ork (ID 27) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL266.C:dng07_fights` |
| (3,14), (3,16), (3,23) | **Alarm:** 50 %: 3× Ork (ID 2) + 1× Ork (ID 27); 10 %: 2× Ork (ID 27) (ersetzt den einen)<br>**Tag:** 20 %: 1× Ork (ID 2) + 1× Ork (ID 26); 5 %: 2× Ork (ID 27)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 1× Ork (ID 26); 5 %: 1× Ork (ID 27) | Streife; Würfe W100 je Gruppe | **wiederkehrend:** nach einem Sieg 2 Stunden Ruhe, dann wieder | `OVL266.C:dng07_fights` |
| (3,5) | 2× Ork (ID 26) + 1× Ork (ID 72) | – | bis zum Sieg | `OVL266.C:dng07_fights` |
| (3,25), (5,27) | 2× Ork (ID 2) + 1× Ork (ID 26) | nur bei Alarm oder am Tag | bis zum Sieg | `OVL266.C:dng07_fights` |
| (1,36) | 2× Höhlenspinne (ID 38) + 3× Höhlenspinne (ID 39) | – | **wiederkehrend:** bei jedem Betreten, bis das Nest auf (2,37) zerstört ist (Fix 13) | `OVL266.C:dng07_fights` |
| (24,23) | 2× Großer Schröter (ID 11) | im Unrat wühlen | bis zum Sieg | `OVL264.CPP:dng07_handler` |
| (24,26) | 2× Großer Schröter (ID 11) | W100 ≤ 20 | **Zufallskampf:** neu, sobald man über (23,26) zurückkommt | `OVL264.CPP:dng07_handler` |
| (10,6) | **Tag:** 4× Kampfhund (ID 108)<br>**Nacht:** 8× Kampfhund (ID 108) | Tür öffnen | bis zum Sieg | `OVL265.CPP:dng07_door` |
| (16,6) | **Tag:** 4× Kampfhund (ID 108)<br>**Nacht:** 8× Kampfhund (ID 108) | Tür öffnen | bis zum Sieg | `OVL265.CPP:dng07_door` |
| (19,33) | 2× Höhlenspinne (ID 38) + 2× Höhlenspinne (ID 39) | Spinnennetz zerteilen | bis zum Sieg | `OVL265.CPP:dng07_web` |
| (16,34), (9,34) | 2× Höhlenspinne (ID 38) + 1× Höhlenspinne (ID 39) | Spinnennetz zerteilen | bis zum Sieg | `OVL265.CPP:dng07_web` |
| (14,37) | 3× Höhlenspinne (ID 39) | Spinnennetz zerteilen | bis zum Sieg | `OVL265.CPP:dng07_web` |
| (3,32), (3,35) | 2× Höhlenspinne (ID 38) + 3× Höhlenspinne (ID 39) | Spinnennetz zerteilen | bis zum Sieg | `OVL265.CPP:dng07_web` |
| (9,39) | 2× Höhlenspinne (ID 38) | Spinnennetz zerteilen | bis zum Sieg | `OVL265.CPP:dng07_web` |
| (3,43) | 2× Höhlenspinne (ID 38) + 3× Höhlenspinne (ID 39) | Spinnennetz zerteilen | bis zum Sieg | `OVL265.CPP:dng07_web` |
| (1,40) | 3× Höhlenspinne (ID 38) + 4× Höhlenspinne (ID 39) | eingesponnene Leiche aufschneiden | einmal, auch nach Flucht | `OVL265.CPP:dng07_web_corpse` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–20 | 3–7× Ork (ID 2), 0–1× Ork (ID 72), 1× Ork (ID 27, ab Runde 8) |
| 21–40 | 2–5× Ork (ID 27), 0–1× Ork (ID 72) |
| 41–60 | 2–5× Ork (ID 27), 1× Kriegshund (ID 94, ab Runde 3), 1× Orkveteran (ID 91, ab Runde 3) |
| 61–80 | 2–5× Ork (ID 27), 0–1× Ork (ID 72), 0–1× Kampfhund (ID 108) |
| 81–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 1× Skelett (ID 116); dann mit 50 % noch 1× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 1× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 1× Zombie (ID 115); dann mit 50 % noch 1× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 1× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** Streife auf (3,14), (3,16), (3,23): nach jedem Sieg 2 Stunden Ruhe, dann wieder; Spinnennest (1,36): bei jedem Betreten, bis das Nest auf (2,37) zerstört ist; Höhle (24,26): 20 % je Rückkehr; auf sieben weiteren Feldern wird gewürfelt, ob jemand da ist.

<a id="dungeon-8"></a>
### Dungeon 8: Orkfestung, Ebene 3

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (12,21) | 5× Ork (ID 27) + 3× Ork (ID 27, ab Runde 2) + 3× Ork (ID 72, ab Runde 4) | Halle, erstes Betreten: wer beim Schleichen patzt, weckt mit W100 ≤ 5 die Orks (setzt Alarm) | einmal, auch nach Flucht | `OVL267.CPP:dng08_handler` |
| (4,21) | 5× Ork (ID 27) + 3× Ork (ID 27, ab Runde 2) + 3× Ork (ID 72, ab Runde 4) | Halle, erstes Betreten: wie (12,21) | einmal, auch nach Flucht | `OVL267.CPP:dng08_handler` |
| (31,11) | 1× Zwerg (untot) (ID 95) | Sarkophag öffnen (zwei Helden, KK zusammen mindestens 38) | bis zum Sieg, danach siehe letzte Zeile | `OVL267.CPP:dng08_handler` |
| (30,25) | **Alarm:** 50 %: 2× Ork (ID 2) + 1× Ork (ID 27); 10 %: 2× Kriegsoger (ID 92)<br>**Tag:** 20 %: 2× Ork (ID 2) + 1× Ork (ID 27); 5 %: 1× Kriegsoger (ID 92)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 1× Ork (ID 27); 5 %: 1× Kriegsoger (ID 92) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (30,21) | **Alarm:** 50 %: 2× Ork (ID 2) + 1× Ork (ID 27); 10 %: 2× Kriegsoger (ID 92)<br>**Tag:** 20 %: 2× Ork (ID 2) + 1× Ork (ID 27); 5 %: 1× Kriegsoger (ID 92)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 1× Ork (ID 27); 5 %: 1× Kriegsoger (ID 92) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (26,17) | **Alarm:** 3× Ork (ID 2) + 5× Ork (ID 27) + 1× Kriegsoger (ID 92)<br>**Tag:** 2× Ork (ID 2) + 2× Ork (ID 27) + 1× Kriegsoger (ID 92)<br>**Nacht:** 1× Ork (ID 2) + 1× Ork (ID 27) + 1× Kriegsoger (ID 92) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (21,22), (22,21) | **Alarm:** 4× Ork (ID 72)<br>**Tag:** 2× Ork (ID 72) + 1× Ork (ID 72, ab Runde 5)<br>**Nacht:** 2× Ork (ID 72) + 2× Ork (ID 72, ab Runde 5) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (18,27) | **Alarm:** 2× Ork (ID 2) + 4× Ork (ID 27) + 2× Kriegsoger (ID 92, ab Runde 4)<br>**Tag:** 2× Ork (ID 2) + 2× Ork (ID 27) + 4× Kriegsoger (ID 92, ab Runde 4)<br>**Nacht:** 1× Ork (ID 2) + 1× Ork (ID 27) + 3× Kriegsoger (ID 92, ab Runde 4) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (14,25) | **Alarm:** 4× Oger (ID 1) + 3× Ork (ID 2)<br>**Tag:** 3× Oger (ID 1) + 1× Kriegsoger (ID 92, ab Runde 5)<br>**Nacht:** 2× Oger (ID 1) + 1× Ork (ID 2) + 4× Kriegsoger (ID 92, ab Runde 5) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (17,19) | **Alarm:** 3× Ork (ID 27) + 1× Ork (ID 2)<br>**Tag:** 2× Ork (ID 27) + 1× Ork (ID 27, ab Runde 5)<br>**Nacht:** 1× Ork (ID 27) + 1× Ork (ID 2) + 2× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (17,16) | **Alarm:** 3× Ork (ID 27) + 1× Ork (ID 2)<br>**Tag:** 2× Ork (ID 27) + 1× Ork (ID 27, ab Runde 5)<br>**Nacht:** 1× Ork (ID 27) + 1× Ork (ID 2) + 2× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (13,15) | **Alarm:** 3× Ork (ID 27) + 1× Ork (ID 2)<br>**Tag:** 2× Ork (ID 27) + 1× Ork (ID 27, ab Runde 5)<br>**Nacht:** 1× Ork (ID 27) + 1× Ork (ID 2) + 2× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (15,12) | **Alarm:** 2× Ork (ID 27) + 2× Ork (ID 2)<br>**Tag:** 2× Ork (ID 27) + 1× Ork (ID 2) + 1× Ork (ID 27, ab Runde 5)<br>**Nacht:** 1× Ork (ID 27) + 2× Ork (ID 2) + 2× Ork (ID 27, ab Runde 5) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (7,13), (9,13), (6,14), (7,14), (9,14), (10,14), (6,17), (6,20), (7,20), (7,21), (9,20), (10,20), (9,21) | 7× Ork (ID 27) + 7× Ork (ID 72) + 5× Orkveteran (ID 91) | große Halle; setzt Alarm | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (5,17), (5,21) | **Alarm:** 50 %: 2× Ork (ID 2) + 2× Ork (ID 27); 10 %: 2× Kriegsoger (ID 92)<br>**Tag:** 20 %: 2× Ork (ID 2) + 1× Ork (ID 27); 5 %: 1× Kriegsoger (ID 92)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 1× Ork (ID 27); 5 %: 1× Kriegsoger (ID 92) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (2,13), (4,13), (2,12) | 2× Ork (ID 2) + 2× Ork (ID 27) + 5× Ork (ID 27, ab Runde 10) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (3,9), (4,9), (8,4), (8,5) | **Alarm:** 2× Ork (ID 2) + 1× Ork (ID 27) + 1× Kriegsoger (ID 92)<br>**Tag:** 2× Ork (ID 2) + 2× Ork (ID 27) + 1× Kriegsoger (ID 92)<br>**Nacht:** 1× Ork (ID 2) + 1× Ork (ID 27) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (14,6) | **Alarm:** 50 %: 2× Ork (ID 2) + 1× Ork (ID 27); 10 %: 1× Ork (ID 72)<br>**Tag:** 20 %: 1× Ork (ID 2) + 1× Ork (ID 27); 5 %: 1× Ork (ID 72)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 2× Ork (ID 27); 5 %: 2× Ork (ID 72) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (10,6), (10,10) | **Alarm:** 50 %: 2× Ork (ID 2) + 1× Ork (ID 27); 10 %: 1× Ork (ID 72)<br>**Tag:** 20 %: 1× Ork (ID 2) + 1× Ork (ID 27); 5 %: 1× Ork (ID 72)<br>**Nacht:** 10 %: 1× Ork (ID 2); 10 %: 2× Ork (ID 27); 5 %: 2× Ork (ID 72) | Würfe W100 je Gruppe | je Eintritt neu gewürfelt, bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (13,4) | 2× Ork (ID 27) + 1× Ork (ID 72) | nur bei Alarm oder am Tag | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (22,3) | **Alarm:** 1× Oger (ID 1) + 2× Kriegsoger (ID 92)<br>**Tag:** 1× Oger (ID 1) + 1× Kriegsoger (ID 92)<br>**Nacht:** 2× Oger (ID 1) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (25,7), (25,10) | 1× Orkveteran (ID 91) + 2× Oger (ID 1) | – | bis zum Sieg | `OVL268.CPP:dng08_fights` |
| (31,10), (31,9), (30,10), (30,9), (29,10), (29,11), (28,11), (28,12), (28,13), (28,14), (28,15) | 1× Zwerg (untot) (ID 95) | Sarkophag geöffnet und die Gruppe ist dem untoten Zwerg entkommen | bis zum Sieg, bei jedem Betreten | `OVL268.CPP:dng08_fights` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–20 | 3–7× Ork (ID 2), 1–2× Ork (ID 72), 2–3× Ork (ID 27, ab Runde 8) |
| 21–40 | 2–5× Ork (ID 27), 1× Orkveteran (ID 91), 1–2× Ork (ID 72) |
| 41–60 | 2–5× Ork (ID 27), 2–3× Kriegshund (ID 94, ab Runde 3), 2–3× Orkveteran (ID 91, ab Runde 3) |
| 61–80 | 2–5× Ork (ID 27), 1–2× Ork (ID 72), 1–2× Kampfhund (ID 108) |
| 81–100 | **Ausweichwurf W4** |

| Ausweichwurf W4 | Gegner |
|---|---|
| 1 | 3–6× Skelett (ID 33); mit 50 % dazu 2–3× Skelett (ID 116); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 2 | 1–3× Mumie (ID 45); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |
| 3 | 2–4× Zombie (ID 16); mit 50 % dazu 2–3× Zombie (ID 115); dann mit 50 % noch 2–3× Skelett (ID 116, ab Runde 4) |
| 4 | 2–4× Ghul (ID 79); mit 50 % dazu 2–3× Skelett (ID 116, ab Runde 4) |

**Weitere Zufallskämpfe:** zwei Hallen (12,21) und (4,21): 5 %, wenn beim ersten Betreten jemand beim Schleichen patzt; auf sieben Feldern wird gewürfelt, ob jemand da ist.

<a id="dungeon-9"></a>
### Dungeon 9: Zwergensiedlung am Finsterkopp

**Feste Kämpfe**

Keine.

**Überfall beim Lagern**

Keiner.

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-10"></a>
### Dungeon 10: Zwergenbinge

**Feste Kämpfe**

Keine.

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–40 | 3–6× Höhlenspinne (ID 39), 2–3× Ork (ID 27, ab Runde 8) |
| 41–60 | 2–4× Waldspinne (ID 10) |
| 61–100 | 2–4× Großer Schröter (ID 11) |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-11"></a>
### Dungeon 11: Binge

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (11,7) | 5× Zwerg (untot) (ID 95) | Hebel umlegen: Boden gibt nach; fester Kampf Nr. 168 (TRAP1) | einmal | `OVL062.CPP:dng11_lever_floor` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–40 | 3–6× Höhlenspinne (ID 39), 2–3× Ork (ID 27, ab Runde 8) |
| 41–60 | 2–4× Waldspinne (ID 10) |
| 61–100 | 2–4× Großer Schröter (ID 11) |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-12"></a>
### Dungeon 12: Binge-Stollen

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (17,5) | 1× Skelett (ID 116) | Skelett anklicken | bis zum Sieg, dann Pergament | `OVL063.CPP:dng12_skeleton_fight` |
| (4,12), (5,12), (6,12), (1,13), (4,14), (5,14), (6,14) | 1× Zwerg (untot) (ID 95) | Zwergengrab plündern (nach der Axt noch weitersuchen) | je Grab einmal | `OVL064.CPP:dng12_dwarf_grave` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–40 | 2–4× Ghul (ID 79) |
| 41–100 | kein Kampf |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-13"></a>
### Dungeon 13: Binge mit Feuerschlund

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (6,3) | 1× Zombie (ID 115) + 5× Zwerg (untot) (ID 95, weiter weg) | – | bis zum Sieg | `OVL065.CPP:dng13_ambush` |
| (3,12), (5,12), (3,14), (5,14) | 1× Gargoyle (ID 97) + 3× Gargoyle (ID 96) | Wasserspeier anklicken | bis zum Sieg | `OVL065.CPP:dng13_gargoyles` |

**Überfall beim Lagern**

| W100 | Gegner |
|---|---|
| 1–40 | 3–6× Höhlenspinne (ID 39), 2–3× Ork (ID 27, ab Runde 8) |
| 41–60 | 2–4× Waldspinne (ID 10) |
| 61–100 | 2–4× Großer Schröter (ID 11) |

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-14"></a>
### Dungeon 14: Binge mit Wasserbecken

**Feste Kämpfe**

Keine.

**Überfall beim Lagern**

Keiner.

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-15"></a>
### Dungeon 15: Binge, unter dem Wasserbecken

**Feste Kämpfe**

Keine.

**Überfall beim Lagern**

Keiner.

**Weitere Zufallskämpfe:** keine.

<a id="dungeon-16"></a>
### Dungeon 16: Ingerimms Schmiede

**Feste Kämpfe**

| Feld | Gegner | Bedingung | Wie oft | Code |
|---|---|---|---|---|
| (8,16), (8,17), (9,16), (9,17) | 1× Golem (ID 98) | Golem: Antwort „angreifen“ oder im Gespräch das Medaillon nicht hergeben | bis zum Sieg | `OVL002.C:dng16_golem_fight` |

**Überfall beim Lagern**

Keiner.

**Weitere Zufallskämpfe:** keine.

## 4. Städte

- **Lagern in der Stadt:** kein Kampf. Wer auf der Straße lagert, kann bestohlen werden. Die Überfalltabelle hat zwar einen Zweig für „kein Dungeon“, er wird in der Stadt aber nie erreicht.
- **Zufallskämpfe auf der Straße** gibt es nur in **Lowangen**:

| Kampf (FIGHT.LST) | Wann | Gegner | Code |
|---|---|---|---|
| 157 HOLDUP (Straßenbande) | nach Proviantpaketen im Gepäck: ab 5 je Held sicher, bei 4, 3, 2 je Held zu 75, 50, 25 % | W15+5 Gegner | `OVL185.CPP` |
| 158 PATROL (Stadtgarde) | nach Waffen im Gepäck (nicht angelegt) der ganzen Gruppe: ab 25 sicher, ab 20, 15, 10 zu 75, 50, 25 %; der Kampf folgt je nach Gespräch | W4+3 Gegner | `OVL185.CPP:lowangen_weapon_check` |

- **Feste Kämpfe in Städten** (alle aus FIGHT.LST, Aufstellung in `Kampfliste.md`):

| Ort | Kämpfe |
|---|---|
| Lowangen, Stadttore | 149, 150 |
| Lowangen, Haus 60 | 151, 152 |
| Lowangen, Torhaus | 154 |
| Lowangen, Markthalle | 160 |
| Lowangen, Schauhaus | 161, 162 |
| Lowangen, Haus 59 | 163, 164 |
| Gashok | 167 (CITYLOTH) |

- In Finsterkoppen führt der Zorn der Zwerge zu keinem eigenen Kampf.

## 5. Was das Probenlog dazu anzeigt

- **Kampf, Dungeon, Feld:** eine Zeile je Kampf mit Name des Dungeons, Feld, Gegnern und Anzahl, auch „ab Runde N“. Beispiel: „Kampf, Orkgefängnis (Dungeon 7), Feld (13,5): …“.
- **Lager:** der W100 des Überfalls, der getroffene Bereich, gegebenenfalls der Ausweichwurf und die erste Gegnergruppe. Alle Gruppen stehen in der Kampfzeile danach.
- **Zuteilung in Dungeon 7 und 8:** je Gruppe der Wurf, die Grenze und ob Gegner zugelost wurden.
- **Schleichen, Sinnesschärfe:** die Talentproben, von denen ein Kampf abhängt, stehen als normale Probenzeilen davor.
- Ab Fassung 1.10. Ältere Fassungen nennen bei Dungeonkämpfen nur die Kampfnummer 171.

## 6. Gegenrechnung

Die Kampfliste nannte bisher 153 Aufrufe von `event_fight1`, `event_fight2` und `event_fight`. Nachgezählt sind es im Original **146**. Die alte Zahl enthielt zehn doppelte Fassungen aus eigenen Fixes und ließ drei echte Aufrufe aus.

| Dungeon | Aufrufe |
|---|---|
| 1 Gewölbe unter Tjolmar | 8 |
| 2 Keller des Namenlosen-Dieners | 16 |
| 3 Gewölbe des Namenlosen-Kults | 15 |
| 4 Altsvellt-Sumpf | 18 |
| 5 Phex-Tempel | 18 |
| 6 Orkfestung, Ebene 1 | 11 |
| 7 Orkgefängnis | 30 |
| 8 Orkfestung, Ebene 3 | 25 |
| 12 Binge-Stollen | 2 |
| 13 Binge mit Feuerschlund | 2 |
| 16 Ingerimms Schmiede | 1 |
| **zusammen** | **146** |

Dazu kommen die festen FIGHT.LST-Kämpfe 155, 165, 168, 169 und 170 und die Sonderkämpfe 0x493 und 0x495; sie sind oben eingetragen. Ein Aufruf kann mehrere Zeilen haben (Alarm, Tag, Nacht) und eine Zeile mehrere Felder.
