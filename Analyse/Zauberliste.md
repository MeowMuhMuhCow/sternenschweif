# Zauberliste – Sternenschweif (aus dem Quelltext)

> **Hinweis:** Diese Liste wurde von einer KI aus dem rekonstruierten Quelltext erstellt. „Im Code“ ist das, was das Programm tatsächlich rechnet. „Deutung der KI“ ist die Auslegung der KI und kann falsch sein. Wer im Spiel etwas anderes beobachtet oder es genauer weiß: bitte im Crystals-DSA-Forum melden.
>
> **Stand:** Bugfix-Fassung 1.7 (19.12.2026) zur deutschen GOG-Fassung C1.02. Alle Angaben gelten für das Originalverhalten. Wo ein Fix des Patches etwas ändert, steht die Fix-Nummer dabei, mit Stufe W (in WICHTIG und ALLES) oder A (nur in ALLES); Liste aller Fixes: `BUGFIXES.md`.

- **Grundlage:** Quelltext `Quelle/` (Overlays `OVL091` Magiemenü und Probe, `OVL233` bis `OVL237` Heldenzauber, `OVL192`/`OVL194` Gegnerzauber, `OVL151`/`OVL152` Gegner-KI) und die Tabellen im Datensegment (`g_spell_descriptions`, `g_mon_spell_descriptions`, `g_mon_spell_repertoire` in `OVL032.CPP`), dazu `MONSTER.DAT` und `SCHOOL.DAT` aus `STAR.DAT`. Namen der Menüs aus `GLOBLTXT.LTX`.
- **Zeiteinheiten:** 1 Spielminute = 90 Ticks; eine Kampfrunde lässt 9 Ticks vergehen (10 Runden = 1 Minute).
- **Prüfstand:** Jede Angabe unter „Im Code“ wurde gegen die genannte Codestelle nachgelesen („Status: im Code geprüft“). „Im Spiel bestätigt“ setzen wir erst, wenn Spieler es im Spiel nachgeprüft haben.

## Inhaltsverzeichnis

1. [Wie Zaubern im Code funktioniert](#1-wie-zaubern-im-code-funktioniert)
2. [Übersichtstabelle aller 85 Heldenzauber](#2-übersichtstabelle-aller-85-heldenzauber)
3. [Alle 85 Heldenzauber im Detail](#3-alle-85-heldenzauber-im-detail)
4. [Stabzauber, Meditation und Zaubern mit Gegenständen](#4-stabzauber-meditation-und-zaubern-mit-gegenständen)
5. [Die 14 Gegnerzauber und die Spruchbücher](#5-die-14-gegnerzauber-und-die-spruchbücher)
6. [Auffälligkeiten und mögliche Originalfehler](#6-auffälligkeiten-und-mögliche-originalfehler)

---

## 1. Wie Zaubern im Code funktioniert

- **Im Code:**
  - **Wer zaubern kann:** Hexe, Druide, Magier und die drei Elfen (Heldentyp ab 7), und nur Sprüche mit einem Zauberwert (ZfW) von mindestens −5. Die Zaubergruppe im Menü ist im Kampf wählbar, wenn sie einen beherrschten Spruch enthält, der im Kampf geht, außerhalb entsprechend (anders als in der Schicksalsklinge gibt es hier keine gesperrte Heilungsgruppe). Der Held braucht mindestens die Tabellenkosten an AE (bei variablen Kosten nur mehr als 0). Fix 148 (A) verhindert, dass Nichtzauberer im Heldenbogen das Zaubermenü öffnen. (`Quelle/Overlays/OVL091.CPP:select_spell`, `can_use_spellclass`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL093.CPP`)
  - **Die Probe** (`Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL076.CPP:test_attrib3`): Zuschlag = Spruchzuschlag (normal 0) − ZfW; bei gesetzter MR-Spalte zusätzlich + MR des Ziels (Gegner oder Held; ist das Ziel der Zaubernde selbst, seine eigene MR). Gegen Arkandor (Gegnertyp 51) +5. Gelungen, wenn Summe der drei Eigenschaften − (3W20 + Zuschlag) + 1 größer als 0 ist. Zwei Zwanziger sind ein Patzer (−99); zwei Einsen haben keine Sonderwirkung. Ist das Ziel ein Pilz (Salander), misslingt jeder Spruch mit MR-Spalte. Während des Rondra-Wunders, das Zauber verbietet, misslingt jede Probe. Zauber aus Gegenständen gelingen ohne Probe.
  - **Eigene Probe:** 19 Sprüche (`g_spells_own_test`: Gardianum, Balsam, Hexenspeichel, Tiere besprechen, Ecliptifactus, Ignifaxius, Nihilatio, Solidirid, Spurlos, Armatrutz, In See und Fluss, Visibili, Brenne, Claudibus, Böser Blick, Heptagon, Elementare, Furor Blut, Blitz) werden ohne Vorab-Probe an den Handler gegeben, der selbst würfelt – Spurlos und Blitz dich find würfeln dabei im Original und in WICHTIG gar nicht. ALLES nimmt beide seit 1.7 aus dieser Ausnahme heraus.
  - **Einsatz und Ziel:** „nur im Kampf“ bzw. „nur außerhalb“ wird geprüft (Meldung). Außerhalb des Kampfes wählt man bei Zielart Held einen Helden (Tote nur bei Balsam und Nekropathia); Zielart Gegner bricht dort mit Meldung ab. Im Kampf: Berührungszauber nur auf ein Nachbarfeld, Fernzauber Reichweite 99; Zielart Feld (Beschwörungen, Hexenknoten) braucht ein freies Feld. Ein Zauber kostet im Kampf 5 Bewegungspunkte und ist nur wählbar, wenn die halben Tabellenkosten bezahlbar sind. (`Quelle/Overlays/OVL155.CPP:fig_menu_spell`, Fix 188 (W): richtige Prüfung bei Sondergegnern)
  - **Kosten:** Misslingt die Probe, kostet der Spruch die halben Tabellenkosten (mindestens 1 AE; variabel: 5–10 AE), sofern der Handler keinen eigenen Fehlschlagpreis setzt. Gelingt er, gilt der Preis des Handlers oder der Tabellenwert. „Abbruch“ und „ohne Wirkung“ kosten nichts. Magier mit 4. Stabzauber zahlen weniger (siehe Abschnitt 4). (`Quelle/Overlays/OVL233.CPP:hero_spell_cost`, `Cast::cast`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`)
  - **Schaden durch Zauber** (Fulminictus, Ignifaxius, Krähenruf, Radau) geht ohne Rüstungsschutz direkt von der LE ab. (`Quelle/Overlays/OVL233.CPP:Cast::damage`)
  - **Skelette:** Gegner mit Kampfgrafik 0x19 oder 0x3f (Skelett 6/33/116, Skelettkrieger 93) sind immun gegen Band und Fessel, Bannbaladin, Böser Blick, Große Verwirrung, Horriphobus, Somnigravis und Zwingtanz. Zombies (Grafik 0x1f) sind nicht immun. Horriphobus wirkt außerdem nicht auf magische Gegner (Heshthot (4), Heshthot (17), Spinnendämon (76), Heshthot (77), Zant (80), Feuergeist (82), Kampfmagier (99), Hexe (122)).
  - **Zustände von Gegnern** lösen sich jede Runde mit einer Chance, die mit der Rundenzahl steigt (höchstens 50 %): Versteinerung, Pilz, Übernahme durch Böser Blick mit Runde + 2 %, besänftigt, tanzend, gefesselt mit Runde + 5 %, Schlaf mit Runde + 10 %. Geblendete verlieren ihren Zug. Bei Helden endet nach dem Kampf: gefesselt, Schlaf, Chamaelioni, Duplicatus, Angst, Blendung, Ecliptifactus, Gardianum, Übernahme – nicht aber eine Versteinerung. (`Quelle/Overlays/OVL128.CPP`, `Quelle/Overlays/OVL080.CPP`)
  - **Steigern** (`Quelle/Overlays/OVL087.CPP:Lvl::inc_spell`): je Zauber und Stufenanstieg höchstens 1 Erfolg; 2 für Zauber der eigenen Herkunft (Hexe: Hexenzauber, Druide: Druidenzauber, Elfen: alle Elfenzauber, Magier: Magierzauber und alle Zauber im Bereich seiner Akademie); 3 für die Hauszauber der Akademie. Wurf gleichverteilt W(2..12), ab ZfW 11 W(3..18), muss größer als der ZfW sein; nach 3 Fehlversuchen gesperrt. Fix 161 (W) und Fix 372 (A) betreffen das automatische Steigern.

| Akademie | Bereich (Steig. 2) | Hauszauber (Steig. 3) mit Startbonus |
|---:|---|---|
| 0 | Antimagie (1–5) | Beherrschung brechen +3, Destructibo Arcanitas +1, Gardianum Paradei +2, Illusionen zerstören +2, Verwandlung beenden +3, Odem Arcanum +1 |
| 1 | Beherrschung (6–17) | Bannbaladin +3, Horriphobus +4, Respondami Veritar +2, Somnigravis Tausendschlaf +2, Sensibar wahr und klar +1 |
| 2 | Dämonologie/Elementar (18–26) | Furor Blut und Sulphurdampf +3, Geister austreiben +2, Heptagon und Krötenei +2, Skelettarius Kryptaduft +2, Elementare beschwören +2, Nekropathia modernd Leich +1 |
| 3 | Bewegung (27–32) | Axxeleratus Blitzgeschwind +3, Foramen Foraminor +3, Motoricus Motilitich +2, Spurlos trittlos fährtenlos +2, Transversalis Teleport +2 |
| 4 | Heilung (33–37) | Balsam Salabunde +3, Klarum Purum Kräutersud +3, Ruhe Körper, ruhe Geist +3, Arcano Psychostabilis +2, Mut steigern +1 |
| 5 | Hellsicht (38–44) | Adleraug und Luchsenohr +2, Analüs Arcanstruktur +2, Exposami Creatur +1, Eigenschaften seid gelesen +1, Odem Arcanum +2, Penetrizzel Holz und Stein +2, Sensibar wahr und klar +2 |
| 6 | Kampf (49–57) | Blitz dich find +2, Eisenrost und grüner Span +1, Fulminictus Donnerkeil +2, Ignifaxius Flammenstrahl +2, Plumbumbarum und Narretei +2, Scharfes Auge und sichre Hand +2, Armatrutz +1 |
| 7 | Verwandlung (60–75) | Adler, Wolf und Hammerhai +3, Armatrutz +2, Paralü Paralein +2, Salander Mutanderer +3, Visibili Vanitar +2 |
| 8 | Veränderung (76–85) | Abvenenum Pest und Galle +2, Brenne toter Stoff! +1, Claudibus Clavistibor +2, Dunkelheit +2, Flim Flam Funkel +2, Hartes schmelze! +1, Silentium Silentille +2 |

- **Deutung der KI:** Die Probe ist wie in der Schicksalsklinge eine Summenprobe und leichter als die Papierregel. Viele Sprüche, die nur „auf ein Ereignis hin“ wirken sollten, haben im Original keine Gelegenheit dazu, weil der Merker `g_spell_event` nirgends gesetzt wird.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 2. Übersichtstabelle aller 85 Heldenzauber

| Nr. | Zauber | Menü | Gruppe | Herkunft | Probe | AE (Tabelle) | Einsatz | Ziel | MR | Im Code |
|---:|---|---|---|---|---|---|---|---|---|---|
| 1 | [Beherrschung brechen](#zauber-1) | Beherrschung | Antimagie | Druide | KL/IN/CH | variabel | im Kampf und außerhalb | Held | nein | umgesetzt |
| 2 | [Destructibo Arcanitas](#zauber-2) | Destructibo | Antimagie | Magier | KL/IN/FF | variabel | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 3 | [Gardianum Paradei](#zauber-3) | Gardianum | Antimagie | Magier | IN/CH/KK | variabel | nur im Kampf | – | nein | Original ohne Wirkung (mit Fix 378 umgesetzt) |
| 4 | [Illusionen zerstören](#zauber-4) | Illusionen | Antimagie | Magier | KL/IN/CH | variabel | nur im Kampf | Gegner | nein | ohne Wirkung (keine Illusionen im Spiel) |
| 5 | [Verwandlung beenden](#zauber-5) | Verwandlung | Antimagie | Hexe | MU/KL/CH | variabel | im Kampf und außerhalb | Held | nein | umgesetzt (nur Versteinerung) |
| 6 | [Band und Fessel](#zauber-6) | Band und Fessel | Beherrschung | Waldelf | KL/CH/KK | 12 | nur im Kampf | Held/Gegner | ja | umgesetzt |
| 7 | [Bannbaladin](#zauber-7) | Bannbaladin | Beherrschung | Auelf | IN/CH/CH | 8 | nur im Kampf | Gegner | ja | umgesetzt |
| 8 | [Böser Blick](#zauber-8) | Böser Blick | Beherrschung | Druide | MU/CH/CH | 8 | nur im Kampf | Gegner | ja | umgesetzt (MR doppelt) |
| 9 | [Große Gier](#zauber-9) | Grosse Gier | Beherrschung | Hexe | KL/IN/CH | 8 | nur im Kampf | Gegner | ja | umgesetzt |
| 10 | [Große Verwirrung](#zauber-10) | Gr. Verwirrung | Beherrschung | Druide | KL/KL/CH | 8 | nur im Kampf | Gegner | ja | umgesetzt |
| 11 | [Herr über das Tierreich](#zauber-11) | Herr der Tiere | Beherrschung | Druide | MU/MU/CH | variabel | nur im Kampf | Gegner | ja | umgesetzt |
| 12 | [Horriphobus](#zauber-12) | Horriphobus | Beherrschung | Magier | MU/IN/CH | 7 | nur im Kampf | Gegner | ja | umgesetzt |
| 13 | [Magischer Raub](#zauber-13) | Magischer Raub | Beherrschung | Druide | MU/KL/KK | 6 | nur außerhalb des Kampfes | Held | nein | umgesetzt |
| 14 | [Respondami Veritar](#zauber-14) | Respondami | Beherrschung | Magier | KL/IN/CH | 5 | nur außerhalb des Kampfes | – | ja | nur mit NSC |
| 15 | [Sanftmut](#zauber-15) | Sanftmut | Beherrschung | Hexe | MU/CH/CH | variabel | nur im Kampf | Gegner | ja | umgesetzt (wie 11) |
| 16 | [Somnigravis Tausendschlaf](#zauber-16) | Somnigravis | Beherrschung | Waldelf | KL/CH/CH | 8 | nur im Kampf | Held/Gegner | ja | umgesetzt |
| 17 | [Zwingtanz](#zauber-17) | Zwingtanz | Beherrschung | Druide | MU/KL/CH | 6 | nur im Kampf | Gegner | ja | umgesetzt |
| 18 | [Furor Blut und Sulphurdampf](#zauber-18) | Furor Blut | Dämonologie | Magier | MU/MU/CH | variabel | nur im Kampf | Feld | nein | umgesetzt (Beschwörung) |
| 19 | [Geister austreiben](#zauber-19) | Geister bannen | Dämonologie | Druide | MU/MU/CH | 13 | nur außerhalb des Kampfes | – | nein | nur im Phex-Tempel |
| 20 | [Geister beschwören](#zauber-20) | Geister rufen | Dämonologie | Druide | MU/MU/CH | 11 | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 21 | [Heptagon und Krötenei](#zauber-21) | Heptagon | Dämonologie | Magier | MU/MU/CH | variabel | nur im Kampf | Feld | nein | umgesetzt (Beschwörung) |
| 22 | [Krähenruf](#zauber-22) | Krähenruf | Dämonologie | Hexe | MU/CH/CH | 13 | nur im Kampf | Held/Gegner | nein | umgesetzt |
| 23 | [Skelettarius Kryptaduft](#zauber-23) | Skelettarius | Dämonologie | Magier | MU/MU/CH | 15 | nur im Kampf | Gegner | nein | umgesetzt |
| 24 | [Elementare beschwören](#zauber-24) | Elementare | Elementar | Druide | MU/KL/CH | variabel | nur im Kampf | Feld | nein | umgesetzt (Beschwörung) |
| 25 | [Nihilatio Gravitas](#zauber-25) | Nihilatio | Elementar | Magier | KL/KK/KK | variabel | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 26 | [Solidirid Farbenspiel](#zauber-26) | Solidirid | Elementar | Firnelf | IN/GE/KK | variabel | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 27 | [Axxeleratus Blitzgeschwind](#zauber-27) | Axxeleratus | Bewegung | Waldelf | KL/GE/KK | 7 | nur im Kampf | Held | nein | umgesetzt |
| 28 | [Foramen Foraminor](#zauber-28) | Foramen | Bewegung | Magier | KL/KL/FF | 6 | nur außerhalb des Kampfes | – | nein | nur im Schloss-/Truhenmenü |
| 29 | [Motoricus Motilitich](#zauber-29) | Motoricus | Bewegung | Magier | KL/FF/KK | variabel | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 30 | [Spurlos trittlos fährtenlos](#zauber-30) | Spurlos | Bewegung | Waldelf | IN/GE/GE | 7 | nur außerhalb des Kampfes | – | nein | nur Meldung (kostet AE) |
| 31 | [Transversalis Teleport](#zauber-31) | Transversalis | Bewegung | Magier | KL/KL/KK | variabel | nur außerhalb des Kampfes | – | nein | umgesetzt (nur Dungeon) |
| 32 | [Über Eis und über Schnee](#zauber-32) | Über Eis | Bewegung | Firnelf | KL/GE/KK | 5 | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 33 | [Balsam Salabunde](#zauber-33) | Balsam | Heilung | Auelf | KL/IN/CH | variabel | im Kampf und außerhalb | Held | nein | umgesetzt |
| 34 | [Hexenspeichel](#zauber-34) | Hexenspeichel | Heilung | Hexe | IN/CH/FF | variabel | im Kampf und außerhalb | Held | nein | umgesetzt |
| 35 | [Klarum Purum Kräutersud](#zauber-35) | Klarum Purum | Heilung | Magier | KL/KL/CH | variabel | im Kampf und außerhalb | Held | nein | umgesetzt |
| 36 | [Ruhe Körper, ruhe Geist](#zauber-36) | Ruhe Körper | Heilung | Firnelf | KL/CH/KK | 7 | nur außerhalb des Kampfes | Held | nein | umgesetzt |
| 37 | [Tiere besprechen](#zauber-37) | Tiere heilen | Heilung | Hexe | MU/IN/CH | variabel | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 38 | [Adleraug und Luchsenohr](#zauber-38) | Adleraug | Hellsicht | Auelf | KL/IN/FF | 5 | im Kampf und außerhalb | – | nein | umgesetzt |
| 39 | [Analüs Arcanstruktur](#zauber-39) | Analüs | Hellsicht | Magier | KL/KL/IN | 10 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 40 | [Eigenschaften seid gelesen](#zauber-40) | Eigenschaften | Hellsicht | Auelf | KL/IN/CH | 7 | nur im Kampf | Gegner | ja | umgesetzt |
| 41 | [Exposami Creatur](#zauber-41) | Exposami | Hellsicht | Waldelf | KL/KL/IN | 5 | nur im Kampf | – | nein | umgesetzt |
| 42 | [Odem Arcanum](#zauber-42) | Odem Arcanum | Hellsicht | Auelf | KL/IN/CH | 5 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 43 | [Penetrizzel Holz und Stein](#zauber-43) | Penetrizzel | Hellsicht | Magier | KL/KL/KK | 5 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 44 | [Sensibar wahr und klar](#zauber-44) | Sensibar | Hellsicht | Auelf | KL/IN/CH | 5 | nur außerhalb des Kampfes | – | ja | nur mit NSC |
| 45 | [Chamaelioni Mimikry](#zauber-45) | Chamaelioni | Illusion | Waldelf | IN/CH/GE | 5 | nur im Kampf | – | nein | umgesetzt |
| 46 | [Duplicatus Doppelpein](#zauber-46) | Duplicatus | Illusion | Magier | KL/CH/GE | 8 | nur im Kampf | Held | nein | umgesetzt |
| 47 | [Harmlose Gestalt](#zauber-47) | Harmlos | Illusion | Hexe | KL/CH/GE | 6 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 48 | [Hexenknoten](#zauber-48) | Hexenknoten | Illusion | Hexe | KL/IN/CH | 4 | nur im Kampf | Feld | nein | umgesetzt |
| 49 | [Blitz dich find](#zauber-49) | Blitz | Kampf | Waldelf | KL/IN/GE | 5 | nur im Kampf | Held/Gegner | nein | umgesetzt (ALLES mit Probe) |
| 50 | [Ecliptifactus](#zauber-50) | Ecliptifactus | Kampf | Magier | MU/KL/KK | variabel | nur im Kampf | – | nein | umgesetzt |
| 51 | [Eisenrost und grüner Span](#zauber-51) | Eisenrost | Kampf | Magier | KL/CH/GE | 5 | nur im Kampf | Held/Gegner | nein | umgesetzt |
| 52 | [Fulminictus Donnerkeil](#zauber-52) | Fulminictus | Kampf | Auelf | KL/GE/KK | variabel | nur im Kampf | Held/Gegner | nein | umgesetzt |
| 53 | [Ignifaxius Flammenstrahl](#zauber-53) | Ignifaxius | Kampf | Magier | KL/GE/FF | variabel | nur im Kampf | Held/Gegner | nein | umgesetzt |
| 54 | [Plumbumbarum und Narretei](#zauber-54) | Plumbumbarum | Kampf | Magier | CH/GE/KK | 5 | nur im Kampf | Held/Gegner | ja | umgesetzt |
| 55 | [Radau](#zauber-55) | Radau | Kampf | Hexe | MU/IN/CH | 4 | nur im Kampf | Held/Gegner | nein | nur mit Hexenbesen |
| 56 | [Saft, Kraft, Monstermacht](#zauber-56) | Saft Kraft | Kampf | Magier | MU/IN/CH | variabel | nur im Kampf | Held | nein | umgesetzt |
| 57 | [Scharfes Auge und sichre Hand](#zauber-57) | Scharfes Auge | Kampf | Waldelf | IN/GE/FF | 5 | nur im Kampf | Held | nein | umgesetzt |
| 58 | [Hexenblick](#zauber-58) | Hexenblick | Verständigung | Hexe | IN/IN/CH | 2 | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 59 | [Nekropathia modernd Leich](#zauber-59) | Nekropathia | Verständigung | Magier | MU/KL/CH | 11 | nur außerhalb des Kampfes | – | nein | umgesetzt (nur Text) |
| 60 | [Adler, Wolf und Hammerhai](#zauber-60) | Adler, Wolf | Verwandlung | Waldelf | MU/IN/GE | 7 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 61 | [Arcano Psychostabilis](#zauber-61) | Arcano | Verwandlung | Magier | MU/KL/CH | 7 | nur im Kampf | Held | nein | umgesetzt |
| 62 | [Armatrutz](#zauber-62) | Armatrutz | Verwandlung | Auelf | IN/GE/KK | variabel | nur im Kampf | – | nein | umgesetzt |
| 63 | [Charisma steigern](#zauber-63) | CH steigern | Verwandlung | Magier | KL/CH/CH | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 64 | [Feuerbann](#zauber-64) | Feuerbann | Verwandlung | Hexe | MU/MU/KK | 7 | im Kampf und außerhalb | – | nein | umgesetzt |
| 65 | [Fingerfertigkeit steigern](#zauber-65) | FF steigern | Verwandlung | Waldelf | KL/CH/FF | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 66 | [Gewandtheit steigern](#zauber-66) | GE steigern | Verwandlung | Auelf | KL/CH/GE | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 67 | [Intuition steigern](#zauber-67) | IN steigern | Verwandlung | Firnelf | KL/IN/CH | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 68 | [Körperkraft steigern](#zauber-68) | KK steigern | Verwandlung | Firnelf | KL/CH/KK | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 69 | [Klugheit steigern](#zauber-69) | KL steigern | Verwandlung | Magier | KL/KL/CH | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 70 | [Mut steigern](#zauber-70) | MU steigern | Verwandlung | Firnelf | MU/KL/CH | 7 | im Kampf und außerhalb | Held | nein | umgesetzt |
| 71 | [Mutabili Hybridil](#zauber-71) | Mutabili | Verwandlung | Magier | KL/GE/KK | variabel | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 72 | [Paralü Paralein](#zauber-72) | Paralü | Verwandlung | Magier | IN/CH/KK | 13 | nur im Kampf | Held/Gegner | ja | umgesetzt |
| 73 | [Salander Mutanderer](#zauber-73) | Salander | Verwandlung | Magier | KL/IN/CH | variabel | nur im Kampf | Gegner | ja | umgesetzt |
| 74 | [In See und Fluss](#zauber-74) | See und Fluss | Verwandlung | Auelf | MU/KL/KK | variabel | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 75 | [Visibili Vanitar](#zauber-75) | Visibili | Verwandlung | Auelf | KL/KL/GE | variabel | nur außerhalb des Kampfes | – | nein | umgesetzt (Fix 377) |
| 76 | [Abvenenum Pest und Galle](#zauber-76) | Abvenenum | Veränderung | Waldelf | KL/KL/FF | 5 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 77 | [Aeolitus Windgebraus](#zauber-77) | Aeolitus | Veränderung | Firnelf | KL/CH/KK | 5 | nur außerhalb des Kampfes | – | nein | nur Meldung (kostet AE) |
| 78 | [Brenne toter Stoff!](#zauber-78) | Brenne | Veränderung | Magier | MU/KL/KK | variabel | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 79 | [Claudibus Clavistibor](#zauber-79) | Claudibus | Veränderung | Magier | KL/FF/KK | variabel | nur außerhalb des Kampfes | – | nein | nur im Schlossmenü |
| 80 | [Dunkelheit](#zauber-80) | Dunkelheit | Veränderung | Druide | KL/KL/FF | 3 | nur im Kampf | – | nein | umgesetzt |
| 81 | [Weiches erstarre!](#zauber-81) | Erstarre | Veränderung | Magier | MU/KL/KK | variabel | nur außerhalb des Kampfes | – | nein | ohne Wirkung |
| 82 | [Flim Flam Funkel](#zauber-82) | Flim Flam | Veränderung | Firnelf | KL/KL/FF | 1 | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 83 | [Hartes schmelze!](#zauber-83) | Schmelze | Veränderung | Magier | MU/KL/KK | variabel | nur außerhalb des Kampfes | – | nein | nur in Dungeon 1 |
| 84 | [Silentium Silentille](#zauber-84) | Silentium | Veränderung | Auelf | KL/KL/CH | variabel | nur außerhalb des Kampfes | – | nein | umgesetzt |
| 85 | [Sturmgebrüll besänft'ge dich](#zauber-85) | Sturmgebrüll | Veränderung | Firnelf | KL/CH/KK | 5 | nur außerhalb des Kampfes | – | nein | ohne Wirkung |

---

## 3. Alle 85 Heldenzauber im Detail

### Gruppe Antimagie

<a id="zauber-1"></a>
#### 1. Beherrschung brechen (`SP_BEHERRSCHUNG_BRECHEN`)

- **Im Code:** Zauber-ID 1 (`SP_BEHERRSCHUNG_BRECHEN`, Menüname „Beherrschung“). Gruppe Antimagie, Herkunft Druide. Probe auf KL/IN/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 0 (Antimagie, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. Auf sich selbst: kostenlos abgebrochen. Ist das Ziel nicht abtrünnig (nicht von einem Gegner per Böser Blick übernommen), kostenloser Abbruch mit Meldung. Sonst kostet der Zauber zufällig 8, 12, 16 oder 20 AE (W(2..5) × 4); reicht die AE nicht, misslingt er mit der Hälfte dieser Kosten. Gelingt er, ist der Held wieder frei.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_beherrschung_brechen`
- **Deutung der KI:** Das Gegenmittel, wenn ein gegnerischer Druide oder Gorah einen Helden mit Böser Blick übernommen hat.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-2"></a>
#### 2. Destructibo Arcanitas (`SP_DESTRUCTIBO`)

- **Im Code:** Zauber-ID 2 (`SP_DESTRUCTIBO`, Menüname „Destructibo“). Gruppe Antimagie, Herkunft Magier. Probe auf KL/IN/FF. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 0 (Antimagie, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Der Zaubernde wählt einen Gegenstand im eigenen Gepäck. Lässt er sich ablegen, wird er vernichtet und der Zauber kostet zufällig 5–50 AE. Lässt er sich nicht ablegen (z. B. Questgegenstand), kommt eine Meldung, und der Zauber kostet nichts (der Tabellenwert −1 wird nicht abgezogen). Der Zweig für einen Einsatz „auf ein Ereignis hin“ (Merker `g_spell_event`) ist im Original nie aktiv, weil kein Programmteil den Merker setzt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_destructibo`
- **Deutung der KI:** Ein teures Mittel, um Gegenstände loszuwerden, die man nicht einfach ablegen kann – mehr nicht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-3"></a>
#### 3. Gardianum Paradei (`SP_GARDIANUM`)

- **Im Code:** Zauber-ID 3 (`SP_GARDIANUM`, Menüname „Gardianum“). Gruppe Antimagie, Herkunft Magier. Probe auf IN/CH/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 0 (Antimagie, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Der Zaubernde gibt ein, wie viele AE in den Schutzschirm fließen sollen, dann folgt die Probe (eigene Probe im Handler). Gelingt sie, kostet der Zauber genau diese AE, und der Schirm des Zaubernden wächst um AE + Stufe. Misslingt sie: halbe eingegebene AE. Im Original wird der Schirmwert nirgends gelesen und nach dem Kampf auf 0 gesetzt – der Zauber wirkt nicht. Mit Fix 378 (W) fängt der Schirm Schaden aus gegnerischem Fulminictus und Ignifaxius ab, bis er verbraucht ist; wird ein Ignifaxius ganz abgefangen, entfallen auch RS-Verlust und AT/PA-Abzug.
- **Fixes:** 378 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_gardianum`, `Quelle/Overlays/OVL194.CPP:fix_gardianum`, `Quelle/Overlays/OVL080.CPP`
- **Deutung der KI:** Im Original reine AE-Verschwendung; erst mit dem Fanpatch ein Schutz gegen die beiden Schadenszauber der Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-4"></a>
#### 4. Illusionen zerstören (`SP_ILLUSIONEN_ZERSTOEREN`)

- **Im Code:** Zauber-ID 4 (`SP_ILLUSIONEN_ZERSTOEREN`, Menüname „Illusionen“). Gruppe Antimagie, Herkunft Magier. Probe auf KL/IN/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: ein Gegner, Fernzauber (Reichweite 99) im Kampf. Steigerung: Hauszauber der Akademie 0 (Antimagie, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Gegner. Ist er eine Illusion, kostet der Zauber 2 × (Stufe des Gegners − Stufe des Zaubernden) AE, mindestens 5; bei genug AE verschwindet die Illusion, sonst Fehlschlag mit allen AE. Ist er keine Illusion: Meldung, 2 AE. Im ganzen Quelltext setzt aber kein Programmteil das Illusions-Merkmal eines Gegners, und MONSTER.DAT enthält es nicht – der Zauber trifft im Spiel also immer auf „keine Illusion“ und kostet 2 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_illusionen_zerstoeren`
- **Deutung der KI:** Sieht so aus, als gäbe es in Sternenschweif keine Illusions-Gegner; der Zauber ist dann nutzlos.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-5"></a>
#### 5. Verwandlung beenden (`SP_VERWANDLUNG_BEENDEN`)

- **Im Code:** Zauber-ID 5 (`SP_VERWANDLUNG_BEENDEN`, Menüname „Verwandlung“). Gruppe Antimagie, Herkunft Hexe. Probe auf MU/KL/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 0 (Antimagie, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. Ist er versteinert, kostet der Zauber 5–50 AE (W10 × 5); reicht die AE nicht, misslingt er und verbraucht alle AE. Im Sonderkampf gegen Arkandor (Kampf 0x493) gelingt er bei einem versteinerten NSC nie (alle AE weg). Gelingt er, ist die Versteinerung aufgehoben. Der Zweig für „verwandelte“ Helden (Eigenschaften je +1 zurück) ist im Original unerreichbar, weil kein Programmteil einen Helden verwandelt. Sonst: kostenloser Abbruch mit Meldung.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_verwandlung_beenden`, `Quelle/Overlays/OVL174.CPP`
- **Deutung der KI:** Wichtig, weil eine Versteinerung (Paralü der Gegner) nach dem Kampf bestehen bleibt; außer diesem Zauber hilft nur ein Heiler.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Beherrschung

<a id="zauber-6"></a>
#### 6. Band und Fessel (`SP_BAND_UND_FESSEL`)

- **Im Code:** Zauber-ID 6 (`SP_BAND_UND_FESSEL`, Menüname „Band und Fessel“). Gruppe Beherrschung, Herkunft Waldelf. Probe auf KL/CH/KK, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 12 (misslungene Probe: 6). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Berührung (Nachbarfeld) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Wirkung im Handler: Ziel Gegner: Skelette (Gegner mit Kampfgrafik 0x19 oder 0x3f: Skelett Gegnertyp 6/33/116, Skelettkrieger 93) sind immun, der Zauber misslingt (halbe Kosten); sonst ist er gefesselt (AT −2, PA −2, löst sich je Runde mit Rundenzahl + 5 %, höchstens 50 %). Ziel Held (nicht der Zaubernde selbst): gefesselt. Im Sonderkampf gegen Arkandor misslingt der Zauber gegen den Gegner immer (`g_spells_no_sfight`).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_band_und_fessel`, `Quelle/Overlays/OVL128.CPP:fight_enemy_turn`
- **Deutung der KI:** Brauchbar gegen starke Einzelgegner, nutzlos gegen Skelette.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-7"></a>
#### 7. Bannbaladin (`SP_BANNBALADIN`)

- **Im Code:** Zauber-ID 7 (`SP_BANNBALADIN`, Menüname „Bannbaladin“). Gruppe Beherrschung, Herkunft Auelf. Probe auf IN/CH/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 8 (misslungene Probe: 4). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 1 (Beherrschung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Gegner. Tiere: kostenloser Abbruch mit Meldung. Skelette: misslingt (halbe Kosten); nur in einer Sondersituation (Kampfende-Merker 6) beendet er dort den Kampf und besänftigt das Ziel – unklar, wo dieser Merker gesetzt wird. Sonst ist der Gegner besänftigt: er handelt nicht mehr, der Zustand löst sich je Runde mit Rundenzahl + 5 % (höchstens 50 %).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_bannbaladin`
- **Deutung der KI:** Nimmt einen menschlichen Gegner für ein paar Runden aus dem Kampf.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-8"></a>
#### 8. Böser Blick (`SP_BOESER_BLICK`)

- **Im Code:** Zauber-ID 8 (`SP_BOESER_BLICK`, Menüname „Böser Blick“). Gruppe Beherrschung, Herkunft Druide. Probe auf MU/CH/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 8 (misslungene Probe: 4). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Wirkung im Handler: Ziel: ein Gegner. Skelette: misslingt. Der Handler würfelt selbst eine zweite Probe und übergibt dabei Zuschlag + MR des Gegners an `test_spell`, das wegen der MR-Spalte die MR noch einmal aufschlägt – die MR zählt also doppelt. Gelingt sie, kämpft der Gegner auf der Seite der Helden (zwei Angriffe je Runde); die Übernahme endet je Runde mit Rundenzahl + 2 % (höchstens 50 %).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL233.CPP:Cast::spell_boeser_blick`
- **Deutung der KI:** Sieht nach einem Originalfehler aus: Gegen Gegner mit hoher MR ist der Zauber deutlich schwerer als die Tabelle vermuten lässt. Kein Fix im Patch.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-9"></a>
#### 9. Große Gier (`SP_GROSSE_GIER`)

- **Im Code:** Zauber-ID 9 (`SP_GROSSE_GIER`, Menüname „Grosse Gier“). Gruppe Beherrschung, Herkunft Hexe. Probe auf KL/IN/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 8 (misslungene Probe: 4). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Wirkung im Handler: Ziel: ein Gegner. Tiere: kostenloser Abbruch. Sonst ist der Gegner verängstigt und flieht. (Ein Zweig für einen Helden als Ziel existiert, ist über die Zielart „Gegner“ aber nicht erreichbar.) Keine Skelett-Ausnahme.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_grosse_gier`
- **Deutung der KI:** Ein billiger Weg, einen menschlichen Gegner zur Flucht zu treiben; wirkt anders als in der Schicksalsklinge.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-10"></a>
#### 10. Große Verwirrung (`SP_GROSSE_VERWIRRUNG`)

- **Im Code:** Zauber-ID 10 (`SP_GROSSE_VERWIRRUNG`, Menüname „Gr. Verwirrung“). Gruppe Beherrschung, Herkunft Druide. Probe auf KL/KL/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 8 (misslungene Probe: 4). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Wirkung im Handler: Ziel: ein Gegner. Skelette (Gegner mit Kampfgrafik 0x19 oder 0x3f: Skelett Gegnertyp 6/33/116, Skelettkrieger 93) sind immun, der Zauber misslingt (halbe Kosten). Sonst AT −2 und PA −2 für den Rest des Kampfes (nicht unter 0).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_grosse_verwirrung`
- **Deutung der KI:** Kleiner, dauerhafter Abzug.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-11"></a>
#### 11. Herr über das Tierreich (`SP_HERR_UEBER_DAS_TIERREICH`)

- **Im Code:** Zauber-ID 11 (`SP_HERR_UEBER_DAS_TIERREICH`, Menüname „Herr der Tiere“). Gruppe Beherrschung, Herkunft Druide. Probe auf MU/MU/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ziel: ein Gegner. Nur Tiere (Merkmal in MONSTER.DAT), sonst kostenloser Abbruch. Kosten = Abenteuerpunkte, die das Tier beim Sieg bringt (Feld `first_ap`); reicht die AE nicht, misslingt der Zauber und verbraucht alle AE. Bei Erfolg ist das Tier besänftigt (handelt nicht mehr, löst sich je Runde mit Rundenzahl + 5 %, höchstens 50 %).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_herr_ueber_das_tierreich`
- **Deutung der KI:** Gegen schwache Tiere billig, gegen starke teuer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-12"></a>
#### 12. Horriphobus (`SP_HORRIPHOBUS`)

- **Im Code:** Zauber-ID 12 (`SP_HORRIPHOBUS`, Menüname „Horriphobus“). Gruppe Beherrschung, Herkunft Magier. Probe auf MU/IN/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 1 (Beherrschung, Startbonus +4) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Gegner. Skelette (Gegner mit Kampfgrafik 0x19 oder 0x3f: Skelett Gegnertyp 6/33/116, Skelettkrieger 93) sind immun, der Zauber misslingt (halbe Kosten). Magische Gegner (MONSTER.DAT-Merkmal „magisch“: Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe) sind ebenfalls immun (misslingt). Sonst ist der Gegner verängstigt und flieht; eine Übernahme durch Böser Blick endet dabei.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_horriphobus`
- **Deutung der KI:** Gut gegen menschliche Gegner und Tiere.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-13"></a>
#### 13. Magischer Raub (`SP_MAGISCHER_RAUB`)

- **Im Code:** Zauber-ID 13 (`SP_MAGISCHER_RAUB`, Menüname „Magischer Raub“). Gruppe Beherrschung, Herkunft Druide. Probe auf MU/KL/KK. AE-Kosten laut Tabelle: 6 (misslungene Probe: 3). Einsatz: nur außerhalb des Kampfes. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ziel: ein anderer Held. Kostenloser Abbruch, wenn es der Zaubernde selbst ist, das Ziel weniger als 7 AE hat oder der Zaubernde schon volle AE hat. Sonst gibt der Spieler 7 bis (AE des Ziels bzw. fehlende AE des Zaubernden) ein; diese AE wandern vom Ziel zum Zaubernden. Der Zauber selbst kostet dazu die Tabellenkosten von 6 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_magischer_raub`
- **Deutung der KI:** Umverteilen von AE in der Gruppe, mit 6 AE Verlust.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-14"></a>
#### 14. Respondami Veritar (`SP_RESPONDAMI`)

- **Im Code:** Zauber-ID 14 (`SP_RESPONDAMI`, Menüname „Respondami“). Gruppe Beherrschung, Herkunft Magier. Probe auf KL/IN/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 1 (Beherrschung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ist ein NSC in der Gruppe, erscheint ein fester Text je NSC (seine „wahre Antwort“), Kosten 5 AE. Ohne NSC: Meldung, keine Kosten. Die Tabelle setzt die MR-Spalte, Ziel ist aber der Zaubernde selbst – die Probe wird dadurch um die eigene MR erschwert.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_respondami`
- **Deutung der KI:** Ein Gag für die NSC; die eigene MR als Zuschlag wirkt wie ein Tabellenfehler.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-15"></a>
#### 15. Sanftmut (`SP_SANFTMUT`)

- **Im Code:** Zauber-ID 15 (`SP_SANFTMUT`, Menüname „Sanftmut“). Gruppe Beherrschung, Herkunft Hexe. Probe auf MU/CH/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ruft denselben Handler wie Herr über das Tierreich auf: nur Tiere, Kosten = AP-Wert des Tiers, sonst gleich. Außerhalb des Zaubermenüs wird Sanftmut an drei Stellen direkt geprüft: beim Tollwut-Anfall eines Helden (mindestens 15 AE, Kosten 15; die Abfrage wertet jedes Ergebnis ungleich 0 als Erfolg, also auch eine misslungene Probe), bei einem verängstigten Helden in einem Dungeon-Ereignis (Kosten 6; geprüft werden AE und Probe aber beim festsitzenden Helden statt beim gewählten Zauberkundigen) – beides mit Zuschlag 0.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_sanftmut`, `Quelle/Overlays/OVL082.CPP:rabies_effect`, `Quelle/Overlays/OVL129.CPP:dragon_claw`
- **Deutung der KI:** Die beiden Sonderabfragen sehen nach Originalfehlern aus (Erfolg fast immer bzw. falscher Held geprüft); im Patch nicht behoben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-16"></a>
#### 16. Somnigravis Tausendschlaf (`SP_SOMNIGRAVIS`)

- **Im Code:** Zauber-ID 16 (`SP_SOMNIGRAVIS`, Menüname „Somnigravis“). Gruppe Beherrschung, Herkunft Waldelf. Probe auf KL/CH/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 8 (misslungene Probe: 4). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 1 (Beherrschung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel Gegner: Skelette (Gegner mit Kampfgrafik 0x19 oder 0x3f: Skelett Gegnertyp 6/33/116, Skelettkrieger 93) sind immun, der Zauber misslingt (halbe Kosten); sonst schläft er (wacht je Runde mit Rundenzahl + 10 % auf, höchstens 50 %). Ziel Held (nicht selbst): schläft (wacht je Runde zu 75 % auf).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_somnigravis`
- **Deutung der KI:** Fernzauber, gut gegen gefährliche Einzelgegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-17"></a>
#### 17. Zwingtanz (`SP_ZWINGTANZ`)

- **Im Code:** Zauber-ID 17 (`SP_ZWINGTANZ`, Menüname „Zwingtanz“). Gruppe Beherrschung, Herkunft Druide. Probe auf MU/KL/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 6 (misslungene Probe: 3). Einsatz: nur im Kampf. Ziel: ein Gegner, Fernzauber (Reichweite 99) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Wirkung im Handler: Ziel: ein Gegner. Skelette (Gegner mit Kampfgrafik 0x19 oder 0x3f: Skelett Gegnertyp 6/33/116, Skelettkrieger 93) sind immun, der Zauber misslingt (halbe Kosten). Sonst tanzt er: AT −5, PA −5, löst sich je Runde mit Rundenzahl + 5 % (höchstens 50 %).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_zwingtanz`
- **Deutung der KI:** Starker Abzug, solange er hält.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Dämonologie

<a id="zauber-18"></a>
#### 18. Furor Blut und Sulphurdampf (`SP_FUROR_BLUT`)

- **Im Code:** Zauber-ID 18 (`SP_FUROR_BLUT`, Menüname „Furor Blut“). Gruppe Dämonologie, Herkunft Magier. Probe auf MU/MU/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: freies Feld im Kampf, Berührung (Nachbarfeld) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 2 (Dämonologie/Elementar, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein freies Feld. Nur mit mindestens 13 AE und weniger als 20 Gegnern im Kampf (sonst Fehlschlag, 13 AE). Gewürfelt wird W2 (1 → Heshthot Gegnertyp 4, 2 → Heshthot Gegnertyp 17). Erste Probe mit Zuschlag W2 + 4: gelingt sie und auch eine zweite mit W2 − 2, erscheint der Dämon auf Seite der Helden (33 AE; reicht die AE nicht, Fehlschlag mit 13 AE). Gelingt nur die erste: bei W6 1–3 Fehlschlag (13 AE), bei 4–6 erscheint der Dämon als Feind (13 AE). Misslingt schon die erste: bei W6 1–4 Fehlschlag (7 AE), bei 5–6 erscheint ein Zant als Feind (13 AE). Im Sonderkampf gegen Arkandor misslingt er immer.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_furor_blut`, `Quelle/Overlays/OVL137.CPP:fig_hero_spell_hit_seq`
- **Deutung der KI:** Riskant: In vielen Fällen kämpft der beschworene Dämon gegen die Gruppe.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-19"></a>
#### 19. Geister austreiben (`SP_GEISTER_AUSTREIBEN`)

- **Im Code:** Zauber-ID 19 (`SP_GEISTER_AUSTREIBEN`, Menüname „Geister bannen“). Gruppe Dämonologie, Herkunft Druide. Probe auf MU/MU/CH. AE-Kosten laut Tabelle: 13 (misslungene Probe: 6). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 2 (Dämonologie/Elementar, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur im Phex-Tempel (Dungeon 5), solange der Poltergeist erschienen ist (Merker 1): Der Merker wird auf 3 gesetzt, beim nächsten Takt löst sich der Geist auf, Helm und Schild des Phex bleiben bei der Gruppe; Kosten 13 AE. Sonst: Meldung, keine Kosten.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_geister_austreiben`, `Quelle/Overlays/OVL204.CPP:dng05_poltergeist`
- **Deutung der KI:** Der Schlüssel zum Poltergeist im Phex-Tempel – sonst holt er nach 2000 Takten Phexenhelm und Phexenschild zurück.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-20"></a>
#### 20. Geister beschwören (`SP_GEISTER_BESCHWOEREN`)

- **Im Code:** Zauber-ID 20 (`SP_GEISTER_BESCHWOEREN`, Menüname „Geister rufen“). Gruppe Dämonologie, Herkunft Druide. Probe auf MU/MU/CH. AE-Kosten laut Tabelle: 11 (misslungene Probe: 5). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Nur eine Meldung, keine Kosten. Der Zweig „auf ein Ereignis hin“ ist im Original nie aktiv (Merker `g_spell_event` wird nie gesetzt).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_geister_beschwoeren`
- **Deutung der KI:** Im Spiel nicht nutzbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-21"></a>
#### 21. Heptagon und Krötenei (`SP_HEPTAGON`)

- **Im Code:** Zauber-ID 21 (`SP_HEPTAGON`, Menüname „Heptagon“). Gruppe Dämonologie, Herkunft Magier. Probe auf MU/MU/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: freies Feld im Kampf, Berührung (Nachbarfeld) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 2 (Dämonologie/Elementar, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein freies Feld. Mindestens 13 AE und weniger als 20 Gegner nötig (sonst Fehlschlag, 13 AE). Erste Probe +6: gelingt sie und eine zweite mit ±0, erscheint ein Zant auf Seite der Helden (37 AE; reicht die AE nicht, Fehlschlag 13 AE). Gelingt nur die erste: W6 1–3 Fehlschlag (13 AE), 4–6 Zant als Feind (13 AE). Misslingt die erste: W6 1–3 Fehlschlag (13 AE), 4–5 Zant als Feind (13 AE), 6 Patzer: Fehlschlag mit 26 AE, Heptagon-Wert −5 (höchstens bis −18) und dauerhaft 2–40 AE weniger Grundwert. Im Sonderkampf gegen Arkandor misslingt er immer. Das Buch (Gegenstand 246) hebt den Heptagon-Wert beim Lesen um 2.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_heptagon`, `Quelle/Overlays/OVL252.CPP:ItemUse::read_heptagon_book`
- **Deutung der KI:** Mächtig, aber mit echtem Risiko bis zum dauerhaften AE-Verlust.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-22"></a>
#### 22. Krähenruf (`SP_KRAEHENRUF`)

- **Im Code:** Zauber-ID 22 (`SP_KRAEHENRUF`, Menüname „Krähenruf“). Gruppe Dämonologie, Herkunft Hexe. Probe auf MU/CH/CH. AE-Kosten laut Tabelle: 13 (misslungene Probe: 6). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Wirkung im Handler: Ziel: Held oder Gegner (nicht der Zaubernde). Stufe + 2 Krähen; jede trifft, wenn ein W20 höchstens 8 zeigt und ein zweiter W20 über der Parade des Ziels liegt. Schaden: 1 + Zahl der Treffer, direkt von der LE (ohne RS). Kosten: Tabellenwert 13 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_kraehenruf`
- **Deutung der KI:** Wenig Schaden für 13 AE.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-23"></a>
#### 23. Skelettarius Kryptaduft (`SP_SKELETTARIUS`)

- **Im Code:** Zauber-ID 23 (`SP_SKELETTARIUS`, Menüname „Skelettarius“). Gruppe Dämonologie, Herkunft Magier. Probe auf MU/MU/CH. AE-Kosten laut Tabelle: 15 (misslungene Probe: 7). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 2 (Dämonologie/Elementar, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein toter Gegner (nicht tot: kostenloser Abbruch). Er erhebt sich als Zombie (Gegnertyp 16) und kämpft für die Helden. Kosten 15 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_skelettarius`
- **Deutung der KI:** Brauchbar in längeren Kämpfen.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Elementar

<a id="zauber-24"></a>
#### 24. Elementare beschwören (`SP_ELEMENTARE_BESCHWOEREN`)

- **Im Code:** Zauber-ID 24 (`SP_ELEMENTARE_BESCHWOEREN`, Menüname „Elementare“). Gruppe Elementar, Herkunft Druide. Probe auf MU/KL/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: freies Feld im Kampf, Berührung (Nachbarfeld) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 2 (Dämonologie/Elementar, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein freies Feld. Mindestens 13 AE und weniger als 20 Gegner nötig. Probe +2: gelingt sie, erscheint ein Feuergeist (Gegnertyp 82) auf Seite der Helden, Kosten 18 AE (reicht die AE nicht: Fehlschlag 13 AE); misslingt sie: 13 AE. Im Sonderkampf gegen Arkandor misslingt er immer.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_elementare_beschwoeren`
- **Deutung der KI:** Die sicherste der drei Beschwörungen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-25"></a>
#### 25. Nihilatio Gravitas (`SP_NIHILATIO_GRAVITAS`)

- **Im Code:** Zauber-ID 25 (`SP_NIHILATIO_GRAVITAS`, Menüname „Nihilatio“). Gruppe Elementar, Herkunft Magier. Probe auf KL/KK/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Wirkung im Handler: Der Zaubernde wählt eine Stufe, dann Probe. Gelingt sie, kostet der Zauber 5 × Stufe AE, und die Stufe wird in `g_spell_level` gemerkt – diese Variable liest aber kein Programmteil. Misslingt sie: 5 × Stufe / 2. Höchststufe im Original: das GRÖSSERE von Heldenstufe und AE/5, die Kosten können also die AE übersteigen; mit Fix 166 (W) das kleinere.
- **Fixes:** 166 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_nihilatio_gravitas`
- **Deutung der KI:** Sieht so aus, als habe der Zauber in Sternenschweif keine Wirkung; er kostet nur AE.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-26"></a>
#### 26. Solidirid Farbenspiel (`SP_SOLIDIRID`)

- **Im Code:** Zauber-ID 26 (`SP_SOLIDIRID`, Menüname „Solidirid“). Gruppe Elementar, Herkunft Firnelf. Probe auf IN/GE/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Wirkung im Handler: Stufe wählbar bis AE/2, dann Probe. Gelingt sie: 2 × Stufe AE, Stufe wird in `g_spell_level` gemerkt (nirgends gelesen). Misslingt sie: Stufe AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL234.CPP:spell_solidirid`
- **Deutung der KI:** Ohne erkennbare Wirkung.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Bewegung

<a id="zauber-27"></a>
#### 27. Axxeleratus Blitzgeschwind (`SP_AXXELERATUS`)

- **Im Code:** Zauber-ID 27 (`SP_AXXELERATUS`, Menüname „Axxeleratus“). Gruppe Bewegung, Herkunft Waldelf. Probe auf KL/GE/KK. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur im Kampf. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 3 (Bewegung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. Ist er schon beschleunigt: kostenloser Abbruch. Sonst für 10 Kampfrunden (90 Ticks) AT +2 und PA +2 (aktuelle Waffenart), +4 Bewegungspunkte und zwei Aktionen je Runde.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_axxeleratus`, `Quelle/Overlays/OVL077.C`, `Quelle/Overlays/OVL080.CPP`
- **Deutung der KI:** Sehr stark für Nahkämpfer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-28"></a>
#### 28. Foramen Foraminor (`SP_FORAMEN`)

- **Im Code:** Zauber-ID 28 (`SP_FORAMEN`, Menüname „Foramen“). Gruppe Bewegung, Herkunft Magier. Probe auf KL/KL/FF. AE-Kosten laut Tabelle: 6 (misslungene Probe: 3). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 3 (Bewegung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Über das Zaubermenü: nur Meldung, keine Kosten. Wirksam ist Foramen nur im Menü einer verschlossenen Tür (Schloss) oder Truhe: ein Zauberkundiger mit mindestens 6 AE würfelt `test_spell` mit dem Zauberzuschlag des Schlosses (`g_lock_types`, 3–10); Erfolg öffnet und kostet 6 AE, Misserfolg (oder unter 6 AE) kostet 3 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_foramen`, `Quelle/Overlays/OVL108.CPP:Lock::foramen`, `Quelle/Overlays/OVL078.CPP:Chest::foramen`
- **Deutung der KI:** Der Schlüsselzauber für Türen und Truhen – aber nur aus deren Menü heraus.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-29"></a>
#### 29. Motoricus Motilitich (`SP_MOTORICUS`)

- **Im Code:** Zauber-ID 29 (`SP_MOTORICUS`, Menüname „Motoricus“). Gruppe Bewegung, Herkunft Magier. Probe auf KL/FF/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 3 (Bewegung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Meldung, keine Kosten. Der Zweig „auf ein Ereignis hin“ (5 AE) ist nie aktiv, weil `g_spell_event` nie gesetzt wird.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_motoricus`
- **Deutung der KI:** Im Spiel nicht nutzbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-30"></a>
#### 30. Spurlos trittlos fährtenlos (`SP_SPURLOS`)

- **Im Code:** Zauber-ID 30 (`SP_SPURLOS`, Menüname „Spurlos“). Gruppe Bewegung, Herkunft Waldelf. Probe auf IN/GE/GE. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). In Original und WICHTIG entfällt die Probe. Seit 1.7 nutzt ALLES die normale Probe. Steigerung: Hauszauber der Akademie 3 (Bewegung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Bei Erfolg nur Meldung, keine Spurenauswertung. Ohne Stabbonus 7 AE, bei Misserfolg 3 AE.
- **Fixes:** 386 (A)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_spurlos`
- **Deutung der KI:** In Original und WICHTIG entfällt die Probe. Seit 1.7 nutzt ALLES die normale Probe.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-31"></a>
#### 31. Transversalis Teleport (`SP_TRANSVERSALIS`)

- **Im Code:** Zauber-ID 31 (`SP_TRANSVERSALIS`, Menüname „Transversalis“). Gruppe Bewegung, Herkunft Magier. Probe auf KL/KL/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 3 (Bewegung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur in einem Dungeon (sonst kostenloser Abbruch). Gesperrt, solange der Poltergeist im Phex-Tempel die Gruppe festhält. Kosten 20 AE (sonst Fehlschlag). In der Zwergenbinge (Dungeon 10) und Ingerimms Schmiede (Dungeon 16) kommt nur eine Meldung, die 20 AE sind trotzdem weg. Sonst öffnet sich die Automap des Dungeons, und die Gruppe springt auf ein gewähltes Feld; ohne Sprung kostenloser Abbruch.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_transversalis`
- **Deutung der KI:** Dass der Zauber in zwei Dungeons 20 AE ohne Wirkung kostet, sieht nach einem Versehen aus.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-32"></a>
#### 32. Über Eis und über Schnee (`SP_UEBER_EIS`)

- **Im Code:** Zauber-ID 32 (`SP_UEBER_EIS`, Menüname „Über Eis“). Gruppe Bewegung, Herkunft Firnelf. Probe auf KL/GE/KK. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Ziel: ein Held. Dauer in Minuten wählbar (bis AE/3 × 5), Probe, Kosten Dauer/5 × 3 + 5 AE (Fehlschlag: die Hälfte einer ähnlichen Rechnung). Gesetzt wird ein Merker „über Eis“ für die gewählte Dauer – den liest aber kein Programmteil.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_ueber_eis`
- **Deutung der KI:** Kostet AE, ohne im Spiel etwas zu bewirken (kein Fix).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Heilung

<a id="zauber-33"></a>
#### 33. Balsam Salabunde (`SP_BALSAM`)

- **Im Code:** Zauber-ID 33 (`SP_BALSAM`, Menüname „Balsam“). Gruppe Heilung, Herkunft Auelf. Probe auf KL/IN/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 4 (Heilung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held (auch ein toter wird zugelassen, dann aber Abbruch). Der Spieler gibt die zu heilenden LE ein (1 bis AE); im automatischen Kampf und für NSC im Kampf die Hälfte der fehlenden LE. Kosten = geheilte LE, mindestens 7 AE; höchstens so viel, wie fehlt, und höchstens die vorhandene AE. Dann Probe (eigene im Handler); bei Erfolg Heilung, sonst halbe Kosten. Voll geheilt: kostenloser Abbruch.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_balsam`
- **Deutung der KI:** Der Standard-Heilzauber, 1 AE je LE, mindestens 7.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-34"></a>
#### 34. Hexenspeichel (`SP_HEXENSPEICHEL`)

- **Im Code:** Zauber-ID 34 (`SP_HEXENSPEICHEL`, Menüname „Hexenspeichel“). Gruppe Heilung, Herkunft Hexe. Probe auf IN/CH/FF. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Wirkung im Handler: Ziel: ein anderer Held (nicht der Zaubernde). Der Spieler gibt einen Wert ein; geheilt wird höchstens die Hälfte der Kosten, Kosten = 2 × geheilte LE. Im Original wird die AE-Obergrenze nie geprüft (die Abfrage vergleicht einen schon überschriebenen Wert): man kann bis zu AE-viele LE heilen und zahlt nur die vorhandene AE. Mit Fix 173 (W) wird die AE-Grenze richtig geprüft. Misslungene Probe: halbe Kosten.
- **Fixes:** 173 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_hexenspeichel`
- **Deutung der KI:** Im Original ein billiger Großheilzauber; mit Fix 173 so teuer wie gedacht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-35"></a>
#### 35. Klarum Purum Kräutersud (`SP_KLARUM_PURUM`)

- **Im Code:** Zauber-ID 35 (`SP_KLARUM_PURUM`, Menüname „Klarum Purum“). Gruppe Heilung, Herkunft Magier. Probe auf KL/KL/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 4 (Heilung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. Ist er nicht vergiftet: kostenloser Abbruch. Kosten = Summe der Giftpreise aller wirkenden Gifte (`g_poison_prices`: Shurinknolle 6, Arax 5, Angstgift 4, Schlafgift 5, Goldleim 5, Krötenschemel 4, Lotus 10, Kukris 12, Bannstaub 15); reicht die AE nicht, Fehlschlag mit der Hälfte. Sonst werden alle Gifte geheilt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_klarum_purum`
- **Deutung der KI:** Zuverlässige Giftheilung.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-36"></a>
#### 36. Ruhe Körper, ruhe Geist (`SP_RUHE_KOERPER`)

- **Im Code:** Zauber-ID 36 (`SP_RUHE_KOERPER`, Menüname „Ruhe Körper“). Gruppe Heilung, Herkunft Firnelf. Probe auf KL/CH/KK. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur außerhalb des Kampfes. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 4 (Heilung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. Setzt einen Zähler auf 10: Bei den nächsten 10 Regenerationen (Rast) erhält der Held zusätzlich W10 LE, die regenerierte AE verdoppelt sich, und negative Ergebnisse werden abgefangen (LE höchstens −2 statt halbiert, AE −1). Kosten 7 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_ruhe_koerper`, `Quelle/Overlays/OVL074.CPP`
- **Deutung der KI:** Lohnt vor längeren Rasten.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-37"></a>
#### 37. Tiere besprechen (`SP_TIERE_BESPRECHEN`)

- **Im Code:** Zauber-ID 37 (`SP_TIERE_BESPRECHEN`, Menüname „Tiere heilen“). Gruppe Heilung, Herkunft Hexe. Probe auf MU/IN/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Wirkung im Handler: Meldung, keine Kosten. Der Zweig mit AE-Eingabe und Probe „auf ein Ereignis hin“ ist nie aktiv (`g_spell_event` wird nie gesetzt).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_tiere_besprechen`
- **Deutung der KI:** Im Spiel nicht nutzbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Hellsicht

<a id="zauber-38"></a>
#### 38. Adleraug und Luchsenohr (`SP_ADLERAUG`)

- **Im Code:** Zauber-ID 38 (`SP_ADLERAUG`, Menüname „Adleraug“). Gruppe Hellsicht, Herkunft Auelf. Probe auf KL/IN/FF. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: im Kampf und außerhalb. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 5 (Hellsicht, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur auf den Zaubernden: Sinnesschärfe +7 für 6 Minuten (540 Ticks). Kosten 5 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_adleraug`
- **Deutung der KI:** Kurz vor einer Sinnesschärfe-Probe sprechen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-39"></a>
#### 39. Analüs Arcanstruktur (`SP_ANALUES`)

- **Im Code:** Zauber-ID 39 (`SP_ANALUES`, Menüname „Analüs“). Gruppe Hellsicht, Herkunft Magier. Probe auf KL/KL/IN. AE-Kosten laut Tabelle: 10 (misslungene Probe: 5). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 5 (Hellsicht, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Der Zaubernde wählt einen Gegenstand. Probe (bei Gegenstands- oder Gesprächseinsatz Ergebnis 99). Misslingt sie: halbe Kosten. Sonst: allgemeine Meldung, bei magischen Gegenständen „magisch“; für 48 Gegenstände gibt es einen eigenen Text, wenn das Probenergebnis (übrige Punkte) mindestens den Tabellenwert erreicht, und der Gegenstand gilt danach als erkannt. Beim Noctrux-Dokument kommt ein anderer Text, wenn der Zaubernde Verwandlung beenden beherrscht. Gegenstände mit Mindestwert: Feueramulett (2), Ring rot (3), Stirnreif silber (4), Stirnreif grün (4), Säbel (3), Amulett rot (6), Amulett grün (0), Travia-Amulett (6), Zweihänder (0), Silberschmuck (3), Speer (3), Stirnreif blau (4), Bastardschwert (4), Orknase (4), Kurzschwert (4), Sichel (6), Amulett blau (2), Amulett (0), Kettenhemd 197 (15), Kraftgürtel (7), Schwert 199 (5), Kettenhemd 197 (5, doppelter Eintrag), Anti-Krankheitselixier (15), Ring grün (5), Wurfdolch (6), Kristallkugel 70 und 264 (2), Stirnband (4), Zwergengoldschlüssel (0), Asthenilring (7), Spiegelamulett (8), Armreif rot (3), Armreif grün (3), Totenkopfgürtel (5), magischer Wasserschlauch (0), magischer Brotbeutel (0), Wein (0), Bogen und Schwert des Artherion (2), Helm 196 (10), Lederhose, Lederwams, Lederstiefel (10), Ring silber (5), Streitkolben (5), Helm 327 (5), Noctrux-Dokument (5), Schwert 340 (5). Das Hesinde-Wunder hebt den Analüs-Wert der Gruppe um 1 (4 Tage). In einem Gespräch (Dialog-Sonderfunktion) kann ein Zauberkundiger der Gruppe den Zauber mit Ergebnis 99 sprechen, wenn die Gruppenkasse mindestens 100 Heller enthält.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_analues`, `Quelle/Overlays/OVL235.CPP:g_analues_items`, `Quelle/Overlays/OVL013.CPP:talk_cast_analues`, `Quelle/Overlays/OVL033.CPP`
- **Deutung der KI:** Der Weg, magische Gegenstände zu erkennen; die genauen Texte gibt es erst mit einem guten Probenergebnis.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-40"></a>
#### 40. Eigenschaften seid gelesen (`SP_EIGENSCHAFTEN`)

- **Im Code:** Zauber-ID 40 (`SP_EIGENSCHAFTEN`, Menüname „Eigenschaften“). Gruppe Hellsicht, Herkunft Auelf. Probe auf KL/IN/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur im Kampf. Ziel: ein Gegner, Fernzauber (Reichweite 99) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 5 (Hellsicht, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Gegner. Zeigt Name, Stufe, AT, PA, RS, MR, Zahl der Angriffe, Schadensspanne, LE und AE des Gegners. Kosten 7 AE. Die MR des Gegners erschwert die Probe. Im Sonderkampf gegen Arkandor misslingt er immer.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_eigenschaften`
- **Deutung der KI:** Nützlich, um einen unbekannten Gegner einzuschätzen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-41"></a>
#### 41. Exposami Creatur (`SP_EXPOSAMI`)

- **Im Code:** Zauber-ID 41 (`SP_EXPOSAMI`, Menüname „Exposami“). Gruppe Hellsicht, Herkunft Waldelf. Probe auf KL/KL/IN. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 5 (Hellsicht, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur im Kampf: Meldung über die Gegner, die erst in späteren Runden auftauchen (versteckte Nachzügler). Kosten 5 AE. Das Stirnband (Gegenstand 265) bewirkt dasselbe.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_exposami`
- **Deutung der KI:** Warnt vor Hinterhalten im laufenden Kampf.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-42"></a>
#### 42. Odem Arcanum (`SP_ODEM_ARCANUM`)

- **Im Code:** Zauber-ID 42 (`SP_ODEM_ARCANUM`, Menüname „Odem Arcanum“). Gruppe Hellsicht, Herkunft Auelf. Probe auf KL/IN/CH. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 0 (Antimagie, Startbonus +1); Hauszauber der Akademie 5 (Hellsicht, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Der Zaubernde wählt einen Gegenstand: magisch → Meldung „magisch“ (bei magischem Wasserschlauch und Brotbeutel eigener Text) und der Gegenstand gilt als erkannt; sonst „nicht magisch“. Kosten 5 AE. Die Sonderliste der beiden Gegenstände ist im Original ohne Endmarke abgelegt (`g_odem_items` als long), die Suche liest also dahinter weiter (Auswirkung unklar, vermutlich keine).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_odem_arcanum`
- **Deutung der KI:** Schnelle Magieprüfung ohne Details.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-43"></a>
#### 43. Penetrizzel Holz und Stein (`SP_PENETRIZZEL`)

- **Im Code:** Zauber-ID 43 (`SP_PENETRIZZEL`, Menüname „Penetrizzel“). Gruppe Hellsicht, Herkunft Magier. Probe auf KL/KL/KK. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 5 (Hellsicht, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Deckt auf der Automap ein Feld von 5 × 5 Kästchen um die Gruppe auf. Kosten 5 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_penetrizzel`
- **Deutung der KI:** Kartenhilfe in Dungeons und Städten.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-44"></a>
#### 44. Sensibar wahr und klar (`SP_SENSIBAR`)

- **Im Code:** Zauber-ID 44 (`SP_SENSIBAR`, Menüname „Sensibar“). Gruppe Hellsicht, Herkunft Auelf. Probe auf KL/IN/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 1 (Beherrschung, Startbonus +1); Hauszauber der Akademie 5 (Hellsicht, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Mit NSC in der Gruppe: fester Gedankentext je NSC, 5 AE. Ohne NSC: Meldung, keine Kosten. Wie bei Respondami ist die MR-Spalte gesetzt, die Probe wird um die eigene MR erschwert.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_sensibar`
- **Deutung der KI:** Nur ein Text.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Illusion

<a id="zauber-45"></a>
#### 45. Chamaelioni Mimikry (`SP_CHAMAELIONI`)

- **Im Code:** Zauber-ID 45 (`SP_CHAMAELIONI`, Menüname „Chamaelioni“). Gruppe Illusion, Herkunft Waldelf. Probe auf IN/CH/GE. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Nur auf den Zaubernden: Gegner greifen ihn mit AT −5 an (im Sonderkampf Trefferwert −3), bis er sich bewegt oder der Kampf endet. Kosten 5 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_chamaelioni`, `Quelle/Overlays/OVL161.CPP`, `Quelle/Overlays/OVL154.CPP`
- **Deutung der KI:** Gut für einen stehenden Zauberer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-46"></a>
#### 46. Duplicatus Doppelpein (`SP_DUPLICATUS`)

- **Im Code:** Zauber-ID 46 (`SP_DUPLICATUS`, Menüname „Duplicatus“). Gruppe Illusion, Herkunft Magier. Probe auf KL/CH/GE. AE-Kosten laut Tabelle: 8 (misslungene Probe: 4). Einsatz: nur im Kampf. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ziel: ein Held. Gegner, die ihn angreifen, haben die halbe AT, nach zweitem Zauber ein Drittel. Ist er schon zweifach verdoppelt: kostenloser Abbruch. Endet mit dem Kampf. Kosten 8 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_duplicatus`, `Quelle/Overlays/OVL137.CPP:fig_hero_spell_hit_seq`, `Quelle/Overlays/OVL161.CPP`
- **Deutung der KI:** Sehr starker Schutz für einen Nahkämpfer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-47"></a>
#### 47. Harmlose Gestalt (`SP_HARMLOSE_GESTALT`)

- **Im Code:** Zauber-ID 47 (`SP_HARMLOSE_GESTALT`, Menüname „Harmlos“). Gruppe Illusion, Herkunft Hexe. Probe auf KL/CH/GE. AE-Kosten laut Tabelle: 6 (misslungene Probe: 3). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Nur auf den Zaubernden: für Stufe × 5 Minuten eine harmlose Gestalt (eigenes Porträt). Wirkung: Die Portalwachen der Zwergensiedlung am Finsterkopp und die Schmiede, die keine Elfen bedient, beachten den Helden nicht. Ist sie schon aktiv: kostenloser Abbruch. Kosten 6 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_harmlose_gestalt`, `Quelle/Overlays/OVL019.C:town03_handler`, `Quelle/Overlays/OVL230.CPP`, `Quelle/Overlays/OVL076.CPP:load_portrait`
- **Deutung der KI:** Der Weg, mit Elfen, Hexen oder Druiden in die Zwergensiedlung zu kommen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-48"></a>
#### 48. Hexenknoten (`SP_HEXENKNOTEN`)

- **Im Code:** Zauber-ID 48 (`SP_HEXENKNOTEN`, Menüname „Hexenknoten“). Gruppe Illusion, Herkunft Hexe. Probe auf KL/IN/CH. AE-Kosten laut Tabelle: 4 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: freies Feld im Kampf, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ziel: ein freies Feld im Kampf. Dort entsteht ein Hindernis (Feldobjekt), der Zaubernde wartet. Kosten 4 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL235.CPP:spell_hexenknoten`, `Quelle/Overlays/OVL137.CPP:fig_hero_spell_hit_seq`
- **Deutung der KI:** Sperrt einen Weg auf dem Kampffeld.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Kampf

<a id="zauber-49"></a>
#### 49. Blitz dich find (`SP_BLITZ`)

- **Im Code:** Zauber-ID 49 (`SP_BLITZ`, Menüname „Blitz“). Gruppe Kampf, Herkunft Waldelf. Probe auf KL/IN/GE. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. In Original und WICHTIG entfällt die Probe. Seit 1.7 nutzt ALLES die normale Probe. Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Bei Erfolg drei Runden Blendung für ein fremdes Ziel. Ohne Stabbonus 5 AE, bei Misserfolg 2 AE.
- **Fixes:** 385 (A)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_blitz`
- **Deutung der KI:** In Original und WICHTIG entfällt die Probe. Seit 1.7 nutzt ALLES die normale Probe.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-50"></a>
#### 50. Ecliptifactus (`SP_ECLIPTIFACTUS`)

- **Im Code:** Zauber-ID 50 (`SP_ECLIPTIFACTUS`, Menüname „Ecliptifactus“). Gruppe Kampf, Herkunft Magier. Probe auf MU/KL/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Wirkung im Handler: Nur mit mehr als 6 AE. Zahl der Kampfrunden wählbar bis (AE − 5)/2, Probe; Kosten 2 × Runden + 5 AE (misslungen: Hälfte). Für diese Runden richtet der Zaubernde mit seiner Waffe doppelten Schaden an.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_ecliptifactus`, `Quelle/Overlays/OVL079.CPP`, `Quelle/Overlays/OVL128.CPP`
- **Deutung der KI:** Starker Schadensverstärker für zaubernde Nahkämpfer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-51"></a>
#### 51. Eisenrost und grüner Span (`SP_EISENROST`)

- **Im Code:** Zauber-ID 51 (`SP_EISENROST`, Menüname „Eisenrost“). Gruppe Kampf, Herkunft Magier. Probe auf KL/CH/GE. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel Held (nicht selbst): ohne Waffe in der rechten Hand Fehlschlag; schon zerbrochen: Meldung, 5 AE; unzerbrechlich: Fehlschlag; sonst zerbricht die Waffe. Ziel Gegner: ohne Waffe (MONSTER.DAT-Feld `f03` = 0) Meldung, trotzdem 5 AE; sonst ist seine Waffe zerbrochen, er macht nur noch halben Schaden.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_eisenrost`, `Quelle/Overlays/OVL192.CPP:Enemy::attack_damage`
- **Deutung der KI:** Gut gegen bewaffnete Gegner, halbiert ihren Schaden.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-52"></a>
#### 52. Fulminictus Donnerkeil (`SP_FULMINICTUS`)

- **Im Code:** Zauber-ID 52 (`SP_FULMINICTUS`, Menüname „Fulminictus“). Gruppe Kampf, Herkunft Auelf. Probe auf KL/GE/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel Held oder Gegner (nicht der Zaubernde selbst; ein anderer Held lässt sich treffen). Schaden 3W6 + Stufe, höchstens so viel wie die AE, direkt von der LE (ohne RS); Kosten = Schaden.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_fulminictus`
- **Deutung der KI:** Der Standard-Schadenszauber; in Sternenschweif ein Auelfen-Zauber.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-53"></a>
#### 53. Ignifaxius Flammenstrahl (`SP_IGNIFAXIUS`)

- **Im Code:** Zauber-ID 53 (`SP_IGNIFAXIUS`, Menüname „Ignifaxius“). Gruppe Kampf, Herkunft Magier. Probe auf KL/GE/FF. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel Held oder Gegner (nicht selbst). Der Spieler wählt eine Stufe bis Heldenstufe + 1 (automatischer Kampf, NSC und übernommene Helden nehmen die höchste). Probe im Handler. Schaden Stufe × W6 (höchstens AE), gegen Mumien (Kampfgrafik 0x1b) doppelt, gegen einen Helden mit Feuerbann halbiert; direkt von der LE. Danach verliert die Körperrüstung (Platz 10) Schaden/10 RS-Punkte (höchstens bis 0), und AT und PA sinken für 1 Stunde um Stufe/2 (bei Gegnern dauerhaft). Kosten = Schaden (bei Mumien der einfache). Misslungen: Stufe/2 AE. Der Ring (silber) (Gegenstand 251) wirkt im Kampf als Ignifaxius mit Schaden Stufe + 21 ohne AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_ignifaxius`
- **Deutung der KI:** Sehr starker Fernzauber, vor allem gegen Mumien.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-54"></a>
#### 54. Plumbumbarum und Narretei (`SP_PLUMBUMBARUM`)

- **Im Code:** Zauber-ID 54 (`SP_PLUMBUMBARUM`, Menüname „Plumbumbarum“). Gruppe Kampf, Herkunft Magier. Probe auf CH/GE/KK, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel Held (nicht selbst): AT −3 für 5 Kampfrunden. Ziel Gegner: AT −3 für den Rest des Kampfes. Kosten 5 AE; die MR des Ziels erschwert. Im Sonderkampf gegen Arkandor misslingt er immer.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_plumbumbarum`
- **Deutung der KI:** Kleiner Angriffsabzug.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-55"></a>
#### 55. Radau (`SP_RADAU`)

- **Im Code:** Zauber-ID 55 (`SP_RADAU`, Menüname „Radau“). Gruppe Kampf, Herkunft Hexe. Probe auf MU/IN/CH. AE-Kosten laut Tabelle: 4 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Wirkung im Handler: Ohne Hexenbesen (Gegenstand 140) im Gepäck: Fehlschlag (halbe Kosten). Mit Besen: wirkt wie Krähenruf (Stufe + 2 Würfe gegen die Parade, Schaden 1 + Treffer), Kosten 4 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_radau`
- **Deutung der KI:** Ein billiger Krähenruf für Hexen mit Besen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-56"></a>
#### 56. Saft, Kraft, Monstermacht (`SP_SAFT_KRAFT`)

- **Im Code:** Zauber-ID 56 (`SP_SAFT_KRAFT`, Menüname „Saft Kraft“). Gruppe Kampf, Herkunft Magier. Probe auf MU/IN/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ziel: ein Held. Wirkt schon: kostenloser Abbruch. Sonst für n = W20 + 2 Kampfrunden AT +5, PA −5 und +5 Schaden je Treffer; Kosten n AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_saft_kraft`, `Quelle/Overlays/OVL079.CPP`
- **Deutung der KI:** Starker Angriffsbonus mit zufälliger Dauer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-57"></a>
#### 57. Scharfes Auge und sichre Hand (`SP_SCHARFES_AUGE`)

- **Im Code:** Zauber-ID 57 (`SP_SCHARFES_AUGE`, Menüname „Scharfes Auge“). Gruppe Kampf, Herkunft Waldelf. Probe auf IN/GE/FF. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur im Kampf. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. Schußwaffen und Wurfwaffen +5 für 5 Kampfrunden. Wirkt schon: Meldung, keine Kosten. Kosten 5 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_scharfes_auge`
- **Deutung der KI:** Für Schützen vor dem Fernkampf.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Verständigung

<a id="zauber-58"></a>
#### 58. Hexenblick (`SP_HEXENBLICK`)

- **Im Code:** Zauber-ID 58 (`SP_HEXENBLICK`, Menüname „Hexenblick“). Gruppe Verständigung, Herkunft Hexe. Probe auf IN/IN/CH. AE-Kosten laut Tabelle: 2 (misslungene Probe: 1). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Meldung, keine Kosten (der Ereigniszweig ist nie aktiv).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_hexenblick`
- **Deutung der KI:** Im Spiel nicht nutzbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-59"></a>
#### 59. Nekropathia modernd Leich (`SP_NEKROPATHIA`)

- **Im Code:** Zauber-ID 59 (`SP_NEKROPATHIA`, Menüname „Nekropathia“). Gruppe Verständigung, Herkunft Magier. Probe auf MU/KL/CH. AE-Kosten laut Tabelle: 11 (misslungene Probe: 5). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 2 (Dämonologie/Elementar, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Liegt ein toter Held in der Gruppe, „antwortet“ er mit einem von neun Zufallstexten, Kosten 11 AE. Sonst Meldung, keine Kosten.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_nekropathia`
- **Deutung der KI:** Atmosphäre ohne Spielwirkung.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Verwandlung

<a id="zauber-60"></a>
#### 60. Adler, Wolf und Hammerhai (`SP_ADLER_WOLF`)

- **Im Code:** Zauber-ID 60 (`SP_ADLER_WOLF`, Menüname „Adler, Wolf“). Gruppe Verwandlung, Herkunft Waldelf. Probe auf MU/IN/GE. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 7 (Verwandlung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur auf den Zaubernden: Tiergestalt für Stufe × 5 Minuten (eigenes Porträt). Wirkung wie Harmlose Gestalt: Zwergenportal am Finsterkopp und Schmiede beachten den Helden nicht. Wirkt schon: kostenloser Abbruch. Kosten 7 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_adler_wolf`, `Quelle/Overlays/OVL019.C:town03_handler`, `Quelle/Overlays/OVL230.CPP`
- **Deutung der KI:** Wie Harmlose Gestalt, für Waldelfen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-61"></a>
#### 61. Arcano Psychostabilis (`SP_ARCANO_PSYCHOSTABILIS`)

- **Im Code:** Zauber-ID 61 (`SP_ARCANO_PSYCHOSTABILIS`, Menüname „Arcano“). Gruppe Verwandlung, Herkunft Magier. Probe auf MU/KL/CH. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: nur im Kampf. Ziel: ein Held, Fernzauber (Reichweite 99) im Kampf. Steigerung: Hauszauber der Akademie 4 (Heilung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Held. MR +2 für 1 Stunde. Kosten 7 AE. Der Ring (rot) (Gegenstand 165) spricht den Zauber ohne Probe und AE auf seinen Träger (eine Ladung).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_arcano_psychostabilis`
- **Deutung der KI:** Schutz vor gegnerischen Beherrschungszaubern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-62"></a>
#### 62. Armatrutz (`SP_ARMATRUTZ`)

- **Im Code:** Zauber-ID 62 (`SP_ARMATRUTZ`, Menüname „Armatrutz“). Gruppe Verwandlung, Herkunft Auelf. Probe auf IN/GE/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 6 (Kampf, Startbonus +1); Hauszauber der Akademie 7 (Verwandlung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur auf den Zaubernden. Höchststufe im Original: die kleinste Zahl k mit k × k ≥ AE (höchstens 9) – die Kosten können die AE übersteigen; mit Fix 159 (W) die größte Zahl mit k × k ≤ AE. Probe im Handler; Kosten Stufe × Stufe AE (misslungen: Hälfte). RS + Stufe für 5 Minuten (50 Kampfrunden). Stirnreif (silber) und Stirnreif (grün) sprechen im Kampf Armatrutz Stufe 5 ohne AE (eine Ladung).
- **Fixes:** 159 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_armatrutz`
- **Deutung der KI:** Guter Selbstschutz, teuer in höheren Stufen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-63"></a>
#### 63. Charisma steigern (`SP_CH_STEIGERN`)

- **Im Code:** Zauber-ID 63 (`SP_CH_STEIGERN`, Menüname „CH steigern“). Gruppe Verwandlung, Herkunft Magier. Probe auf KL/CH/CH. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Ziel: ein anderer Held (nicht selbst). Charisma +2 für 2 Stunden; ist der Wert schon erhöht, nur Meldung (trotzdem 7 AE).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_ch_steigern`
- **Deutung der KI:** Vor Gesprächen und Handel.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-64"></a>
#### 64. Feuerbann (`SP_FEUERBANN`)

- **Im Code:** Zauber-ID 64 (`SP_FEUERBANN`, Menüname „Feuerbann“). Gruppe Verwandlung, Herkunft Hexe. Probe auf MU/MU/KK. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Nur auf den Zaubernden: Feuerbann für Stufe × 5 Minuten. Halbiert Schaden von gegnerischem Ignifaxius, von Feuerwesen (Feuergeist, Kampfgrafik 0x2b) im Nahkampf und vom Flächenangriff im Sonderkampf; ein Ignifaxius der Helden auf ihn wird ebenfalls halbiert. Wirkt schon: kostenloser Abbruch. Kosten 7 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_feuerbann`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_ignifaxius`, `Quelle/Overlays/OVL192.CPP:Enemy::attack_damage`, `Quelle/Overlays/OVL141.CPP`
- **Deutung der KI:** Pflicht vor Kämpfen gegen gegnerische Magier.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-65"></a>
#### 65. Fingerfertigkeit steigern (`SP_FF_STEIGERN`)

- **Im Code:** Zauber-ID 65 (`SP_FF_STEIGERN`, Menüname „FF steigern“). Gruppe Verwandlung, Herkunft Waldelf. Probe auf KL/CH/FF. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Wie Charisma steigern, für Fingerfertigkeit (+2 für 2 Stunden, nicht auf sich selbst, 7 AE).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_ff_steigern`
- **Deutung der KI:** Vor Schlösser- oder Taschendiebstahlproben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-66"></a>
#### 66. Gewandtheit steigern (`SP_GE_STEIGERN`)

- **Im Code:** Zauber-ID 66 (`SP_GE_STEIGERN`, Menüname „GE steigern“). Gruppe Verwandlung, Herkunft Auelf. Probe auf KL/CH/GE. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Wie Charisma steigern, für Gewandtheit.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_ge_steigern`
- **Deutung der KI:** Vor Kletter- oder Körperproben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-67"></a>
#### 67. Intuition steigern (`SP_IN_STEIGERN`)

- **Im Code:** Zauber-ID 67 (`SP_IN_STEIGERN`, Menüname „IN steigern“). Gruppe Verwandlung, Herkunft Firnelf. Probe auf KL/IN/CH. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Wie Charisma steigern, für Intuition.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_in_steigern`
- **Deutung der KI:** Vor Sinnesschärfe- oder Wildnisproben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-68"></a>
#### 68. Körperkraft steigern (`SP_KK_STEIGERN`)

- **Im Code:** Zauber-ID 68 (`SP_KK_STEIGERN`, Menüname „KK steigern“). Gruppe Verwandlung, Herkunft Firnelf. Probe auf KL/CH/KK. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Wie Charisma steigern, für Körperkraft (wirkt auch auf den KK-Schadensbonus und die Traglast).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_kk_steigern`
- **Deutung der KI:** Für Nahkämpfer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-69"></a>
#### 69. Klugheit steigern (`SP_KL_STEIGERN`)

- **Im Code:** Zauber-ID 69 (`SP_KL_STEIGERN`, Menüname „KL steigern“). Gruppe Verwandlung, Herkunft Magier. Probe auf KL/KL/CH. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Wirkung im Handler: Wie Charisma steigern, für Klugheit.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_kl_steigern`
- **Deutung der KI:** Vor Wissensproben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-70"></a>
#### 70. Mut steigern (`SP_MU_STEIGERN`)

- **Im Code:** Zauber-ID 70 (`SP_MU_STEIGERN`, Menüname „MU steigern“). Gruppe Verwandlung, Herkunft Firnelf. Probe auf MU/KL/CH. AE-Kosten laut Tabelle: 7 (misslungene Probe: 3). Einsatz: im Kampf und außerhalb. Ziel: ein Held, Berührung (Nachbarfeld) im Kampf. Steigerung: Hauszauber der Akademie 4 (Heilung, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Wie Charisma steigern, für Mut.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_mu_steigern`
- **Deutung der KI:** Vor Mutproben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-71"></a>
#### 71. Mutabili Hybridil (`SP_MUTABILI`)

- **Im Code:** Zauber-ID 71 (`SP_MUTABILI`, Menüname „Mutabili“). Gruppe Verwandlung, Herkunft Magier. Probe auf KL/GE/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Meldung, keine Kosten (Ereigniszweig nie aktiv).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL236.CPP:spell_mutabili`
- **Deutung der KI:** Im Spiel nicht nutzbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-72"></a>
#### 72. Paralü Paralein (`SP_PARALUE`)

- **Im Code:** Zauber-ID 72 (`SP_PARALUE`, Menüname „Paralü“). Gruppe Verwandlung, Herkunft Magier. Probe auf IN/CH/KK, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: 13 (misslungene Probe: 6). Einsatz: nur im Kampf. Ziel: Held oder Gegner, Fernzauber (Reichweite 99) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 7 (Verwandlung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel Gegner: versteinert (löst sich je Runde mit Rundenzahl + 2 %, höchstens 50 %). Ziel Held (nicht selbst): versteinert – das bleibt nach dem Kampf, bis Verwandlung beenden oder ein Heiler hilft. Kosten 13 AE, MR des Ziels erschwert. Im Sonderkampf gegen Arkandor misslingt er immer.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_paralue`
- **Deutung der KI:** Nimmt einen Gegner sicher aus dem Kampf.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-73"></a>
#### 73. Salander Mutanderer (`SP_SALANDER`)

- **Im Code:** Zauber-ID 73 (`SP_SALANDER`, Menüname „Salander“). Gruppe Verwandlung, Herkunft Magier. Probe auf KL/IN/CH, erschwert um die Magieresistenz des Ziels. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur im Kampf. Ziel: ein Gegner, Berührung (Nachbarfeld) im Kampf. Im Sonderkampf gegen Arkandor (Kampf 0x493) misslingt er gegen den Gegner oder sich selbst immer (`g_spells_no_sfight`). Steigerung: Hauszauber der Akademie 7 (Verwandlung, Startbonus +3) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ziel: ein Gegner. Kosten 3 × MR des Gegners, mindestens 25 AE; reicht die AE nicht: kostenloser Abbruch. Sonst wird der Gegner zum Pilz (handelt nicht; löst sich je Runde mit Rundenzahl + 2 %, höchstens 50 %). Ist er ein Pilz, misslingt jeder weitere Zauber mit MR-Spalte gegen ihn. Im Sonderkampf gegen Arkandor misslingt er immer.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_salander`
- **Deutung der KI:** Teuer, aber gegen Gegner mit niedriger MR sehr wirksam.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-74"></a>
#### 74. In See und Fluss (`SP_IN_SEE_UND_FLUSS`)

- **Im Code:** Zauber-ID 74 (`SP_IN_SEE_UND_FLUSS`, Menüname „See und Fluss“). Gruppe Verwandlung, Herkunft Auelf. Probe auf MU/KL/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Wirkung im Handler: Für die ganze Gruppe. Dauer n Minuten wählbar (höchstens AE × 10 / (7 × Helden)), mindestens 5. Probe; Kosten n/5 × Helden × 7 / 2 AE (misslungen: Hälfte davon). Wirkung: Ein Held, der an einer Schwimmen-Probe scheitert (Hafenstadt, tiefes Wasser im Altsvellt-Sumpf), nimmt keinen Schaden.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_in_see_und_fluss`, `Quelle/Overlays/OVL183.CPP:Town::swim_check`, `Quelle/Overlays/OVL195.CPP:dng04_deep_water`
- **Deutung der KI:** Lohnt vor bekannten Schwimmstellen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-75"></a>
#### 75. Visibili Vanitar (`SP_VISIBILI`)

- **Im Code:** Zauber-ID 75 (`SP_VISIBILI`, Menüname „Visibili“). Gruppe Verwandlung, Herkunft Auelf. Probe auf KL/KL/GE. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 7 (Verwandlung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Dauer n × 5 Minuten (n bis 99, Kosten 5 × n, n × 5 darf die AE nicht übersteigen), Probe (misslungen: halbe Kosten). Im Original wird nur der Zaubernde unsichtbar; ein Kampf fällt nur aus, wenn er allein in seiner Gruppe ist. Mit Fix 377 (W) werden alle lebenden Helden der Gruppe unsichtbar, und ein Kampf fällt aus, wenn alle unsichtbar sind. Unsichtbare werden außerdem von den Portalwachen am Finsterkopp nicht beachtet.
- **Fixes:** 377 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_visibili`, `Quelle/Overlays/OVL018.CPP:fight_run`, `Quelle/Overlays/OVL019.C:town03_handler`
- **Deutung der KI:** Im Original fast nutzlos für Gruppen; mit Fix 377 ein Weg, Kämpfen auszuweichen.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Veränderung

<a id="zauber-76"></a>
#### 76. Abvenenum Pest und Galle (`SP_ABVENENUM`)

- **Im Code:** Zauber-ID 76 (`SP_ABVENENUM`, Menüname „Abvenenum“). Gruppe Veränderung, Herkunft Waldelf. Probe auf KL/KL/FF. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Verwandelt im Gepäck des Zaubernden jede Vierblättrige Einbeere (trocken) Nr. 310 in die gleichnamige Nr. 309 (laut Meldung werden Nahrungsmittel von Gift befreit). Kosten 5 AE; ist keine da: Meldung, 2 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_abvenenum`
- **Deutung der KI:** Vermutlich gibt es eine verdorbene und eine gute Fassung der Einbeere, und nur diese wird gereinigt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-77"></a>
#### 77. Aeolitus Windgebraus (`SP_AEOLITUS`)

- **Im Code:** Zauber-ID 77 (`SP_AEOLITUS`, Menüname „Aeolitus“). Gruppe Veränderung, Herkunft Firnelf. Probe auf KL/CH/KK. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Nur eine Meldung über einen Windstoß, Kosten 5 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_aeolitus`
- **Deutung der KI:** Ohne Spielwirkung.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-78"></a>
#### 78. Brenne toter Stoff! (`SP_BRENNE_TOTER_STOFF`)

- **Im Code:** Zauber-ID 78 (`SP_BRENNE_TOTER_STOFF`, Menüname „Brenne“). Gruppe Veränderung, Herkunft Magier. Probe auf MU/KL/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Zündet eine nicht brennende Fackel (Brenndauer 10) oder eine Laterne an (Laterne braucht Öl: Brenndauer 100, das Öl wird zur Bronzeflasche); bei beidem fragt das Spiel. Probe im Handler; Kosten W20 AE (misslungen: W20/2). Ohne Fackel und Laterne: im Original abhängig von einer uninitialisierten Variable mal eine Meldung, mal stiller Abbruch; mit Fix 48 (A) immer die Meldung.
- **Fixes:** 48 (A)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`
- **Deutung der KI:** Ersatz für ein Zunderkästchen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-79"></a>
#### 79. Claudibus Clavistibor (`SP_CLAUDIBUS`)

- **Im Code:** Zauber-ID 79 (`SP_CLAUDIBUS`, Menüname „Claudibus“). Gruppe Veränderung, Herkunft Magier. Probe auf KL/FF/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Probe nicht vorab: der Handler würfelt sie selbst (`g_spells_own_test`). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Über das Zaubermenü: Meldung, kostenloser Abbruch. Im Menü einer Tür (Schloss): mit mindestens 6 AE Probe mit dem Zauberzuschlag des Schlosses; Erfolg versiegelt das Schloss (Aufbrech-, Zauber- und Schlösser-Werte verdoppelt), Kosten 6 AE, Misserfolg 3 AE. Fix 23 (versiegelte Schlösser) ist laut Fixliste nicht umgesetzt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_claudibus`, `Quelle/Overlays/OVL108.CPP:Lock::claudibus`
- **Deutung der KI:** Nur sinnvoll, um eine Tür hinter sich zu sichern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-80"></a>
#### 80. Dunkelheit (`SP_DUNKELHEIT`)

- **Im Code:** Zauber-ID 80 (`SP_DUNKELHEIT`, Menüname „Dunkelheit“). Gruppe Veränderung, Herkunft Druide. Probe auf KL/KL/FF. AE-Kosten laut Tabelle: 3 (misslungene Probe: 1). Einsatz: nur im Kampf. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur im Kampf: Dunkelheit für (Stufe + 3) Stunden. Solange ein Held der Gruppe Dunkelheit trägt, haben im Kampf alle Beteiligten AT −4 und PA −4 (Helden und Gegner) und im Dungeon ist es dunkler; ein Flim Flam in der Gruppe wird überstimmt. Kosten 3 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_dunkelheit`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL203.C:group_mr_bonus`, `Quelle/Overlays/OVL192.CPP:Enemy::at_value`
- **Deutung der KI:** Trifft beide Seiten gleich, wirkt aber stundenlang nach.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-81"></a>
#### 81. Weiches erstarre! (`SP_WEICHES_ERSTARRE`)

- **Im Code:** Zauber-ID 81 (`SP_WEICHES_ERSTARRE`, Menüname „Erstarre“). Gruppe Veränderung, Herkunft Magier. Probe auf MU/KL/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Meldung, keine Kosten (Ereigniszweig nie aktiv).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_weiches_erstarre`
- **Deutung der KI:** Im Spiel nicht nutzbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-82"></a>
#### 82. Flim Flam Funkel (`SP_FLIM_FLAM`)

- **Im Code:** Zauber-ID 82 (`SP_FLIM_FLAM`, Menüname „Flim Flam“). Gruppe Veränderung, Herkunft Firnelf. Probe auf KL/KL/FF. AE-Kosten laut Tabelle: 1 (misslungene Probe: 1). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Licht für (Stufe + 3) Stunden: Lichtwert +5 (Höchstwert), Dungeons werden heller. Kosten 1 AE. Das Amulett (grün) (Gegenstand 174) wirkt ebenso ohne AE (eine Ladung).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_flim_flam`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL014.CPP`
- **Deutung der KI:** Der billigste Lichtzauber.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-83"></a>
#### 83. Hartes schmelze! (`SP_HARTES_SCHMELZE`)

- **Im Code:** Zauber-ID 83 (`SP_HARTES_SCHMELZE`, Menüname „Schmelze“). Gruppe Veränderung, Herkunft Magier. Probe auf MU/KL/KK. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +1) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Nur im Gewölbe unter Tjolmar (Dungeon 1) auf den Feldern (3,13), (4,13), (2,14), (2,15): Probe, das Eis schmilzt (Merker gesetzt), Kosten W10 + 10 AE (misslungen: Hälfte). Auf anderen Feldern im Bereich x 0–5, y 12–16 nur ein Hinweis, sonst Meldung ohne Kosten. Eine Hesinde-Stelle in diesem Dungeon setzt den Zauberwert auf 15 bzw. +2.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_hartes_schmelze`, `Quelle/Overlays/OVL132.CPP`
- **Deutung der KI:** Ein Rätselzauber für eine einzige Stelle.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-84"></a>
#### 84. Silentium Silentille (`SP_SILENTIUM`)

- **Im Code:** Zauber-ID 84 (`SP_SILENTIUM`, Menüname „Silentium“). Gruppe Veränderung, Herkunft Auelf. Probe auf KL/KL/CH. AE-Kosten laut Tabelle: variabel (−1, der Zauber legt die Kosten selbst fest; misslungene Probe ohne eigene Regel: 5–10 AE). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Steigerung: Hauszauber der Akademie 8 (Veränderung, Startbonus +2) (bis 3 Steigerungen je Stufenanstieg). Wirkung im Handler: Ganze Gruppe: Schleichen +10 für 5 Minuten (450 Ticks), Kosten 5 AE. Solange die Sperre läuft: Meldung, keine Kosten.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_silentium`
- **Deutung der KI:** Vor Schleichen-Proben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="zauber-85"></a>
#### 85. Sturmgebrüll besänft'ge dich (`SP_STURMGEBRUELL`)

- **Im Code:** Zauber-ID 85 (`SP_STURMGEBRUELL`, Menüname „Sturmgebrüll“). Gruppe Veränderung, Herkunft Firnelf. Probe auf KL/CH/KK. AE-Kosten laut Tabelle: 5 (misslungene Probe: 2). Einsatz: nur außerhalb des Kampfes. Ziel: kein Ziel (der Zaubernde). Wirkung im Handler: Setzt einen Zeitzähler (`g_ingame_timers[26]`, 450 Ticks) und zeigt eine Meldung; Kosten 5 AE. Den Zähler liest kein Programmteil.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_spell_descriptions`, `Quelle/Overlays/OVL091.CPP:test_spell`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL237.CPP:spell_sturmgebruell`
- **Deutung der KI:** Sieht so aus, als koste der Zauber 5 AE ohne Wirkung.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 4. Stabzauber, Meditation und Zaubern mit Gegenständen

### Meditation (`Quelle/Overlays/OVL091.CPP:use_magic`)

- **Im Code:** Magie-Menü „Meditation“: Nichtmagier (Hexe, Druide, Elfen) brauchen eine Thonnysblüte, die verbraucht wird. Eingabe bis AE-Höchstwert − AE, Probe auf MU/CH/KK; 1 AE wird vorab abgezogen. Gelingt sie, verliert der Held n + 3 LE und gewinnt n AE, wobei n bei wenig LE auf LE − 8 gesenkt wird. Bei LE unter 9 wird n negativ: Im Original verliert er dann AE und gewinnt LE. Fix 220 (W): dann keine Umwandlung.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Die Stabzauber der Magier

<a id="stab-1"></a>
#### 1. Stabzauber

- **Im Code:** Stabzauber 1 (`g_staffspell_descriptions[0]`). Probe beim Aufprägen auf KL/KL/CH mit Zuschlag 1, Kosten 21 AE, die AE-Höchstgrenze sinkt dauerhaft um 1. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Keine eigene Wirkung im Code; Voraussetzung für die folgenden.
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Nur der Einstieg in die Reihe.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="stab-2"></a>
#### 2. Stabzauber

- **Im Code:** Stabzauber 2 (`g_staffspell_descriptions[1]`). Probe beim Aufprägen auf KL/KL/CH mit Zuschlag 0, Kosten 23 AE. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Ab Stufe 2 gibt der Zauberstab (Gegenstand 133) im Gepäck des Magiers Lichtwert +3 (Dungeons heller; Gesamtwert der Gruppe höchstens 5; Dunkelheit hebt alles auf).
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Ersatz für Fackeln in Dungeons.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="stab-3"></a>
#### 3. Stabzauber

- **Im Code:** Stabzauber 3 (`g_staffspell_descriptions[2]`). Probe beim Aufprägen auf KL/CH/CH mit Zuschlag 3, Kosten 19 AE. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Ab Stufe 3 ersetzt ein Magier mit diesem Stabzauber ein Seil: Gruben und Abseilen in den Binge-Dungeons (11–13), Rettung aus dem Sumpf (Wegereignis), Anseilen im Gebirge (langsameres Reisen).
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Ersatz für ein Seil.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="stab-4"></a>
#### 4. Stabzauber

- **Im Code:** Stabzauber 4 (`g_staffspell_descriptions[3]`). Probe beim Aufprägen auf KL/CH/CH mit Zuschlag 4, Kosten 27 AE. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Ab Stufe 4 kostet jede AE-Ausgabe des Magiers 2 AE weniger (`sub_ae_splash`, nie unter 0). Beim Zaubern zieht zusätzlich `Cast::cast` schon 2 AE von den Kosten ab (wenn sie über 2 liegen) – ein gelungener Zauber wird dadurch um 4 AE billiger. Das sieht nach einem Originalfehler aus (doppelte Ersparnis), es gibt keinen Fix dazu.
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Spart auf Dauer viel AE.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="stab-5"></a>
#### 5. Stabzauber (nicht erreichbar)

- **Im Code:** Stabzauber 5 (`g_staffspell_descriptions[4]`). Probe beim Aufprägen auf MU/KL/KL mit Zuschlag 99, Kosten 30 AE. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Nicht erreichbar: Ab Stufe 4 meldet das Menü, dass ein Stab nur 4 Stabzauber tragen kann. Tabellenzuschlag 99.
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Im Spiel nicht vorgesehen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="stab-6"></a>
#### 6. Stabzauber (nicht erreichbar)

- **Im Code:** Stabzauber 6 (`g_staffspell_descriptions[5]`). Probe beim Aufprägen auf MU/CH/CH mit Zuschlag 99, Kosten 26 AE. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Nicht erreichbar (wie 5).
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Im Spiel nicht vorgesehen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="stab-7"></a>
#### 7. Stabzauber (nicht erreichbar)

- **Im Code:** Stabzauber 7 (`g_staffspell_descriptions[6]`). Probe beim Aufprägen auf MU/KL/CH mit Zuschlag 99, Kosten 21 AE, die AE-Höchstgrenze sinkt dauerhaft um 2. Aufprägen: nur Magier, im Magie-Menü „Stabzauber“, immer der nächste der Reihe, die AE müssen reichen. Gelingt die Probe: Stufe + 1, Kosten abgezogen, 5 Stunden vergehen, 12 Stunden keine Regeneration. Misslingt sie: halbe Kosten, 2 Stunden. Im Original prüft die Probe die zweite Eigenschaft doppelt und die dritte gar nicht; Fix 110 (W) nimmt die dritte. Wirkung: Nicht erreichbar (wie 5).
- **Codestellen:** `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL032.CPP:g_staffspell_descriptions`, `Quelle/Overlays/OVL074.CPP`, `Quelle/Overlays/OVL076.CPP:sub_ae_splash`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL088.CPP:get_hero_staffspell`
- **Deutung der KI:** Im Spiel nicht vorgesehen.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Zauber aus Gegenständen und an besonderen Stellen

| Auslöser | Zauber | Bedingungen | Codestelle |
|---|---|---|---|
| Ring (rot) (165) | Arcano Psychostabilis auf den Träger | ohne Probe und AE, eine Ladung, auch außerhalb des Kampfes | `Quelle/Overlays/OVL047.CPP:ItemUse::use_arcano` |
| Stirnreif (silber) (171), Stirnreif (grün) (245) | Armatrutz Stufe 5 auf den Träger | nur im Kampf, ohne Probe und AE, eine Ladung | `Quelle/Overlays/OVL047.CPP:ItemUse::use_armatrutz` |
| Amulett (grün) (174) | Flim Flam | ohne Probe und AE, eine Ladung | `Quelle/Overlays/OVL047.CPP:ItemUse::use_flim_flam` |
| Ring (silber) (251) | Ignifaxius, Schaden Stufe + 21 | nur im Kampf, Ziel wählbar, ohne AE, eine Ladung | `Quelle/Overlays/OVL047.CPP:ItemUse::use_ignifaxius` |
| Buch (246) | Heptagon-Wert +2 | beim Lesen, Buch wird verbraucht | `Quelle/Overlays/OVL252.CPP:ItemUse::read_heptagon_book` |
| Stirnband (265) | wie Exposami | Gegenstandsfunktion 13 | `Quelle/Overlays/OVL252.CPP` |
| Kristallkugel (264) im Gepäck | schützt vor Bannbaladin, Böser Blick, Horriphobus der Gegner | – | `Quelle/Overlays/OVL194.CPP` |
| Asthenilring (286), Ring (grün) (220) im Gepäck | halbieren gegnerischen Fulminictus und Ignifaxius | – | `Quelle/Overlays/OVL194.CPP` |
| Tür/Truhe, Menüpunkt Foramen | Foramen | Zauberkundiger mit ≥ 6 AE, Zuschlag je Schlossart 3–10, Erfolg 6 AE, sonst 3 AE | `Quelle/Overlays/OVL108.CPP:Lock::foramen`, `Quelle/Overlays/OVL078.CPP:Chest::foramen` |
| Tür, Menüpunkt Claudibus | Claudibus | wie Foramen, versiegelt das Schloss | `Quelle/Overlays/OVL108.CPP:Lock::claudibus` |
| Tollwut-Anfall | Sanftmut | ≥ 15 AE, Kosten 15, jedes Ergebnis ≠ 0 gilt als Erfolg | `Quelle/Overlays/OVL082.CPP:rabies_effect` |
| Verängstigter Held im Dungeon | Sanftmut | Kosten 6; AE und Probe werden beim falschen Helden geprüft | `Quelle/Overlays/OVL129.CPP:dragon_claw` |
| Gespräch (Sonderfunktion) | Analüs mit Ergebnis 99 | Gruppenkasse ≥ 100 Heller | `Quelle/Overlays/OVL013.CPP:talk_cast_analues` |
| Gewölbe unter Tjolmar, Hesinde-Stelle | Hartes schmelze! auf 15 bzw. +2 | einmalig | `Quelle/Overlays/OVL132.CPP` |
| Hesinde-Wunder | Analüs +1 für die Gruppe | 4 Tage | `Quelle/Overlays/OVL033.CPP` |

### Automatischer Kampf der Helden (`Quelle/Overlays/OVL156.CPP`)

- **Im Code:** Im automatischen Kampf wählt ein zaubernder Held zufällig aus `g_af_spell_list` (16 Plätze): Fulminictus, Horriphobus, Ignifaxius und Verwandlung beenden je zweimal, Balsam, Böser Blick, Axxeleratus, Duplicatus, Blitz, Plumbumbarum, Saft Kraft und Paralü je einmal – nur Sprüche mit ZfW über −5, nicht zweimal denselben hintereinander, höchstens 5 Versuche, mit Sinnprüfung je Spruch. Ignifaxius nimmt dann die höchste Stufe. Fix 120 (W): Zielfeld nicht mehr vertauscht und Gegnerzauber nur auf Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 5. Die 14 Gegnerzauber und die Spruchbücher

### Wie Gegner zaubern

- **Im Code:**
  - Ein Gegner zaubert nur, wenn er ein Spruchbuch hat (MONSTER.DAT-Feld `mag_id` ≠ −1), nicht verängstigt ist und noch mindestens 5 AE hat. Ein Zauber kostet ihn 5 Bewegungspunkte. (`Quelle/Overlays/OVL152.CPP:enemy_turn`)
  - **Auswahl** bei jedem Aufruf von `enemy_spell_attack` neu. Der letzte gezogene Spruch gilt nur innerhalb dieser Suche. Bis zu fünf Ziehungen sollen eine direkte Wiederholung vermeiden. Das gilt auch für verworfene Kandidaten vor der Probe. In der nächsten Aktion kann sofort wieder derselbe Spruch kommen. Bis zu fünf Suchdurchgänge sind möglich, mit mehreren Ziehungen pro Durchgang.
  - **Zielwahl** über `get_foe_attack_mode`. Beim normalen Angriff werden die Zielarten 0, 1, 2 und 3 auf 2, 0, 3 und 1 abgebildet. Erst bei einem positiven Suchmodus folgen Selbstziel oder Zielsuche und Sinnprüfung. Ein bereits geblendetes oder fliehendes Ziel wird für Blitz verworfen. Berührungszauber suchen Nachbarn, Fernzauber mit Reichweite 99. Die Figur kann sich bewegen. Siehe OVL151, OVL152 und OVL156.
  - **Nr. 111** – Balsam steht bei den Elfen in FST007_4 im Buch 11. Seine Zielart 1 ergibt beim normalen Angriff Suchmodus 0, bei einem Überläufer −1. Nur Werte über 0 gelangen zur Zielsuche. Die Prüfung auf mindestens 6 fehlende LE wird daher nie erreicht. TEST lässt in Kampf 46 einen handlungsfähigen Elf mit mindestens 5 AE und 5 BP den anderen lebenden Elf bei mindestens 14 fehlenden LE unabhängig vom Abstand behandeln. Die Probe bleibt bestehen.
  - **Ausführung:** Reicht die AE nicht für die Tabellenkosten, unterbleibt der Zauber. Probe: Summe der drei Eigenschaften − (3W20 + Zuschlag) + 1 > 0, ohne Patzer; bei gesetzter MR-Spalte erschwert um die MR des Ziels. Misslingt sie (oder wirkt das Rondra-Zauberverbot), kostet es die halben Tabellenkosten (variabel: 5–10 AE). Sonst setzt der Handler die Kosten oder es gilt der Tabellenwert. (`Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Enemy::test_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`)
  - Für einen übergelaufenen Gegner liefert nur die Zielart 0 einen positiven Suchmodus. Fix 54 (A) sichert den Fall eines leeren Buchs ab, der im Spiel nicht vorkommt.
- Die tatsächlich sichtbaren Zauber sind eine Auswahl aus den gezogenen Kandidaten.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Spruchbücher und welche Gegner sie haben (`g_mon_spell_repertoire`, `MONSTER.DAT`)

| Buch | Sprüche | Gegner mit diesem Buch (Gegnertyp, Stufe, AE, MR) |
|---:|---|---|
| 0 | Verwandlung beenden; Blitz; Eisenrost | Druide (18, St. 2, AE 1W4+25, MR 4) |
| 1 | Verwandlung beenden; Blitz; Böser Blick; Horriphobus | Druide (19, St. 3, AE 2W4+25, MR 5) |
| 2 | Verwandlung beenden; Blitz; Horriphobus; Bannbaladin; Fulminictus | Gorah (70, St. 8, AE 7W4+25, MR 9) |
| 3 | Fulminictus; Paralü; Ignifaxius | Magier (46, St. 3, AE 2W4+25, MR 5) |
| 4 | Fulminictus; Ignifaxius; Saft, Kraft, Monstermacht; Armatrutz | Magier (63, St. 4, AE 3W4+25, MR 6) |
| 5 | Fulminictus; Ignifaxius; Saft, Kraft, Monstermacht; Plumbumbarum; Blitz | Magier (47, St. 6, AE 5W4+25, MR 10) |
| 6 | Fulminictus; Paralü; Blitz | Zauberer (48, St. 3, AE 2W4+25, MR 5) |
| 7 | Fulminictus; Paralü; Blitz; Saft, Kraft, Monstermacht; Horriphobus | Zauberer (49, St. 6, AE 5W4+25, MR 10); Kampfmagier (99, St. 14, AE 5W20+100, MR 15); Hexe (122, St. 10, AE 5W20+100, MR 13) |
| 8 | Balsam; Verwandlung beenden; Eisenrost | Priester (57, St. 2, AE 1W4+25, MR 4) |
| 9 | Balsam; Verwandlung beenden; Axxeleratus; Blitz | Priester (58, St. 3, AE 2W4+25, MR 5) |
| 10 | Balsam; Paralü; Axxeleratus; Saft, Kraft, Monstermacht; Fulminictus | Hohepriester (59, St. 6, AE 5W4+25, MR 10) |
| 11 | Blitz; Fulminictus; Balsam | Elf (112, St. 4, AE 20, MR 4) |
| 12 | Blitz; Fulminictus; Balsam; Horriphobus; Ignifaxius | Elfenveteran (113, St. 10, AE 90, MR 14) |

- **Hinweis:** Welche Kämpfe diese Gegner enthalten, steht in der Kampfliste. Ohne Spruchbuch, aber mit dem Merkmal „magisch“ (immun gegen Horriphobus der Helden): Heshthot (4), Heshthot (17), Spinnendämon (76), Heshthot (77), Zant (80), Feuergeist (82).

### Sondergegner

- **Im Code:** Der Einzelgegner des Sonderkampfs 0x493 ist Gegnertyp 51 (Arkandor, LE mindestens 500). Er hat kein Spruchbuch; seine Zauber zieht er zufällig aus der Liste `g_sfight_spells` (13 Plätze): Blitz 3/13, Böser Blick 1/13, Fulminictus 4/13, Ignifaxius 3/13, Plumbumbarum 1/13, Eisenrost 1/13. Jeder handlungsfähige Held wird mit 50 % Ziel desselben Zaubers (über die normale Gegnerprobe und die Gegnerzauber-Handler). Gegen Arkandor (in jedem Kampf, Gegnertyp 51) sind alle Heldenzauber um 5 erschwert, und im Kampf 0x493 misslingen 15 Zauber immer (`g_spells_no_sfight`: Band und Fessel, Bannbaladin, Böser Blick, Große Gier, Große Verwirrung, Horriphobus, Somnigravis, Zwingtanz, Furor Blut, Heptagon, Elementare beschwören, Eigenschaften seid gelesen, Plumbumbarum, Paralü, Salander).
- **Codestellen:** `Quelle/Overlays/OVL141.CPP:sfight_special_attack`, `Quelle/Overlays/OVL141.CPP:g_sfight_spells`, `Quelle/Overlays/OVL233.CPP:Cast::cast`, `Quelle/Overlays/OVL192.CPP:Enemy::type_check`
- **Deutung der KI:** Arkandor ist im Sonderkampf gegen fast alle Beherrschungszauber geschützt; Schadens- und Schutzzauber bleiben.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Alle 14 Gegnerzauber im Detail

<a id="gegner-1"></a>
#### Verwandlung beenden (Gegnerzauber Nr. 1) (`MSP_VERWANDLUNG_BEENDEN`)

- **Im Code:** Gegnerzauber-ID 1 (`MSP_VERWANDLUNG_BEENDEN`). Probe des Gegners auf MU/KL/CH. AE-Kosten laut Tabelle: 20 AE. Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 1 bezeichnet ein verbündetes Ziel. Die reguläre Auswahl verwirft den Spruch schon vor der Zielsuche (Suchmodus 0 oder −1). Steht in den Spruchbüchern 0, 1, 2, 8, 9. Wirkung im Handler: Ziel: ein verbündeter Gegner. Ist er versteinert oder ein Pilz, kostet der Zauber 5–50 AE (W10 × 5) und hebt das auf; reicht die AE nicht, zahlt der Zaubernde alle AE ohne Wirkung. Sonst 2 AE ohne Wirkung (die Sinnprüfung lässt ihn dann aber gar nicht erst zu).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_verwandlung_beenden`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Gegnerische Heiler retten so versteinerte Verbündete.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-2"></a>
#### Bannbaladin (Gegnerzauber Nr. 2) (`MSP_BANNBALADIN`)

- **Im Code:** Gegnerzauber-ID 2 (`MSP_BANNBALADIN`). Probe des Gegners auf IN/CH/CH, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: 8 AE. Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 2: auf einen Helden; ein übergelaufener Gegner setzt ihn nicht ein. Steht in den Spruchbüchern 2. Wirkung im Handler: Ziel: ein Held. Er wird als „besänftigt“ markiert. Dieses Bit liest im Heldencode aber nichts außer der Sinnprüfung der Gegner (die den Zauber danach nicht mehr auf ihn wählt), und es wird nie zurückgesetzt – laut Suche im Quelltext hat der Zauber auf Helden also keine Wirkung (unklar, ob irgendwo über eine Bytemaske gelesen wird). Trägt der Held die Kristallkugel (Gegenstand 264) irgendwo im Gepäck, wirkt der Zauber nicht (Meldung); die AE sind trotzdem bezahlt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_bannbaladin`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Praktisch wirkungslos gegen Helden.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-3"></a>
#### Böser Blick (Gegnerzauber Nr. 3) (`MSP_BOESER_BLICK`)

- **Im Code:** Gegnerzauber-ID 3 (`MSP_BOESER_BLICK`). Probe des Gegners auf MU/CH/CH, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: 8 AE. Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 2: auf einen Helden; ein übergelaufener Gegner setzt ihn nicht ein. Steht in den Spruchbüchern 1. Wirkung im Handler: Ziel: ein Held. Er wird abtrünnig und kämpft für die Gegner (bis zum Kampfende, Beherrschung brechen oder Hesinde-Wunder). Trägt der Held die Kristallkugel (Gegenstand 264) irgendwo im Gepäck, wirkt der Zauber nicht (Meldung); die AE sind trotzdem bezahlt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_boeser_blick`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Gefährlich: ein Held kämpft gegen die Gruppe.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-4"></a>
#### Horriphobus (Gegnerzauber Nr. 4) (`MSP_HORRIPHOBUS`)

- **Im Code:** Gegnerzauber-ID 4 (`MSP_HORRIPHOBUS`). Probe des Gegners auf MU/IN/CH, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: 7 AE. Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 2: auf einen Helden; ein übergelaufener Gegner setzt ihn nicht ein. Steht in den Spruchbüchern 1, 2, 7, 12. Wirkung im Handler: Ziel: ein Held. Er ist verängstigt und flieht; eine Übernahme durch Böser Blick endet. Trägt der Held die Kristallkugel (Gegenstand 264) irgendwo im Gepäck, wirkt der Zauber nicht (Meldung); die AE sind trotzdem bezahlt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_horriphobus`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Nimmt einen Helden aus dem Kampf.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-5"></a>
#### Axxeleratus (Gegnerzauber Nr. 5) (`MSP_AXXELERATUS`)

- **Im Code:** Gegnerzauber-ID 5 (`MSP_AXXELERATUS`). Probe des Gegners auf KL/GE/KK. AE-Kosten laut Tabelle: 7 AE. Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 1 bezeichnet ein verbündetes Ziel. Die reguläre Auswahl verwirft den Spruch schon vor der Zielsuche (Suchmodus 0 oder −1). Steht in den Spruchbüchern 9, 10. Wirkung im Handler: Ziel: ein verbündeter Gegner. Für den Rest des Kampfes ein Angriff mehr, AT +1, PA +1, Bewegungspunkte verdoppelt.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_axxeleratus`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Macht einen Verbündeten deutlich stärker.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-6"></a>
#### Balsam (Gegnerzauber Nr. 6) (`MSP_BALSAM`)

- **Im Code:** Gegnerzauber-ID 6 (`MSP_BALSAM`). Probe des Gegners auf KL/IN/CH. AE-Kosten laut Tabelle: variabel (−1). Balsam steht bei den Elfen in FST007_4 im Buch 11. Seine Zielart 1 ergibt beim normalen Angriff Suchmodus 0, bei einem Überläufer −1. Nur Werte über 0 gelangen zur Zielsuche. Die Prüfung auf mindestens 6 fehlende LE wird daher nie erreicht. TEST lässt in Kampf 46 einen handlungsfähigen Elf mit mindestens 5 AE und 5 BP den anderen lebenden Elf bei mindestens 14 fehlenden LE unabhängig vom Abstand behandeln. Die Probe bleibt bestehen. Wirkung im Handler: Ziel: ein verbündeter Gegner. Gerechnet wird die Hälfte der fehlenden LE. Im Original: Ist sie kleiner als 7, werden 7 LE geheilt (Kosten 7 AE, höchstens die vorhandene AE); ist sie 7 oder mehr, bleibt das Ergebnis auf „Abbruch“ (−4) stehen – das Ziel erleidet 4 Schaden, und der Zauber kostet nichts. Mit Fix 111 (W, teilweise) wird mindestens 7, sonst die Hälfte der fehlenden LE geheilt, gedeckelt durch die AE; Kosten gleich der Heilung.
- **Fixes:** 111 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_balsam`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Der Heilcode und die Auswahl sind getrennt. Nur TEST macht den Heilcode hier erreichbar.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-7"></a>
#### Blitz (Gegnerzauber Nr. 7) (`MSP_BLITZ`)

- **Im Code:** Gegnerzauber-ID 7 (`MSP_BLITZ`). Probe des Gegners auf KL/IN/GE, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: 5 AE. Fernzauber. Zielart 3 richtet sich gegen einen Helden. Überläufer verwerfen den Spruch vor der Zielsuche (Suchmodus 0). Steht in den Spruchbüchern 0, 1, 2, 5, 6, 7, 9, 11, 12. Wirkung im Handler: Ziel: Held oder Gegner. Geblendet für 3 Kampfrunden (Zug entfällt).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_blitz`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Setzt einen Helden drei Runden aus.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-8"></a>
#### Eisenrost (Gegnerzauber Nr. 8) (`MSP_EISENROST`)

- **Im Code:** Gegnerzauber-ID 8 (`MSP_EISENROST`). Probe des Gegners auf KL/CH/GE. AE-Kosten laut Tabelle: 5 AE. Fernzauber. Zielart 2: auf einen Helden; ein übergelaufener Gegner setzt ihn nicht ein. Steht in den Spruchbüchern 0, 8. Wirkung im Handler: Ziel Held: ohne Waffe in der rechten Hand 2 AE ohne Wirkung; schon zerbrochene Waffe: nichts (5 AE); unzerbrechliche Waffe: Fehlschlag; sonst zerbricht sie. Ziel Gegner: seine Waffe zerbricht (halber Schaden).
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_eisenrost`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Zerstört Waffen der Helden.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-9"></a>
#### Fulminictus (Gegnerzauber Nr. 9) (`MSP_FULMINICTUS`)

- **Im Code:** Gegnerzauber-ID 9 (`MSP_FULMINICTUS`). Probe des Gegners auf KL/GE/KK, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: variabel (−1). Fernzauber. Zielart 3 richtet sich gegen einen Helden. Überläufer verwerfen den Spruch vor der Zielsuche (Suchmodus 0). Steht in den Spruchbüchern 2, 3, 4, 5, 6, 7, 10, 11, 12. Wirkung im Handler: Ziel: ein Held (bzw. bei Übergelaufenen ein Gegner). Schaden 3W6 + Stufe des Gegners, gegen Helden halbiert, wenn sie den Asthenilring (286) oder den Ring (grün) (220) im Gepäck haben; höchstens so viel, wie der Gegner AE hat; direkt von der LE. Kosten gleich dem (halbierten) Schaden. Mit Fix 378 (W) fängt ein Gardianum-Schirm des Helden den Schaden ab, bis er verbraucht ist.
- **Fixes:** 378 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_fulminictus`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Der häufigste Schadenszauber der Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-10"></a>
#### Ignifaxius (Gegnerzauber Nr. 10) (`MSP_IGNIFAXIUS`)

- **Im Code:** Gegnerzauber-ID 10 (`MSP_IGNIFAXIUS`). Probe des Gegners auf KL/GE/FF, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: variabel (−1). Fernzauber. Zielart 3 richtet sich gegen einen Helden. Überläufer verwerfen den Spruch vor der Zielsuche (Suchmodus 0). Steht in den Spruchbüchern 3, 4, 5, 12. Wirkung im Handler: Ziel: ein Held (bzw. ein Gegner). Schaden Stufe × W6, gegen Helden halbiert durch Asthenilring oder Ring (grün) und noch einmal durch Feuerbann; höchstens die AE des Gegners; direkt von der LE. Danach verliert die Körperrüstung des Helden Schaden/10 RS (höchstens bis 0), AT und PA sinken für 1 Stunde um Stufe/2 (Gegner: dauerhaft). Kosten = Schaden. Mit Fix 378 (W) fängt ein Gardianum-Schirm ab; wird alles abgefangen, entfallen RS-Verlust und AT/PA-Abzug.
- **Fixes:** 378 (W)
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_ignifaxius`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Der stärkste Schadenszauber der Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-11"></a>
#### Plumbumbarum (Gegnerzauber Nr. 11) (`MSP_PLUMBUMBARUM`)

- **Im Code:** Gegnerzauber-ID 11 (`MSP_PLUMBUMBARUM`). Probe des Gegners auf CH/GE/KK, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: 5 AE. Fernzauber. Zielart 3 richtet sich gegen einen Helden. Überläufer verwerfen den Spruch vor der Zielsuche (Suchmodus 0). Steht in den Spruchbüchern 5. Wirkung im Handler: Ziel Held: AT −3 für 1 Stunde (der Heldenzauber wirkt nur 5 Kampfrunden). Ziel Gegner: AT −3.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_plumbumbarum`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Lang wirkender AT-Abzug.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-12"></a>
#### Saft, Kraft, Monstermacht (Gegnerzauber Nr. 12) (`MSP_SAFT_KRAFT`)

- **Im Code:** Gegnerzauber-ID 12 (`MSP_SAFT_KRAFT`). Probe des Gegners auf MU/IN/CH. AE-Kosten laut Tabelle: variabel (−1). Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 1 bezeichnet ein verbündetes Ziel. Die reguläre Auswahl verwirft den Spruch schon vor der Zielsuche (Suchmodus 0 oder −1). Steht in den Spruchbüchern 4, 5, 7, 10. Wirkung im Handler: Ziel: ein verbündeter Gegner. Für den Rest des Kampfes AT +5, PA −5, +5 Schaden je Treffer. Kosten W20 AE.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_saft_kraft`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Verstärkt einen Nahkämpfer der Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-13"></a>
#### Armatrutz (Gegnerzauber Nr. 13) (`MSP_ARMATRUTZ`)

- **Im Code:** Gegnerzauber-ID 13 (`MSP_ARMATRUTZ`). Probe des Gegners auf IN/GE/KK. AE-Kosten laut Tabelle: variabel (−1). Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 0: auf sich selbst. Steht in den Spruchbüchern 4. Wirkung im Handler: Nur auf sich selbst: RS steigt um einen Wert zwischen 1 und dem Höchstmaß, Kosten Wert × Wert AE. Höchstmaß ist die kleinste Zahl, deren Quadrat die AE erreicht – kann mehr kosten, als er hat (die AE fällt dann auf 0). Anders als beim Heldenzauber (Fix 159) gibt es dafür keinen Fix.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_armatrutz`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Selbstschutz gegnerischer Zauberer.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="gegner-14"></a>
#### Paralü (Gegnerzauber Nr. 14) (`MSP_PARALUE`)

- **Im Code:** Gegnerzauber-ID 14 (`MSP_PARALUE`). Probe des Gegners auf IN/CH/KK, erschwert um die MR des Ziels. AE-Kosten laut Tabelle: 13 AE. Berührungszauber (Ziel muss angrenzen, sonst läuft der Gegner hin). Zielart 3 richtet sich gegen einen Helden. Überläufer verwerfen den Spruch vor der Zielsuche (Suchmodus 0). Steht in den Spruchbüchern 3, 6, 7, 10. Wirkung im Handler: Ziel: Held oder Gegner. Versteinert. Ein versteinerter Held bleibt es nach dem Kampf, bis Verwandlung beenden oder ein Heiler hilft.
- **Codestellen:** `Quelle/Overlays/OVL032.CPP:g_mon_spell_descriptions`, `Quelle/Overlays/OVL032.CPP:g_mon_spell_repertoire`, `Quelle/Overlays/OVL192.CPP:Enemy::cast_spell`, `Quelle/Overlays/OVL194.CPP:Spell::cast`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_paralue`, `Quelle/Overlays/OVL151.CPP:enemy_spell_target_ok`
- **Deutung der KI:** Nimmt einen Helden ganz aus dem Kampf.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 6. Auffälligkeiten und mögliche Originalfehler

Nicht behoben im Patch (kein Fix vorhanden); jeweils „im Code gesehen, Absicht unklar“:

| Zauber / Stelle | Beobachtung im Code | Codestelle |
|---|---|---|
| Böser Blick (8) | die MR des Ziels wird zweimal aufgeschlagen | `Quelle/Overlays/OVL233.CPP:Cast::spell_boeser_blick` |
| 4. Stabzauber | Ersparnis doppelt: −2 in `Cast::cast` und −2 in `sub_ae_splash` | `Quelle/Overlays/OVL233.CPP`, `Quelle/Overlays/OVL076.CPP` |
| Nihilatio Gravitas (25), Solidirid (26) | gemerkte Stufe `g_spell_level` wird nie gelesen: ohne Wirkung | `Quelle/Overlays/OVL234.CPP` |
| Über Eis (32), Sturmgebrüll (85) | gesetzter Merker bzw. Zeitzähler wird nie gelesen | `Quelle/Overlays/OVL235.CPP`, `Quelle/Overlays/OVL237.CPP` |
| Transversalis (31) | in Dungeon 10 und 16 kosten 20 AE ohne Wirkung | `Quelle/Overlays/OVL235.CPP:spell_transversalis` |
| Ereigniszauber (Destructibo-Zweig, Geister beschwören, Motoricus, Tiere besprechen, Hexenblick, Mutabili, Weiches erstarre u. a.) | der Merker `g_spell_event` wird nirgends gesetzt; die Ereigniszweige sind tot | `Quelle/Overlays/OVL032.CPP:g_spell_event` |
| Respondami (14), Sensibar (44) | MR-Spalte gesetzt, Ziel ist der Zaubernde: eigene MR erschwert | `Quelle/Overlays/OVL032.CPP:g_spell_descriptions` |
| Illusionen zerstören (4) | kein Gegner wird je als Illusion markiert | `Quelle/Overlays/OVL233.CPP` |
| Odem Arcanum (42) | Sonderliste ohne Endmarke (`g_odem_items`) | `Quelle/Overlays/OVL235.CPP:spell_odem_arcanum` |
| Sanftmut beim Tollwut-Anfall | `if (test_spell(..))` wertet auch misslungene Proben als Erfolg | `Quelle/Overlays/OVL082.CPP` |
| Sanftmut beim verängstigten Helden | AE und Probe beim falschen Helden geprüft | `Quelle/Overlays/OVL129.CPP` |
| Gegnerzauber Bannbaladin | Wirkung auf Helden wird nirgends ausgewertet und nie zurückgesetzt | `Quelle/Overlays/OVL194.CPP` |
| Gegnerzauber Armatrutz | Höchstmaß kann mehr AE kosten als vorhanden (beim Heldenzauber Fix 159) | `Quelle/Overlays/OVL194.CPP` |

Seit 1.7 behebt ALLES die fehlenden Proben für Blitz (385) und Spurlos (386).

Vom Patch behoben (Zauber betreffend): 48 (A) Brenne toter Stoff, 54 (A) leeres Gegner-Spruchbuch, 110 (W) Stabzauber-Probe, 111 (W, teilweise) gegnerischer Balsam, 120 (W) automatischer Kampf, 148 (A) Zaubermenü für Nichtzauberer, 159 (W) Armatrutz, 161 (W) automatische Zaubersteigerung, 163 (A, teilweise) Lesen hinter der Zaubergruppen-Tabelle, 166 (W) Nihilatio, 173 (W) Hexenspeichel, 188 (W) Ziele bei Sondergegnern, 220 (W) Meditation, 372 (A) Zaubersteigerung für Nichtzauberer, 377 (W) Visibili, 378 (W) Gardianum.

- **Status:** im Code geprüft, im Spiel unbestätigt
