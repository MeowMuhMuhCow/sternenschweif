# Gegenstandsliste – Sternenschweif (aus dem Quelltext)

> **Hinweis:** Diese Liste wurde von einer KI aus dem rekonstruierten Quelltext erstellt. „Im Code“ ist das, was das Programm tatsächlich rechnet. „Deutung der KI“ ist die Auslegung der KI und kann falsch sein. Wer im Spiel etwas anderes beobachtet oder es genauer weiß: bitte im Crystals-DSA-Forum melden.
>
> **Stand:** Bugfix-Fassung 1.5 (11.12.2026) zur deutschen GOG-Fassung C1.02. Alle Angaben gelten für das Originalverhalten. Wo ein Fix des Patches etwas ändert, steht die Fix-Nummer dabei, mit Stufe W (in WICHTIG und ALLES) oder A (nur in ALLES); Liste aller Fixes: `BUGFIXES.md`.

- **Grundlage:** rekonstruierter Quelltext `Quelle/` (Sternenschweif 1.5) mit den Tabellen im Datensegment (`Quelle/Overlays/OVL032.CPP` und die Daten der Gegenstandsmodule), dazu die Spieldateien aus `STAR.DAT`: `ITEMS.DAT` (Werte, 14 Bytes je Gegenstand), `ITEMS.LTX` (Namen), `CHEST.DAT` (Truhen), `DOOR.DAT` (Schlösser) und `FIGHT.LST` (Kampfbeute). „Im Original“ heißt: ohne Fanpatch.
- **Nicht im Code:** Wo die Truhen und Kämpfe liegen, steht nicht im Programm; die Truhennummern hier sind die Satznummern in `CHEST.DAT`, die Kampfnamen die Kennungen aus `FIGHT.LST` (Orte dazu in der Kampfliste, `Kampfliste.md`). Welche Läden es in welcher Stadt gibt, steht in den Ortsdaten und ist hier nicht ausgewertet; angegeben ist nur der Sortimentswert. Gegenstände, die Dungeon- und Ortsereignisse direkt geben, stehen unter „Weitere Stellen im Code“ mit „gibt/erzeugt“.
- **Prüfstand:** Jede Angabe unter „Im Code“ wurde gegen die genannte Codestelle bzw. Datei nachgelesen („Status: im Code geprüft“). „Im Spiel bestätigt“ setzen wir erst, wenn Spieler es im Spiel nachgeprüft haben.

## Inhaltsverzeichnis

1. [Allgemeine Regeln im Code](#1-allgemeine-regeln-im-code)
2. [Gegenstände ohne jede Spielwirkung im Code](#2-gegenstände-ohne-jede-spielwirkung-im-code)
3. [Übersichtstabelle aller 351 Einträge](#3-übersichtstabelle-aller-351-einträge-itemsdat)
4. [Alle Einträge im Detail](#4-alle-einträge-im-detail)

---

## 1. Allgemeine Regeln im Code

### Werte aus ITEMS.DAT (`Quelle/Overlays/OVL182.CPP:Items::Items`)

- **Im Code:** Jeder Gegenstand hat 14 Bytes: Bild, Typbits (Rüstung, Waffe, benutzbar, Nahrung, stapelbar, Kraut/Trank/Gift, nicht ablegbar, dazu Platzbits für Schmuck), Untertyp, Tabellenindex, Gewicht in Unzen, Preis mit Preiseinheit (1 = Heller, 10 = Silbertaler, 100 = Dukaten), Sortimentswert und Magie-Merker. ITEMS.DAT hat 352 Sätze (ID 0 „Bloße Hand“ ist leer, der Satz mit lauter −1 dahinter beendet die Tabelle). ITEMS.LTX hat 356 Namen: Nr. 352 „Dukaten“ dient als Pseudo-Gegenstand für Geld in Truhen und Ablagen, Nr. 353–355 (200 Pfeile, 50 Bolzen, 20 Kletterhaken) haben keinen Gegenstandssatz.
- **Handel:** Ein Laden führt einen Gegenstand, wenn seine Stufe höchstens so groß ist wie der Sortimentswert; Waffen und Rüstungen nur beim Waffenhändler, Kräuter/Tränke/Gifte nur beim Kräuterhändler, alles andere beim Krämer. Dazu kommen drei feste Zusatzwaren je Laden. Sortimentswert 0 heißt: nie im normalen Sortiment. Gegenstände mit Sortimentswert 0 schreibt das Spiel beim ersten Fund ins Tagebuch (`Quelle/Overlays/OVL085.CPP:give_hero_new_item`). (`Quelle/Overlays/OVL226.CPP:Shop::build_wares`)
- **Status:** im Code geprüft, im Spiel unbestätigt

### Inventarplätze (`Quelle/Overlays/OVL083.CPP:can_item_at_pos`)

- **Im Code:** Waffen nur in die Hände (Platz 3 rechts, Platz 12 links). Rüstungen nach Untertyp: 0 Kopf (Platz 0), 5 Beine (5), 10 Körper (10), 14 Füße (14), 9 Schild (in der Hand). Schmuck über Platzbits: Kopf (0), Gürtel (7), Hals (8), Umhang (9), Armreif (2/11), Ring (4/13), Arme (1/6). Die Platznamen sind aus der Belegung abgeleitet (Ringe, Amulette, Gürtel), im Code stehen nur Nummern. Zweihänder (Waffenart 6) belegen beide Hände.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Waffen (`Quelle/Overlays/OVL079.CPP:hero_attack_damage`)

- **Im Code:**
  - **Schaden:** Würfel der Waffentabelle (`g_weapons_table`, 78 Einträge); im Nahkampf zusätzlich +1 TP je KK-Punkt über dem KK-Zuschlagswert. Danach Saft-Kraft-Monstermacht, Waffengift, Ecliptifactus (doppelt), dann zieht der Rüstungsschutz des Gegners ab.
  - **Magische Gegner** (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe; Gegner mit Magie-Merker in MONSTER.DAT) nehmen nur Schaden von Waffen, deren Inventarplatz das Magie-Bit hat. Das Bit kommt beim Erzeugen aus dem Magie-Merker in ITEMS.DAT. Fix 359 (nicht umgesetzt) betrifft geweihte Waffen, die „magisch“ verlieren.
  - **Zuschläge gegen Gegnerarten** gibt es nur bei: Säbel (magisch) +1 gegen Skelette und Zombies, Silberstreitkolben +4 gegen Skelette, Drachentöter +10 gegen den Arkandor; Kukrisdolch und Kukrismengbilar ersetzen den Schaden einmalig durch 20–99 (gegen den Arkandor 4–25).
  - **AT/PA:** Die Modifikatoren der Waffe gelten, solange sie in der rechten Hand liegt. Die Behinderung (BE) zieht von AT BE/2 und von PA BE/2 (bei ungerader BE PA 1 mehr) ab (`Quelle/Overlays/OVL077.C:hero_at`).
  - **Bruch:** Pariert ein Held mit gleichem Wurf wie der Angreifer, gibt es eine Bruchprobe: Ist der Bruchfaktor über 3, bricht die Waffe bei W12 + BF > 15, sonst steigt der BF um 1 (höchstens 20). BF −99 heißt unzerbrechlich. Der Schleifstein senkt den BF wieder bis Grundwert + 1. (`Quelle/Overlays/OVL158.CPP`, `Quelle/Overlays/OVL159.CPP`, `Quelle/Overlays/OVL161.CPP`)
  - **Fernkampf:** Waffen mit Klasse ≥ 4 in der Waffentabelle sind Fernwaffen (Angriff nur auf Distanz). Probe auf Wurfwaffen (Untertyp 8) bzw. sonst Schußwaffen mit Grundzuschlag der Fernkampftabelle + 2 je Entfernungsstufe − 2 × Zielgröße (Held 3, Zwerg 2, Gegner nach MONSTER.DAT). Gelingt sie, gilt der Schadenszuschlag der Entfernungsstufe (bis 2, 4, 6, 9, 15, 20, über 20 Felder), sonst kein Schaden. Kein KK-Zuschlag. Bögen brauchen Pfeile, Armbrüste Bolzen in der linken Hand (je Schuss eins). Geworfene Waffen kommen nach dem Kampf zurück. (`Quelle/Overlays/OVL157.CPP:range_attack_check_ammo`)
  - **Waffengift:** Gift auf der Waffe wirkt bei jedem Treffer, der durch die Rüstung geht, und verbraucht je Treffer eine Ladung (`Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Licht (`Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/SEG010.CPP:sub_light_timers`)

- **Im Code:** Der Lichtwert der Gruppe (im Code `group_mr_bonus` genannt) zählt je Held: brennende Fackel +2, brennende Laterne +3, Magierstab ab Stabzauberstufe 2 +3; höchstens 5. Dunkelheit (Zauber) setzt −5, dann gibt es im Kampf AT −4; Flim Flam +5. Fackeln brennen 2,5 Stunden, Laternen 25 Stunden (Zähler alle 15 Spielminuten).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Essen, Trinken, Kräuter, Tränke (`Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL254.CPP`)

- **Im Code:** Nahrung mit Untertyp 1 senkt den Hunger um den Tabellenindex, Getränke (Untertyp 0) den Durst. Alkohol macht betrunken. Kräuter (Untertyp 0) wirken nach `herb_effect`; giftige und nicht essbare Kräuter werden verweigert. Tränke (Untertyp 1) wirken nach `potion_effect`, die leere Flasche (Glas- oder Bronzeflasche) kommt meist zurück. Zeitwirkungen (Gulmond, Belmart, Menchal, Atmonblüte, Elixiere) belegen einen der 20 Wirkungsplätze des Helden; sind alle belegt, wird Platz 0 vorzeitig beendet (Fix 369, W: im Heldenbogen geschah das im Original nicht wirklich). Gegenstände lassen sich auch auf das Essen/Trinken-Feld des Heldenbogens ziehen, dann wird direkt `consume` aufgerufen.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 2. Gegenstände ohne jede Spielwirkung im Code

- **Im Code:** Bei diesen Gegenständen fragt der Quelltext weder die Gegenstandsnummer noch eine Eigenschaft ab, über die sie wirken könnten (keine Waffe, keine Rüstung, nicht benutzbar, keine Nahrung, kein Kraut, keine Rezeptzutat, kein Schlüssel in den Schlossdaten). Sie haben nur Gewicht und Preis; manche gibt ein Ereignis oder eine Truhe:
  24. Wurfhaken, 27. Hammer, 31. Glasflasche, 32. Strickleiter, 34. Messingspiegel, 38. Trinkhorn, 39. Silberschmuck, 40. Kletterhaken, 74. Goldschmuck, 94. Praios Amulett, 162. Feueramulett, 173. Amulett (rot), 177. Mondscheibe (rot), 188. Amulett, 192. Münzen (rot), 207. Ring (blau), 221. Schmuck (rot), 247. Schmuck (grün), 250. Edelsteine, 260. Kristall, 261. Stab, 262. Leuchtstab (grün), 263. Leuchtstab (orange), 275. Orkschmuck, 280. Zwergengoldschlüssel, 282. Mondsichelamulett, 287. Edelsteine (grün), 288. Münzen (grün), 292. Ring (schwarz), 293. Luchsohr, 320. Edelstein, 321. Spiegelamulett, 345. Drachenkopfring.
- **Deutung der KI:** Sieht so aus, als wären das vor allem Wertgegenstände zum Verkaufen und Überbleibsel aus der Schicksalsklinge (Wurfhaken, Strickleiter, Kletterhaken, Messingspiegel). Auffällig sind das Feueramulett und die Amulette ohne Wirkung sowie der Geldscheißer, der im Spiel nie entstehen kann. Wer im Spiel doch eine Wirkung beobachtet: bitte melden.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 3. Übersichtstabelle aller 351 Einträge (`ITEMS.DAT`)

| ID | Name | Typ | Gewicht (Unzen) | Grundpreis (Heller) | Kampf-/Rüstungswerte | Wirkung im Code |
|---:|---|---|---:|---:|---|---|
| 1 | [Schwert](#item-1) | Waffe | 80 | 850 | TP 1W6+4, KK 14, BF 2, AT ±0/PA ±0 | nur Tabellenwerte |
| 2 | [Knüppel](#item-2) | Waffe | 60 | 50 | TP 1W6+1, KK 14, BF 6, AT −1/PA −3 | nur Tabellenwerte |
| 3 | [Säbel](#item-3) | Waffe | 60 | 600 | TP 1W6+3, KK 15, BF 2, AT ±0/PA ±0 | nur Tabellenwerte |
| 4 | [Messer](#item-4) | Waffe | 10 | 50 | TP 1W6, KK 16, BF 4, AT −3/PA −4 | ja (siehe Eintrag) |
| 5 | [Speer](#item-5) | Waffe | 80 | 300 | TP 1W6+3, BF 5, AT ±0/PA −3, Fernkampf | ja (siehe Eintrag) |
| 6 | [Kurzschwert](#item-6) | Waffe | 40 | 450 | TP 1W6+2, KK 15, BF 1, AT ±0/PA −1 | nur Tabellenwerte |
| 7 | [Schild](#item-7) | Rüstung | 140 | 250 | RS 1, BE 0 (Schildhand (Platz 3/12)) | nur Tabellenwerte |
| 8 | [Kriegsbeil (alte Axt)](#item-8) | Waffe | 120 | 450 | TP 1W6+4, KK 14, BF 5, AT ±0/PA −3 | nur Tabellenwerte |
| 9 | [Kurzbogen](#item-9) | Waffe | 20 | 450 | TP 1W6+3, BF 0, AT ±0/PA ±0, Fernkampf | ja (siehe Eintrag) |
| 10 | [Pfeil](#item-10) | Waffe, stapelbar | 4 | 5 | TP –, BF 0, AT ±0/PA ±0 | ja (siehe Eintrag) |
| 11 | [Streitaxt](#item-11) | Waffe | 150 | 1100 | TP 2W6+4, KK 14, BF 3, AT −1/PA −4 | ja (siehe Eintrag) |
| 12 | [Armbrust](#item-12) | Waffe | 200 | 1230 | TP 1W6+6, BF 0, AT ±0/PA ±0, Fernkampf | ja (siehe Eintrag) |
| 13 | [Bolzen](#item-13) | Waffe, stapelbar | 5 | 8 | TP –, BF 0, AT ±0/PA ±0 | ja (siehe Eintrag) |
| 14 | [Dolch](#item-14) | Waffe | 20 | 200 | TP 1W6+1, KK 15, BF 3, AT −2/PA −3 | ja (siehe Eintrag) |
| 15 | [Eisenschild](#item-15) | Rüstung | 200 | 450 | RS 2, BE 1 (Schildhand (Platz 3/12)) | ja (siehe Eintrag) |
| 16 | [Wurfbeil](#item-16) | Waffe | 60 | 350 | TP 1W6+3, BF 4, AT −1/PA −3, Fernkampf | ja (siehe Eintrag) |
| 17 | [Wurfstern](#item-17) | Waffe, stapelbar | 15 | 250 | TP 1W6+1, BF 0, AT ±0/PA ±0, Fernkampf | nur Tabellenwerte |
| 18 | [Zweihänder](#item-18) | Waffe | 160 | 1350 | TP 2W6+4, KK 14, BF 3, AT −2/PA −3 | nur Tabellenwerte |
| 19 | [Langbogen](#item-19) | Waffe | 30 | 500 | TP 1W6+4, BF 0, AT ±0/PA ±0, Fernkampf | ja (siehe Eintrag) |
| 20 | [Morgenstern](#item-20) | Waffe | 120 | 500 | TP 1W6+5, KK 15, BF 5, AT −1/PA −3 | nur Tabellenwerte |
| 21 | [Vulkanglasdolch](#item-21) | Waffe, magisch | 30 | 500 | TP 1W6, KK 16, BF 6, AT −2/PA −3 | nur Tabellenwerte |
| 22 | [Fackel (brennend)](#item-22) | benutzbar | 20 | 5 | – | ja (siehe Eintrag) |
| 23 | [Bier](#item-23) | Nahrung | 40 | 3 | – | ja (siehe Eintrag) |
| 24 | [Wurfhaken](#item-24) | ohne Typ | 30 | 100 | – | keine |
| 25 | [Laterne (nicht brennend)](#item-25) | benutzbar | 15 | 30 | – | ja (siehe Eintrag) |
| 26 | [Brecheisen](#item-26) | ohne Typ | 90 | 100 | – | ja (siehe Eintrag) |
| 27 | [Hammer](#item-27) | ohne Typ | 20 | 60 | – | keine |
| 28 | [Angelhaken](#item-28) | ohne Typ | 1 | 2 | – | ja (siehe Eintrag) |
| 29 | [Buch (leer)](#item-29) | benutzbar | 30 | 400 | – | ja (siehe Eintrag) |
| 30 | [Wasserschlauch](#item-30) | Nahrung | 40 | 20 | – | ja (siehe Eintrag) |
| 31 | [Glasflasche](#item-31) | ohne Typ | 10 | 2 | – | keine |
| 32 | [Strickleiter](#item-32) | ohne Typ | 70 | 120 | – | keine |
| 33 | [Wurfaxt](#item-33) | Waffe | 120 | 350 | TP 1W6+3, BF 4, AT −1/PA −4, Fernkampf | ja (siehe Eintrag) |
| 34 | [Messingspiegel](#item-34) | ohne Typ | 20 | 120 | – | keine |
| 35 | [Dietriche](#item-35) | ohne Typ | 15 | 1200 | – | ja (siehe Eintrag) |
| 36 | [Schreibzeug](#item-36) | benutzbar | 10 | 150 | – | ja (siehe Eintrag) |
| 37 | [Harfe](#item-37) | benutzbar | 40 | 1000 | – | ja (siehe Eintrag) |
| 38 | [Trinkhorn](#item-38) | ohne Typ | 20 | 10 | – | keine |
| 39 | [Silberschmuck](#item-39) | Schmuck/Ausrüstung | 10 | 50 | – | keine |
| 40 | [Kletterhaken](#item-40) | stapelbar | 5 | 5 | – | keine |
| 41 | [Öl](#item-41) | benutzbar | 60 | 100 | – | ja (siehe Eintrag) |
| 42 | [Bronzeflasche](#item-42) | ohne Typ | 50 | 80 | – | ja (siehe Eintrag) |
| 43 | [Eisenhelm](#item-43) | Rüstung | 180 | 800 | RS 3, BE 2 (Kopf (Platz 0)) | ja (siehe Eintrag) |
| 44 | [Pike](#item-44) | Waffe | 150 | 500 | TP 1W6+3, KK 19, BF 7, AT −1/PA −4 | nur Tabellenwerte |
| 45 | [Proviantpaket](#item-45) | Nahrung, stapelbar | 20 | 30 | – | ja (siehe Eintrag) |
| 46 | [Flöte](#item-46) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 47 | [Alchimieset](#item-47) | ohne Typ | 100 | 2000 | – | ja (siehe Eintrag) |
| 48 | [Hemd](#item-48) | Rüstung | 30 | 20 | RS 1, BE 0 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 49 | [Hose](#item-49) | Rüstung | 30 | 30 | RS 0, BE 0 (Beine (Platz 5)) | ja (siehe Eintrag) |
| 50 | [Schuhe](#item-50) | Rüstung | 40 | 10 | RS 0, BE 0 (Füße (Platz 14)) | ja (siehe Eintrag) |
| 51 | [Stiefel](#item-51) | Rüstung | 75 | 90 | RS 0, BE 0 (Füße (Platz 14)) | ja (siehe Eintrag) |
| 52 | [Schneeschuhe](#item-52) | Rüstung | 40 | 50 | RS 0, BE 0 (Füße (Platz 14)) | ja (siehe Eintrag) |
| 53 | [Lederharnisch](#item-53) | Rüstung | 180 | 800 | RS 3, BE 3 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 54 | [Schuppenpanzer](#item-54) | Rüstung | 480 | 10000 | RS 5, BE 4 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 55 | [Shurinknollengift](#item-55) | Trank/Gift | 10 | 7000 | – | ja (siehe Eintrag) |
| 56 | [Araxgift](#item-56) | Trank/Gift | 10 | 3500 | – | ja (siehe Eintrag) |
| 57 | [Angstgift](#item-57) | Trank/Gift | 10 | 2500 | – | ja (siehe Eintrag) |
| 58 | [Schlafgift](#item-58) | Trank/Gift | 10 | 3500 | – | ja (siehe Eintrag) |
| 59 | [Goldleim](#item-59) | Trank/Gift | 10 | 3000 | – | ja (siehe Eintrag) |
| 60 | [Vierblättrige Einbeere](#item-60) | Kraut, stapelbar | 1 | 70 | – | ja (siehe Eintrag) |
| 61 | [Wirselkraut](#item-61) | Kraut, stapelbar | 1 | 700 | – | ja (siehe Eintrag) |
| 62 | [Eitriger Krötenschemel](#item-62) | Kraut, stapelbar | 1 | 1500 | – | ja (siehe Eintrag) |
| 63 | [Gulmond Blatt](#item-63) | Kraut, stapelbar | 1 | 600 | – | ja (siehe Eintrag) |
| 64 | [Tarnele](#item-64) | Kraut, stapelbar | 1 | 50 | – | ja (siehe Eintrag) |
| 65 | [Fackel (nicht brennend)](#item-65) | benutzbar | 20 | 5 | – | ja (siehe Eintrag) |
| 66 | [Streitkolben](#item-66) | Waffe | 110 | 500 | TP 1W6+4, KK 13, BF 1, AT ±0/PA −2 | nur Tabellenwerte |
| 67 | [Degen](#item-67) | Waffe | 35 | 550 | TP 1W6+3, KK 16, BF 3, AT ±0/PA −1 | nur Tabellenwerte |
| 68 | [Florett](#item-68) | Waffe | 30 | 500 | TP 1W6+3, KK 16, BF 3, AT ±0/PA −1 | nur Tabellenwerte |
| 69 | [Kampfstab](#item-69) | Waffe | 70 | 150 | TP 1W6+1, KK 15, BF 5, AT ±0/PA −1 | ja (siehe Eintrag) |
| 70 | [Kristallkugel (Händlerware)](#item-70) | ohne Typ | 50 | 2000 | – | ja (siehe Eintrag) |
| 71 | [Peitsche](#item-71) | Waffe | 60 | 300 | TP 1W6, KK 19, BF 2, AT ±0/PA −6 | nur Tabellenwerte |
| 72 | [Decke](#item-72) | ohne Typ | 60 | 20 | – | ja (siehe Eintrag) |
| 73 | [Schaufel](#item-73) | ohne Typ | 80 | 100 | – | ja (siehe Eintrag) |
| 74 | [Goldschmuck](#item-74) | Schmuck/Ausrüstung | 15 | 2000 | – | keine |
| 75 | [Robe (leicht)](#item-75) | Rüstung | 50 | 50 | RS 0, BE 0 (Körper (Platz 10), Umhang (Platz 9)) | ja (siehe Eintrag) |
| 76 | [Robe (schwer)](#item-76) | Rüstung | 200 | 2000 | RS 0, BE 0 (Körper (Platz 10), Umhang (Platz 9)) | nur Tabellenwerte |
| 77 | [Topfhelm](#item-77) | Rüstung | 100 | 500 | RS 2, BE 1 (Kopf (Platz 0)) | nur Tabellenwerte |
| 78 | [Lederhelm](#item-78) | Rüstung | 90 | 400 | RS 1, BE 0 (Kopf (Platz 0)) | nur Tabellenwerte |
| 79 | [Waffenrock](#item-79) | Rüstung | 120 | 500 | RS 2, BE 2 (Körper (Platz 10)) | nur Tabellenwerte |
| 80 | [Kettenhemd](#item-80) | Rüstung | 320 | 2000 | RS 4, BE 4 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 81 | [Krötenhaut](#item-81) | Rüstung | 150 | 600 | RS 3, BE 3 (Körper (Platz 10)) | nur Tabellenwerte |
| 82 | [Plattenzeug](#item-82) | Rüstung | 100 | 600 | RS 2, BE 1 (Untertyp 1, Arme (Platz 1/6)) | ja (siehe Eintrag) |
| 83 | [Kettenzeug](#item-83) | Rüstung | 80 | 500 | RS 1, BE 1 (Untertyp 1, Arme (Platz 1/6)) | ja (siehe Eintrag) |
| 84 | [Lederzeug](#item-84) | Rüstung | 70 | 400 | RS 1, BE 0 (Untertyp 1, Arme (Platz 1/6)) | nur Tabellenwerte |
| 85 | [Zunderkästchen](#item-85) | benutzbar | 25 | 80 | – | ja (siehe Eintrag) |
| 86 | [Schleifstein](#item-86) | benutzbar | 25 | 90 | – | ja (siehe Eintrag) |
| 87 | [Essbesteck](#item-87) | ohne Typ | 10 | 50 | – | ja (siehe Eintrag) |
| 88 | [Essgeschirr](#item-88) | ohne Typ | 50 | 600 | – | ja (siehe Eintrag) |
| 89 | [Lakritze](#item-89) | Nahrung, stapelbar | 1 | 3 | – | ja (siehe Eintrag) |
| 90 | [Bonbons](#item-90) | Nahrung, stapelbar | 1 | 10 | – | ja (siehe Eintrag) |
| 91 | [Weinflasche](#item-91) | Nahrung | 40 | 5 | – | ja (siehe Eintrag) |
| 92 | [Schnapsflasche](#item-92) | Nahrung | 40 | 10 | – | ja (siehe Eintrag) |
| 93 | [Hacke](#item-93) | ohne Typ | 200 | 200 | – | ja (siehe Eintrag) |
| 94 | [Praios Amulett](#item-94) | Schmuck/Ausrüstung | 10 | 1500 | – | keine |
| 95 | [Laute](#item-95) | benutzbar | 200 | 1500 | – | ja (siehe Eintrag) |
| 96 | [Wintermantel](#item-96) | Rüstung | 120 | 500 | RS 1, BE 1 (Körper (Platz 10), Umhang (Platz 9)) | ja (siehe Eintrag) |
| 97 | [Netz](#item-97) | ohne Typ | 35 | 100 | – | ja (siehe Eintrag) |
| 98 | [Wurfmesser](#item-98) | Waffe | 10 | 100 | TP 1W6, BF 4, AT −3/PA −4, Fernkampf | nur Tabellenwerte |
| 99 | [Sichel](#item-99) | Waffe | 30 | 250 | TP 1W6+2, KK 17, BF 5, AT −3/PA −4 | nur Tabellenwerte |
| 100 | [Sense](#item-100) | Waffe | 100 | 350 | TP 1W6+3, KK 17, BF 6, AT −3/PA −4 | nur Tabellenwerte |
| 101 | [Kriegshammer](#item-101) | Waffe | 150 | 1000 | TP 2W6+3, KK 15, BF 2, AT −2/PA −4 | nur Tabellenwerte |
| 102 | [Dreizack](#item-102) | Waffe | 90 | 450 | TP 1W6+3, KK 15, BF 3, AT ±0/PA −3 | nur Tabellenwerte |
| 103 | [Hellebarde](#item-103) | Waffe | 150 | 750 | TP 1W6+4, KK 15, BF 5, AT −1/PA −3 | nur Tabellenwerte |
| 104 | [Dreschflegel](#item-104) | Waffe | 100 | 150 | TP 1W6+2, KK 13, BF 6, AT −2/PA −3 | nur Tabellenwerte |
| 105 | [Zweililien](#item-105) | Waffe | 80 | 950 | TP 1W6+3, KK 18, BF 4, AT −1/PA −1 | nur Tabellenwerte |
| 106 | [Ochsenherde](#item-106) | Waffe | 240 | 1100 | TP 3W6+3, KK 17, BF 4, AT −3/PA −4 | nur Tabellenwerte |
| 107 | [Basiliskenzunge](#item-107) | Waffe | 25 | 250 | TP 1W6+1, KK 16, BF 4, AT −2/PA −3 | ja (siehe Eintrag) |
| 108 | [Ogerfänger](#item-108) | Waffe | 30 | 950 | TP 1W6+2, KK 15, BF 4, AT −2/PA −3 | nur Tabellenwerte |
| 109 | [Mengbilar](#item-109) | Waffe | 20 | 1100 | TP 1W6+1, KK 16, BF 7, AT −3/PA −4 | ja (siehe Eintrag) |
| 110 | [Dolch (schwer)](#item-110) | Waffe | 30 | 300 | TP 1W6+2, KK 15, BF 2, AT −1/PA −2 | nur Tabellenwerte |
| 111 | [Rondrakamm](#item-111) | Waffe | 150 | 1400 | TP 2W6+2, KK 15, BF 3, AT −2/PA −2 | nur Tabellenwerte |
| 112 | [Entermesser](#item-112) | Waffe | 70 | 450 | TP 1W6+3, KK 15, BF 2, AT ±0/PA −1 | nur Tabellenwerte |
| 113 | [Bastardschwert](#item-113) | Waffe | 140 | 1100 | TP 1W6+5, KK 14, BF 2, AT −1/PA −2 | nur Tabellenwerte |
| 114 | [Tuzakmesser](#item-114) | Waffe | 135 | 2000 | TP 1W6+6, KK 15, BF 1, AT −2/PA −2 | nur Tabellenwerte |
| 115 | [Rabenschnabel](#item-115) | Waffe | 90 | 1100 | TP 1W6+4, KK 16, BF 3, AT −1/PA −3 | nur Tabellenwerte |
| 116 | [Brabakbengel](#item-116) | Waffe | 120 | 800 | TP 1W6+5, KK 14, BF 1, AT −1/PA −2 | nur Tabellenwerte |
| 117 | [Rapier](#item-117) | Waffe | 35 | 600 | TP 1W6+3, KK 16, BF 4, AT ±0/PA −1 | nur Tabellenwerte |
| 118 | [Khunchomer](#item-118) | Waffe | 70 | 700 | TP 1W6+4, KK 14, BF 2, AT ±0/PA −1 | nur Tabellenwerte |
| 119 | [Doppelkhunchomer](#item-119) | Waffe | 150 | 1250 | TP 1W6+6, KK 15, BF 3, AT −1/PA −3 | nur Tabellenwerte |
| 120 | [Kupferscheibe](#item-120) | ohne Typ | 5 | 100 | – | ja (siehe Eintrag) |
| 121 | [Seil](#item-121) | ohne Typ | 55 | 70 | – | ja (siehe Eintrag) |
| 122 | [Shurinknolle](#item-122) | Kraut, stapelbar | 1 | 800 | – | ja (siehe Eintrag) |
| 123 | [Belmart Blatt](#item-123) | Kraut, stapelbar | 1 | 1200 | – | ja (siehe Eintrag) |
| 124 | [Donfstengel](#item-124) | Kraut, stapelbar | 1 | 2000 | – | ja (siehe Eintrag) |
| 125 | [Menchalkaktus](#item-125) | Kraut, stapelbar | 1 | 2000 | – | ja (siehe Eintrag) |
| 126 | [Alraune](#item-126) | Kraut, stapelbar | 1 | 80 | – | ja (siehe Eintrag) |
| 127 | [Atmonblüte](#item-127) | Kraut, stapelbar | 1 | 3000 | – | ja (siehe Eintrag) |
| 128 | [Ilmenblatt](#item-128) | Kraut, stapelbar | 1 | 1100 | – | ja (siehe Eintrag) |
| 129 | [Finagebäumchen](#item-129) | Kraut, stapelbar | 1 | 800 | – | ja (siehe Eintrag) |
| 130 | [Jorugawurzel](#item-130) | Kraut, stapelbar | 1 | 1800 | – | ja (siehe Eintrag) |
| 131 | [Thonnysblüte](#item-131) | Kraut, stapelbar | 1 | 3500 | – | ja (siehe Eintrag) |
| 132 | [Lotosblüte](#item-132) | Kraut, stapelbar | 1 | 2000 | – | ja (siehe Eintrag) |
| 133 | [Zauberstab](#item-133) | Waffe, nicht ablegbar, magisch | 70 | 10000 | TP 1W6+1, KK 15, BF unzerbr., AT ±0/PA ±0 | ja (siehe Eintrag) |
| 134 | [Skraja](#item-134) | Waffe | 90 | 500 | TP 1W6+3, KK 13, BF 4, AT ±0/PA −2 | nur Tabellenwerte |
| 135 | [Kriegsbeil (Zwergengrab)](#item-135) | Waffe | 120 | 500 | TP 1W6+4, KK 13, BF 2, AT −2/PA −4 | nur Tabellenwerte |
| 136 | [Orknase](#item-136) | Waffe | 120 | 600 | TP 1W6+5, KK 14, BF 2, AT −1/PA −3 | nur Tabellenwerte |
| 137 | [Schneidzahn](#item-137) | Waffe | 50 | 500 | TP 1W6+4, BF 0, AT ±0/PA ±0, Fernkampf | nur Tabellenwerte |
| 138 | [Robbentöter](#item-138) | Waffe | 70 | 600 | TP 1W6+3, KK 15, BF 2, AT ±0/PA ±0 | nur Tabellenwerte |
| 139 | [Wolfmesser](#item-139) | Waffe | 50 | 900 | TP 1W6+3, KK 15, BF 2, AT ±0/PA −1 | nur Tabellenwerte |
| 140 | [Hexenbesen](#item-140) | Waffe, nicht ablegbar, magisch | 60 | 2000 | TP 1W6+1, KK 15, BF unzerbr., AT ±0/PA ±0 | ja (siehe Eintrag) |
| 141 | [Lotosgift](#item-141) | Trank/Gift | 10 | 10000 | – | ja (siehe Eintrag) |
| 142 | [Kukris](#item-142) | Trank/Gift | 10 | 9000 | – | ja (siehe Eintrag) |
| 143 | [Bannstaub](#item-143) | Trank/Gift | 10 | 25000 | – | ja (siehe Eintrag) |
| 144 | [Krötenschemelgift](#item-144) | Trank/Gift | 10 | 1500 | – | ja (siehe Eintrag) |
| 145 | [Heiltrank](#item-145) | Trank/Gift | 10 | 1000 | – | ja (siehe Eintrag) |
| 146 | [Starker Heiltrank](#item-146) | Trank/Gift | 60 | 2400 | – | ja (siehe Eintrag) |
| 147 | [MU Elixier](#item-147) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 148 | [KL Elixier](#item-148) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 149 | [CH Elixier](#item-149) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 150 | [FF Elixier](#item-150) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 151 | [GE Elixier](#item-151) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 152 | [IN Elixier](#item-152) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 153 | [KK Elixier](#item-153) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 154 | [Zaubertrank](#item-154) | Trank/Gift | 10 | 1000 | – | ja (siehe Eintrag) |
| 155 | [Starker Zaubertrank](#item-155) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 156 | [Olginwurzel](#item-156) | Kraut, stapelbar | 1 | 200 | – | ja (siehe Eintrag) |
| 157 | [Kairanhalm](#item-157) | Kraut, stapelbar | 1 | 150 | – | ja (siehe Eintrag) |
| 158 | [Bastardschwert (magisch)](#item-158) | Waffe, magisch | 50 | 1100 | TP 1W6+5, KK 14, BF -5, AT −2/PA −3 | nur Tabellenwerte |
| 159 | [Orknase (magisch)](#item-159) | Waffe, magisch | 120 | 600 | TP 1W6+10, KK 14, BF unzerbr., AT −2/PA −8 | nur Tabellenwerte |
| 160 | [Kurzschwert (magisch)](#item-160) | Waffe, magisch | 40 | 450 | TP 1W6+2, KK 15, BF unzerbr., AT +2/PA −1 | nur Tabellenwerte |
| 161 | [Sichel (magisch)](#item-161) | Waffe, magisch | 30 | 250 | TP 1W6+2, KK 17, BF 5, AT −3/PA −4 | ja (siehe Eintrag) |
| 162 | [Feueramulett](#item-162) | magisch | 10 | 1000 | – | keine |
| 163 | [Amulett (blau)](#item-163) | magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 164 | [Depotschein (Lagerhaus 1)](#item-164) | ohne Typ | 5 | 20 | – | ja (siehe Eintrag) |
| 165 | [Ring (rot)](#item-165) | benutzbar, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 166 | [Expurgicum](#item-166) | benutzbar | 60 | 1000 | – | ja (siehe Eintrag) |
| 167 | [Rezept für Expurgicum](#item-167) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 168 | [Vomicum](#item-168) | benutzbar | 60 | 1000 | – | ja (siehe Eintrag) |
| 169 | [Rezept für Vomicum](#item-169) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 170 | [Depotschein (Lagerhaus 2)](#item-170) | ohne Typ | 5 | 20 | – | ja (siehe Eintrag) |
| 171 | [Stirnreif (silber)](#item-171) | benutzbar, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 172 | [Säbel (magisch)](#item-172) | Waffe, magisch | 60 | 600 | TP 1W6+3, KK 15, BF 0, AT ±0/PA ±0 | ja (siehe Eintrag) |
| 173 | [Amulett (rot)](#item-173) | magisch | 10 | 1000 | – | keine |
| 174 | [Amulett (grün)](#item-174) | benutzbar, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 175 | [Travia Amulett](#item-175) | magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 176 | [Depotschein (Lagerhaus 3)](#item-176) | ohne Typ | 5 | 20 | – | ja (siehe Eintrag) |
| 177 | [Mondscheibe (rot)](#item-177) | Schmuck/Ausrüstung | 10 | 200 | – | keine |
| 178 | [Zweihänder (magisch)](#item-178) | Waffe, magisch | 160 | 5000 | TP 2W6+4, KK 14, BF unzerbr., AT −3/PA −4 | nur Tabellenwerte |
| 179 | [Asthenilmesser](#item-179) | Waffe | 10 | 500 | TP 1W6, KK 16, BF 0, AT −3/PA −4 | nur Tabellenwerte |
| 180 | [Gegengift](#item-180) | Trank/Gift | 10 | 1600 | – | ja (siehe Eintrag) |
| 181 | [Erzklumpen](#item-181) | ohne Typ | 10 | 1 | – | ja (siehe Eintrag) |
| 182 | [Totenkopfgürtel](#item-182) | magisch | 10 | 200 | – | ja (siehe Eintrag) |
| 183 | [Kraftgürtel](#item-183) | magisch | 10 | 2000 | – | ja (siehe Eintrag) |
| 184 | [Brotbeutel (magisch)](#item-184) | Nahrung, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 185 | [Wasserschlauch (magisch)](#item-185) | Nahrung, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 186 | [Rezept für Heiltrank](#item-186) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 187 | [Schlüssel (grob)](#item-187) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 188 | [Amulett](#item-188) | Schmuck/Ausrüstung | 10 | 200 | – | keine |
| 189 | [Lobpreisungen](#item-189) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 190 | [Mitgliederliste](#item-190) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 191 | [Rezeptbuch](#item-191) | benutzbar, magisch | 30 | 20 | – | ja (siehe Eintrag) |
| 192 | [Münzen (rot)](#item-192) | ohne Typ | 5 | 2000 | – | keine |
| 193 | [Kukrisdolch](#item-193) | Waffe | 30 | 1000 | TP 1W6+1, KK 15, BF 3, AT −2/PA −3 | ja (siehe Eintrag) |
| 194 | [Bronzeschlüssel](#item-194) | benutzbar | 10 | 200 | – | ja (siehe Eintrag) |
| 195 | [Goldschlüssel (reich verziert)](#item-195) | benutzbar | 10 | 200 | – | ja (siehe Eintrag) |
| 196 | [Helm (magisch)](#item-196) | Rüstung, magisch | 90 | 20 | RS 1, BE 0 (Kopf (Platz 0)) | ja (siehe Eintrag) |
| 197 | [Kettenhemd (magisch, ID 197)](#item-197) | Rüstung, magisch | 320 | 4000 | RS 2, BE 4 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 198 | [Kettenhemd (magisch, ID 198)](#item-198) | Rüstung, magisch | 320 | 10000 | RS 5, BE 3 (Körper (Platz 10)) | nur Tabellenwerte |
| 199 | [Schwert (magisch)](#item-199) | Waffe, magisch | 80 | 2000 | TP 1W6+4, KK 14, BF 0, AT +2/PA ±0 | nur Tabellenwerte |
| 200 | [Kukrismengbilar](#item-200) | Waffe | 20 | 4000 | TP 1W6+1, KK 16, BF 7, AT −3/PA −4 | ja (siehe Eintrag) |
| 201 | [Silberschlüssel (reich verziert)](#item-201) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 202 | [Rezept für Gegengift](#item-202) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 203 | [Rezept für Hylailer Feuer](#item-203) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 204 | [Rezept für Kraftelixier](#item-204) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 205 | [Rezept für Mutelixier](#item-205) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 206 | [Rezept für Zaubertrank](#item-206) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 207 | [Ring (blau)](#item-207) | Schmuck/Ausrüstung | 10 | 500 | – | keine |
| 208 | [Doppelbartschlüssel](#item-208) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 209 | [Kupferschlüssel (groß)](#item-209) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 210 | [Silberschlüssel](#item-210) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 211 | [Goldschlüssel](#item-211) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 212 | [Pfeilschlüssel (rot)](#item-212) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 213 | [Silberhelm](#item-213) | Rüstung, magisch | 180 | 1500 | RS 3, BE 2 (Kopf (Platz 0)) | ja (siehe Eintrag) |
| 214 | [Silberstreitkolben](#item-214) | Waffe | 110 | 3000 | TP 1W6+4, KK 13, BF 1, AT ±0/PA −2 | ja (siehe Eintrag) |
| 215 | [Silberschmuck (magisch)](#item-215) | magisch | 10 | 2000 | – | ja (siehe Eintrag) |
| 216 | [Speer (magisch)](#item-216) | Waffe, magisch | 80 | 1000 | TP 1W6+3, BF 5, AT +1/PA +1, Fernkampf | ja (siehe Eintrag) |
| 217 | [Stirnreif (blau)](#item-217) | magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 218 | [Wurfdolch](#item-218) | Waffe, magisch | 10 | 1000 | TP 1W6, BF 4, AT −3/PA −4, Fernkampf | nur Tabellenwerte |
| 219 | [Bogenschlüssel (rot)](#item-219) | benutzbar | 10 | 200 | – | ja (siehe Eintrag) |
| 220 | [Ring (grün)](#item-220) | magisch | 10 | 2000 | – | ja (siehe Eintrag) |
| 221 | [Schmuck (rot)](#item-221) | Schmuck/Ausrüstung | 10 | 8000 | – | keine |
| 222 | [Brillenschlüssel (golden)](#item-222) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 223 | [Anti-Krankheitselixier](#item-223) | Trank/Gift | 10 | 1000 | – | ja (siehe Eintrag) |
| 224 | [Asthenil Dolch](#item-224) | Waffe | 20 | 500 | TP 1W6+1, KK 15, BF 0, AT −2/PA −3 | nur Tabellenwerte |
| 225 | [Holzkohle](#item-225) | ohne Typ | 10 | 2 | – | ja (siehe Eintrag) |
| 226 | [MU Elixier (verdorben)](#item-226) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 227 | [KL Elixier (verdorben)](#item-227) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 228 | [CH Elixier (verdorben)](#item-228) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 229 | [FF Elixier (verdorben)](#item-229) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 230 | [GE Elixier (verdorben)](#item-230) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 231 | [IN Elixier (verdorben)](#item-231) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 232 | [KK Elixier (verdorben)](#item-232) | Trank/Gift | 10 | 4000 | – | ja (siehe Eintrag) |
| 233 | [Robe (Sonderfassung)](#item-233) | Rüstung | 50 | 50 | RS 0, BE 0 (Körper (Platz 10), Umhang (Platz 9)) | nur Tabellenwerte |
| 234 | [Schild (gold)](#item-234) | Rüstung | 200 | 2500 | RS 2, BE 1 (Schildhand (Platz 3/12)) | nur Tabellenwerte |
| 235 | [Asthenilschwert](#item-235) | Waffe | 80 | 2000 | TP 1W6+4, KK 14, BF 0, AT ±0/PA ±0 | ja (siehe Eintrag) |
| 236 | [Wunderkur](#item-236) | Trank/Gift | 10 | 6000 | – | ja (siehe Eintrag) |
| 237 | [Schlaftrunk](#item-237) | Trank/Gift | 10 | 600 | – | ja (siehe Eintrag) |
| 238 | [Miasthmaticum](#item-238) | benutzbar | 10 | 1000 | – | ja (siehe Eintrag) |
| 239 | [Hylailer Feuer](#item-239) | benutzbar | 10 | 1000 | – | ja (siehe Eintrag) |
| 240 | [Rezept für Starken Heiltrank](#item-240) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 241 | [Rezept für Wunderkur](#item-241) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 242 | [Rezept für Schlaftrunk](#item-242) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 243 | [Rezept für Starken Zaubertrank](#item-243) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 244 | [Rezept für Miasthmaticum](#item-244) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 245 | [Stirnreif (grün)](#item-245) | benutzbar, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 246 | [Buch (Heptagon)](#item-246) | benutzbar | 30 | 1000 | – | ja (siehe Eintrag) |
| 247 | [Schmuck (grün)](#item-247) | Schmuck/Ausrüstung | 20 | 50000 | – | keine |
| 248 | [Schwarze Statuette](#item-248) | ohne Typ | 10 | 2000 | – | ja (siehe Eintrag) |
| 249 | [Laterne (brennend)](#item-249) | benutzbar | 15 | 30 | – | ja (siehe Eintrag) |
| 250 | [Edelsteine](#item-250) | ohne Typ | 5 | 2000 | – | keine |
| 251 | [Ring (silber)](#item-251) | benutzbar, magisch | 10 | 5000 | – | ja (siehe Eintrag) |
| 252 | [Salamanderstein (Fälschung)](#item-252) | nicht ablegbar, magisch | 10 | 5000 | – | ja (siehe Eintrag) |
| 253 | [Brosche](#item-253) | Schmuck/Ausrüstung | 5 | 1000 | – | ja (siehe Eintrag) |
| 254 | [Herzschlüssel](#item-254) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 255 | [Schwert des Artherion](#item-255) | Waffe, magisch | 80 | 8500 | TP 1W6+5, KK 14, BF -5, AT +3/PA −1 | ja (siehe Eintrag) |
| 256 | [Bogen des Artherion](#item-256) | Waffe, magisch | 30 | 7500 | TP 1W6+6, BF 0, AT ±0/PA ±0, Fernkampf | ja (siehe Eintrag) |
| 257 | [Schwere Armbrust](#item-257) | Waffe | 220 | 2500 | TP 1W6+7, BF 0, AT ±0/PA ±0, Fernkampf | ja (siehe Eintrag) |
| 258 | [Wurfaxt (golden)](#item-258) | Waffe | 120 | 400 | TP 1W6+3, BF 2, AT −1/PA −4, Fernkampf | ja (siehe Eintrag) |
| 259 | [Schädelschlüssel](#item-259) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 260 | [Kristall](#item-260) | ohne Typ | 5 | 200 | – | keine |
| 261 | [Stab](#item-261) | ohne Typ | 15 | 500 | – | keine |
| 262 | [Leuchtstab (grün)](#item-262) | ohne Typ | 15 | 500 | – | keine |
| 263 | [Leuchtstab (orange)](#item-263) | ohne Typ | 15 | 500 | – | keine |
| 264 | [Kristallkugel (magisch)](#item-264) | magisch | 50 | 5000 | – | ja (siehe Eintrag) |
| 265 | [Stirnband](#item-265) | benutzbar, magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 266 | [Knochenschlüssel](#item-266) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 267 | [Trockenwirselkraut](#item-267) | Kraut, stapelbar | 1 | 700 | – | ja (siehe Eintrag) |
| 268 | [Klare Flüssigkeit](#item-268) | Trank/Gift | 60 | 2500 | – | ja (siehe Eintrag) |
| 269 | [Amuletteil (Teil 1)](#item-269) | ohne Typ | 10 | 20 | – | ja (siehe Eintrag) |
| 270 | [Amuletteil (Teil 2)](#item-270) | ohne Typ | 10 | 20 | – | ja (siehe Eintrag) |
| 271 | [Amuletteil (Teil 3)](#item-271) | ohne Typ | 10 | 20 | – | ja (siehe Eintrag) |
| 272 | [Amuletteil (Teil 4)](#item-272) | ohne Typ | 10 | 20 | – | ja (siehe Eintrag) |
| 273 | [Gußeisenschlüssel](#item-273) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 274 | [Orksäbel](#item-274) | Waffe | 100 | 1200 | TP 1W6+4, KK 14, BF 4, AT −5/PA −5 | nur Tabellenwerte |
| 275 | [Orkschmuck](#item-275) | Schmuck/Ausrüstung | 2 | 10 | – | keine |
| 276 | [Orkbeil](#item-276) | Waffe | 130 | 900 | TP 1W6+5, KK 14, BF 4, AT −5/PA −5 | nur Tabellenwerte |
| 277 | [Gruufhai](#item-277) | Waffe | 180 | 1200 | TP 1W6+6, KK 15, BF 2, AT −2/PA −4 | nur Tabellenwerte |
| 278 | [Ringelpanzer](#item-278) | Rüstung | 280 | 3000 | RS 4, BE 3 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 279 | [Salamanderstein (echt)](#item-279) | nicht ablegbar, magisch | 10 | 5000 | – | ja (siehe Eintrag) |
| 280 | [Zwergengoldschlüssel](#item-280) | magisch | 2 | 1500 | – | keine |
| 281 | [Kupferschlüssel](#item-281) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 282 | [Mondsichelamulett](#item-282) | Schmuck/Ausrüstung | 10 | 2000 | – | keine |
| 283 | [Ork-Tuchrüstung](#item-283) | Rüstung | 40 | 100 | RS 2, BE 2 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 284 | [Borndorn](#item-284) | Waffe | 30 | 300 | TP 1W6+2, BF 4, AT −1/PA −3, Fernkampf | nur Tabellenwerte |
| 285 | [Ork-Lederrüstung](#item-285) | Rüstung | 200 | 1 | RS 3, BE 3 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 286 | [Asthenilring](#item-286) | magisch | 10 | 5000 | – | ja (siehe Eintrag) |
| 287 | [Edelsteine (grün)](#item-287) | ohne Typ | 20 | 200000 | – | keine |
| 288 | [Münzen (grün)](#item-288) | ohne Typ | 5 | 30000 | – | keine |
| 289 | [Fisch (groß)](#item-289) | Nahrung, stapelbar | 20 | 1 | – | ja (siehe Eintrag) |
| 290 | [Fisch (klein)](#item-290) | Nahrung, stapelbar | 10 | 1 | – | ja (siehe Eintrag) |
| 291 | [Otterfell](#item-291) | ohne Typ | 10 | 100 | – | ja (siehe Eintrag) |
| 292 | [Ring (schwarz)](#item-292) | Schmuck/Ausrüstung | 5 | 300 | – | keine |
| 293 | [Luchsohr](#item-293) | ohne Typ | 3 | 10 | – | keine |
| 294 | [Schlafsack](#item-294) | ohne Typ | 120 | 650 | – | ja (siehe Eintrag) |
| 295 | [Kupferkessel](#item-295) | ohne Typ | 200 | 120 | – | ja (siehe Eintrag) |
| 296 | [Superheiltrank](#item-296) | Trank/Gift | 60 | 5000 | – | ja (siehe Eintrag) |
| 297 | [Dokument des Bannstrahlordens](#item-297) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 298 | [Streitkolben (magisch)](#item-298) | Waffe, magisch | 95 | 2500 | TP 1W6+4, KK 13, BF unzerbr., AT ±0/PA −1 | nur Tabellenwerte |
| 299 | [Runendokument](#item-299) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 300 | [Luchsschlüssel](#item-300) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 301 | [Bogenschlüssel (silbern)](#item-301) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 302 | [Zangenschlüssel](#item-302) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 303 | [Zinnschlüssel](#item-303) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 304 | [Goldschlüssel (klein)](#item-304) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 305 | [Silberschlüssel (klein)](#item-305) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 306 | [Eisenschlüssel](#item-306) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 307 | [Lowangen-Schlüssel](#item-307) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 308 | [Schlüssel (blau)](#item-308) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 309 | [Vierblättrige Einbeere (trocken, gut)](#item-309) | Kraut, stapelbar | 1 | 70 | – | ja (siehe Eintrag) |
| 310 | [Vierblättrige Einbeere (trocken, giftig)](#item-310) | Kraut, stapelbar | 1 | 70 | – | ja (siehe Eintrag) |
| 311 | [Lederhose](#item-311) | Rüstung, magisch | 50 | 30 | RS 0, BE 0 (Beine (Platz 5)) | ja (siehe Eintrag) |
| 312 | [Lederstiefel](#item-312) | Rüstung, magisch | 75 | 90 | RS 0, BE 0 (Füße (Platz 14)) | ja (siehe Eintrag) |
| 313 | [Lederwams](#item-313) | Rüstung, magisch | 120 | 500 | RS 2, BE 2 (Körper (Platz 10)) | ja (siehe Eintrag) |
| 314 | [Pergamente](#item-314) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 315 | [Feuerpulver](#item-315) | benutzbar | 5 | 100 | – | ja (siehe Eintrag) |
| 316 | [Steinmedaillon](#item-316) | Schmuck/Ausrüstung | 10 | 1000 | – | ja (siehe Eintrag) |
| 317 | [Orkbogen](#item-317) | Waffe | 20 | 5 | TP 1W6+3, BF 0, AT ±0/PA ±0, Fernkampf | ja (siehe Eintrag) |
| 318 | [Dämonenbuch](#item-318) | benutzbar | 30 | 1000 | – | ja (siehe Eintrag) |
| 319 | [Magistratsdokument](#item-319) | benutzbar | 5 | 1000 | – | ja (siehe Eintrag) |
| 320 | [Edelstein](#item-320) | ohne Typ | 10 | 1000 | – | keine |
| 321 | [Spiegelamulett](#item-321) | magisch | 10 | 1000 | – | keine |
| 322 | [Wein](#item-322) | Nahrung, magisch | 40 | 4000 | – | ja (siehe Eintrag) |
| 323 | [Armreif (rot)](#item-323) | magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 324 | [Armreif (grün)](#item-324) | magisch | 10 | 1000 | – | ja (siehe Eintrag) |
| 325 | [Schlüsselbund](#item-325) | benutzbar | 100 | 20 | – | ja (siehe Eintrag) |
| 326 | [Sumpfrantze](#item-326) | ohne Typ | 500 | 500 | – | ja (siehe Eintrag) |
| 327 | [Helm (Phex)](#item-327) | Rüstung, magisch | 10 | 5000 | RS 3, BE 0 (Kopf (Platz 0)) | nur Tabellenwerte |
| 328 | [Drachenklaue](#item-328) | ohne Typ | 10 | 1000 | – | ja (siehe Eintrag) |
| 329 | [Kult-Dokument](#item-329) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 330 | [Päckchen](#item-330) | ohne Typ | 50 | 10 | – | ja (siehe Eintrag) |
| 331 | [Dokument (Fassung A)](#item-331) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 332 | [Dokument (Fassung B)](#item-332) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 333 | [Sumpfrantzendokument](#item-333) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 334 | [Heidekraut (richtige Staude)](#item-334) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 335 | [Heidekraut (andere Staude)](#item-335) | benutzbar | 10 | 100 | – | ja (siehe Eintrag) |
| 336 | [Noctrux-Dokument](#item-336) | benutzbar, magisch | 5 | 20 | – | ja (siehe Eintrag) |
| 337 | [Kristallkugel (gewöhnlich)](#item-337) | ohne Typ | 50 | 200 | – | ja (siehe Eintrag) |
| 338 | [Rezept für Geldscheißer](#item-338) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 339 | [Geldscheißer](#item-339) | ohne Typ | 5 | 20 | – | ja (siehe Eintrag) |
| 340 | [Schwert (reich verzierter Griff)](#item-340) | Waffe, magisch | 90 | 1000 | TP 1W6+4, KK 14, BF 2, AT ±0/PA ±0 | ja (siehe Eintrag) |
| 341 | [Phiole](#item-341) | Trank/Gift | 10 | 10 | – | ja (siehe Eintrag) |
| 342 | [Wagenschmiere](#item-342) | ohne Typ | 50 | 20 | – | ja (siehe Eintrag) |
| 343 | [Kurbel](#item-343) | ohne Typ | 20 | 30 | – | ja (siehe Eintrag) |
| 344 | [Kette](#item-344) | ohne Typ | 50 | 10 | – | ja (siehe Eintrag) |
| 345 | [Drachenkopfring](#item-345) | nicht ablegbar | 10 | 500 | – | keine |
| 346 | [Dokument (Tjolmar)](#item-346) | benutzbar | 5 | 20 | – | ja (siehe Eintrag) |
| 347 | [Flammenschlüssel](#item-347) | benutzbar | 10 | 20 | – | ja (siehe Eintrag) |
| 348 | [Drachentöter](#item-348) | Waffe, magisch | 150 | 5000 | TP 1W6+3, KK 15, BF unzerbr., AT −2/PA −4 | ja (siehe Eintrag) |
| 349 | [Zweihänder (2. Fassung)](#item-349) | Waffe, nicht ablegbar | 160 | 1350 | TP 2W6+4, KK 14, BF unzerbr., AT −3/PA −4 | nur Tabellenwerte |
| 350 | [Phexenhelm](#item-350) | Rüstung, magisch | 10 | 5000 | RS 3, BE 0 (Kopf (Platz 0)) | ja (siehe Eintrag) |
| 351 | [Phexenschild](#item-351) | Rüstung, magisch | 200 | 2500 | RS 2, BE 1 (Schildhand (Platz 3/12)) | ja (siehe Eintrag) |

---

## 4. Alle Einträge im Detail

<a id="item-1"></a>
### 1. Schwert (`ITEM_SWORD`)

- **Im Code:** Gegenstands-ID 1 (`ITEM_SWORD`, Rohname in ITEMS.LTX `Schwert..er`). ITEMS.DAT: Waffe; Gewicht 80 Unzen; Grundpreis 85 Silbertaler (= 850 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[0]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA ±0. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 19 (Läden mit Stufe ≤ 19 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Krieger. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 43 × 1. Kampfbeute (FIGHT.LST): RFIGHT02 (2×), FST097 (2×), FST193 (8×), FRP197_1 (2×), GEB60_V, GEB60_U, GEB52UNV (4×), GEB52VER (6×), GEB59UNV (2×), GEB59VOR (5×). Weitere Stellen im Code: `Overlays/OVL267.CPP:dng08_handler` (Orkfestung, Ebene 3 (Dungeon 8); gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-2"></a>
### 2. Knüppel

- **Im Code:** Gegenstands-ID 2 (Rohname in ITEMS.LTX `Knüppel..`). ITEMS.DAT: Waffe; Gewicht 60 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[1]`: TP 1W6+1, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 6, AT −1, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Magier. Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 43 × 1. Kampfbeute (FIGHT.LST): RFIGHT01 (2×), RFIGHT51 (2×), RFIGHT52 (2×), RFIGHT59 (3×), RFIGHT10, RFIGHT60 (2×), RFIGHT12, RFIGHT62 (2×), RFIGHT13, RFIGHT63 (2×), RFIGHT09 (2×), RF09_1 (2×), RF59_2 (3×), RF59_1 (3×), RF51_2 (2×), RF51_1 (2×), RF60_1 (2×), RF60_2 (2×). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-3"></a>
### 3. Säbel (`ITEM_SABRE`)

- **Im Code:** Gegenstands-ID 3 (`ITEM_SABRE`, Rohname in ITEMS.LTX `Säbel..`). ITEMS.DAT: Waffe; Gewicht 60 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[2]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA ±0. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Thorwaler. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 9 × 2, Nr. 20 × 2. Kampfbeute (FIGHT.LST): FST004 (2×), FST004_2 (2×), FST004_3 (2×), RFIGHT11 (5×), RFIGHT52 (3×), RFIGHT61 (5×), RFIGHT10 (2×), RFIGHT60 (2×), RFIGHT12 (2×), RFIGHT62 (3×), RFIGHT13 (3×), RFIGHT63 (2×), FST099_3 (2×), FST099_4 (2×), FST166_3, FST166_4, FST020_1 (2×), FST020_2 (2×), FST020_3 (3×), FST020_4 (3×), FST250_4 (2×), FST250_3 (3×), RF11_1 (5×), RF11_2 (5×), RF11_3 (5×), RF11_4 (5×), RF60_1 (2×), RF60_2 (2×), FST004_1 (2×), GEB60_V (2×), GEB60_U (2×). Weitere Stellen im Code: `Overlays/OVL262.CPP:dng06_straw` (Orkfestung, Ebene 1: Feldereignisse; gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL262.CPP:dng06_straw`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-4"></a>
### 4. Messer (`ITEM_KNIFE`)

- **Im Code:** Gegenstands-ID 4 (`ITEM_KNIFE`, Rohname in ITEMS.LTX `Messer..`). ITEMS.DAT: Waffe; Gewicht 10 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[3]`: TP 1W6, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −3, PA −4. Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Waldelf. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 41 × 2. Kampfbeute (FIGHT.LST): GEB60_V (2×), GEB60_U (2×), MARKTHALLE (5×), GEB59VOR (2×). Weitere Stellen im Code: `Overlays/OVL262.CPP:dng06_weapon_rack` (Orkfestung, Ebene 1: Feldereignisse; fragt ab); `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL262.CPP:dng06_weapon_rack`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-5"></a>
### 5. Speer (`ITEM_SPEAR`)

- **Im Code:** Gegenstands-ID 5 (`ITEM_SPEAR`, Rohname in ITEMS.LTX `Speer..e`). ITEMS.DAT: Waffe; Gewicht 80 Unzen; Grundpreis 30 Silbertaler (= 300 Heller). Waffe, Waffenart Speer/Stab (Untertyp 5), Waffentabelle `g_weapons_table[4]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 5, AT ±0, PA −3. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[1]`): Probe auf Schußwaffen mit Grundzuschlag +6 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +1, +1, ±0, ±0, −1, außer Reichweite, außer Reichweite. Auffällig: Der Speer ist im Kampf eine reine Fernwaffe (Angriff = Wurf) und die Probe nimmt das Talent Schußwaffen, weil nur Untertyp 8 als Wurfwaffe gilt (unklar, ob gewollt). Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Firnelf. Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-6"></a>
### 6. Kurzschwert

- **Im Code:** Gegenstands-ID 6 (Rohname in ITEMS.LTX `Kurzschwert..er`). ITEMS.DAT: Waffe; Gewicht 40 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[5]`: TP 1W6+2, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 1, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-7"></a>
### 7. Schild

- **Im Code:** Gegenstands-ID 7 (Rohname in ITEMS.LTX `Schild..e`). ITEMS.DAT: Rüstung; Gewicht 140 Unzen; Grundpreis 25 Silbertaler (= 250 Heller). Rüstung, Tabelle `g_armors_table[0]`: RS 1, BE 0; Platz: Schildhand (Platz 3/12). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 38 × 3. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-8"></a>
### 8. Kriegsbeil (alte Axt) (`ITEM_WAR_AXE_8`)

- **Im Code:** Gegenstands-ID 8 (`ITEM_WAR_AXE_8`, Rohname in ITEMS.LTX `Kriegsbeil..e`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Waffe, Waffenart Axt (Untertyp 4), Waffentabelle `g_weapons_table[6]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 5, AT ±0, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 37 × 1. Weitere Stellen im Code: `Overlays/OVL262.CPP:dng06_dwarf_skeleton` (Orkfestung, Ebene 1: Feldereignisse; gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL262.CPP:dng06_dwarf_skeleton`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-9"></a>
### 9. Kurzbogen (`ITEM_SHORTBOW`)

- **Im Code:** Gegenstands-ID 9 (`ITEM_SHORTBOW`, Rohname in ITEMS.LTX `Kurzbogen..`). ITEMS.DAT: Waffe; Gewicht 20 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Waffe, Waffenart Schußwaffe (Untertyp 7), Waffentabelle `g_weapons_table[7]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[3]`): Probe auf Schußwaffen mit Grundzuschlag +4 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +1, +1, ±0, ±0, ±0, −1, außer Reichweite. Braucht Pfeile (ID 10) in der linken Hand. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): RFIGHT02. Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein). Weitere Stellen im Code: `Overlays/OVL118.CPP:tevent_083` (Reiseereignisse der Wege 81 bis 99; fragt ab); `Overlays/OVL120.CPP:tevent_136` (Reiseereignisse der Wege 121 bis 138; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`, `Quelle/Overlays/OVL118.CPP:tevent_083`, `Quelle/Overlays/OVL120.CPP:tevent_136`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-10"></a>
### 10. Pfeil (`ITEM_ARROW`)

- **Im Code:** Gegenstands-ID 10 (`ITEM_ARROW`, Rohname in ITEMS.LTX `Pfeil..e`). ITEMS.DAT: Waffe, stapelbar; Gewicht 4 Unzen; Grundpreis 5 Heller (= 5 Heller). Waffe, Waffenart Munition (Untertyp 0), Waffentabelle `g_weapons_table[53]`: TP –, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Jäger, Auelf, Waldelf (20 Stück). Kampfbeute (FIGHT.LST): RFIGHT02 (4×). Munition in der linken Hand; jeder Schuss verbraucht ein Stück. Bei der Waffenabgabe bleibt die Munition bei der passenden Fernwaffe. Jäger, Auelfen und Waldelfen beginnen mit 20 Pfeilen. Weitere Stellen im Code: `Overlays/OVL058.CPP:preselect_hunter` (Helden für Aufgaben vorwählen; fragt ab); `Overlays/OVL118.CPP:tevent_083` (Reiseereignisse der Wege 81 bis 99; fragt ab); `Overlays/OVL120.CPP:tevent_136` (Reiseereignisse der Wege 121 bis 138; fragt ab); `Overlays/OVL157.CPP:ki_hero` (Automatischer Kampfzug eines Helden; fragt ab); `Overlays/OVL163.CPP:deer_hunt` (Wegereignisse unterwegs; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL157.CPP:range_attack_check_ammo`, `Quelle/Overlays/OVL077.C:hero_take_weapons`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL118.CPP:tevent_083`, `Quelle/Overlays/OVL120.CPP:tevent_136`, `Quelle/Overlays/OVL157.CPP:ki_hero`, `Quelle/Overlays/OVL163.CPP:deer_hunt`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-11"></a>
### 11. Streitaxt (`ITEM_BATTLE_AXE`)

- **Im Code:** Gegenstands-ID 11 (`ITEM_BATTLE_AXE`, Rohname in ITEMS.LTX `Streit.axt.äxte`). ITEMS.DAT: Waffe; Gewicht 150 Unzen; Grundpreis 110 Silbertaler (= 1100 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[8]`: TP 2W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −1, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 45 × 1. Reiseereignisse 89 und 117 sowie Wegbegegnungen (`armed_hero_fight`): Gesucht wird ein Held mit einer Axt (Waffenart Äxte in der Hand, sonst Streitaxt, Wurfbeil, Wurfaxt oder goldene Wurfaxt im Gepäck). Er wird für den Kampf an die Spitze getauscht. Weitere Stellen im Code: `Overlays/OVL267.CPP:dng08_handler` (Orkfestung, Ebene 3 (Dungeon 8); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:armed_hero_fight`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-12"></a>
### 12. Armbrust (`ITEM_CROSSBOW`)

- **Im Code:** Gegenstands-ID 12 (`ITEM_CROSSBOW`, Rohname in ITEMS.LTX `Arm.brust.brüste`). ITEMS.DAT: Waffe; Gewicht 200 Unzen; Grundpreis 123 Silbertaler (= 1230 Heller). Waffe, Waffenart Schußwaffe (Untertyp 7), Waffentabelle `g_weapons_table[9]`: TP 1W6+6, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[5]`): Probe auf Schußwaffen mit Grundzuschlag +3 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +2, +2, +1, ±0, −1, −2, −3. Braucht Bolzen (ID 13) in der linken Hand. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Hexe, Druide, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 25 × 1. Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein). Weitere Stellen im Code: `Overlays/OVL118.CPP:tevent_083` (Reiseereignisse der Wege 81 bis 99; fragt ab); `Overlays/OVL120.CPP:tevent_136` (Reiseereignisse der Wege 121 bis 138; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`, `Quelle/Overlays/OVL118.CPP:tevent_083`, `Quelle/Overlays/OVL120.CPP:tevent_136`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-13"></a>
### 13. Bolzen (`ITEM_BOLT`)

- **Im Code:** Gegenstands-ID 13 (`ITEM_BOLT`, Rohname in ITEMS.LTX `Bolzen..`). ITEMS.DAT: Waffe, stapelbar; Gewicht 5 Unzen; Grundpreis 8 Heller (= 8 Heller). Waffe, Waffenart Munition (Untertyp 0), Waffentabelle `g_weapons_table[53]`: TP –, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 25 × 20, Nr. 45 × 40. Munition in der linken Hand; jeder Schuss verbraucht ein Stück. Bei der Waffenabgabe bleibt die Munition bei der passenden Fernwaffe. Weitere Stellen im Code: `Overlays/OVL058.CPP:preselect_hunter` (Helden für Aufgaben vorwählen; fragt ab); `Overlays/OVL118.CPP:tevent_083` (Reiseereignisse der Wege 81 bis 99; fragt ab); `Overlays/OVL120.CPP:tevent_136` (Reiseereignisse der Wege 121 bis 138; fragt ab); `Overlays/OVL163.CPP:deer_hunt` (Wegereignisse unterwegs; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL157.CPP:range_attack_check_ammo`, `Quelle/Overlays/OVL077.C:hero_take_weapons`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL118.CPP:tevent_083`, `Quelle/Overlays/OVL120.CPP:tevent_136`, `Quelle/Overlays/OVL163.CPP:deer_hunt`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-14"></a>
### 14. Dolch (`ITEM_DAGGER`)

- **Im Code:** Gegenstands-ID 14 (`ITEM_DAGGER`, Rohname in ITEMS.LTX `Dolch..e`). ITEMS.DAT: Waffe; Gewicht 20 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[10]`: TP 1W6+1, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide. Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Gaukler, Jäger, Krieger, Streuner, Magier. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 9 × 4, Nr. 10 × 2, Nr. 15 × 3, Nr. 20 × 4, Nr. 41 × 1. Kampfbeute (FIGHT.LST): MARKTHALLE. Ein benutzter Kukrisdolch (ID 193) wird nach dem Treffer zu diesem Dolch. Weitere Stellen im Code: `Overlays/OVL239.CPP:town_rnd_find_item_0e` (Zufallsereignisse in der Stadt; gibt/erzeugt); `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL239.CPP:town_rnd_find_item_0e`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-15"></a>
### 15. Eisenschild

- **Im Code:** Gegenstands-ID 15 (Rohname in ITEMS.LTX `Eisenschild..e`). ITEMS.DAT: Rüstung; Gewicht 200 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Rüstung, Tabelle `g_armors_table[1]`: RS 2, BE 1; Platz: Schildhand (Platz 3/12). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 38 × 3. Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-16"></a>
### 16. Wurfbeil

- **Im Code:** Gegenstands-ID 16 (Rohname in ITEMS.LTX `Wurfbeil..e`). ITEMS.DAT: Waffe; Gewicht 60 Unzen; Grundpreis 35 Silbertaler (= 350 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[11]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 4, AT −1, PA −3. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[2]`): Probe auf Wurfwaffen mit Grundzuschlag +7 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +2, +1, ±0, ±0, ±0, außer Reichweite, außer Reichweite. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Reiseereignisse 89 und 117 sowie Wegbegegnungen (`armed_hero_fight`): Gesucht wird ein Held mit einer Axt (Waffenart Äxte in der Hand, sonst Streitaxt, Wurfbeil, Wurfaxt oder goldene Wurfaxt im Gepäck). Er wird für den Kampf an die Spitze getauscht.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:armed_hero_fight`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-17"></a>
### 17. Wurfstern

- **Im Code:** Gegenstands-ID 17 (Rohname in ITEMS.LTX `Wurfstern..e`). ITEMS.DAT: Waffe, stapelbar; Gewicht 15 Unzen; Grundpreis 25 Silbertaler (= 250 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[12]`: TP 1W6+1, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[0]`): Probe auf Wurfwaffen mit Grundzuschlag +6 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +1, ±0, ±0, −1, außer Reichweite, außer Reichweite, außer Reichweite. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 43 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-18"></a>
### 18. Zweihänder (`ITEM_TWO_HANDED_SWORD`)

- **Im Code:** Gegenstands-ID 18 (`ITEM_TWO_HANDED_SWORD`, Rohname in ITEMS.LTX `Zweihänder..`). ITEMS.DAT: Waffe; Gewicht 160 Unzen; Grundpreis 135 Silbertaler (= 1350 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[13]`: TP 2W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): FST037. Weitere Stellen im Code: `Overlays/OVL120.CPP:tevent_135` (Reiseereignisse der Wege 121 bis 138; gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL120.CPP:tevent_135`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-19"></a>
### 19. Langbogen (`ITEM_LONGBOW`)

- **Im Code:** Gegenstands-ID 19 (`ITEM_LONGBOW`, Rohname in ITEMS.LTX `Langbogen..`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Schußwaffe (Untertyp 7), Waffentabelle `g_weapons_table[14]`: TP 1W6+4, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[4]`): Probe auf Schußwaffen mit Grundzuschlag +4 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +2, +2, +1, ±0, ±0, −1, −2. Braucht Pfeile (ID 10) in der linken Hand. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Jäger, Auelf, Waldelf. Kampfbeute (FIGHT.LST): GEB59UNV (2×), GEB59VOR (2×). Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein). Weitere Stellen im Code: `Overlays/OVL118.CPP:tevent_083` (Reiseereignisse der Wege 81 bis 99; fragt ab); `Overlays/OVL120.CPP:tevent_136` (Reiseereignisse der Wege 121 bis 138; fragt ab); `Overlays/OVL157.CPP:ki_hero` (Automatischer Kampfzug eines Helden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`, `Quelle/Overlays/OVL118.CPP:tevent_083`, `Quelle/Overlays/OVL120.CPP:tevent_136`, `Quelle/Overlays/OVL157.CPP:ki_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-20"></a>
### 20. Morgenstern

- **Im Code:** Gegenstands-ID 20 (Rohname in ITEMS.LTX `Morgenstern..e`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[15]`: TP 1W6+5, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 5, AT −1, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 8 (Läden mit Stufe ≤ 8 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): FST037. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-21"></a>
### 21. Vulkanglasdolch (`ITEM_OBSIDIAN_DAGGER`)

- **Im Code:** Gegenstands-ID 21 (`ITEM_OBSIDIAN_DAGGER`, Rohname in ITEMS.LTX `Vulkanglasdolch..e`). ITEMS.DAT: Waffe, magisch; Gewicht 30 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[16]`: TP 1W6, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 6, AT −2, PA −3. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Handel: Sortimentswert 1 (Läden mit Stufe ≤ 1 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Druide. Beute: Kampf 0xaf (feste Kampfdefinition in `g_fight_defs_ab`). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 35 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL140.CPP:g_fight_defs_ab`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-22"></a>
### 22. Fackel (brennend) (`ITEM_TORCH_ON`)

- **Im Code:** Gegenstands-ID 22 (`ITEM_TORCH_ON`, Rohname in ITEMS.LTX `Fackel..n`). ITEMS.DAT: benutzbar; Gewicht 20 Unzen; Grundpreis 5 Heller (= 5 Heller). Benutzbar über `g_usable_table[6]`: mit Gegenstand kombinieren; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Beute: Kampf 0xaf (feste Kampfdefinition in `g_fight_defs_ab`). Brennende Fackel: alle 15 Spielminuten Brennzähler −1, Start 10 (also 2,5 Stunden), danach verschwindet sie. Licht +2 (siehe Abschnitt 1). Mit einem Gegenstand kombiniert (`use_with_item`): Hylailer Feuer (ID 239) explodiert, 10–25 Schadenspunkte für den Benutzer. Wird auch in Dungeon-Ereignissen gebraucht (Zwergenbinge, Wandloch, Pelzwand). Weitere Stellen im Code: `Overlays/OVL000.CPP:dng10_relief` (Zwergenbinge (Dungeon 10): Ereignisse; fragt ab); `Overlays/OVL002.C:dng16_lava_wall` (Ingerimms Schmiede (Dungeon 16), Teil 2; fragt ab); `Overlays/OVL005.CPP:hero_fur_tick` (Zeitgeber: Hunger, Durst, Sucht, Stufenaufstieg; fragt ab); `Overlays/OVL047.CPP:ItemUse::use_with_item` (Gegenstand benutzen (ItemUse); fragt ab); `Overlays/OVL059.CPP:binge_wall_hole` (Gemeinsame Binge-Ereignisse; fragt ab); `Overlays/OVL065.CPP:dng13_fur_burn` (Binge mit Feuerschlund (Dungeon 13); fragt ab); `Overlays/OVL072.CPP:camp_regenerate` (Lager und Rast unterwegs; fragt ab); `Overlays/OVL117.CPP:tevent_078` (Reiseereignisse der Wege 66 bis 78; fragt ab); `Overlays/OVL237.CPP:spell_brenne_toter_stoff` (Zauber 72 bis 85; gibt/erzeugt); `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; gibt/erzeugt); `Overlays/OVL261.CPP:dng06_handler` (Orkfestung, Ebene 1 (Dungeon 6); fragt ab); `Overlays/OVL264.CPP:dng07_prison_day` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL140.CPP:g_fight_defs_ab`, `Quelle/SEG010.CPP:sub_light_timers`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_with_item`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL000.CPP:dng10_relief`, `Quelle/Overlays/OVL002.C:dng16_lava_wall`, `Quelle/Overlays/OVL005.CPP:hero_fur_tick`, `Quelle/Overlays/OVL059.CPP:binge_wall_hole`, `Quelle/Overlays/OVL065.CPP:dng13_fur_burn`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`, `Quelle/Overlays/OVL117.CPP:tevent_078`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`, `Quelle/Overlays/OVL261.CPP:dng06_handler`, `Quelle/Overlays/OVL264.CPP:dng07_prison_day`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-23"></a>
### 23. Bier (`ITEM_BEER`)

- **Im Code:** Gegenstands-ID 23 (`ITEM_BEER`, Rohname in ITEMS.LTX `Bier..`). ITEMS.DAT: Nahrung; Gewicht 40 Unzen; Grundpreis 3 Heller (= 3 Heller). Getränk: Durst −40. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Weitere Stellen im Code: `Overlays/OVL083.CPP:hero_find_drink` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL083.CPP:hero_find_drink`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-24"></a>
### 24. Wurfhaken

- **Im Code:** Gegenstands-ID 24 (Rohname in ITEMS.LTX `Wurfhaken..`). ITEMS.DAT: ohne Typ; Gewicht 30 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 40 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-25"></a>
### 25. Laterne (nicht brennend) (`ITEM_LANTERN_OFF`)

- **Im Code:** Gegenstands-ID 25 (`ITEM_LANTERN_OFF`, Rohname in ITEMS.LTX `Laterne..n`). ITEMS.DAT: benutzbar; Gewicht 15 Unzen; Grundpreis 3 Silbertaler (= 30 Heller). Benutzbar über `g_usable_table[12]`: Licht (anzünden/füllen); Ladungen beim Erzeugen 1. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 12 × 1, Nr. 15 × 1, Nr. 29 × 3, Nr. 34 × 1. Unbenutzte Laterne. Anzünden mit Zunderkästchen und Öl im Gepäck: wird zur brennenden Laterne (ID 249) mit Brennzähler 100 (25 Stunden), das Öl wird zur leeren Bronzeflasche. Weitere Stellen im Code: `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab); `SEG010.CPP:sub_light_timers` (Zeitgeber; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`, `Quelle/SEG010.CPP:sub_light_timers`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-26"></a>
### 26. Brecheisen (`ITEM_CROWBAR`)

- **Im Code:** Gegenstands-ID 26 (`ITEM_CROWBAR`, Rohname in ITEMS.LTX `Brecheisen..`). ITEMS.DAT: ohne Typ; Gewicht 90 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Zwerg. Brecheisen: hebt die Platte am Beckengrund in der Binge mit Wasserbecken. Startausrüstung Zwerg.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL066.C:dng14_floor_plate`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-27"></a>
### 27. Hammer (`ITEM_HAMMER`)

- **Im Code:** Gegenstands-ID 27 (`ITEM_HAMMER`, Rohname in ITEMS.LTX `H.ammer.ämmer.`). ITEMS.DAT: ohne Typ; Gewicht 20 Unzen; Grundpreis 6 Silbertaler (= 60 Heller). Handel: Sortimentswert 17 (Läden mit Stufe ≤ 17 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Zwerg. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-28"></a>
### 28. Angelhaken (`ITEM_FISHHOOK`)

- **Im Code:** Gegenstands-ID 28 (`ITEM_FISHHOOK`, Rohname in ITEMS.LTX `Angelhaken..`). ITEMS.DAT: ohne Typ; Gewicht 1 Unze; Grundpreis 2 Heller (= 2 Heller). Handel: Sortimentswert 13 (Läden mit Stufe ≤ 13 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Angelhaken (oder Netz) in der Gruppe: an Quellen kann gefischt werden (Wildnisleben-Probe des Besten; 2W6 ≤ 10 gibt so viele kleine Fische ID 290, sonst einen großen ID 289). Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_handler` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL164.CPP:spring_event`, `Quelle/Overlays/OVL130.CPP:dng02_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-29"></a>
### 29. Buch (leer) (`ITEM_SCROLL`)

- **Im Code:** Gegenstands-ID 29 (`ITEM_SCROLL`, Rohname in ITEMS.LTX `B.uch.ücher`). ITEMS.DAT: benutzbar; Gewicht 30 Unzen; Grundpreis 40 Silbertaler (= 400 Heller). Benutzbar über `g_usable_table[14]`: Rezept abschreiben; Ladungen beim Erzeugen 10. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Buch (im Code `ITEM_SCROLL`): leeres Buch, in das sich mit Schreibzeug Rezepte abschreiben lassen; es wird dabei zum Rezeptbuch (ID 191). Allein benutzt: wie Schreiben (10 Ladungen laut Tabelle). Weitere Stellen im Code: `Overlays/OVL252.CPP:ItemUse::write_recipe` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::write_recipe`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-30"></a>
### 30. Wasserschlauch (`ITEM_WATERSKIN`)

- **Im Code:** Gegenstands-ID 30 (`ITEM_WATERSKIN`, Rohname in ITEMS.LTX `Wasserschl.auch.äuche`). ITEMS.DAT: Nahrung; Gewicht 40 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Getränk: Durst −100. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: alle Helden. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 39 × 10. Nach zwei Schlucken ist er leer (voll → halb leer → leer). Wird an Quellen, Wasserstellen auf dem Weg und in Orten mit Wasser wieder gefüllt. Hilft auch gegen die Pelzhände (Binge mit Feuerschlund). Weitere Stellen im Code: `Overlays/OVL065.CPP:dng13_fur_wall_cold` (Binge mit Feuerschlund (Dungeon 13); fragt ab); `Overlays/OVL083.CPP:hero_find_drink` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL083.CPP:get_full_waterskin_pos` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL124.CPP:tevent_257` (Reiseereignisse der Wege 225 bis 259; fragt ab); `Overlays/OVL202.CPP:group::refill_water` (Gruppenklasse, Teil 3; fragt ab); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL202.CPP:group::refill_water`, `Quelle/Overlays/OVL215.CPP:travel_route`, `Quelle/Overlays/OVL005.CPP:hero_fur_tick`, `Quelle/Overlays/OVL065.CPP:dng13_fur_wall_cold`, `Quelle/Overlays/OVL083.CPP:hero_find_drink`, `Quelle/Overlays/OVL083.CPP:get_full_waterskin_pos`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL124.CPP:tevent_257`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-31"></a>
### 31. Glasflasche (`ITEM_FLASK_GLASS`)

- **Im Code:** Gegenstands-ID 31 (`ITEM_FLASK_GLASS`, Rohname in ITEMS.LTX `Glasflasche..n`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 2 Heller (= 2 Heller). Handel: Sortimentswert 5 (Läden mit Stufe ≤ 5 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 30 × 3. Weitere Stellen im Code: `Overlays/OVL060.CPP:dng10_skeleton` (Zwergenbinge (Dungeon 10): Kartenverteiler; gibt/erzeugt); `Overlays/OVL074.CPP:hero_use_ingredients` (Heldenfunktionen: Geld, LE/AE, Regeneration; gibt/erzeugt); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; gibt/erzeugt). Fixes an diesen Stellen: Fix 131 (A): Starker Zaubertrank nennt Lebenspunkte. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL060.CPP:dng10_skeleton`, `Quelle/Overlays/OVL074.CPP:hero_use_ingredients`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-32"></a>
### 32. Strickleiter

- **Im Code:** Gegenstands-ID 32 (Rohname in ITEMS.LTX `Strickleiter..n`). ITEMS.DAT: ohne Typ; Gewicht 70 Unzen; Grundpreis 12 Silbertaler (= 120 Heller). Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 40 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-33"></a>
### 33. Wurfaxt

- **Im Code:** Gegenstands-ID 33 (Rohname in ITEMS.LTX `Wurf.axt.äxte`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 35 Silbertaler (= 350 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[17]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 4, AT −1, PA −4. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[2]`): Probe auf Wurfwaffen mit Grundzuschlag +7 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +2, +1, ±0, ±0, ±0, außer Reichweite, außer Reichweite. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 37 × 1. Reiseereignisse 89 und 117 sowie Wegbegegnungen (`armed_hero_fight`): Gesucht wird ein Held mit einer Axt (Waffenart Äxte in der Hand, sonst Streitaxt, Wurfbeil, Wurfaxt oder goldene Wurfaxt im Gepäck). Er wird für den Kampf an die Spitze getauscht.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:armed_hero_fight`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-34"></a>
### 34. Messingspiegel

- **Im Code:** Gegenstands-ID 34 (Rohname in ITEMS.LTX `Messingspiegel..`). ITEMS.DAT: ohne Typ; Gewicht 20 Unzen; Grundpreis 12 Silbertaler (= 120 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-35"></a>
### 35. Dietriche (`ITEM_PICKLOCKS`)

- **Im Code:** Gegenstands-ID 35 (`ITEM_PICKLOCKS`, Rohname in ITEMS.LTX `Dietriche..`). ITEMS.DAT: ohne Typ; Gewicht 15 Unzen; Grundpreis 120 Silbertaler (= 1200 Heller). Handel: Sortimentswert 3 (Läden mit Stufe ≤ 3 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Streuner. Dietriche: Ein Held mit Dietrichen in der Gruppe kann Schlösser und Truhen knacken (Schlösser-Probe); auch an der morschen Truhe und dem verschlossenen Portal in der Zwergenbinge. Startausrüstung Streuner. Weitere Stellen im Code: `Overlays/OVL078.CPP:Chest::pick` (Truhen; fragt ab); `Overlays/OVL108.CPP:Lock::pick` (Schlösser; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL108.CPP:Lock::pick`, `Quelle/Overlays/OVL078.CPP:Chest::pick`, `Quelle/Overlays/OVL000.CPP:dng10_rotten_chest`, `Quelle/Overlays/OVL060.CPP:dng10_portal_locked`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-36"></a>
### 36. Schreibzeug (`ITEM_WRITING_SET`)

- **Im Code:** Gegenstands-ID 36 (`ITEM_WRITING_SET`, Rohname in ITEMS.LTX `Schreibzeug..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 15 Silbertaler (= 150 Heller). Benutzbar über `g_usable_table[14]`: Rezept abschreiben; Ladungen beim Erzeugen 10. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Magier. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 30 × 3. Schreibzeug: 10 Ladungen. Mit einem Rezept und Rezeptbuch (ID 191) oder Buch (ID 29) benutzt, schreibt es das Rezept ab (eine Ladung je Rezept); das Buch wird dabei zum Rezeptbuch. Startausrüstung Magier. Weitere Stellen im Code: `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::write_recipe` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL252.CPP:ItemUse::write_recipe`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-37"></a>
### 37. Harfe (`ITEM_HARP`)

- **Im Code:** Gegenstands-ID 37 (`ITEM_HARP`, Rohname in ITEMS.LTX `Harfe..n`). ITEMS.DAT: benutzbar; Gewicht 40 Unzen; Grundpreis 100 Silbertaler (= 1000 Heller). Benutzbar über `g_usable_table[10]`: Instrument spielen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Auelf. Instrument: Voraussetzung für das Talent Musizieren (Harfe, Laute oder Flöte, zuerst beim Helden, sonst in der Gruppe; welches, ändert nur den Klang). Benutzen in Schenke/Ort mit passender Musik spielt eine Begleitung. Weitere Stellen im Code: `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::play_instrument` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL006.CPP:skill_music`, `Quelle/Overlays/OVL252.CPP:ItemUse::play_instrument`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-38"></a>
### 38. Trinkhorn

- **Im Code:** Gegenstands-ID 38 (Rohname in ITEMS.LTX `Trinkh.orn.örner`). ITEMS.DAT: ohne Typ; Gewicht 20 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Handel: Sortimentswert 7 (Läden mit Stufe ≤ 7 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 39 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-39"></a>
### 39. Silberschmuck

- **Im Code:** Gegenstands-ID 39 (Rohname in ITEMS.LTX `Silberschmuck..stücke`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 19 × 1, Nr. 24 × 2, Nr. 25 × 1, Nr. 28 × 13. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-40"></a>
### 40. Kletterhaken

- **Im Code:** Gegenstands-ID 40 (Rohname in ITEMS.LTX `Kletterhaken..`). ITEMS.DAT: stapelbar; Gewicht 5 Unzen; Grundpreis 5 Heller (= 5 Heller). Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 40 × 10. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-41"></a>
### 41. Öl (`ITEM_OIL`)

- **Im Code:** Gegenstands-ID 41 (`ITEM_OIL`, Rohname in ITEMS.LTX `Öl..e`). ITEMS.DAT: benutzbar; Gewicht 60 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[12]`: Licht (anzünden/füllen); Ladungen beim Erzeugen 1. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Vomicum (1×); Hylailer Feuer (2×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 12 × 5, Nr. 15 × 1, Nr. 29 × 10, Nr. 34 × 2. Öl: füllt eine Laterne (Brennzähler 100), die Bronzeflasche (ID 42) bleibt zurück. Zutat für Expurgicum- und Hylailer-Feuer-Rezept (beim Brauen kommt eine Flasche zurück). Weitere Stellen im Code: `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL237.CPP:spell_brenne_toter_stoff` (Zauber 72 bis 85; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL074.CPP:hero_use_ingredients`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-42"></a>
### 42. Bronzeflasche (`ITEM_FLASK_BRONZE`)

- **Im Code:** Gegenstands-ID 42 (`ITEM_FLASK_BRONZE`, Rohname in ITEMS.LTX `Bronzeflasche..n`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 8 Silbertaler (= 80 Heller). Handel: Sortimentswert 8 (Läden mit Stufe ≤ 8 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Expurgicum (1×); Starker Heiltrank (1×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 21 × 1, Nr. 35 × 2. Weitere Stellen im Code: `Overlays/OVL074.CPP:hero_use_ingredients` (Heldenfunktionen: Geld, LE/AE, Regeneration; gibt/erzeugt); `Overlays/OVL237.CPP:spell_brenne_toter_stoff` (Zauber 72 bis 85; gibt/erzeugt); `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL074.CPP:hero_use_ingredients`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-43"></a>
### 43. Eisenhelm

- **Im Code:** Gegenstands-ID 43 (Rohname in ITEMS.LTX `Eisenhelm..e`). ITEMS.DAT: Rüstung; Gewicht 180 Unzen; Grundpreis 80 Silbertaler (= 800 Heller). Rüstung, Tabelle `g_armors_table[2]`: RS 3, BE 2; Platz: Kopf (Platz 0). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Firnelf, Waldelf. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 13 × 3. Kampfbeute (FIGHT.LST): GEB52UNV (2×). Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-44"></a>
### 44. Pike (`ITEM_PIKE`)

- **Im Code:** Gegenstands-ID 44 (`ITEM_PIKE`, Rohname in ITEMS.LTX `Pike..n`). ITEMS.DAT: Waffe; Gewicht 150 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[18]`: TP 1W6+3, KK-Zuschlag ab KK 19 (je Punkt darüber +1 TP), Bruchfaktor 7, AT −1, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Zwerg, Hexe, Druide, Magier. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-45"></a>
### 45. Proviantpaket (`ITEM_FOOD_PACKAGE`)

- **Im Code:** Gegenstands-ID 45 (`ITEM_FOOD_PACKAGE`, Rohname in ITEMS.LTX `Proviantpaket..e`). ITEMS.DAT: Nahrung, stapelbar; Gewicht 20 Unzen; Grundpreis 3 Silbertaler (= 30 Heller). Nahrung (essen): Hunger −50. Handel: Sortimentswert 19 (Läden mit Stufe ≤ 19 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: alle Helden. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 11 × 2, Nr. 39 × 10. Startausrüstung: 2 Stück je Held. Taucht in vielen Ereignissen auf (Jagdbeute, Wegzoll, Diebe, Lowangen). Weitere Stellen im Code: `Overlays/OVL013.CPP:talk_hand_over_items` (Dialog-Sonderfunktionen; fragt ab); `Overlays/OVL031.CPP:Ev::guardhouse` (Ereignisorte in Lowangen; fragt ab); `Overlays/OVL071.CPP:Camp::find_food` (Rastplatz und Lager; gibt/erzeugt); `Overlays/OVL113.CPP:tevent_006` (Reiseereignisse der Wege 0 bis 8; gibt/erzeugt); `Overlays/OVL114.CPP:tevent_010` (Reiseereignisse der Wege 9 bis 36; fragt ab); `Overlays/OVL117.CPP:tevent_066` (Reiseereignisse der Wege 66 bis 78; gibt/erzeugt); `Overlays/OVL118.CPP:tevent_094` (Reiseereignisse der Wege 81 bis 99; gibt/erzeugt); `Overlays/OVL163.CPP:deer_hunt` (Wegereignisse unterwegs; gibt/erzeugt); `Overlays/OVL179.CPP:Inn::theft_morning` (Herberge, Teil 2; fragt ab); `Overlays/OVL179.CPP:Inn::theft_night` (Herberge, Teil 2; fragt ab); `Overlays/OVL184.CPP:Ev::tribute` (Ereignisfunktionen in Lowangen; fragt ab); `Overlays/OVL185.CPP:lowangen_food_thugs` (Ereignisse in Lowangen; fragt ab); `Overlays/OVL185.CPP:lowangen_drop_food` (Ereignisse in Lowangen; fragt ab); `Overlays/OVL202.CPP:group::give_item` (Gruppenklasse, Teil 3; fragt ab); `Overlays/OVL204.CPP:dng05_handler` (Phex-Tempel (Dungeon 5); gibt/erzeugt); `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL013.CPP:talk_hand_over_items`, `Quelle/Overlays/OVL031.CPP:Ev::guardhouse`, `Quelle/Overlays/OVL071.CPP:Camp::find_food`, `Quelle/Overlays/OVL113.CPP:tevent_006`, `Quelle/Overlays/OVL114.CPP:tevent_010`, `Quelle/Overlays/OVL117.CPP:tevent_066`, `Quelle/Overlays/OVL118.CPP:tevent_094`, `Quelle/Overlays/OVL163.CPP:deer_hunt`, `Quelle/Overlays/OVL179.CPP:Inn::theft_morning`, `Quelle/Overlays/OVL179.CPP:Inn::theft_night`, `Quelle/Overlays/OVL184.CPP:Ev::tribute`, `Quelle/Overlays/OVL185.CPP:lowangen_food_thugs`, `Quelle/Overlays/OVL185.CPP:lowangen_drop_food`, `Quelle/Overlays/OVL202.CPP:group::give_item`, `Quelle/Overlays/OVL204.CPP:dng05_handler`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-46"></a>
### 46. Flöte (`ITEM_FLUTE`)

- **Im Code:** Gegenstands-ID 46 (`ITEM_FLUTE`, Rohname in ITEMS.LTX `Flöte..n`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[10]`: Instrument spielen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Firnelf, Waldelf. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 22 × 1. Instrument: Voraussetzung für das Talent Musizieren (Harfe, Laute oder Flöte, zuerst beim Helden, sonst in der Gruppe; welches, ändert nur den Klang). Benutzen in Schenke/Ort mit passender Musik spielt eine Begleitung. Weitere Stellen im Code: `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::play_instrument` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL006.CPP:skill_music`, `Quelle/Overlays/OVL252.CPP:ItemUse::play_instrument`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-47"></a>
### 47. Alchimieset

- **Im Code:** Gegenstands-ID 47 (Rohname in ITEMS.LTX `Alchimieset..s`). ITEMS.DAT: ohne Typ; Gewicht 100 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 30 × 1, Nr. 35 × 1. Alchimieset: Voraussetzung für das Talent Alchimie (ohne Set keine Rezeptauswahl).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-48"></a>
### 48. Hemd (`ITEM_SHIRT`)

- **Im Code:** Gegenstands-ID 48 (`ITEM_SHIRT`, Rohname in ITEMS.LTX `Hemd..en`). ITEMS.DAT: Rüstung; Gewicht 30 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Rüstung, Tabelle `g_armors_table[3]`: RS 1, BE 0; Platz: Körper (Platz 10). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Heldinnen außer Kriegerin und Magierin. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 44 × 5. Startausrüstung: Heldinnen (außer Kriegerin und Magierin) bekommen ein Hemd. Weitere Stellen im Code: `Overlays/OVL263.CPP:group_give_clothes` (Gefangennahme: Gegenstände einsammeln; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL263.CPP:group_give_clothes`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-49"></a>
### 49. Hose (`ITEM_TROUSERS`)

- **Im Code:** Gegenstands-ID 49 (`ITEM_TROUSERS`, Rohname in ITEMS.LTX `Hose..n`). ITEMS.DAT: Rüstung; Gewicht 30 Unzen; Grundpreis 3 Silbertaler (= 30 Heller). Rüstung, Tabelle `g_armors_table[4]`: RS 0, BE 0; Platz: Beine (Platz 5). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: alle Helden. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 44 × 5, Nr. 46 × 1. Startausrüstung aller Helden (Platz 5). Weitere Stellen im Code: `Overlays/OVL263.CPP:group_give_clothes` (Gefangennahme: Gegenstände einsammeln; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL263.CPP:group_give_clothes`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-50"></a>
### 50. Schuhe (`ITEM_SHOES`)

- **Im Code:** Gegenstands-ID 50 (`ITEM_SHOES`, Rohname in ITEMS.LTX `Schuhe..`). ITEMS.DAT: Rüstung; Gewicht 40 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Rüstung, Tabelle `g_armors_table[5]`: RS 0, BE 0; Platz: Füße (Platz 14). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: alle Helden. Schuhwerk auf Reisen (Platz 14 Füße): Wer keine Schuhe, Stiefel oder Lederstiefel trägt, verliert bei der Zustandsprüfung unterwegs 1 LE. Getragene Schuhe nutzen sich ab (Schuhe je Prüfung 1:80, Stiefel/Lederstiefel 1:120, nach 10 Abnutzungen gehen sie kaputt und verschwinden). Weitere Stellen im Code: `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL263.CPP:group_give_clothes` (Gefangennahme: Gegenstände einsammeln; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL216.CPP:travel_health_factor`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL263.CPP:group_give_clothes`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-51"></a>
### 51. Stiefel (`ITEM_BOOTS`)

- **Im Code:** Gegenstands-ID 51 (`ITEM_BOOTS`, Rohname in ITEMS.LTX `Stiefel..`). ITEMS.DAT: Rüstung; Gewicht 75 Unzen; Grundpreis 9 Silbertaler (= 90 Heller). Rüstung, Tabelle `g_armors_table[6]`: RS 0, BE 0; Platz: Füße (Platz 14). Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 32 × 1, Nr. 38 × 3. Schuhwerk auf Reisen (Platz 14 Füße): Wer keine Schuhe, Stiefel oder Lederstiefel trägt, verliert bei der Zustandsprüfung unterwegs 1 LE. Getragene Schuhe nutzen sich ab (Schuhe je Prüfung 1:80, Stiefel/Lederstiefel 1:120, nach 10 Abnutzungen gehen sie kaputt und verschwinden). Weitere Stellen im Code: `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL115.CPP:tevent_045` (Reiseereignisse der Wege 37 bis 48; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL216.CPP:travel_health_factor`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL115.CPP:tevent_045`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-52"></a>
### 52. Schneeschuhe (`ITEM_SNOWSHOES`)

- **Im Code:** Gegenstands-ID 52 (`ITEM_SNOWSHOES`, Rohname in ITEMS.LTX `Schneeschuhe..`). ITEMS.DAT: Rüstung; Gewicht 40 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Rüstung, Tabelle `g_armors_table[7]`: RS 0, BE 0; Platz: Füße (Platz 14). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Schneewehen-Ereignisse 181 und 209 prüfen Schneeschuhe. Auffällig: Bei der Schuhprüfung auf Reisen zählen Schneeschuhe nicht als Schuhe, wer nur sie trägt, verliert dort 1 LE wie barfuß.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL122.CPP:tevent_181`, `Quelle/Overlays/OVL123.CPP:tevent_209`, `Quelle/Overlays/OVL216.CPP:travel_health_factor`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-53"></a>
### 53. Lederharnisch (`ITEM_LEATHER_ARMOR`)

- **Im Code:** Gegenstands-ID 53 (`ITEM_LEATHER_ARMOR`, Rohname in ITEMS.LTX `Lederharnisch..e`). ITEMS.DAT: Rüstung; Gewicht 180 Unzen; Grundpreis 80 Silbertaler (= 800 Heller). Rüstung, Tabelle `g_armors_table[8]`: RS 3, BE 3; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Krieger. Kampfbeute (FIGHT.LST): GEB52VER (2×).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-54"></a>
### 54. Schuppenpanzer

- **Im Code:** Gegenstands-ID 54 (Rohname in ITEMS.LTX `Schuppenpanzer..`). ITEMS.DAT: Rüstung; Gewicht 480 Unzen; Grundpreis 100 Dukaten (= 10000 Heller). Rüstung, Tabelle `g_armors_table[9]`: RS 5, BE 4; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): RF62_1 (2×). Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-55"></a>
### 55. Shurinknollengift (`ITEM_SHURIN_POISON`)

- **Im Code:** Gegenstands-ID 55 (`ITEM_SHURIN_POISON`, Rohname in ITEMS.LTX `Shurinknollengift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 70 Dukaten (= 7000 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 13 × 3, Nr. 27 × 3, Nr. 31 × 1. Waffengift: auf die Waffe in der rechten Hand streichen (nicht auf Bögen/Armbrüste). Gewöhnliche Waffe 5 Treffer, stapelbare Wurfwaffen bis zu 10 Ladungen (plus Rest gleicher Art, höchstens Stückzahl). Glasflasche zurück. Wirkt nur bei Treffern, die durch die Rüstung gehen: gegen Gegner +W6 TP (gegen den Arkandor nur +1). Beim Benutzen fragt das Spiel, ob getrunken oder aufgetragen wird; Trinken vergiftet den Helden (NSC lehnen ab). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL254.CPP:item_poison_type` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL254.CPP:item_poison_type`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-56"></a>
### 56. Araxgift (`ITEM_ARAX_POISON`)

- **Im Code:** Gegenstands-ID 56 (`ITEM_ARAX_POISON`, Rohname in ITEMS.LTX `Araxgift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 35 Dukaten (= 3500 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Beute: Kampf 0xb1 (feste Kampfdefinition in `g_fight_defs_ab`). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 18 × 3. Waffengift: auf die Waffe in der rechten Hand streichen (nicht auf Bögen/Armbrüste). Gewöhnliche Waffe 5 Treffer, stapelbare Wurfwaffen bis zu 10 Ladungen (plus Rest gleicher Art, höchstens Stückzahl). Glasflasche zurück. Wirkt nur bei Treffern, die durch die Rüstung gehen: Gegner: BP −2, AT −1, PA −1 (gegen den Arkandor wirkungslos; gegen Helden +W6 TP); Fix 213 (W, Exploit): Im Original wurden die BP nach oben statt nach unten begrenzt, der Gegner konnte völlig gelähmt werden. Beim Benutzen fragt das Spiel, ob getrunken oder aufgetragen wird; Trinken vergiftet den Helden (NSC lehnen ab). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL254.CPP:item_poison_type` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL140.CPP:g_fight_defs_ab`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL254.CPP:item_poison_type`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-57"></a>
### 57. Angstgift (`ITEM_ANGST_POISON`)

- **Im Code:** Gegenstands-ID 57 (`ITEM_ANGST_POISON`, Rohname in ITEMS.LTX `Angstgift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 25 Dukaten (= 2500 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 13 × 2, Nr. 18 × 2, Nr. 21 × 1, Nr. 27 × 2. Waffengift: auf die Waffe in der rechten Hand streichen (nicht auf Bögen/Armbrüste). Gewöhnliche Waffe 5 Treffer, stapelbare Wurfwaffen bis zu 10 Ladungen (plus Rest gleicher Art, höchstens Stückzahl). Glasflasche zurück. Wirkt nur bei Treffern, die durch die Rüstung gehen: Gegner wird verängstigt (gegen den Arkandor wirkungslos; gegen Helden: Held verängstigt). Beim Benutzen fragt das Spiel, ob getrunken oder aufgetragen wird; Trinken vergiftet den Helden (NSC lehnen ab). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL254.CPP:item_poison_type` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL254.CPP:item_poison_type`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-58"></a>
### 58. Schlafgift (`ITEM_SLEEP_POISON`)

- **Im Code:** Gegenstands-ID 58 (`ITEM_SLEEP_POISON`, Rohname in ITEMS.LTX `Schlafgift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 35 Dukaten (= 3500 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 7 (Läden mit Stufe ≤ 7 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 6 × 1, Nr. 16 × 1, Nr. 27 × 1. Waffengift: auf die Waffe in der rechten Hand streichen (nicht auf Bögen/Armbrüste). Gewöhnliche Waffe 5 Treffer, stapelbare Wurfwaffen bis zu 10 Ladungen (plus Rest gleicher Art, höchstens Stückzahl). Glasflasche zurück. Wirkt nur bei Treffern, die durch die Rüstung gehen: Gegner schläft ein (gegen den Arkandor wirkungslos; gegen Helden: Held schläft). Beim Benutzen fragt das Spiel, ob getrunken oder aufgetragen wird; Trinken vergiftet den Helden (NSC lehnen ab). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL254.CPP:item_poison_type` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL254.CPP:item_poison_type`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-59"></a>
### 59. Goldleim (`ITEM_GOLDLEIM`)

- **Im Code:** Gegenstands-ID 59 (`ITEM_GOLDLEIM`, Rohname in ITEMS.LTX `Goldleim..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 30 Dukaten (= 3000 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 3 (Läden mit Stufe ≤ 3 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 13 × 1, Nr. 18 × 1, Nr. 23 × 2, Nr. 25 × 2, Nr. 27 × 1. Wurf-/Giftgegenstand: außerhalb des Kampfes auf einen Helden anwendbar (Goldleim-Vergiftung, 1–20 SP, Glasflasche zurück). Im Kampf aus der linken Hand werfen: 1–20 SP, beim Gegner zusätzlich RS −2. Auf das Essen/Trinken-Feld im Heldenbogen gezogen: Vergiftung und 1–20 SP, Glasflasche zurück. Weitere Stellen im Code: `Overlays/OVL137.CPP:fig_hero_throw_seq` (Animationsfolgen Fernkampf und Zauber (Helden); fragt ab); `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_attack_item` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_attack_item`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL137.CPP:fig_hero_throw_seq`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-60"></a>
### 60. Vierblättrige Einbeere (`ITEM_EINBEERE`)

- **Im Code:** Gegenstands-ID 60 (`ITEM_EINBEERE`, Rohname in ITEMS.LTX `Vierblättrige Einbeere..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 7 Silbertaler (= 70 Heller). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Hexe. Zutat für: Heiltrank (2×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 10 × 2. Essen: LE +W6 (bis zum Maximum). Heilen Krankheiten: gegen Dumpfschädel. Startausrüstung Hexe (2 Stück). Weitere Stellen im Code: `Overlays/OVL121.CPP:tevent_140` (Reiseereignisse der Wege 140 bis 154; gibt/erzeugt); `Overlays/OVL122.CPP:tevent_165` (Reiseereignisse der Wege 157 bis 190; gibt/erzeugt); `Overlays/OVL195.CPP:dng04_handler` (Altsvellt-Sumpf (Dungeon 4); gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/Overlays/OVL121.CPP:tevent_140`, `Quelle/Overlays/OVL122.CPP:tevent_165`, `Quelle/Overlays/OVL195.CPP:dng04_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-61"></a>
### 61. Wirselkraut (`ITEM_WHIRLWEED`)

- **Im Code:** Gegenstands-ID 61 (`ITEM_WHIRLWEED`, Rohname in ITEMS.LTX `Wirselkr.aut.äuter`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 7 Dukaten (= 700 Heller). Handel: Sortimentswert 19 (Läden mit Stufe ≤ 19 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Druide. Zutat für: Starker Heiltrank (2×); Wunderkur (2×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 10 × 1. Essen: LE +10 (bis zum Maximum). Heilen Krankheiten: gegen Dumpfschädel und Frostschäden. Startausrüstung Druide. Fix 63 (W, Exploit): Kräuterstelle an Weg 201 ließ sich beliebig oft ernten. Weitere Stellen im Code: `Overlays/OVL113.CPP:tevent_003` (Reiseereignisse der Wege 0 bis 8; gibt/erzeugt); `Overlays/OVL114.CPP:tevent_016` (Reiseereignisse der Wege 9 bis 36; gibt/erzeugt); `Overlays/OVL114.CPP:tevent_036` (Reiseereignisse der Wege 9 bis 36; gibt/erzeugt); `Overlays/OVL115.CPP:tevent_041` (Reiseereignisse der Wege 37 bis 48; gibt/erzeugt); `Overlays/OVL116.CPP:tevent_063` (Reiseereignisse der Wege 49 bis 64; gibt/erzeugt); `Overlays/OVL118.CPP:tevent_084` (Reiseereignisse der Wege 81 bis 99; gibt/erzeugt); `Overlays/OVL120.CPP:tevent_127` (Reiseereignisse der Wege 121 bis 138; gibt/erzeugt); `Overlays/OVL122.CPP:tevent_165` (Reiseereignisse der Wege 157 bis 190; gibt/erzeugt); `Overlays/OVL122.CPP:tevent_185` (Reiseereignisse der Wege 157 bis 190; gibt/erzeugt); `Overlays/OVL123.CPP:tevent_201` (Reiseereignisse der Wege 191 bis 221; gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL267.CPP:dng08_handler` (Orkfestung, Ebene 3 (Dungeon 8); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/Overlays/OVL113.CPP:tevent_003`, `Quelle/Overlays/OVL114.CPP:tevent_016`, `Quelle/Overlays/OVL114.CPP:tevent_036`, `Quelle/Overlays/OVL115.CPP:tevent_041`, `Quelle/Overlays/OVL116.CPP:tevent_063`, `Quelle/Overlays/OVL118.CPP:tevent_084`, `Quelle/Overlays/OVL120.CPP:tevent_127`, `Quelle/Overlays/OVL122.CPP:tevent_165`, `Quelle/Overlays/OVL122.CPP:tevent_185`, `Quelle/Overlays/OVL123.CPP:tevent_201`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-62"></a>
### 62. Eitriger Krötenschemel

- **Im Code:** Gegenstands-ID 62 (Rohname in ITEMS.LTX `Eitrige.r Krötenschemel. Krötenschemel`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 15 Dukaten (= 1500 Heller). Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Giftiges Kraut: Essen wird verweigert (Meldung). Zutat für Rezepte (siehe unten).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_toxic`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-63"></a>
### 63. Gulmond Blatt (`ITEM_GULMOND_LEAF`)

- **Im Code:** Gegenstands-ID 63 (`ITEM_GULMOND_LEAF`, Rohname in ITEMS.LTX `Gulmond Bl.att.ätter`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 6 Dukaten (= 600 Heller). Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: KK Elixier (2×); Schlaftrunk (1×). Essen: KK +2 für 12 Stunden und LE +2, aber nur, wenn die KK nicht schon über dem Grundwert liegt; sonst nur Meldung (Blatt trotzdem verbraucht). Fix 130 (W): Im Original überschrieb dieser Fall den Spieltext 74 mit dem Heldennamen und zeigte eine alte Meldung. Fix 369 (W, Exploit) betrifft das Verfallen aller Kräuterwirkungen. Heilen Krankheiten: zusammen mit Jorugawurzel gegen Schlachtfeldfieber (beide verbraucht). Weitere Stellen im Code: `Overlays/OVL090.CPP:skill_cure_disease` (Heilkunde, Alchimie, Schätzen; fragt ab); `Overlays/OVL195.CPP:dng04_handler` (Altsvellt-Sumpf (Dungeon 4); gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/SEG002.C:get_free_effect`, `Quelle/Overlays/OVL090.CPP:skill_cure_disease`, `Quelle/Overlays/OVL195.CPP:dng04_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-64"></a>
### 64. Tarnele (`ITEM_TARNELE`)

- **Im Code:** Gegenstands-ID 64 (`ITEM_TARNELE`, Rohname in ITEMS.LTX `Tarnele..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 5 Silbertaler (= 50 Heller). Handel: Sortimentswert 19 (Läden mit Stufe ≤ 19 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Heiltrank (1×); Starker Heiltrank (1×); Schlaftrunk (1×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 10 × 1, Nr. 18 × 5, Nr. 22 × 2. Essen: Ruhe-Körper-Zustand für die nächste Rast (LE +W10 extra, AE-Erholung doppelt). Heilen Krankheiten: gegen Dumpfschädel. Weitere Stellen im Code: `Overlays/OVL090.CPP:has_herb_for_disease` (Heilkunde, Alchimie, Schätzen; fragt ab); `Overlays/OVL121.CPP:tevent_153` (Reiseereignisse der Wege 140 bis 154; gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL074.CPP:hero_sleep`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/Overlays/OVL121.CPP:tevent_153`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-65"></a>
### 65. Fackel (nicht brennend) (`ITEM_TORCH_OFF`)

- **Im Code:** Gegenstands-ID 65 (`ITEM_TORCH_OFF`, Rohname in ITEMS.LTX `Fackel..n`). ITEMS.DAT: benutzbar; Gewicht 20 Unzen; Grundpreis 5 Heller (= 5 Heller). Benutzbar über `g_usable_table[12]`: Licht (anzünden/füllen); Ladungen beim Erzeugen 1. Handel: Sortimentswert 19 (Läden mit Stufe ≤ 19 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 9 × 2, Nr. 12 × 20, Nr. 20 × 2, Nr. 29 × 20. Unbenutzte Fackel. Anzünden nur mit Zunderkästchen im Gepäck (oder mit dem Zauber Brenne toter Stoff): wird zu ID 22 mit Brennzähler 10. Weitere Stellen im Code: `Overlays/OVL005.CPP:hero_fur_tick` (Zeitgeber: Hunger, Durst, Sucht, Stufenaufstieg; fragt ab); `Overlays/OVL059.CPP:binge_wall_hole` (Gemeinsame Binge-Ereignisse; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab). Fixes an diesen Stellen: Fix 48 (A): Brenne toter Stoff ohne Fackel: Meldung zufällig.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`, `Quelle/Overlays/OVL005.CPP:hero_fur_tick`, `Quelle/Overlays/OVL059.CPP:binge_wall_hole`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-66"></a>
### 66. Streitkolben (`ITEM_MACE`)

- **Im Code:** Gegenstands-ID 66 (`ITEM_MACE`, Rohname in ITEMS.LTX `Streitkolben..`). ITEMS.DAT: Waffe; Gewicht 110 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[19]`: TP 1W6+4, KK-Zuschlag ab KK 13 (je Punkt darüber +1 TP), Bruchfaktor 1, AT ±0, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Zwerg. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-67"></a>
### 67. Degen

- **Im Code:** Gegenstands-ID 67 (Rohname in ITEMS.LTX `Degen..`). ITEMS.DAT: Waffe; Gewicht 35 Unzen; Grundpreis 55 Silbertaler (= 550 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[20]`: TP 1W6+3, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 3, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-68"></a>
### 68. Florett

- **Im Code:** Gegenstands-ID 68 (Rohname in ITEMS.LTX `Florett..e`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[21]`: TP 1W6+3, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 3, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-69"></a>
### 69. Kampfstab (`ITEM_FIGHTING_STAFF`)

- **Im Code:** Gegenstands-ID 69 (`ITEM_FIGHTING_STAFF`, Rohname in ITEMS.LTX `Kampfst.ab.äbe`). ITEMS.DAT: Waffe; Gewicht 70 Unzen; Grundpreis 15 Silbertaler (= 150 Heller). Waffe, Waffenart Speer/Stab (Untertyp 5), Waffentabelle `g_weapons_table[22]`: TP 1W6+1, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 5, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Magier. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 34 × 1. Weitere Stellen im Code: `Overlays/OVL265.CPP:dng07_shelves` (Orkgefängnis: Türen und Regale; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL265.CPP:dng07_shelves`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-70"></a>
### 70. Kristallkugel (Händlerware)

- **Im Code:** Gegenstands-ID 70 (Rohname in ITEMS.LTX `Kristallkugel..n`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 4 (Läden mit Stufe ≤ 4 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Geldscheißer (1×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 35 × 1. Kampfbeute (FIGHT.LST): GEB59VOR. Im Gepäck: Gefahrensinn +2 (beim Aufnehmen, Weitergeben und Ablegen verrechnet). Zutat für das Rezept Geldscheißer. Weitere Stellen im Code: `Overlays/OVL085.CPP:drop_item` (Inventar: bewegen, ablegen, geben; fragt ab); `Overlays/OVL085.CPP:give_item_at` (Inventar: bewegen, ablegen, geben; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL085.CPP:give_hero_new_item`, `Quelle/Overlays/OVL085.CPP:pass_item`, `Quelle/Overlays/OVL085.CPP:drop_item`, `Quelle/Overlays/OVL085.CPP:give_item_at`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-71"></a>
### 71. Peitsche

- **Im Code:** Gegenstands-ID 71 (Rohname in ITEMS.LTX `Peitsche..n`). ITEMS.DAT: Waffe; Gewicht 60 Unzen; Grundpreis 30 Silbertaler (= 300 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[23]`: TP 1W6, KK-Zuschlag ab KK 19 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA −6. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Magier. Handel: Sortimentswert 8 (Läden mit Stufe ≤ 8 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 11 × 1. Kampfbeute (FIGHT.LST): FST163_2, FST163_1 (2×), FST250_4, FST250_3 (2×). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-72"></a>
### 72. Decke (`ITEM_BLANKET`)

- **Im Code:** Gegenstands-ID 72 (`ITEM_BLANKET`, Rohname in ITEMS.LTX `Decke..n`). ITEMS.DAT: ohne Typ; Gewicht 60 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: alle Helden. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 20 × 2, Nr. 46 × 2. Im Lager (Wildnis): mit Decke oder Schlafsack +1 Erholung; ohne beides im Winter, bei Regen/Sturm −2 und Erkältungsprobe auf Frostschäden.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-73"></a>
### 73. Schaufel (`ITEM_SHOVEL`)

- **Im Code:** Gegenstands-ID 73 (`ITEM_SHOVEL`, Rohname in ITEMS.LTX `Schaufel..n`). ITEMS.DAT: ohne Typ; Gewicht 80 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Schaufel: freischaufeln im Binge-Stollen (Anzahl der Schaufeln zählt) und mit Hacke zusammen bei verschütteten Wegen (Reiseereignis 110, Felssturz). Weitere Stellen im Code: `Overlays/OVL064.CPP:dng12_dig_collapse` (Binge-Stollen (Dungeon 12), Teil 2; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL064.CPP:dng12_dig_rubble`, `Quelle/Overlays/OVL119.CPP:tevent_110`, `Quelle/Overlays/OVL165.CPP:rockslide_dig`, `Quelle/Overlays/OVL064.CPP:dng12_dig_collapse`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-74"></a>
### 74. Goldschmuck (`ITEM_GOLD_JEWELRY`)

- **Im Code:** Gegenstands-ID 74 (`ITEM_GOLD_JEWELRY`, Rohname in ITEMS.LTX `Goldschmuck..stücke`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 15 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 7 (Läden mit Stufe ≤ 7 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 10 × 1, Nr. 16 × 1, Nr. 24 × 1, Nr. 28 × 11. Kampfbeute (FIGHT.LST): GEB60_V (2×), GEB60_U (2×). Weitere Stellen im Code: `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt); `Overlays/OVL265.CPP:dng07_gold_statue` (Orkgefängnis: Türen und Regale; gibt/erzeugt); `Overlays/OVL267.CPP:dng08_handler` (Orkfestung, Ebene 3 (Dungeon 8); gibt/erzeugt). Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL264.CPP:dng07_handler`, `Quelle/Overlays/OVL265.CPP:dng07_gold_statue`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-75"></a>
### 75. Robe (leicht) (`ITEM_ROBE`)

- **Im Code:** Gegenstands-ID 75 (`ITEM_ROBE`, Rohname in ITEMS.LTX `Robe..n`). ITEMS.DAT: Rüstung; Gewicht 50 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Rüstung, Tabelle `g_armors_table[10]`: RS 0, BE 0; Platz: Körper (Platz 10), Umhang (Platz 9). Handel: Sortimentswert 17 (Läden mit Stufe ≤ 17 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Magier. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 44 × 5.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-76"></a>
### 76. Robe (schwer)

- **Im Code:** Gegenstands-ID 76 (Rohname in ITEMS.LTX `Robe..n`). ITEMS.DAT: Rüstung; Gewicht 200 Unzen; Grundpreis 200 Silbertaler (= 2000 Heller). Rüstung, Tabelle `g_armors_table[11]`: RS 0, BE 0; Platz: Körper (Platz 10), Umhang (Platz 9). Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 32 × 1, Nr. 35 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-77"></a>
### 77. Topfhelm (`ITEM_POT_HELMET`)

- **Im Code:** Gegenstands-ID 77 (`ITEM_POT_HELMET`, Rohname in ITEMS.LTX `Topfhelm..e`). ITEMS.DAT: Rüstung; Gewicht 100 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Rüstung, Tabelle `g_armors_table[12]`: RS 2, BE 1; Platz: Kopf (Platz 0). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 16 × 1. Kampfbeute (FIGHT.LST): GEB52UNV (2×). Weitere Stellen im Code: `Overlays/OVL261.CPP:dng06_handler` (Orkfestung, Ebene 1 (Dungeon 6); gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL261.CPP:dng06_handler`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-78"></a>
### 78. Lederhelm

- **Im Code:** Gegenstands-ID 78 (Rohname in ITEMS.LTX `Lederhelm..e`). ITEMS.DAT: Rüstung; Gewicht 90 Unzen; Grundpreis 40 Silbertaler (= 400 Heller). Rüstung, Tabelle `g_armors_table[13]`: RS 1, BE 0; Platz: Kopf (Platz 0). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Magier. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-79"></a>
### 79. Waffenrock

- **Im Code:** Gegenstands-ID 79 (Rohname in ITEMS.LTX `Waffenr.ock.öcke`). ITEMS.DAT: Rüstung; Gewicht 120 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Rüstung, Tabelle `g_armors_table[14]`: RS 2, BE 2; Platz: Körper (Platz 10). Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 44 × 5. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-80"></a>
### 80. Kettenhemd

- **Im Code:** Gegenstands-ID 80 (Rohname in ITEMS.LTX `Kettenhemd..en`). ITEMS.DAT: Rüstung; Gewicht 320 Unzen; Grundpreis 200 Silbertaler (= 2000 Heller). Rüstung, Tabelle `g_armors_table[15]`: RS 4, BE 4; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 16 × 1. Kampfbeute (FIGHT.LST): FST193 (8×), RF61_1 (2×), RF61_2 (2×), RF62_2 (2×), GEB52VER, GEB59VOR (2×). Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-81"></a>
### 81. Krötenhaut

- **Im Code:** Gegenstands-ID 81 (Rohname in ITEMS.LTX `Krötenh.aut.äute`). ITEMS.DAT: Rüstung; Gewicht 150 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Rüstung, Tabelle `g_armors_table[16]`: RS 3, BE 3; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Magier. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-82"></a>
### 82. Plattenzeug

- **Im Code:** Gegenstands-ID 82 (Rohname in ITEMS.LTX `Plattenzeug..`). ITEMS.DAT: Rüstung; Gewicht 100 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Rüstung, Tabelle `g_armors_table[17]`: RS 2, BE 1; Platz: Untertyp 1, Arme (Platz 1/6). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-83"></a>
### 83. Kettenzeug

- **Im Code:** Gegenstands-ID 83 (Rohname in ITEMS.LTX `Kettenzeug..`). ITEMS.DAT: Rüstung; Gewicht 80 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Rüstung, Tabelle `g_armors_table[18]`: RS 1, BE 1; Platz: Untertyp 1, Arme (Platz 1/6). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-84"></a>
### 84. Lederzeug

- **Im Code:** Gegenstands-ID 84 (Rohname in ITEMS.LTX `Lederzeug..`). ITEMS.DAT: Rüstung; Gewicht 70 Unzen; Grundpreis 40 Silbertaler (= 400 Heller). Rüstung, Tabelle `g_armors_table[19]`: RS 1, BE 0; Platz: Untertyp 1, Arme (Platz 1/6). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Magier. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): GEB52UNV (2×). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-85"></a>
### 85. Zunderkästchen (`ITEM_TINDERBOX`)

- **Im Code:** Gegenstands-ID 85 (`ITEM_TINDERBOX`, Rohname in ITEMS.LTX `Zunderkästchen..`). ITEMS.DAT: benutzbar; Gewicht 25 Unzen; Grundpreis 8 Silbertaler (= 80 Heller). Benutzbar über `g_usable_table[12]`: Licht (anzünden/füllen); Ladungen beim Erzeugen 1. Handel: Sortimentswert 17 (Läden mit Stufe ≤ 17 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 20 × 1. Zunderkästchen: Voraussetzung zum Anzünden von Fackel und Laterne. Es hat beim Erzeugen 1 Ladung, die im Code nirgends verringert wird: Es wird also nie leer (die Meldung für ein leeres Kästchen ist im Spiel nicht erreichbar). Fix 95 (A) betrifft nur diese Meldung. Im Lager: ohne Zunderkästchen, brennende Fackel oder Laterne in der Gruppe −2 auf die nächtliche Erholung. Weitere Stellen im Code: `Overlays/OVL000.CPP:dng10_relief` (Zwergenbinge (Dungeon 10): Ereignisse; fragt ab); `Overlays/OVL065.CPP:dng13_fur_burn` (Binge mit Feuerschlund (Dungeon 13); fragt ab); `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab); `Overlays/OVL261.CPP:dng06_handler` (Orkfestung, Ebene 1 (Dungeon 6); fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`, `Quelle/Overlays/OVL000.CPP:dng10_relief`, `Quelle/Overlays/OVL065.CPP:dng13_fur_burn`, `Quelle/Overlays/OVL261.CPP:dng06_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-86"></a>
### 86. Schleifstein

- **Im Code:** Gegenstands-ID 86 (Rohname in ITEMS.LTX `Schleifstein..e`). ITEMS.DAT: benutzbar; Gewicht 25 Unzen; Grundpreis 9 Silbertaler (= 90 Heller). Benutzbar über `g_usable_table[19]`: Waffen pflegen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 41 × 1. Benutzbar (über Tabellenindex 19, der hinter der 19-zeiligen Tabelle `g_usable_table` liegt; die beiden Bytes dort ergeben 1 Ladung und Funktion 19): Waffen pflegen. Senkt bei allen heilen, nicht stapelbaren Waffen im Inventar den Bruchfaktor um 1, aber nicht unter Grundwert + 1. Wird nicht verbraucht. Weitere Stellen im Code: `Overlays/OVL223.CPP:place_reveal_dirs` (Route abgehen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:ItemUse::maintain_weapons`, `Quelle/Overlays/OVL032.CPP:g_usable_table`, `Quelle/Overlays/OVL223.CPP:place_reveal_dirs`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-87"></a>
### 87. Essbesteck

- **Im Code:** Gegenstands-ID 87 (Rohname in ITEMS.LTX `Essbesteck..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 39 × 10. Im Lager: Essbesteck irgendwo in der Gruppe gibt +1 auf die nächtliche Erholung aller Helden.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-88"></a>
### 88. Essgeschirr

- **Im Code:** Gegenstands-ID 88 (Rohname in ITEMS.LTX `Essgeschirr..e`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 39 × 10. Kampfbeute (FIGHT.LST): GEB52VER (4×), GEB59VOR (2×). Im Lager: Essgeschirr (oder Kupferkessel) in der Gruppe gibt +1 auf die nächtliche Erholung aller Helden.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-89"></a>
### 89. Lakritze (`ITEM_LIQUORICE`)

- **Im Code:** Gegenstands-ID 89 (`ITEM_LIQUORICE`, Rohname in ITEMS.LTX `Lakritze..`). ITEMS.DAT: Nahrung, stapelbar; Gewicht 1 Unze; Grundpreis 3 Heller (= 3 Heller). Nahrung (essen): Hunger −2. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Expurgicum (1×); Hylailer Feuer (1×). Süßigkeit: Besucher am Lagerfeuer und der Steinbock (Reiseereignisse 114, 198) verlangen bzw. fressen Lakritze oder Bonbons. Fix 43 (W): Der Steinbock fraß im Original die letzte Süßigkeit, ohne dass es etwas brachte. Weitere Stellen im Code: `Overlays/OVL073.CPP:camp_visitor_hunter` (Besucher am Lagerfeuer; fragt ab); `Overlays/OVL073.CPP:camp_visitor_juggler` (Besucher am Lagerfeuer; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL073.CPP:camp_visitor_vagabond`, `Quelle/Overlays/OVL119.CPP:tevent_114`, `Quelle/Overlays/OVL123.CPP:tevent_198`, `Quelle/Overlays/OVL073.CPP:camp_visitor_hunter`, `Quelle/Overlays/OVL073.CPP:camp_visitor_juggler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-90"></a>
### 90. Bonbons (`ITEM_SWEETS`)

- **Im Code:** Gegenstands-ID 90 (`ITEM_SWEETS`, Rohname in ITEMS.LTX `Bonbons..`). ITEMS.DAT: Nahrung, stapelbar; Gewicht 1 Unze; Grundpreis 1 Silbertaler (= 10 Heller). Nahrung (essen): Hunger −2. Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 21 × 1. Süßigkeit: Besucher am Lagerfeuer und der Steinbock (Reiseereignisse 114, 198) verlangen bzw. fressen Lakritze oder Bonbons. Fix 43 (W): Der Steinbock fraß im Original die letzte Süßigkeit, ohne dass es etwas brachte. Weitere Stellen im Code: `Overlays/OVL073.CPP:camp_visitor_hunter` (Besucher am Lagerfeuer; fragt ab); `Overlays/OVL073.CPP:camp_visitor_juggler` (Besucher am Lagerfeuer; fragt ab); `Overlays/OVL222.C:debug_travel_events` (Testmenüs für Schlussszenen und Reiseereignisse; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL073.CPP:camp_visitor_vagabond`, `Quelle/Overlays/OVL119.CPP:tevent_114`, `Quelle/Overlays/OVL123.CPP:tevent_198`, `Quelle/Overlays/OVL073.CPP:camp_visitor_hunter`, `Quelle/Overlays/OVL073.CPP:camp_visitor_juggler`, `Quelle/Overlays/OVL222.C:debug_travel_events`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-91"></a>
### 91. Weinflasche (`ITEM_WINE`)

- **Im Code:** Gegenstands-ID 91 (`ITEM_WINE`, Rohname in ITEMS.LTX `Weinflasche..n`). ITEMS.DAT: Nahrung; Gewicht 40 Unzen; Grundpreis 5 Heller (= 5 Heller). Getränk: Durst −5. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Schlaftrunk (1×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 9 × 2, Nr. 10 × 3, Nr. 19 × 5, Nr. 23 × 2, Nr. 24 × 4, Nr. 26 × 1, Nr. 31 × 1, Nr. 32 × 2. Weitere Stellen im Code: `Overlays/OVL083.CPP:hero_find_drink` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL083.CPP:hero_find_drink`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-92"></a>
### 92. Schnapsflasche (`ITEM_BRANDY`)

- **Im Code:** Gegenstands-ID 92 (`ITEM_BRANDY`, Rohname in ITEMS.LTX `Schnapsflasche..n`). ITEMS.DAT: Nahrung; Gewicht 40 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Getränk: Durst −2. Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Thorwaler. Zutat für: Gegengift (1×); Hylailer Feuer (2×); KK Elixier (1×); MU Elixier (1×); Zaubertrank (1×); Heiltrank (1×); Starker Heiltrank (1×); Starker Zaubertrank (1×); Miasthmaticum (1×); Wunderkur (1×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 9 × 1, Nr. 10 × 1, Nr. 11 × 1, Nr. 15 × 2, Nr. 16 × 1, Nr. 19 × 2, Nr. 20 × 5, Nr. 21 × 3, Nr. 22 × 2, Nr. 23 × 1, Nr. 24 × 2, Nr. 31 × 1, Nr. 46 × 2. Weitere Stellen im Code: `Overlays/OVL083.CPP:hero_find_drink` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab); `Overlays/OVL265.CPP:dng07_straw` (Orkgefängnis: Türen und Regale; gibt/erzeugt); `Overlays/OVL267.CPP:dng08_handler` (Orkfestung, Ebene 3 (Dungeon 8); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL083.CPP:hero_find_drink`, `Quelle/Overlays/OVL265.CPP:dng07_straw`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-93"></a>
### 93. Hacke (`ITEM_PICKAXE`)

- **Im Code:** Gegenstands-ID 93 (`ITEM_PICKAXE`, Rohname in ITEMS.LTX `Hacke..n`). ITEMS.DAT: ohne Typ; Gewicht 200 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Handel: Sortimentswert 17 (Läden mit Stufe ≤ 17 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Hacke: zusammen mit einer Schaufel nötig, um verschüttete Wege freizulegen (Reiseereignis 110, Felssturz).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL119.CPP:tevent_110`, `Quelle/Overlays/OVL165.CPP:rockslide_dig`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-94"></a>
### 94. Praios Amulett

- **Im Code:** Gegenstands-ID 94 (Rohname in ITEMS.LTX `Praios Amulett..e`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 15 Dukaten (= 1500 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-95"></a>
### 95. Laute (`ITEM_LUTE`)

- **Im Code:** Gegenstands-ID 95 (`ITEM_LUTE`, Rohname in ITEMS.LTX `Laute..n`). ITEMS.DAT: benutzbar; Gewicht 200 Unzen; Grundpreis 15 Dukaten (= 1500 Heller). Benutzbar über `g_usable_table[10]`: Instrument spielen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 3 (Läden mit Stufe ≤ 3 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 30 × 1. Instrument: Voraussetzung für das Talent Musizieren (Harfe, Laute oder Flöte, zuerst beim Helden, sonst in der Gruppe; welches, ändert nur den Klang). Benutzen in Schenke/Ort mit passender Musik spielt eine Begleitung. Weitere Stellen im Code: `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::play_instrument` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL006.CPP:skill_music`, `Quelle/Overlays/OVL252.CPP:ItemUse::play_instrument`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-96"></a>
### 96. Wintermantel

- **Im Code:** Gegenstands-ID 96 (Rohname in ITEMS.LTX `Winterm.antel.äntel`). ITEMS.DAT: Rüstung; Gewicht 120 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Rüstung, Tabelle `g_armors_table[20]`: RS 1, BE 1; Platz: Körper (Platz 10), Umhang (Platz 9). Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 32 × 1, Nr. 44 × 5. Als Umhang (Platz 9) getragen: schützt im Winter bzw. in kaltem Gelände vor Frostschäden (zusammen mit Schuhwerk). Bei warmem Wetter (Sommer ohne Regen, sonst bei klarem Wetter) kostet er je Prüfung 0–1 LE.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL213.CPP:travel_weather_effects`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-97"></a>
### 97. Netz

- **Im Code:** Gegenstands-ID 97 (Rohname in ITEMS.LTX `Netz..e`). ITEMS.DAT: ohne Typ; Gewicht 35 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Handel: Sortimentswert 11 (Läden mit Stufe ≤ 11 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 7 × 1. Netz: an Quellen zum Fischen wie der Angelhaken. Im Sonderkampf um die Sumpfrantze (Kampfende-Art 3) gegen den Gegner einsetzbar: Auswahl einfangen (gibt die Sumpfrantze ID 326) oder angreifen; das Netz kommt zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL164.CPP:spring_event`, `Quelle/Overlays/OVL155.CPP:fig_menu_use_item`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-98"></a>
### 98. Wurfmesser (`ITEM_THROWING_KNIFE`)

- **Im Code:** Gegenstands-ID 98 (`ITEM_THROWING_KNIFE`, Rohname in ITEMS.LTX `Wurfmesser..`). ITEMS.DAT: Waffe; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[24]`: TP 1W6, kein KK-Zuschlag, Bruchfaktor 4, AT −3, PA −4. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[0]`): Probe auf Wurfwaffen mit Grundzuschlag +6 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +1, ±0, ±0, −1, außer Reichweite, außer Reichweite, außer Reichweite. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Gaukler. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 23 × 5. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-99"></a>
### 99. Sichel

- **Im Code:** Gegenstands-ID 99 (Rohname in ITEMS.LTX `Sichel..n`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 25 Silbertaler (= 250 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[25]`: TP 1W6+2, KK-Zuschlag ab KK 17 (je Punkt darüber +1 TP), Bruchfaktor 5, AT −3, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 41 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-100"></a>
### 100. Sense

- **Im Code:** Gegenstands-ID 100 (Rohname in ITEMS.LTX `Sense..n`). ITEMS.DAT: Waffe; Gewicht 100 Unzen; Grundpreis 35 Silbertaler (= 350 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[26]`: TP 1W6+3, KK-Zuschlag ab KK 17 (je Punkt darüber +1 TP), Bruchfaktor 6, AT −3, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-101"></a>
### 101. Kriegshammer

- **Im Code:** Gegenstands-ID 101 (Rohname in ITEMS.LTX `Kriegsh.ammer.ämmer`). ITEMS.DAT: Waffe; Gewicht 150 Unzen; Grundpreis 100 Silbertaler (= 1000 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[27]`: TP 2W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT −2, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 7 (Läden mit Stufe ≤ 7 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): FST037 (2×), RF61_1 (2×), RF62_1 (3×), RF62_2 (3×). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-102"></a>
### 102. Dreizack

- **Im Code:** Gegenstands-ID 102 (Rohname in ITEMS.LTX `Dreizack..e`). ITEMS.DAT: Waffe; Gewicht 90 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[28]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 3, AT ±0, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-103"></a>
### 103. Hellebarde

- **Im Code:** Gegenstands-ID 103 (Rohname in ITEMS.LTX `Hellebarde..n`). ITEMS.DAT: Waffe; Gewicht 150 Unzen; Grundpreis 75 Silbertaler (= 750 Heller). Waffe, Waffenart Axt (Untertyp 4), Waffentabelle `g_weapons_table[29]`: TP 1W6+4, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 5, AT −1, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 12 (Läden mit Stufe ≤ 12 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-104"></a>
### 104. Dreschflegel

- **Im Code:** Gegenstands-ID 104 (Rohname in ITEMS.LTX `Dreschflegel..`). ITEMS.DAT: Waffe; Gewicht 100 Unzen; Grundpreis 15 Silbertaler (= 150 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[30]`: TP 1W6+2, KK-Zuschlag ab KK 13 (je Punkt darüber +1 TP), Bruchfaktor 6, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Zwerg, Hexe, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): RFIGHT09, RF09_1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-105"></a>
### 105. Zweililien

- **Im Code:** Gegenstands-ID 105 (Rohname in ITEMS.LTX `Zweililien..`). ITEMS.DAT: Waffe; Gewicht 80 Unzen; Grundpreis 95 Silbertaler (= 950 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[31]`: TP 1W6+3, KK-Zuschlag ab KK 18 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −1, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 1 (Läden mit Stufe ≤ 1 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-106"></a>
### 106. Ochsenherde

- **Im Code:** Gegenstands-ID 106 (Rohname in ITEMS.LTX `Ochsenherde..n`). ITEMS.DAT: Waffe; Gewicht 240 Unzen; Grundpreis 110 Silbertaler (= 1100 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[32]`: TP 3W6+3, KK-Zuschlag ab KK 17 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −3, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 5 (Läden mit Stufe ≤ 5 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 21 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-107"></a>
### 107. Basiliskenzunge

- **Im Code:** Gegenstands-ID 107 (Rohname in ITEMS.LTX `Basiliskenzunge..n`). ITEMS.DAT: Waffe; Gewicht 25 Unzen; Grundpreis 25 Silbertaler (= 250 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[33]`: TP 1W6+1, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide, Magier. Handel: Sortimentswert 4 (Läden mit Stufe ≤ 4 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Geldscheißer (1×).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL032.CPP:g_recipes`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-108"></a>
### 108. Ogerfänger

- **Im Code:** Gegenstands-ID 108 (Rohname in ITEMS.LTX `Ogerfänger..`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 95 Silbertaler (= 950 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[34]`: TP 1W6+2, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide, Magier. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 21 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-109"></a>
### 109. Mengbilar (`ITEM_MENGBILAR`)

- **Im Code:** Gegenstands-ID 109 (`ITEM_MENGBILAR`, Rohname in ITEMS.LTX `Mengbilar..e`). ITEMS.DAT: Waffe; Gewicht 20 Unzen; Grundpreis 110 Silbertaler (= 1100 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[35]`: TP 1W6+1, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 7, AT −3, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide, Magier. Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Ein benutzter Kukrismengbilar (ID 200) wird nach dem Treffer zu diesem Mengbilar.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-110"></a>
### 110. Dolch (schwer) (`ITEM_HEAVY_DAGGER`)

- **Im Code:** Gegenstands-ID 110 (`ITEM_HEAVY_DAGGER`, Rohname in ITEMS.LTX `Dolch. (schwer).e (schwer)`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 30 Silbertaler (= 300 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[36]`: TP 1W6+2, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT −1, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 16 × 1, Nr. 19 × 1, Nr. 41 × 1, Nr. 43 × 1. Weitere Stellen im Code: `Overlays/OVL261.CPP:dng06_handler` (Orkfestung, Ebene 1 (Dungeon 6); gibt/erzeugt); `Overlays/OVL264.CPP:dng07_prison_day` (Orkgefängnis (Dungeon 7); gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL261.CPP:dng06_handler`, `Quelle/Overlays/OVL264.CPP:dng07_prison_day`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-111"></a>
### 111. Rondrakamm

- **Im Code:** Gegenstands-ID 111 (Rohname in ITEMS.LTX `Rondrak.amm.ämme`). ITEMS.DAT: Waffe; Gewicht 150 Unzen; Grundpreis 140 Silbertaler (= 1400 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[37]`: TP 2W6+2, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −2, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-112"></a>
### 112. Entermesser

- **Im Code:** Gegenstands-ID 112 (Rohname in ITEMS.LTX `Entermesser..`). ITEMS.DAT: Waffe; Gewicht 70 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[38]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-113"></a>
### 113. Bastardschwert

- **Im Code:** Gegenstands-ID 113 (Rohname in ITEMS.LTX `Bastardschwert..er`). ITEMS.DAT: Waffe; Gewicht 140 Unzen; Grundpreis 110 Silbertaler (= 1100 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[39]`: TP 1W6+5, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 2, AT −1, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-114"></a>
### 114. Tuzakmesser

- **Im Code:** Gegenstands-ID 114 (Rohname in ITEMS.LTX `Tuzakmesser..`). ITEMS.DAT: Waffe; Gewicht 135 Unzen; Grundpreis 200 Silbertaler (= 2000 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[40]`: TP 1W6+6, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 1, AT −2, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): GEB60_V, GEB60_U. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-115"></a>
### 115. Rabenschnabel

- **Im Code:** Gegenstands-ID 115 (Rohname in ITEMS.LTX `Rabenschn.abel.äbel`). ITEMS.DAT: Waffe; Gewicht 90 Unzen; Grundpreis 110 Silbertaler (= 1100 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[41]`: TP 1W6+4, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −1, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 4 (Läden mit Stufe ≤ 4 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-116"></a>
### 116. Brabakbengel

- **Im Code:** Gegenstands-ID 116 (Rohname in ITEMS.LTX `Brabakbengel..`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 80 Silbertaler (= 800 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[42]`: TP 1W6+5, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 1, AT −1, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 4 (Läden mit Stufe ≤ 4 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-117"></a>
### 117. Rapier (`ITEM_RAPIER`)

- **Im Code:** Gegenstands-ID 117 (`ITEM_RAPIER`, Rohname in ITEMS.LTX `Rapier..e`). ITEMS.DAT: Waffe; Gewicht 35 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[43]`: TP 1W6+3, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 4, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 13 (Läden mit Stufe ≤ 13 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Streuner, Auelf. Kampfbeute (FIGHT.LST): GEB60_V (3×), GEB60_U (3×). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-118"></a>
### 118. Khunchomer

- **Im Code:** Gegenstands-ID 118 (Rohname in ITEMS.LTX `Khunchomer..`). ITEMS.DAT: Waffe; Gewicht 70 Unzen; Grundpreis 70 Silbertaler (= 700 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[44]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-119"></a>
### 119. Doppelkhunchomer

- **Im Code:** Gegenstands-ID 119 (Rohname in ITEMS.LTX `Doppelkhunchomer..`). ITEMS.DAT: Waffe; Gewicht 150 Unzen; Grundpreis 125 Silbertaler (= 1250 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[45]`: TP 1W6+6, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −1, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-120"></a>
### 120. Kupferscheibe (`ITEM_COPPER_DISC`)

- **Im Code:** Gegenstands-ID 120 (`ITEM_COPPER_DISC`, Rohname in ITEMS.LTX `Kupferscheibe..n`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Öffnet als Sonderschlüssel eine bestimmte Truhe (`Chest::special_key`). Fundort: Orkfestung Ebene 3. Weitere Stellen im Code: `Overlays/OVL078.CPP:Chest::special_key` (Truhen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL078.CPP:Chest::special_key`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-121"></a>
### 121. Seil (`ITEM_ROPE`)

- **Im Code:** Gegenstands-ID 121 (`ITEM_ROPE`, Rohname in ITEMS.LTX `Seil..e`). ITEMS.DAT: ohne Typ; Gewicht 55 Unzen; Grundpreis 7 Silbertaler (= 70 Heller). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 40 × 1. Seil: in Dungeons (Binge, Stollen, Lavaschacht, Winde) und auf Reisen (Sumpfpfad, Bergweg, Wegstrecken mit `travel_slow4_on`) Voraussetzung zum Weiterkommen; ohne Seil Meldung bzw. kein Weg. Ein Magier mit Stabzauberstufe ab 3 zählt als Seil. An der Winde in der Binge wird ein Seil verbraucht. Weitere Stellen im Code: `Overlays/OVL059.CPP:binge_has_rope` (Gemeinsame Binge-Ereignisse; fragt ab); `Overlays/OVL064.CPP:dng12_pit` (Binge-Stollen (Dungeon 12), Teil 2; fragt ab); `Overlays/OVL065.CPP:dng13_lava_shaft` (Binge mit Feuerschlund (Dungeon 13); fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL217.CPP:travel_slow4_on`, `Quelle/Overlays/OVL203.C:group_count_item`, `Quelle/Overlays/OVL061.CPP:dng11_winch`, `Quelle/Overlays/OVL165.CPP:mountain_rope`, `Quelle/Overlays/OVL163.CPP:swamp_path`, `Quelle/Overlays/OVL059.CPP:binge_has_rope`, `Quelle/Overlays/OVL064.CPP:dng12_pit`, `Quelle/Overlays/OVL065.CPP:dng13_lava_shaft`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-122"></a>
### 122. Shurinknolle

- **Im Code:** Gegenstands-ID 122 (Rohname in ITEMS.LTX `Shurinknolle..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 8 Dukaten (= 800 Heller). Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Expurgicum (2×); Vomicum (1×); Gegengift (1×); Miasthmaticum (1×). Giftiges Kraut: Essen wird verweigert (Meldung). Zutat für Rezepte (siehe unten).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_toxic`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-123"></a>
### 123. Belmart Blatt (`ITEM_BELMART`)

- **Im Code:** Gegenstands-ID 123 (`ITEM_BELMART`, Rohname in ITEMS.LTX `Belmart Bl.att.ätter`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 12 Dukaten (= 1200 Heller). Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Wunderkur (1×). Essen: heilt ein Gift bis Stufe 5 und gibt MR +1 für 1 Tag. Heilen Krankheiten: erstes Mittel gegen Dumpfschädel. Fix 369 (W, Exploit): Bei vielen Kräutern hintereinander verfielen die Wirkungen nicht, Werte konnten kippen. Weitere Stellen im Code: `Overlays/OVL114.CPP:tevent_016` (Reiseereignisse der Wege 9 bis 36; gibt/erzeugt); `Overlays/OVL195.CPP:dng04_handler` (Altsvellt-Sumpf (Dungeon 4); gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/SEG002.C:get_free_effect`, `Quelle/Overlays/OVL114.CPP:tevent_016`, `Quelle/Overlays/OVL195.CPP:dng04_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-124"></a>
### 124. Donfstengel

- **Im Code:** Gegenstands-ID 124 (Rohname in ITEMS.LTX `Donfstengel..`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 11 (Läden mit Stufe ≤ 11 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: MU Elixier (1×); Wunderkur (1×). Nicht essbares Kraut: Essen wird verweigert (Meldung). Heilen Krankheiten: Mittel gegen Paralyse und Dumpfschädel.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_uneatable`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-125"></a>
### 125. Menchalkaktus (`ITEM_MENCHAL`)

- **Im Code:** Gegenstands-ID 125 (`ITEM_MENCHAL`, Rohname in ITEMS.LTX `Menchalkakt.us.een`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Gegengift (2×). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 23 × 1, Nr. 25 × 2. Essen: heilt ein Gift bis Stufe 10 und gibt MR +2 für 1 Tag (als zeitlich begrenzte Wirkung). Heilen Krankheiten: gegen Dumpfschädel. Fix 369 (W, Exploit): Sind alle 20 Wirkungsplätze des Helden belegt, nimmt das Spiel Platz 0 zurück; im Heldenbogen geschah das im Original nicht wirklich, die Werte stiegen so dauerhaft und konnten ins Negative kippen. Mit Fix wird die älteste Wirkung sauber zurückgenommen (deshalb kann vor der Steigerungsmeldung eine „sinkt“-Meldung erscheinen). Dasselbe Verhalten gilt für alle Kräuter und Elixiere mit Zeitwirkung (Belmart, Gulmond, Atmonblüte, Elixiere). Weitere Stellen im Code: `Overlays/OVL090.CPP:has_herb_for_disease` (Heilkunde, Alchimie, Schätzen; fragt ab); `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/SEG002.C:get_free_effect`, `Quelle/SEG002.C:effects_tick`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-126"></a>
### 126. Alraune (`ITEM_MANDRAKE`)

- **Im Code:** Gegenstands-ID 126 (`ITEM_MANDRAKE`, Rohname in ITEMS.LTX `Alraune..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 8 Silbertaler (= 80 Heller). Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Expurgicum (2×); Vomicum (1×); Gegengift (1×); KK Elixier (1×); MU Elixier (1×); Zaubertrank (2×); Starker Heiltrank (1×); Starker Zaubertrank (3×); Miasthmaticum (1×); Wunderkur (1×). Giftiges Kraut: Essen wird verweigert (Meldung). Zutat für Rezepte (siehe unten). Weitere Stellen im Code: `Overlays/OVL122.CPP:tevent_165` (Reiseereignisse der Wege 157 bis 190; gibt/erzeugt); `Overlays/OVL239.CPP:town_rnd_gift_7e` (Zufallsereignisse in der Stadt; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_toxic`, `Quelle/Overlays/OVL122.CPP:tevent_165`, `Quelle/Overlays/OVL239.CPP:town_rnd_gift_7e`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-127"></a>
### 127. Atmonblüte (`ITEM_ATMONBLUETE`)

- **Im Code:** Gegenstands-ID 127 (`ITEM_ATMONBLUETE`, Rohname in ITEMS.LTX `Atmonblüte..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 30 Dukaten (= 3000 Heller). Handel: Sortimentswert 8 (Läden mit Stufe ≤ 8 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Essen: alle zehn Körpertalente (Akrobatik bis Zechen) +2 für 5 Stunden. Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-128"></a>
### 128. Ilmenblatt

- **Im Code:** Gegenstands-ID 128 (Rohname in ITEMS.LTX `Ilmenbl.att.ätter`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 11 Dukaten (= 1100 Heller). Handel: Sortimentswert 8 (Läden mit Stufe ≤ 8 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: MU Elixier (1×); Miasthmaticum (1×). Nicht essbares Kraut: Essen wird verweigert (Meldung).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_uneatable`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-129"></a>
### 129. Finagebäumchen

- **Im Code:** Gegenstands-ID 129 (Rohname in ITEMS.LTX `Finagebäumchen..`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 8 Dukaten (= 800 Heller). Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: KK Elixier (1×); MU Elixier (1×). Nicht essbares Kraut: Essen wird verweigert (Meldung). Heilen Krankheiten: Mittel gegen Dumpfschädel.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_uneatable`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-130"></a>
### 130. Jorugawurzel (`ITEM_JORUGA_ROOT`)

- **Im Code:** Gegenstands-ID 130 (`ITEM_JORUGA_ROOT`, Rohname in ITEMS.LTX `Jorugawurzel..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 18 Dukaten (= 1800 Heller). Handel: Sortimentswert 6 (Läden mit Stufe ≤ 6 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Druide. Zutat für: Wunderkur (1×). Nicht essbares Kraut: Essen wird verweigert (Meldung). Heilen Krankheiten: Mittel gegen Tollwut und Dumpfschädel, mit Gulmondblatt gegen Schlachtfeldfieber. Startausrüstung Druide.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_uneatable`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/Overlays/OVL090.CPP:skill_cure_disease`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-131"></a>
### 131. Thonnysblüte (`ITEM_THONNYS`)

- **Im Code:** Gegenstands-ID 131 (`ITEM_THONNYS`, Rohname in ITEMS.LTX `Thonnysblüte..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 35 Dukaten (= 3500 Heller). Handel: Sortimentswert 3 (Läden mit Stufe ≤ 3 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Zaubertrank (1×); Starker Zaubertrank (1×). Essen: nur ein Text. Wichtiger: Nicht-Magier (auch Hexen, Druiden, Elfen) brauchen eine Thonnysblüte, um zu meditieren (AE aus LE gewinnen); sie wird dabei verbraucht. In Städten kann ein Zufallsereignis die Gruppe wegen Thonnysblüten verhaften (alle werden abgenommen). Fix 220 (W) betrifft die Meditation mit wenig LE. Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::herb_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL091.CPP:use_magic`, `Quelle/Overlays/OVL239.CPP:town_rnd_item83_arrest`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-132"></a>
### 132. Lotosblüte

- **Im Code:** Gegenstands-ID 132 (Rohname in ITEMS.LTX `Lotosblüte..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Giftiges Kraut: Essen wird verweigert (Meldung). Zutat für Rezepte (siehe unten).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_toxic`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-133"></a>
### 133. Zauberstab (`ITEM_MAGE_STAFF`)

- **Im Code:** Gegenstands-ID 133 (`ITEM_MAGE_STAFF`, Rohname in ITEMS.LTX `Zauberst.ab.äbe`). ITEMS.DAT: Waffe, nicht ablegbar, magisch; Gewicht 70 Unzen; Grundpreis 100 Dukaten (= 10000 Heller). Waffe, Waffenart Speer/Stab (Untertyp 5), Waffentabelle `g_weapons_table[63]`: TP 1W6+1, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT ±0, PA ±0. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Krieger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Startausrüstung: Magier. Magierstab: nicht ablegbar. Im Kampf wird der Held damit wie waffenlos dargestellt. Die Beschreibung zeigt die Stabzauberstufe. Ab Stabzauberstufe 2 gibt er Licht +3 (wie eine Laterne, siehe Abschnitt 1). Beim Import aus der Schicksalsklinge bekommen Magier ihn neu. Ab Stabzauberstufe 3 zählt jeder Magier zusätzlich als ein Seil (Reise und Dungeons, siehe ID 121). Heldenimport aus der Schicksalsklinge: Magier bekommen den Magierstab, Hexen den Hexenbesen neu in die rechte Hand. Ist das Gepäck voll, leert das Spiel dafür Rucksackplätze ab Platz 15 (`hero_clear_slot`). Fix 165 (W) ändert diese Stelle (beim Magierstab wird wie beim Besen der nächste Platz genommen) und setzt negatives Geld auf 0 statt 1000. Weitere Stellen im Code: `Overlays/OVL135.CPP:fig_hero_defend_seq` (Animationsfolgen der Helden; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL239.CPP:town_rnd_best_weapon` (Zufallsereignisse in der Stadt; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL135.CPP:fig_hero_attack_seq`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL203.C:group_count_item`, `Quelle/Overlays/OVL135.CPP:fig_hero_defend_seq`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`, `Quelle/Overlays/OVL239.CPP:town_rnd_best_weapon`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-134"></a>
### 134. Skraja (`ITEM_SKRAJA`)

- **Im Code:** Gegenstands-ID 134 (`ITEM_SKRAJA`, Rohname in ITEMS.LTX `Skraja..s`). ITEMS.DAT: Waffe; Gewicht 90 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Axt (Untertyp 4), Waffentabelle `g_weapons_table[47]`: TP 1W6+3, KK-Zuschlag ab KK 13 (je Punkt darüber +1 TP), Bruchfaktor 4, AT ±0, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Thorwaler. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 15 × 1. Kampfbeute (FIGHT.LST): GEB59VOR. Weitere Stellen im Code: `Overlays/OVL264.CPP:dng07_prison_day` (Orkgefängnis (Dungeon 7); gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL264.CPP:dng07_prison_day`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-135"></a>
### 135. Kriegsbeil (Zwergengrab) (`ITEM_WAR_AXE`)

- **Im Code:** Gegenstands-ID 135 (`ITEM_WAR_AXE`, Rohname in ITEMS.LTX `Kriegsbeil..e`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Axt (Untertyp 4), Waffentabelle `g_weapons_table[48]`: TP 1W6+4, KK-Zuschlag ab KK 13 (je Punkt darüber +1 TP), Bruchfaktor 2, AT −2, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Kampfbeute (FIGHT.LST): TRAP1 (5×). Weitere Stellen im Code: `Overlays/OVL064.CPP:dng12_dwarf_grave` (Binge-Stollen (Dungeon 12), Teil 2; gibt/erzeugt). Fixes an diesen Stellen: Fix 151 (W): Zwergengrab: Frevel ohne Kriegsaxt. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL064.CPP:dng12_dwarf_grave`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-136"></a>
### 136. Orknase

- **Im Code:** Gegenstands-ID 136 (Rohname in ITEMS.LTX `Orknase..n`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Waffe, Waffenart Axt (Untertyp 4), Waffentabelle `g_weapons_table[49]`: TP 1W6+5, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 2, AT −1, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 16 (Läden mit Stufe ≤ 16 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-137"></a>
### 137. Schneidzahn

- **Im Code:** Gegenstands-ID 137 (Rohname in ITEMS.LTX `Schneidz.ahn.ähne`). ITEMS.DAT: Waffe; Gewicht 50 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[50]`: TP 1W6+4, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernwaffe ohne Eintrag in der Fernkampftabelle (Index −1): Der Wurf wird ohne Fernkampfprobe ausgeführt und trifft immer, Schaden wie oben ohne KK-Zuschlag. Mögliche Originalfehler (unklar, ob gewollt). Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 14 (Läden mit Stufe ≤ 14 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-138"></a>
### 138. Robbentöter (`ITEM_SEAL_KILLER`)

- **Im Code:** Gegenstands-ID 138 (`ITEM_SEAL_KILLER`, Rohname in ITEMS.LTX `Robbentöter..`). ITEMS.DAT: Waffe; Gewicht 70 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[51]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA ±0. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 1 (Läden mit Stufe ≤ 1 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Startausrüstung: Firnelf. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-139"></a>
### 139. Wolfmesser

- **Im Code:** Gegenstands-ID 139 (Rohname in ITEMS.LTX `Wolfmesser..`). ITEMS.DAT: Waffe; Gewicht 50 Unzen; Grundpreis 90 Silbertaler (= 900 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[52]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA −1. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 1 (Läden mit Stufe ≤ 1 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 34 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-140"></a>
### 140. Hexenbesen (`ITEM_WITCHES_BROOM`)

- **Im Code:** Gegenstands-ID 140 (`ITEM_WITCHES_BROOM`, Rohname in ITEMS.LTX `Hexenbesen..`). ITEMS.DAT: Waffe, nicht ablegbar, magisch; Gewicht 60 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[63]`: TP 1W6+1, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT ±0, PA ±0. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Krieger, Streuner, Thorwaler, Zwerg, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Startausrüstung: Hexe. Hexenbesen: nicht ablegbar; Voraussetzung für den Zauber Radau (ohne Besen im Gepäck kein Radau). Heldenimport aus der Schicksalsklinge: Magier bekommen den Magierstab, Hexen den Hexenbesen neu in die rechte Hand. Ist das Gepäck voll, leert das Spiel dafür Rucksackplätze ab Platz 15 (`hero_clear_slot`). Fix 165 (W) ändert diese Stelle (beim Magierstab wird wie beim Besen der nächste Platz genommen) und setzt negatives Geld auf 0 statt 1000. Weitere Stellen im Code: `Overlays/OVL177.CPP:Save::import_heroes` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL177.CPP:Save::import_heroes_v1` (Heldenimport aus DSA 1: Umsetzen; fragt ab); `Overlays/OVL239.CPP:town_rnd_best_weapon` (Zufallsereignisse in der Stadt; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL084.CPP:startup_equipment`, `Quelle/Overlays/OVL236.CPP:spell_radau`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes`, `Quelle/Overlays/OVL177.CPP:Save::import_heroes_v1`, `Quelle/Overlays/OVL239.CPP:town_rnd_best_weapon`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-141"></a>
### 141. Lotosgift (`ITEM_LOTUS_POISON`)

- **Im Code:** Gegenstands-ID 141 (`ITEM_LOTUS_POISON`, Rohname in ITEMS.LTX `Lotosgift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 100 Dukaten (= 10000 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Wurf-/Giftgegenstand: außerhalb des Kampfes Lotosgift und 10–40 SP beim Ziel; im Kampf geworfen 10–40 SP. Auf das Essen/Trinken-Feld im Heldenbogen gezogen: Vergiftung und 10–40 SP, im Original ohne leere Flasche (Fix 131, A: Glasflasche zurück). Über „Benutzen“ ist das nicht erreichbar, weil Lotosgift als Wurfgegenstand gilt. Weitere Stellen im Code: `Overlays/OVL137.CPP:fig_hero_throw_seq` (Animationsfolgen Fernkampf und Zauber (Helden); fragt ab); `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_attack_item` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_attack_item`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL137.CPP:fig_hero_throw_seq`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-142"></a>
### 142. Kukris (`ITEM_KUKRIS`)

- **Im Code:** Gegenstands-ID 142 (`ITEM_KUKRIS`, Rohname in ITEMS.LTX `Kukris..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 90 Dukaten (= 9000 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 2 (Läden mit Stufe ≤ 2 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 13 × 1, Nr. 27 × 1. Waffengift: auf die Waffe in der rechten Hand streichen (nicht auf Bögen/Armbrüste). Gewöhnliche Waffe 5 Treffer, stapelbare Wurfwaffen bis zu 10 Ladungen (plus Rest gleicher Art, höchstens Stückzahl). Glasflasche zurück. Wirkt nur bei Treffern, die durch die Rüstung gehen: gegen Gegner +20–99 TP (gegen den Arkandor +4–25). Beim Benutzen fragt das Spiel, ob getrunken oder aufgetragen wird; Trinken vergiftet den Helden (NSC lehnen ab). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL254.CPP:item_poison_type` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL254.CPP:item_poison_type`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-143"></a>
### 143. Bannstaub (`ITEM_BANNSTAUB`)

- **Im Code:** Gegenstands-ID 143 (`ITEM_BANNSTAUB`, Rohname in ITEMS.LTX `Bannstaub..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 250 Dukaten (= 25000 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 1 (Läden mit Stufe ≤ 1 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 31 × 1. Wurfgegenstand: Ein Zauberkundiger mit AE verliert 10–20 AE (auf andere keine Wirkung); im Kampf geworfen gegen Ziele mit AE. Auf das Essen/Trinken-Feld gezogen wirkt er beim Helden selbst genauso. Es bleibt kein Gefäß zurück (Bannstaub ist ein Beutel). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_attack_item` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_attack_item`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-144"></a>
### 144. Krötenschemelgift (`ITEM_KROETEN_POISON`)

- **Im Code:** Gegenstands-ID 144 (`ITEM_KROETEN_POISON`, Rohname in ITEMS.LTX `Krötenschemelgift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 15 Dukaten (= 1500 Heller). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger. Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Waffengift: auf die Waffe in der rechten Hand streichen (nicht auf Bögen/Armbrüste). Gewöhnliche Waffe 5 Treffer, stapelbare Wurfwaffen bis zu 10 Ladungen (plus Rest gleicher Art, höchstens Stückzahl). Glasflasche zurück. Wirkt nur bei Treffern, die durch die Rüstung gehen: gegen Gegner +1–3 TP (gegen den Arkandor +1). Beim Benutzen fragt das Spiel, ob getrunken oder aufgetragen wird; Trinken vergiftet den Helden (NSC lehnen ab). Klassensperre Krieger. Weitere Stellen im Code: `Overlays/OVL254.CPP:item_poison_type` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL254.CPP:item_poison_type`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-145"></a>
### 145. Heiltrank (`ITEM_LE_POTION`)

- **Im Code:** Gegenstands-ID 145 (`ITEM_LE_POTION`, Rohname in ITEMS.LTX `Heiltr.ank.änke`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Brauen: aus dem Rezept für Heiltrank. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 1 × 10, Nr. 6 × 2, Nr. 7 × 1, Nr. 15 × 1, Nr. 18 × 2, Nr. 23 × 1, Nr. 26 × 2. Trinken: LE +10 (höchstens bis zum Maximum), leere Glasflasche zurück. Alchimie: Rezept ID 186. Weitere Stellen im Code: `Overlays/OVL059.CPP:binge_wall_hole` (Gemeinsame Binge-Ereignisse; gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL262.CPP:dng06_straw` (Orkfestung, Ebene 1: Feldereignisse; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL059.CPP:binge_wall_hole`, `Quelle/Overlays/OVL262.CPP:dng06_straw`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-146"></a>
### 146. Starker Heiltrank (`ITEM_STRONG_LE_POTION`)

- **Im Code:** Gegenstands-ID 146 (`ITEM_STRONG_LE_POTION`, Rohname in ITEMS.LTX `Starke.r Heiltrank. Heiltränke`). ITEMS.DAT: Trank/Gift; Gewicht 60 Unzen; Grundpreis 24 Dukaten (= 2400 Heller). Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Brauen: aus dem Rezept für Starken Heiltrank. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 11 × 1, Nr. 31 × 1, Nr. 33 × 1. Trinken: LE +W20+10 (höchstens bis zum Maximum), leere Bronzeflasche zurück. Weitere Stellen im Code: `Overlays/OVL122.CPP:tevent_167` (Reiseereignisse der Wege 157 bis 190; gibt/erzeugt); `Overlays/OVL131.CPP:dng03_handler` (Gewölbe des Namenlosen-Kults (Dungeon 3); gibt/erzeugt); `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab); `Overlays/OVL259.CPP:conv_scene_music` (Szenen in Gesprächen; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL122.CPP:tevent_167`, `Quelle/Overlays/OVL131.CPP:dng03_handler`, `Quelle/Overlays/OVL259.CPP:conv_scene_music`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-147"></a>
### 147. MU Elixier

- **Im Code:** Gegenstands-ID 147 (Rohname in ITEMS.LTX `MU Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Brauen: aus dem Rezept für Mutelixier. Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-148"></a>
### 148. KL Elixier

- **Im Code:** Gegenstands-ID 148 (Rohname in ITEMS.LTX `KL Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-149"></a>
### 149. CH Elixier

- **Im Code:** Gegenstands-ID 149 (Rohname in ITEMS.LTX `CH Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-150"></a>
### 150. FF Elixier

- **Im Code:** Gegenstands-ID 150 (Rohname in ITEMS.LTX `FF Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 33 × 1. Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-151"></a>
### 151. GE Elixier

- **Im Code:** Gegenstands-ID 151 (Rohname in ITEMS.LTX `GE Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-152"></a>
### 152. IN Elixier

- **Im Code:** Gegenstands-ID 152 (Rohname in ITEMS.LTX `IN Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-153"></a>
### 153. KK Elixier

- **Im Code:** Gegenstands-ID 153 (Rohname in ITEMS.LTX `KK Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 9 (Läden mit Stufe ≤ 9 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Brauen: aus dem Rezept für Kraftelixier. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 33 × 1. Elixier: Eigenschaft +5 für 1 Stunde (5400 Takte); nur wenn sie nicht schon über dem Grundwert liegt. Glasflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-154"></a>
### 154. Zaubertrank (`ITEM_AE_POTION`)

- **Im Code:** Gegenstands-ID 154 (`ITEM_AE_POTION`, Rohname in ITEMS.LTX `Zaubertr.ank.änke`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Handel: Sortimentswert 18 (Läden mit Stufe ≤ 18 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Brauen: aus dem Rezept für Zaubertrank. Trinken (nur Zauberkundige, Heldentyp ≥ 7): AE +10, Glasflasche zurück. Andere bekommen eine Meldung; der Trank ist trotzdem weg (Flasche zurück). Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-155"></a>
### 155. Starker Zaubertrank (`ITEM_STRONG_AE_POTION`)

- **Im Code:** Gegenstands-ID 155 (`ITEM_STRONG_AE_POTION`, Rohname in ITEMS.LTX `Starke.r Zaubertrank. Zaubertränke`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Brauen: aus dem Rezept für Starken Zaubertrank. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 31 × 2, Nr. 46 × 1. Trinken (nur Zauberkundige): AE +30, Glasflasche zurück; sonst Meldung, Trank weg. Fix 131 (A): Die Meldung nannte im Original „Lebenspunkte“ statt Astralpunkte (nur wenn die AE danach nicht voll ist). Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-156"></a>
### 156. Olginwurzel

- **Im Code:** Gegenstands-ID 156 (Rohname in ITEMS.LTX `Olginwurzel..n`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 2 Dukaten (= 200 Heller). Handel: Sortimentswert 4 (Läden mit Stufe ≤ 4 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Nicht essbares Kraut: Essen wird verweigert (Meldung). Heilen Krankheiten: Mittel gegen Dumpfschädel.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_uneatable`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-157"></a>
### 157. Kairanhalm

- **Im Code:** Gegenstands-ID 157 (Rohname in ITEMS.LTX `Kairanhalm..e`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 15 Silbertaler (= 150 Heller). Handel: Sortimentswert 4 (Läden mit Stufe ≤ 4 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Zaubertrank (2×); Starker Zaubertrank (3×); Miasthmaticum (1×). Nicht essbares Kraut: Essen wird verweigert (Meldung).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL032.CPP:g_herbs_uneatable`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-158"></a>
### 158. Bastardschwert (magisch)

- **Im Code:** Gegenstands-ID 158 (Rohname in ITEMS.LTX `Bastardschwert..er`). ITEMS.DAT: Waffe, magisch; Gewicht 50 Unzen; Grundpreis 110 Silbertaler (= 1100 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[54]`: TP 1W6+5, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor -5, AT −2, PA −3. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-159"></a>
### 159. Orknase (magisch)

- **Im Code:** Gegenstands-ID 159 (Rohname in ITEMS.LTX `Orknase..n`). ITEMS.DAT: Waffe, magisch; Gewicht 120 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Waffe, Waffenart Axt (Untertyp 4), Waffentabelle `g_weapons_table[55]`: TP 1W6+10, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT −2, PA −8. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-160"></a>
### 160. Kurzschwert (magisch)

- **Im Code:** Gegenstands-ID 160 (Rohname in ITEMS.LTX `Kurzschwert..er`). ITEMS.DAT: Waffe, magisch; Gewicht 40 Unzen; Grundpreis 45 Silbertaler (= 450 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[56]`: TP 1W6+2, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT +2, PA −1. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-161"></a>
### 161. Sichel (magisch)

- **Im Code:** Gegenstands-ID 161 (Rohname in ITEMS.LTX `Sichel..n`). ITEMS.DAT: Waffe, magisch; Gewicht 30 Unzen; Grundpreis 25 Silbertaler (= 250 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[25]`: TP 1W6+2, KK-Zuschlag ab KK 17 (je Punkt darüber +1 TP), Bruchfaktor 5, AT −3, PA −4. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Im Gepäck: Pflanzenkunde +3 (beim Aufnehmen, Weitergeben und Ablegen verrechnet). Weitere Stellen im Code: `Overlays/OVL085.CPP:give_item_at` (Inventar: bewegen, ablegen, geben; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL085.CPP:give_hero_new_item`, `Quelle/Overlays/OVL085.CPP:pass_item`, `Quelle/Overlays/OVL085.CPP:drop_item`, `Quelle/Overlays/OVL085.CPP:give_item_at`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-162"></a>
### 162. Feueramulett

- **Im Code:** Gegenstands-ID 162 (Rohname in ITEMS.LTX `Feueramulett..e`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-163"></a>
### 163. Amulett (blau)

- **Im Code:** Gegenstands-ID 163 (Rohname in ITEMS.LTX `Amulett. (blau).e (blau)`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Im Gepäck: Magieresistenz +5 (beim Aufnehmen, Weitergeben und Ablegen verrechnet; auch beim Heldenimport geprüft). Weitere Stellen im Code: `Overlays/OVL085.CPP:pass_item` (Inventar: bewegen, ablegen, geben; fragt ab); `Overlays/OVL085.CPP:drop_item` (Inventar: bewegen, ablegen, geben; fragt ab); `Overlays/OVL085.CPP:give_item_at` (Inventar: bewegen, ablegen, geben; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL085.CPP:give_hero_new_item`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`, `Quelle/Overlays/OVL085.CPP:pass_item`, `Quelle/Overlays/OVL085.CPP:drop_item`, `Quelle/Overlays/OVL085.CPP:give_item_at`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-164"></a>
### 164. Depotschein (Lagerhaus 1) (`ITEM_DEPOT_TICKET_1`)

- **Im Code:** Gegenstands-ID 164 (`ITEM_DEPOT_TICKET_1`, Rohname in ITEMS.LTX `Depotschein..e`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Lagerschein des Lagerhauses 1: wird beim Einlagern ausgegeben und zum Abholen gebraucht. Weitere Stellen im Code: `Overlays/OVL099.CPP:store_deposit_fill` (Lagerhaus: einlagern; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL099.CPP:store_deposit_commit`, `Quelle/Overlays/OVL100.CPP:store_fetch_check`, `Quelle/Overlays/OVL099.CPP:store_deposit_fill`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-165"></a>
### 165. Ring (rot)

- **Im Code:** Gegenstands-ID 165 (Rohname in ITEMS.LTX `Ring. (rot).e (rot)`). ITEMS.DAT: benutzbar, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Ring (Platz 4/13). Benutzbar über `g_usable_table[1]`: Zauber Arcano Psychostabilis (61) auf sich; Ladungen beim Erzeugen 5. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Angelegt (Ringplatz): Magieresistenz +2. Benutzbar: wirkt Arcano Psychostabilis (Zauber 61) auf den Träger, 5 Ladungen. Weitere Stellen im Code: `Overlays/OVL001.C:dng16_door` (Ingerimms Schmiede (Dungeon 16), Teil 1; fragt ab); `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab); `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_arcano`, `Quelle/Overlays/OVL001.C:dng16_door`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-166"></a>
### 166. Expurgicum

- **Im Code:** Gegenstands-ID 166 (Rohname in ITEMS.LTX `Expurgicum..`). ITEMS.DAT: benutzbar; Gewicht 60 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[8]`: Waffe vergiften; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Expurgicum. Benutzbar: auf die Waffe streichen (Giftart 10): Treffer gegen Gegner +5–25 TP (gegen den Arkandor +1–5). Bronzeflasche zurück. Weitere Stellen im Code: `Overlays/OVL001.C:dng16_door` (Ingerimms Schmiede (Dungeon 16), Teil 1; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL001.C:dng16_door`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-167"></a>
### 167. Rezept für Expurgicum

- **Im Code:** Gegenstands-ID 167 (Rohname in ITEMS.LTX `Rezept für Expurgicum..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Expurgicum (`g_recipes`): Zutaten Bronzeflasche, Lakritze, 2× Shurinknolle, 2× Alraune; AE-Kosten 0; Alchimie-Probe +8; Dauer 48 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück. Weitere Stellen im Code: `Overlays/OVL001.C:dng16_door` (Ingerimms Schmiede (Dungeon 16), Teil 1; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`, `Quelle/Overlays/OVL001.C:dng16_door`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-168"></a>
### 168. Vomicum

- **Im Code:** Gegenstands-ID 168 (Rohname in ITEMS.LTX `Vomicum..`). ITEMS.DAT: benutzbar; Gewicht 60 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[8]`: Waffe vergiften; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Vomicum. Benutzbar: auf die Waffe streichen (Giftart 11): Treffer gegen Gegner +3–8 TP (gegen den Arkandor +1). Bronzeflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::poison_weapon`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-169"></a>
### 169. Rezept für Vomicum

- **Im Code:** Gegenstands-ID 169 (Rohname in ITEMS.LTX `Rezept für Vomicum..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Vomicum (`g_recipes`): Zutaten Öl, Shurinknolle, Alraune; AE-Kosten 0; Alchimie-Probe +5; Dauer 8 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 33 × 1.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-170"></a>
### 170. Depotschein (Lagerhaus 2) (`ITEM_DEPOT_TICKET_2`)

- **Im Code:** Gegenstands-ID 170 (`ITEM_DEPOT_TICKET_2`, Rohname in ITEMS.LTX `Depotschein..e`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Lagerschein des Lagerhauses 2: wird beim Einlagern ausgegeben und zum Abholen gebraucht. Weitere Stellen im Code: `Overlays/OVL099.CPP:store_deposit_fill` (Lagerhaus: einlagern; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL099.CPP:store_deposit_commit`, `Quelle/Overlays/OVL100.CPP:store_fetch_check`, `Quelle/Overlays/OVL099.CPP:store_deposit_fill`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-171"></a>
### 171. Stirnreif (silber)

- **Im Code:** Gegenstands-ID 171 (Rohname in ITEMS.LTX `Stirnreif. (silber).en (silber)`). ITEMS.DAT: benutzbar, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Kopf (Platz 0). Benutzbar über `g_usable_table[4]`: Zauber Armatrutz (62), nur im Kampf; Ladungen beim Erzeugen 3. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Benutzbar (nur im Kampf): wirkt Armatrutz (Zauber 62) auf den Träger, 3 Ladungen. Weitere Stellen im Code: `Overlays/OVL015.C:sheet_equip_anim_id` (Heldenbogen-Animationen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_armatrutz`, `Quelle/Overlays/OVL015.C:sheet_equip_anim_id`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-172"></a>
### 172. Säbel (magisch) (`ITEM_SABER_MAGIC`)

- **Im Code:** Gegenstands-ID 172 (`ITEM_SABER_MAGIC`, Rohname in ITEMS.LTX `Säbel..`). ITEMS.DAT: Waffe, magisch; Gewicht 60 Unzen; Grundpreis 60 Silbertaler (= 600 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[57]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 0, AT ±0, PA ±0. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Zuschlag gegen Gegnerarten: +1 TP gegen Skelett, Skelettkrieger und Zombie (Kampfgrafiken 0x19/0x3f/0x1f; Gegner-IDs 6, 16, 33, 93, 115, 116).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL192.CPP:Enemy::is_gfx_19_3f`
- **Deutung der KI:** Lohnt sich vor allem gegen die genannten Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-173"></a>
### 173. Amulett (rot)

- **Im Code:** Gegenstands-ID 173 (Rohname in ITEMS.LTX `Amulett. (rot).e (rot)`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 47 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-174"></a>
### 174. Amulett (grün)

- **Im Code:** Gegenstands-ID 174 (Rohname in ITEMS.LTX `Amulett. (grün).e (grün)`). ITEMS.DAT: benutzbar, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Benutzbar über `g_usable_table[5]`: Zauber Flim Flam (82); Ladungen beim Erzeugen 6. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Benutzbar: wirkt Flim Flam (Zauber 82), 6 Ladungen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_flim_flam`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-175"></a>
### 175. Travia Amulett

- **Im Code:** Gegenstands-ID 175 (Rohname in ITEMS.LTX `Travia Amulett..e`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Im Gepäck des Helden: Er bekommt keinen Hunger und keinen Durst (stündlicher Zeitgeber und Lager prüfen das Amulett). Weitere Stellen im Code: `Overlays/OVL054.CPP:anim_sound` (Hintergrundanimationen abspielen; fragt ab); `Overlays/OVL071.CPP:Camp::eat_drink` (Rastplatz und Lager; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL005.CPP:hero_hunger_thirst`, `Quelle/Overlays/OVL071.CPP:Camp::eat_drink`, `Quelle/Overlays/OVL054.CPP:anim_sound`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-176"></a>
### 176. Depotschein (Lagerhaus 3) (`ITEM_DEPOT_TICKET_3`)

- **Im Code:** Gegenstands-ID 176 (`ITEM_DEPOT_TICKET_3`, Rohname in ITEMS.LTX `Depotschein..e`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Lagerschein des Lagerhauses 3: wird beim Einlagern ausgegeben und zum Abholen gebraucht. Weitere Stellen im Code: `Overlays/OVL054.CPP:anim_sound` (Hintergrundanimationen abspielen; fragt ab); `Overlays/OVL099.CPP:store_deposit_fill` (Lagerhaus: einlagern; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL099.CPP:store_deposit_commit`, `Quelle/Overlays/OVL100.CPP:store_fetch_check`, `Quelle/Overlays/OVL054.CPP:anim_sound`, `Quelle/Overlays/OVL099.CPP:store_deposit_fill`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-177"></a>
### 177. Mondscheibe (rot)

- **Im Code:** Gegenstands-ID 177 (Rohname in ITEMS.LTX `Mondscheibe. (rot).n (rot)`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-178"></a>
### 178. Zweihänder (magisch)

- **Im Code:** Gegenstands-ID 178 (Rohname in ITEMS.LTX `Zweihänder..`). ITEMS.DAT: Waffe, magisch; Gewicht 160 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[58]`: TP 2W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT −3, PA −4. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-179"></a>
### 179. Asthenilmesser

- **Im Code:** Gegenstands-ID 179 (Rohname in ITEMS.LTX `Asthenilmesser..`). ITEMS.DAT: Waffe; Gewicht 10 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[73]`: TP 1W6, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 0, AT −3, PA −4. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-180"></a>
### 180. Gegengift (`ITEM_ANTIVENOM`)

- **Im Code:** Gegenstands-ID 180 (`ITEM_ANTIVENOM`, Rohname in ITEMS.LTX `Gegengift..`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 16 Dukaten (= 1600 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Gegengift. Trinken: heilt ein Gift unter Stufe 5 (dann Glasflasche zurück). Bei stärkerem oder ohne Gift nur Meldung, der Trank ist aber verbraucht (keine Flasche). Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-181"></a>
### 181. Erzklumpen (`ITEM_ORE_LUMP`)

- **Im Code:** Gegenstands-ID 181 (`ITEM_ORE_LUMP`, Rohname in ITEMS.LTX `Erzklumpen..`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 1 Heller (= 1 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Zutat für: Geldscheißer (1×). Weitere Stellen im Code: `Overlays/OVL063.CPP:dng12_ore_heap` (Binge-Stollen (Dungeon 12), Teil 1; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL063.CPP:dng12_ore_heap`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-182"></a>
### 182. Totenkopfgürtel

- **Im Code:** Gegenstands-ID 182 (Rohname in ITEMS.LTX `Totenkopfgürtel..`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Anlegbar: Gürtel (Platz 7). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 37 × 1. Angelegt (Gürtelplatz): Totenangst −4. Irgendwo im Gepäck: kein Schaden durch Angriffe von Skelett, Skelettkrieger und Zombie (Kampfgrafiken 0x19/0x3f/0x1f; Gegner-IDs 6, 16, 33, 93, 115, 116); bei jedem solchen Treffer zerbricht der Gürtel zu 5 % (verschwindet mit Meldung). Weitere Stellen im Code: `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab); `Overlays/OVL192.CPP:Enemy::attack_damage` (Gegnerklasse; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL192.CPP:Enemy::attack_damage`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-183"></a>
### 183. Kraftgürtel

- **Im Code:** Gegenstands-ID 183 (Rohname in ITEMS.LTX `Kraftgürtel..`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Anlegbar: Gürtel (Platz 7). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 34 × 2, Nr. 37 × 1, Nr. 38 × 1, Nr. 43 × 3. Angelegt (Gürtelplatz): KK +5, beim Ablegen −5. Weitere Stellen im Code: `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-184"></a>
### 184. Brotbeutel (magisch) (`ITEM_MAGIC_BREADBAG`)

- **Im Code:** Gegenstands-ID 184 (`ITEM_MAGIC_BREADBAG`, Rohname in ITEMS.LTX `Brotbeutel (magisch)..`). ITEMS.DAT: Nahrung, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Nahrung (essen): Hunger −50. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Wird beim Essen nicht verbraucht. Liegt er irgendwo in der Gruppe, bekommt die ganze Gruppe keinen Hunger mehr (außerhalb der Herberge prüft der stündliche Zeitgeber ihn zuerst). Weitere Stellen im Code: `Overlays/OVL071.CPP:Camp::eat_drink` (Rastplatz und Lager; fragt ab); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL005.CPP:hero_hunger_thirst`, `Quelle/Overlays/OVL071.CPP:Camp::eat_drink`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-185"></a>
### 185. Wasserschlauch (magisch) (`ITEM_MAGIC_WATERSKIN`)

- **Im Code:** Gegenstands-ID 185 (`ITEM_MAGIC_WATERSKIN`, Rohname in ITEMS.LTX `Wasserschl.auch (magisch).äuche (magisch)`). ITEMS.DAT: Nahrung, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Getränk: Durst −100. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Wird beim Trinken nie leer. Liegt er irgendwo in der Gruppe, bekommt die ganze Gruppe unterwegs keinen Durst mehr. Fundort: Binge mit Wasserbecken (Tauchen). Fix 361 (W): bei vollem Inventar ging er im Original verloren. Weitere Stellen im Code: `Overlays/OVL071.CPP:Camp::eat_drink` (Rastplatz und Lager; fragt ab); `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL005.CPP:hero_hunger_thirst`, `Quelle/Overlays/OVL066.C:dng14_dive`, `Quelle/Overlays/OVL071.CPP:Camp::eat_drink`, `Quelle/Overlays/OVL084.CPP:print_item_description`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-186"></a>
### 186. Rezept für Heiltrank

- **Im Code:** Gegenstands-ID 186 (Rohname in ITEMS.LTX `Rezept für Heiltrank..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Heiltrank (`g_recipes`): Zutaten Schnapsflasche, 2× Vierblättrige Einbeere, Tarnele; AE-Kosten 5; Alchimie-Probe +2; Dauer 8 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-187"></a>
### 187. Schlüssel (grob)

- **Im Code:** Gegenstands-ID 187 (Rohname in ITEMS.LTX `Schlüssel (grob)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 0).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-188"></a>
### 188. Amulett

- **Im Code:** Gegenstands-ID 188 (Rohname in ITEMS.LTX `Amulett..e`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-189"></a>
### 189. Lobpreisungen

- **Im Code:** Gegenstands-ID 189 (Rohname in ITEMS.LTX `Lobpreisungen..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-190"></a>
### 190. Mitgliederliste

- **Im Code:** Gegenstands-ID 190 (Rohname in ITEMS.LTX `Mitgliederliste..n`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-191"></a>
### 191. Rezeptbuch (`ITEM_RECIPE_BOOK`)

- **Im Code:** Gegenstands-ID 191 (`ITEM_RECIPE_BOOK`, Rohname in ITEMS.LTX `Rezeptb.uch..ücher`). ITEMS.DAT: benutzbar, magisch; Gewicht 30 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[15]`: Rezeptbuch lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezeptbuch mit 14 Fächern (je ein Rezept der Liste `g_recipe_items`). Allein benutzt: Rezepte lesen. Beim Brauen (Alchimie) zählen Rezepte im Buch wie Rezepte im Gepäck. Fix 15 (A): falsche „schon drin“-Meldung. Fix 358 (nicht umgesetzt): Inhalt geht im Lagerhaus verloren. Weitere Stellen im Code: `Overlays/OVL048.CPP:ItemUse::in_recipe_book` (Gegenstand benutzen, Sonderfälle; fragt ab); `Overlays/OVL077.C:hero_find_item_box` (Heldenfunktionen: BP, Eigenschaften, AT/PA; fragt ab); `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL252.CPP:ItemUse::write_recipe` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab); `Overlays/OVL252.CPP:ItemUse::read_recipe_book` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::read_recipe_book`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL048.CPP:ItemUse::in_recipe_book`, `Quelle/Overlays/OVL077.C:hero_find_item_box`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL252.CPP:ItemUse::write_recipe`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-192"></a>
### 192. Münzen (rot)

- **Im Code:** Gegenstands-ID 192 (Rohname in ITEMS.LTX `Münzen (rot)..`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 200 Silbertaler (= 2000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 42 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-193"></a>
### 193. Kukrisdolch (`ITEM_KUKRIS_DAGGER`)

- **Im Code:** Gegenstands-ID 193 (`ITEM_KUKRIS_DAGGER`, Rohname in ITEMS.LTX `Kukrisdolch..e`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[10]`: TP 1W6+1, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 3, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger, Druide. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 32 × 1, Nr. 42 × 1. Kampfbeute (FIGHT.LST): GEB59VOR (2×). Einmalwaffe: Der Treffer macht statt des normalen Schadens 20–99 TP (gegen den Arkandor, Gegner-ID 51, nur 4–25). Danach wird die Waffe zum gewöhnlichen Dolch (ID 14). Die Gegenstandsbeschreibung nennt das Gift.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL084.CPP:print_item_description`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-194"></a>
### 194. Bronzeschlüssel (`ITEM_BRONZE_KEY`)

- **Im Code:** Gegenstands-ID 194 (`ITEM_BRONZE_KEY`, Rohname in ITEMS.LTX `Bronzeschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 1). Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_handler` (Keller des Namenlosen-Dieners (Dungeon 2); fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL130.CPP:dng02_handler`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-195"></a>
### 195. Goldschlüssel (reich verziert) (`ITEM_GOLD_KEY`)

- **Im Code:** Gegenstands-ID 195 (`ITEM_GOLD_KEY`, Rohname in ITEMS.LTX `Goldschlüssel (reich verziert)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 2). Weitere Stellen im Code: `Overlays/OVL019.C:dng09_handler` (Zwergensiedlung am Finsterkopp; fragt ab); `Overlays/OVL060.CPP:dng10_portal_enter` (Zwergenbinge (Dungeon 10): Kartenverteiler; fragt ab); `Overlays/OVL060.CPP:dng10_portal_leave` (Zwergenbinge (Dungeon 10): Kartenverteiler; gibt/erzeugt); `Overlays/OVL258.CPP:conv_cb_low04` (Gesprächs-Rückrufe; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL019.C:dng09_handler`, `Quelle/Overlays/OVL060.CPP:dng10_portal_enter`, `Quelle/Overlays/OVL060.CPP:dng10_portal_leave`, `Quelle/Overlays/OVL258.CPP:conv_cb_low04`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-196"></a>
### 196. Helm (magisch)

- **Im Code:** Gegenstands-ID 196 (Rohname in ITEMS.LTX `Helm..e`). ITEMS.DAT: Rüstung, magisch; Gewicht 90 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Rüstung, Tabelle `g_armors_table[21]`: RS 1, BE 0; Platz: Kopf (Platz 0). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Angelegt (Kopf): Charisma −1. Rüstungsschutz aus der Tabelle. Weitere Stellen im Code: `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-197"></a>
### 197. Kettenhemd (magisch, ID 197)

- **Im Code:** Gegenstands-ID 197 (Rohname in ITEMS.LTX `Kettenhemd..en`). ITEMS.DAT: Rüstung, magisch; Gewicht 320 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Rüstung, Tabelle `g_armors_table[22]`: RS 2, BE 4; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Als Körperrüstung getragen (Platz 10): Angriffe von Skelett, Skelettkrieger und Zombie (Kampfgrafiken 0x19/0x3f/0x1f; Gegner-IDs 6, 16, 33, 93, 115, 116) machen 3 TP weniger. Weitere Stellen im Code: `Overlays/OVL005.CPP:hero_hunger_thirst` (Zeitgeber: Hunger, Durst, Sucht, Stufenaufstieg; fragt ab); `Overlays/OVL192.CPP:Enemy::attack_damage` (Gegnerklasse; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL192.CPP:Enemy::attack_damage`, `Quelle/Overlays/OVL005.CPP:hero_hunger_thirst`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-198"></a>
### 198. Kettenhemd (magisch, ID 198)

- **Im Code:** Gegenstands-ID 198 (Rohname in ITEMS.LTX `Kettenhemd..en`). ITEMS.DAT: Rüstung, magisch; Gewicht 320 Unzen; Grundpreis 100 Dukaten (= 10000 Heller). Rüstung, Tabelle `g_armors_table[23]`: RS 5, BE 3; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-199"></a>
### 199. Schwert (magisch)

- **Im Code:** Gegenstands-ID 199 (Rohname in ITEMS.LTX `Schwert..er`). ITEMS.DAT: Waffe, magisch; Gewicht 80 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[60]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 0, AT +2, PA ±0. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-200"></a>
### 200. Kukrismengbilar (`ITEM_KUKRIS_MENGBILAR`)

- **Im Code:** Gegenstands-ID 200 (`ITEM_KUKRIS_MENGBILAR`, Rohname in ITEMS.LTX `Kukrismengbilar..e`). ITEMS.DAT: Waffe; Gewicht 20 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[35]`: TP 1W6+1, KK-Zuschlag ab KK 16 (je Punkt darüber +1 TP), Bruchfaktor 7, AT −3, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Krieger, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 35 × 1. Einmalwaffe: Der Treffer macht statt des normalen Schadens 20–99 TP (gegen den Arkandor, Gegner-ID 51, nur 4–25). Danach wird die Waffe zum gewöhnlichen Mengbilar (ID 109). Die Gegenstandsbeschreibung nennt das Gift.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL084.CPP:print_item_description`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-201"></a>
### 201. Silberschlüssel (reich verziert) (`ITEM_SILVER_KEY`)

- **Im Code:** Gegenstands-ID 201 (`ITEM_SILVER_KEY`, Rohname in ITEMS.LTX `Silberschlüssel (reich verziert)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 3). Weitere Stellen im Code: `Overlays/OVL060.CPP:dng10_portal_enter` (Zwergenbinge (Dungeon 10): Kartenverteiler; gibt/erzeugt); `Overlays/OVL060.CPP:dng10_portal_leave` (Zwergenbinge (Dungeon 10): Kartenverteiler; fragt ab); `Overlays/OVL062.CPP:dng11_kobold_riddle` (Binge (Dungeon 11), Teil 2; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL060.CPP:dng10_portal_enter`, `Quelle/Overlays/OVL060.CPP:dng10_portal_leave`, `Quelle/Overlays/OVL062.CPP:dng11_kobold_riddle`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-202"></a>
### 202. Rezept für Gegengift

- **Im Code:** Gegenstands-ID 202 (Rohname in ITEMS.LTX `Rezept für Gegengift..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Gegengift (`g_recipes`): Zutaten Schnapsflasche, 2× Menchalkaktus, Alraune, Shurinknolle; AE-Kosten 10; Alchimie-Probe +5; Dauer 24 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-203"></a>
### 203. Rezept für Hylailer Feuer

- **Im Code:** Gegenstands-ID 203 (Rohname in ITEMS.LTX `Rezept für Hylailer Feuer..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Hylailer Feuer (`g_recipes`): Zutaten 2× Schnapsflasche, Lakritze, 2× Öl; AE-Kosten 0; Alchimie-Probe +5; Dauer 8 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 33 × 1.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-204"></a>
### 204. Rezept für Kraftelixier

- **Im Code:** Gegenstands-ID 204 (Rohname in ITEMS.LTX `Rezept für Kraftelixier..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für KK Elixier (`g_recipes`): Zutaten Schnapsflasche, Finagebäumchen, Alraune, 2× Gulmond Blatt; AE-Kosten 15; Alchimie-Probe +8; Dauer 48 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-205"></a>
### 205. Rezept für Mutelixier

- **Im Code:** Gegenstands-ID 205 (Rohname in ITEMS.LTX `Rezept für Mutelixier..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für MU Elixier (`g_recipes`): Zutaten Schnapsflasche, Finagebäumchen, Alraune, Donfstengel, Ilmenblatt; AE-Kosten 12; Alchimie-Probe +7; Dauer 48 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-206"></a>
### 206. Rezept für Zaubertrank (`ITEM_RECIPE_MAGIC_POTION`)

- **Im Code:** Gegenstands-ID 206 (`ITEM_RECIPE_MAGIC_POTION`, Rohname in ITEMS.LTX `Rezept für Zaubertrank..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Zaubertrank (`g_recipes`): Zutaten Schnapsflasche, 2× Alraune, 2× Kairanhalm, Thonnysblüte; AE-Kosten 7; Alchimie-Probe +8; Dauer 48 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück. Weitere Stellen im Code: `Overlays/OVL204.CPP:dng05_handler` (Phex-Tempel (Dungeon 5); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`, `Quelle/Overlays/OVL204.CPP:dng05_handler`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-207"></a>
### 207. Ring (blau)

- **Im Code:** Gegenstands-ID 207 (Rohname in ITEMS.LTX `Ring. (blau).e (blau)`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Anlegbar: Ring (Platz 4/13). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 46 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-208"></a>
### 208. Doppelbartschlüssel (`ITEM_DOUBLE_KEY`)

- **Im Code:** Gegenstands-ID 208 (`ITEM_DOUBLE_KEY`, Rohname in ITEMS.LTX `Doppelbartschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 4). Weitere Stellen im Code: `Overlays/OVL001.C:dng16_double_key` (Ingerimms Schmiede (Dungeon 16), Teil 1; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL001.C:dng16_double_key`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-209"></a>
### 209. Kupferschlüssel (groß)

- **Im Code:** Gegenstands-ID 209 (Rohname in ITEMS.LTX `Kupferschlüssel (groß)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 5).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-210"></a>
### 210. Silberschlüssel

- **Im Code:** Gegenstands-ID 210 (Rohname in ITEMS.LTX `Silberschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 6).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-211"></a>
### 211. Goldschlüssel

- **Im Code:** Gegenstands-ID 211 (Rohname in ITEMS.LTX `Goldschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 2 Schlösser in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 7).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-212"></a>
### 212. Pfeilschlüssel (rot)

- **Im Code:** Gegenstands-ID 212 (Rohname in ITEMS.LTX `Pfeilschlüssel (rot)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 8). Weitere Stellen im Code: `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-213"></a>
### 213. Silberhelm

- **Im Code:** Gegenstands-ID 213 (Rohname in ITEMS.LTX `Silberhelm..e`). ITEMS.DAT: Rüstung, magisch; Gewicht 180 Unzen; Grundpreis 150 Silbertaler (= 1500 Heller). Rüstung, Tabelle `g_armors_table[2]`: RS 3, BE 2; Platz: Kopf (Platz 0). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-214"></a>
### 214. Silberstreitkolben (`ITEM_SILVER_MACE`)

- **Im Code:** Gegenstands-ID 214 (`ITEM_SILVER_MACE`, Rohname in ITEMS.LTX `Silberstreitkolben..`). ITEMS.DAT: Waffe; Gewicht 110 Unzen; Grundpreis 30 Dukaten (= 3000 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[19]`: TP 1W6+4, KK-Zuschlag ab KK 13 (je Punkt darüber +1 TP), Bruchfaktor 1, AT ±0, PA −2. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Zuschlag gegen Gegnerarten: +4 TP gegen Skelett und Skelettkrieger (Kampfgrafiken 0x19/0x3f), nicht gegen Zombies.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`
- **Deutung der KI:** Lohnt sich vor allem gegen die genannten Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-215"></a>
### 215. Silberschmuck (magisch)

- **Im Code:** Gegenstands-ID 215 (Rohname in ITEMS.LTX `Silberschmuck..stücke`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Angelegt (Halsplatz): Totenangst −2. Weitere Stellen im Code: `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-216"></a>
### 216. Speer (magisch) (`ITEM_SPEAR_D8`)

- **Im Code:** Gegenstands-ID 216 (`ITEM_SPEAR_D8`, Rohname in ITEMS.LTX `Speer..e`). ITEMS.DAT: Waffe, magisch; Gewicht 80 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Waffe, Waffenart Speer/Stab (Untertyp 5), Waffentabelle `g_weapons_table[61]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 5, AT +1, PA +1. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[6]`): Probe auf Schußwaffen mit Grundzuschlag +4 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +2, +2, +1, +1, ±0, ±0, −1. Auffällig: Der Speer ist im Kampf eine reine Fernwaffe (Angriff = Wurf) und die Probe nimmt das Talent Schußwaffen, weil nur Untertyp 8 als Wurfwaffe gilt (unklar, ob gewollt). Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-217"></a>
### 217. Stirnreif (blau)

- **Im Code:** Gegenstands-ID 217 (Rohname in ITEMS.LTX `Stirnreif. (blau).en (blau)`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Kopf (Platz 0). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Angelegt (Kopfplatz): Magieresistenz +2. Weitere Stellen im Code: `Overlays/OVL015.C:sheet_equip_anim_id` (Heldenbogen-Animationen; fragt ab); `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL015.C:sheet_equip_anim_id`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-218"></a>
### 218. Wurfdolch

- **Im Code:** Gegenstands-ID 218 (Rohname in ITEMS.LTX `Wurfdolch..e`). ITEMS.DAT: Waffe, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[62]`: TP 1W6, kein KK-Zuschlag, Bruchfaktor 4, AT −3, PA −4. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[7]`): Probe auf Wurfwaffen mit Grundzuschlag +2 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +9, +9, +9, +9, +9, +9, +9. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-219"></a>
### 219. Bogenschlüssel (rot)

- **Im Code:** Gegenstands-ID 219 (Rohname in ITEMS.LTX `Bogenschlüssel (rot)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 10 Schlösser in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 9). Weitere Stellen im Code: `Overlays/OVL264.CPP:dng07_prison_day` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL264.CPP:dng07_prison_day`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-220"></a>
### 220. Ring (grün)

- **Im Code:** Gegenstands-ID 220 (Rohname in ITEMS.LTX `Ring. (grün).e (grün)`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Anlegbar: Ring (Platz 4/13). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 47 × 2. Irgendwo im Gepäck: halbiert den Schaden der Gegnerzauber Fulminictus und Ignifaxius. Weitere Stellen im Code: `Overlays/OVL194.CPP:Spell::mon_spell_fulminictus` (Zauber der Gegner; fragt ab); `Overlays/OVL194.CPP:Spell::mon_spell_ignifaxius` (Zauber der Gegner; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_fulminictus`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_ignifaxius`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-221"></a>
### 221. Schmuck (rot)

- **Im Code:** Gegenstands-ID 221 (Rohname in ITEMS.LTX `Schmuck. (rot).stücke (rot)`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 80 Dukaten (= 8000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-222"></a>
### 222. Brillenschlüssel (golden) (`ITEM_GLASSES_KEY`)

- **Im Code:** Gegenstands-ID 222 (`ITEM_GLASSES_KEY`, Rohname in ITEMS.LTX `Brillenschlüssel (golden)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 10). Weitere Stellen im Code: `Overlays/OVL266.C:dng07_glasses_key` (Orkgefängnis: feste Kämpfe; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL266.C:dng07_glasses_key`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-223"></a>
### 223. Anti-Krankheitselixier (`ITEM_ANTI_SICKNESS_ELIXIR`)

- **Im Code:** Gegenstands-ID 223 (`ITEM_ANTI_SICKNESS_ELIXIR`, Rohname in ITEMS.LTX `Anti-Krankheitselixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Trinken: heilt alle Krankheiten, Glasflasche zurück. Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-224"></a>
### 224. Asthenil Dolch

- **Im Code:** Gegenstands-ID 224 (Rohname in ITEMS.LTX `Asthenil Dolch..e`). ITEMS.DAT: Waffe; Gewicht 20 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Waffe, Waffenart Stichwaffe (Untertyp 2), Waffentabelle `g_weapons_table[74]`: TP 1W6+1, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 0, AT −2, PA −3. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-225"></a>
### 225. Holzkohle

- **Im Code:** Gegenstands-ID 225 (Rohname in ITEMS.LTX `Holzkohle..`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 2 Heller (= 2 Heller). Handel: Sortimentswert 20 (Läden mit Stufe ≤ 20 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Geldscheißer (1×).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-226"></a>
### 226. MU Elixier (verdorben)

- **Im Code:** Gegenstands-ID 226 (Rohname in ITEMS.LTX `MU Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-227"></a>
### 227. KL Elixier (verdorben)

- **Im Code:** Gegenstands-ID 227 (Rohname in ITEMS.LTX `KL Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-228"></a>
### 228. CH Elixier (verdorben)

- **Im Code:** Gegenstands-ID 228 (Rohname in ITEMS.LTX `CH Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-229"></a>
### 229. FF Elixier (verdorben)

- **Im Code:** Gegenstands-ID 229 (Rohname in ITEMS.LTX `FF Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-230"></a>
### 230. GE Elixier (verdorben)

- **Im Code:** Gegenstands-ID 230 (Rohname in ITEMS.LTX `GE Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-231"></a>
### 231. IN Elixier (verdorben)

- **Im Code:** Gegenstands-ID 231 (Rohname in ITEMS.LTX `IN Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-232"></a>
### 232. KK Elixier (verdorben)

- **Im Code:** Gegenstands-ID 232 (Rohname in ITEMS.LTX `KK Elixier..e`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Verdorbenes Elixier (gleicher Name wie das gute): Eigenschaft −7 für 1 Stunde. Glasflasche zurück. Wer die beiden Fassungen unterscheiden will: an der ID (226–232 statt 147–153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-233"></a>
### 233. Robe (Sonderfassung)

- **Im Code:** Gegenstands-ID 233 (Rohname in ITEMS.LTX `Robe..n`). ITEMS.DAT: Rüstung; Gewicht 50 Unzen; Grundpreis 5 Silbertaler (= 50 Heller). Rüstung, Tabelle `g_armors_table[10]`: RS 0, BE 0; Platz: Körper (Platz 10), Umhang (Platz 9). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-234"></a>
### 234. Schild (gold)

- **Im Code:** Gegenstands-ID 234 (Rohname in ITEMS.LTX `Schild. (gold).e`). ITEMS.DAT: Rüstung; Gewicht 200 Unzen; Grundpreis 25 Dukaten (= 2500 Heller). Rüstung, Tabelle `g_armors_table[1]`: RS 2, BE 1; Platz: Schildhand (Platz 3/12). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-235"></a>
### 235. Asthenilschwert (`ITEM_ASTHENIL_SWORD`)

- **Im Code:** Gegenstands-ID 235 (`ITEM_ASTHENIL_SWORD`, Rohname in ITEMS.LTX `Asthenilschwert..er`). ITEMS.DAT: Waffe; Gewicht 80 Unzen; Grundpreis 200 Silbertaler (= 2000 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[75]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 0, AT ±0, PA ±0. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL001.C:dng16_salamander_chest` (Ingerimms Schmiede (Dungeon 16), Teil 1; fragt ab); `Overlays/OVL002.C:dng16_golem_forge` (Ingerimms Schmiede (Dungeon 16), Teil 2; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL001.C:dng16_salamander_chest`, `Quelle/Overlays/OVL002.C:dng16_golem_forge`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-236"></a>
### 236. Wunderkur (`ITEM_WUNDERKUR`)

- **Im Code:** Gegenstands-ID 236 (`ITEM_WUNDERKUR`, Rohname in ITEMS.LTX `Wunderkur..en`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 60 Dukaten (= 6000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Wunderkur. Trinken: LE-Grundwert wiederhergestellt (abgezogene LE-Maximum-Punkte zurück), LE voll, heilt Krankheit Dumpfschädel oder Blaue Keuche und ein Gift unter Stufe 7. Glasflasche zurück. Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-237"></a>
### 237. Schlaftrunk (`ITEM_SLEEPING_POTION`)

- **Im Code:** Gegenstands-ID 237 (`ITEM_SLEEPING_POTION`, Rohname in ITEMS.LTX `Schlaftr.unk.änke`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 6 Dukaten (= 600 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Schlaftrunk. Trinken: Ruhe-Körper-Zustand für 3 Rasten (je Rast LE +W10 extra und doppelte AE-Erholung). Glasflasche zurück. Weitere Stellen im Code: `Overlays/OVL254.CPP:ItemUse::potion_effect` (Wirkung von Kräutern und Tränken; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL074.CPP:hero_sleep`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-238"></a>
### 238. Miasthmaticum (`ITEM_MIASTHMATICUM`)

- **Im Code:** Gegenstands-ID 238 (`ITEM_MIASTHMATICUM`, Rohname in ITEMS.LTX `Miasthmatic.um.a`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[9]`: auf Helden werfen/anwenden (nur außerhalb des Kampfes); Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Miasthmaticum. Wurfgegenstand: außerhalb des Kampfes 5–10 SP beim Ziel, im Kampf geworfen 5–10 SP. Weitere Stellen im Code: `Overlays/OVL137.CPP:fig_hero_throw_seq` (Animationsfolgen Fernkampf und Zauber (Helden); fragt ab); `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_attack_item` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_attack_item`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`, `Quelle/Overlays/OVL137.CPP:fig_hero_throw_seq`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-239"></a>
### 239. Hylailer Feuer (`ITEM_HYLAILIC_FIRE`)

- **Im Code:** Gegenstands-ID 239 (`ITEM_HYLAILIC_FIRE`, Rohname in ITEMS.LTX `Hylailer Feuer..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[9]`: auf Helden werfen/anwenden (nur außerhalb des Kampfes); Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Hylailer Feuer. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 33 × 2. Wurfgegenstand: außerhalb des Kampfes 10–25 SP beim Ziel, im Kampf geworfen 10–25 SP. Mit einer brennenden Fackel kombiniert: 10–25 SP für den Benutzer. Weitere Stellen im Code: `Overlays/OVL047.CPP:ItemUse::use_with_item` (Gegenstand benutzen (ItemUse); fragt ab); `Overlays/OVL137.CPP:fig_hero_throw_seq` (Animationsfolgen Fernkampf und Zauber (Helden); fragt ab); `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL252.CPP:ItemUse::use_attack_item` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_attack_item`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_with_item`, `Quelle/Overlays/OVL137.CPP:fig_hero_throw_seq`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-240"></a>
### 240. Rezept für Starken Heiltrank

- **Im Code:** Gegenstands-ID 240 (Rohname in ITEMS.LTX `Rezept für Starken Heiltrank..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Starker Heiltrank (`g_recipes`): Zutaten Bronzeflasche, 2× Wirselkraut, Tarnele, Schnapsflasche, Alraune; AE-Kosten 12; Alchimie-Probe +5; Dauer 24 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-241"></a>
### 241. Rezept für Wunderkur

- **Im Code:** Gegenstands-ID 241 (Rohname in ITEMS.LTX `Rezept für Wunderkur..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Wunderkur (`g_recipes`): Zutaten Schnapsflasche, 2× Wirselkraut, Donfstengel, Belmart Blatt, Alraune, Jorugawurzel; AE-Kosten 25; Alchimie-Probe +10; Dauer 72 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-242"></a>
### 242. Rezept für Schlaftrunk (`ITEM_RECIPE_SLEEPING_POTION`)

- **Im Code:** Gegenstands-ID 242 (`ITEM_RECIPE_SLEEPING_POTION`, Rohname in ITEMS.LTX `Rezept für Schlaftrunk..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Schlaftrunk (`g_recipes`): Zutaten Weinflasche, Gulmond Blatt, Tarnele; AE-Kosten 2; Alchimie-Probe +2; Dauer 8 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück. Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_handler` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`, `Quelle/Overlays/OVL130.CPP:dng02_handler`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-243"></a>
### 243. Rezept für Starken Zaubertrank

- **Im Code:** Gegenstands-ID 243 (Rohname in ITEMS.LTX `Rezept für Starken Zaubertrank..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Starker Zaubertrank (`g_recipes`): Zutaten Schnapsflasche, 3× Alraune, 3× Kairanhalm, Thonnysblüte; AE-Kosten 15; Alchimie-Probe +12; Dauer 120 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-244"></a>
### 244. Rezept für Miasthmaticum

- **Im Code:** Gegenstands-ID 244 (Rohname in ITEMS.LTX `Rezept für Miasthmaticum..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Miasthmaticum (`g_recipes`): Zutaten Schnapsflasche, Kairanhalm, Ilmenblatt, Shurinknolle, Alraune; AE-Kosten 0; Alchimie-Probe +6; Dauer 48 Stunden. Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-245"></a>
### 245. Stirnreif (grün)

- **Im Code:** Gegenstands-ID 245 (Rohname in ITEMS.LTX `Stirnreif. (grün).en (grün)`). ITEMS.DAT: benutzbar, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Kopf (Platz 0). Benutzbar über `g_usable_table[4]`: Zauber Armatrutz (62), nur im Kampf; Ladungen beim Erzeugen 3. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Benutzbar (nur im Kampf): wirkt Armatrutz (Zauber 62) auf den Träger, 3 Ladungen. Weitere Stellen im Code: `Overlays/OVL015.C:sheet_equip_anim_id` (Heldenbogen-Animationen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_armatrutz`, `Quelle/Overlays/OVL015.C:sheet_equip_anim_id`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-246"></a>
### 246. Buch (Heptagon)

- **Im Code:** Gegenstands-ID 246 (Rohname in ITEMS.LTX `B.uch.ücher`). ITEMS.DAT: benutzbar; Gewicht 30 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[11]`: Buch lesen (Heptagon +2); Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Benutzbar: Text, der Zauber Heptagon und Krötenei steigt um 2 (ZfW), das Buch wird verbraucht.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::read_heptagon_book`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-247"></a>
### 247. Schmuck (grün)

- **Im Code:** Gegenstands-ID 247 (Rohname in ITEMS.LTX `Schmuck. (grün).stücke (grün)`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 20 Unzen; Grundpreis 500 Dukaten (= 50000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-248"></a>
### 248. Schwarze Statuette (`ITEM_BLACK_STATUETTE`)

- **Im Code:** Gegenstands-ID 248 (`ITEM_BLACK_STATUETTE`, Rohname in ITEMS.LTX `Schwarze Statuette..n`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Weitere Stellen im Code: `Overlays/OVL132.CPP:dng01_black_statue` (Gewölbe unter Tjolmar (Dungeon 1); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL132.CPP:dng01_black_statue`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-249"></a>
### 249. Laterne (brennend) (`ITEM_LANTERN_ON`)

- **Im Code:** Gegenstands-ID 249 (`ITEM_LANTERN_ON`, Rohname in ITEMS.LTX `Laterne..n`). ITEMS.DAT: benutzbar; Gewicht 15 Unzen; Grundpreis 3 Silbertaler (= 30 Heller). Benutzbar über `g_usable_table[12]`: Licht (anzünden/füllen); Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brennende Laterne: alle 15 Spielminuten Brennzähler −1, Start 100 (25 Stunden), danach wird sie wieder zu ID 25. Mit Öl nachfüllen setzt den Zähler auf 100. Licht +3. Weitere Stellen im Code: `Overlays/OVL000.CPP:dng10_relief` (Zwergenbinge (Dungeon 10): Ereignisse; fragt ab); `Overlays/OVL065.CPP:dng13_fur_burn` (Binge mit Feuerschlund (Dungeon 13); fragt ab); `Overlays/OVL072.CPP:camp_regenerate` (Lager und Rast unterwegs; fragt ab); `Overlays/OVL237.CPP:spell_brenne_toter_stoff` (Zauber 72 bis 85; gibt/erzeugt); `Overlays/OVL252.CPP:ItemUse::use_light` (Gegenstände benutzen: Angriff, Licht, Instrumente; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/SEG010.CPP:sub_light_timers`, `Quelle/Overlays/OVL252.CPP:ItemUse::use_light`, `Quelle/Overlays/OVL077.C:hero_mr_bonus`, `Quelle/Overlays/OVL000.CPP:dng10_relief`, `Quelle/Overlays/OVL065.CPP:dng13_fur_burn`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`, `Quelle/Overlays/OVL237.CPP:spell_brenne_toter_stoff`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-250"></a>
### 250. Edelsteine (`ITEM_GEMS`)

- **Im Code:** Gegenstands-ID 250 (`ITEM_GEMS`, Rohname in ITEMS.LTX `Edelsteine..`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Handel: Sortimentswert 5 (Läden mit Stufe ≤ 5 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Kampfbeute (FIGHT.LST): GEB59VOR. Weitere Stellen im Code: `Overlays/OVL059.CPP:binge_wall_hole` (Gemeinsame Binge-Ereignisse; gibt/erzeugt). Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL059.CPP:binge_wall_hole`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-251"></a>
### 251. Ring (silber)

- **Im Code:** Gegenstands-ID 251 (Rohname in ITEMS.LTX `Ring. (silber).e (silber)`). ITEMS.DAT: benutzbar, magisch; Gewicht 10 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Anlegbar: Ring (Platz 4/13). Benutzbar über `g_usable_table[7]`: Zauber Ignifaxius (53), nur im Kampf; Ladungen beim Erzeugen 3. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Benutzbar (nur im Kampf): wirkt Ignifaxius (Zauber 53), 3 Ladungen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::use_ignifaxius`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-252"></a>
### 252. Salamanderstein (Fälschung) (`ITEM_SALAMANDER_STONE_FAKE`)

- **Im Code:** Gegenstands-ID 252 (`ITEM_SALAMANDER_STONE_FAKE`, Rohname in ITEMS.LTX `Salamanderstein..`). ITEMS.DAT: nicht ablegbar, magisch; Gewicht 10 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Salamanderstein (Fälschung): gleicher Name wie der echte; nicht ablegbar, aber weitergebbar. Das Spielende zeigt einen anderen Text, wenn die Gruppe die Fälschung trägt. Weitere Stellen im Code: `Overlays/OVL017.CPP:place_event_100` (Ortsereignisse der Reisekarte; fragt ab); `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL085.CPP:pass_item` (Inventar: bewegen, ablegen, geben; fragt ab); `Overlays/OVL185.CPP:lowangen_arrival` (Ereignisse in Lowangen; fragt ab). Fixes an diesen Stellen: Fix 180 (W): Sieg über die Schwarzmagier wird nicht gemerkt.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL034.CPP:show_end_sequence`, `Quelle/Overlays/OVL017.CPP:place_event_041`, `Quelle/Overlays/OVL007.C:blackmage_scene`, `Quelle/Overlays/OVL017.CPP:place_event_100`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL085.CPP:pass_item`, `Quelle/Overlays/OVL185.CPP:lowangen_arrival`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-253"></a>
### 253. Brosche (`ITEM_BROOCH`)

- **Im Code:** Gegenstands-ID 253 (`ITEM_BROOCH`, Rohname in ITEMS.LTX `Brosche..`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 5 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL031.CPP:Ev::showhouse` (Ereignisorte in Lowangen; gibt/erzeugt); `Overlays/OVL031.CPP:Ev::dragan` (Ereignisorte in Lowangen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL031.CPP:Ev::showhouse`, `Quelle/Overlays/OVL031.CPP:Ev::dragan`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-254"></a>
### 254. Herzschlüssel

- **Im Code:** Gegenstands-ID 254 (Rohname in ITEMS.LTX `Herzschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 11).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-255"></a>
### 255. Schwert des Artherion (`ITEM_ARTHERION_SWORD`)

- **Im Code:** Gegenstands-ID 255 (`ITEM_ARTHERION_SWORD`, Rohname in ITEMS.LTX `Schwert des Artherion..`). ITEMS.DAT: Waffe, magisch; Gewicht 80 Unzen; Grundpreis 85 Dukaten (= 8500 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[64]`: TP 1W6+5, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor -5, AT +3, PA −1. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL017.CPP:place_event_087` (Ortsereignisse der Reisekarte; gibt/erzeugt); `Overlays/OVL153.CPP:FigList::add` (Figurenliste und Kampffeld-Hilfen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL017.CPP:place_event_087`, `Quelle/Overlays/OVL153.CPP:FigList::add`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-256"></a>
### 256. Bogen des Artherion (`ITEM_ARTHERION_BOW`)

- **Im Code:** Gegenstands-ID 256 (`ITEM_ARTHERION_BOW`, Rohname in ITEMS.LTX `Bogen des Artherion..`). ITEMS.DAT: Waffe, magisch; Gewicht 30 Unzen; Grundpreis 75 Dukaten (= 7500 Heller). Waffe, Waffenart Schußwaffe (Untertyp 7), Waffentabelle `g_weapons_table[65]`: TP 1W6+6, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[8]`): Probe auf Schußwaffen mit Grundzuschlag +4 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +5, +5, +4, +3, +3, +2, +1. Braucht Pfeile (ID 10) in der linken Hand. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein). Weitere Stellen im Code: `Overlays/OVL017.CPP:place_event_087` (Ortsereignisse der Reisekarte; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`, `Quelle/Overlays/OVL017.CPP:place_event_087`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-257"></a>
### 257. Schwere Armbrust (`ITEM_HEAVY_CROSSBOW`)

- **Im Code:** Gegenstands-ID 257 (`ITEM_HEAVY_CROSSBOW`, Rohname in ITEMS.LTX `Schwere Armbr.ust.üste`). ITEMS.DAT: Waffe; Gewicht 220 Unzen; Grundpreis 25 Dukaten (= 2500 Heller). Waffe, Waffenart Schußwaffe (Untertyp 7), Waffentabelle `g_weapons_table[66]`: TP 1W6+7, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[9]`): Probe auf Schußwaffen mit Grundzuschlag +3 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +3, +3, +2, +1, ±0, −1, −2. Braucht Bolzen (ID 13) in der linken Hand. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Zwerg, Hexe, Druide, Magier. Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 45 × 2. Jagd auf Reisen (`preselect_hunter`, `deer_hunt`): zählt als Jagdwaffe (Bogen bzw. Armbrust nur mit passender Munition, Speer auch allein).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL058.CPP:preselect_hunter`, `Quelle/Overlays/OVL163.CPP:deer_hunt`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-258"></a>
### 258. Wurfaxt (golden)

- **Im Code:** Gegenstands-ID 258 (Rohname in ITEMS.LTX `Wurf.axt (golden).äxte (golden)`). ITEMS.DAT: Waffe; Gewicht 120 Unzen; Grundpreis 4 Dukaten (= 400 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[67]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 2, AT −1, PA −4. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[2]`): Probe auf Wurfwaffen mit Grundzuschlag +7 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +2, +1, ±0, ±0, ±0, außer Reichweite, außer Reichweite. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 8 × 1. Reiseereignisse 89 und 117 sowie Wegbegegnungen (`armed_hero_fight`): Gesucht wird ein Held mit einer Axt (Waffenart Äxte in der Hand, sonst Streitaxt, Wurfbeil, Wurfaxt oder goldene Wurfaxt im Gepäck). Er wird für den Kampf an die Spitze getauscht. Eigene Zeile in der Gegenstandsbeschreibung (Hinweistext).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:armed_hero_fight`, `Quelle/Overlays/OVL084.CPP:print_item_description`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-259"></a>
### 259. Schädelschlüssel

- **Im Code:** Gegenstands-ID 259 (Rohname in ITEMS.LTX `Schädelschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 12).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-260"></a>
### 260. Kristall

- **Im Code:** Gegenstands-ID 260 (Rohname in ITEMS.LTX `Kristall..e`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-261"></a>
### 261. Stab

- **Im Code:** Gegenstands-ID 261 (Rohname in ITEMS.LTX `St.ab.äbe`). ITEMS.DAT: ohne Typ; Gewicht 15 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-262"></a>
### 262. Leuchtstab (grün)

- **Im Code:** Gegenstands-ID 262 (Rohname in ITEMS.LTX `Leuchtst.ab (grün).äbe (grün)`). ITEMS.DAT: ohne Typ; Gewicht 15 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-263"></a>
### 263. Leuchtstab (orange)

- **Im Code:** Gegenstands-ID 263 (Rohname in ITEMS.LTX `Leuchtst.ab (orange).äbe (orange)`). ITEMS.DAT: ohne Typ; Gewicht 15 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-264"></a>
### 264. Kristallkugel (magisch)

- **Im Code:** Gegenstands-ID 264 (Rohname in ITEMS.LTX `Kristallkugel..n`). ITEMS.DAT: magisch; Gewicht 50 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Irgendwo im Gepäck: schützt den Helden vor den Gegnerzaubern Bannbaladin, Böser Blick und Horriphobus (der Zauber verpufft). Weitere Stellen im Code: `Overlays/OVL194.CPP:Spell::mon_spell_bannbaladin` (Zauber der Gegner; fragt ab); `Overlays/OVL194.CPP:Spell::mon_spell_boeser_blick` (Zauber der Gegner; fragt ab); `Overlays/OVL194.CPP:Spell::mon_spell_horriphobus` (Zauber der Gegner; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_bannbaladin`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_boeser_blick`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_horriphobus`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-265"></a>
### 265. Stirnband

- **Im Code:** Gegenstands-ID 265 (Rohname in ITEMS.LTX `Stirnb.and.änder`). ITEMS.DAT: benutzbar, magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Kopf (Platz 0). Benutzbar über `g_usable_table[13]`: verborgene Gegner anzeigen (nur im Kampf); Ladungen beim Erzeugen 10. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Benutzbar (nur im Kampf): nennt die Gegner, die noch nicht erschienen sind (Erscheinungsrunde > 0), 10 Ladungen. Weitere Stellen im Code: `Overlays/OVL015.C:sheet_equip_anim_id` (Heldenbogen-Animationen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL252.CPP:ItemUse::show_hidden_enemies`, `Quelle/Overlays/OVL162.CPP:fig_hidden_enemies_text`, `Quelle/Overlays/OVL015.C:sheet_equip_anim_id`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-266"></a>
### 266. Knochenschlüssel

- **Im Code:** Gegenstands-ID 266 (Rohname in ITEMS.LTX `Knochenschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für die Truhe(n) Nr. 28 (CHEST.DAT). Passt an den Schlüsselbund (Fach 13). Weitere Stellen im Code: `Overlays/OVL261.CPP:dng06_handler` (Orkfestung, Ebene 1 (Dungeon 6); fragt ab); `Overlays/OVL262.CPP:dng06_beetle_pit` (Orkfestung, Ebene 1: Feldereignisse; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL078.CPP:Chest::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL261.CPP:dng06_handler`, `Quelle/Overlays/OVL262.CPP:dng06_beetle_pit`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-267"></a>
### 267. Trockenwirselkraut (`ITEM_DRIED_WHIRLWEED`)

- **Im Code:** Gegenstands-ID 267 (`ITEM_DRIED_WHIRLWEED`, Rohname in ITEMS.LTX `Trockenwirselkraut..`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 7 Dukaten (= 700 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 46 × 3. Essen: LE +10–18 (bis zum Maximum). Heilen Krankheiten: gegen Dumpfschädel und Frostschäden. Weitere Stellen im Code: `Overlays/OVL124.CPP:tevent_234` (Reiseereignisse der Wege 225 bis 259; gibt/erzeugt); `Overlays/OVL130.CPP:dng02_handler` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`, `Quelle/Overlays/OVL124.CPP:tevent_234`, `Quelle/Overlays/OVL130.CPP:dng02_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-268"></a>
### 268. Klare Flüssigkeit

- **Im Code:** Gegenstands-ID 268 (Rohname in ITEMS.LTX `Klare Flüssigkeit..`). ITEMS.DAT: Trank/Gift; Gewicht 60 Unzen; Grundpreis 25 Dukaten (= 2500 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Trinken: 30 Schadenspunkte, Bronzeflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-269"></a>
### 269. Amuletteil (Teil 1) (`ITEM_AMULET_PART1`)

- **Im Code:** Gegenstands-ID 269 (`ITEM_AMULET_PART1`, Rohname in ITEMS.LTX `Amuletteil..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Amuletteil: vier Teile von den Skelettkriegern im Keller des Namenlosen-Dieners (Dungeon 2) ergeben zusammen den sonnenförmigen Schlüssel; die Teile haben dort eigene Zeitgeber. Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_amulet_part1` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL130.CPP:dng02_handler`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_timers`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_part1`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-270"></a>
### 270. Amuletteil (Teil 2) (`ITEM_AMULET_PART2`)

- **Im Code:** Gegenstands-ID 270 (`ITEM_AMULET_PART2`, Rohname in ITEMS.LTX `Amuletteil..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Amuletteil: vier Teile von den Skelettkriegern im Keller des Namenlosen-Dieners (Dungeon 2) ergeben zusammen den sonnenförmigen Schlüssel; die Teile haben dort eigene Zeitgeber. Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_amulet_part2` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL130.CPP:dng02_handler`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_timers`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_part2`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-271"></a>
### 271. Amuletteil (Teil 3) (`ITEM_AMULET_PART3`)

- **Im Code:** Gegenstands-ID 271 (`ITEM_AMULET_PART3`, Rohname in ITEMS.LTX `Amuletteil..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Amuletteil: vier Teile von den Skelettkriegern im Keller des Namenlosen-Dieners (Dungeon 2) ergeben zusammen den sonnenförmigen Schlüssel; die Teile haben dort eigene Zeitgeber. Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_amulet_part3` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL130.CPP:dng02_handler`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_timers`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_part3`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-272"></a>
### 272. Amuletteil (Teil 4) (`ITEM_AMULET_PART4`)

- **Im Code:** Gegenstands-ID 272 (`ITEM_AMULET_PART4`, Rohname in ITEMS.LTX `Amuletteil..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Amuletteil: vier Teile von den Skelettkriegern im Keller des Namenlosen-Dieners (Dungeon 2) ergeben zusammen den sonnenförmigen Schlüssel; die Teile haben dort eigene Zeitgeber. Weitere Stellen im Code: `Overlays/OVL130.CPP:dng02_amulet_part4` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL130.CPP:dng02_handler`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_timers`, `Quelle/Overlays/OVL130.CPP:dng02_amulet_part4`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-273"></a>
### 273. Gußeisenschlüssel

- **Im Code:** Gegenstands-ID 273 (Rohname in ITEMS.LTX `Gußeisenschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 32 × 1. Schlüssel für 2 Schlösser in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 14). Weitere Stellen im Code: `Overlays/OVL078.CPP:Chest::special_key` (Truhen; fragt ab); `Overlays/OVL261.CPP:dng06_handler` (Orkfestung, Ebene 1 (Dungeon 6); fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL078.CPP:Chest::special_key`, `Quelle/Overlays/OVL261.CPP:dng06_handler`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-274"></a>
### 274. Orksäbel (`ITEM_ORC_SABRE`)

- **Im Code:** Gegenstands-ID 274 (`ITEM_ORC_SABRE`, Rohname in ITEMS.LTX `Orksäbel..`). ITEMS.DAT: Waffe; Gewicht 100 Unzen; Grundpreis 120 Silbertaler (= 1200 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[68]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −5, PA −5. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 19 × 1, Nr. 26 × 2, Nr. 27 × 5. Weitere Stellen im Code: `Overlays/OVL262.CPP:dng06_straw` (Orkfestung, Ebene 1: Feldereignisse; gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL262.CPP:dng06_straw`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-275"></a>
### 275. Orkschmuck (`ITEM_ORC_JEWELRY`)

- **Im Code:** Gegenstands-ID 275 (`ITEM_ORC_JEWELRY`, Rohname in ITEMS.LTX `Orkschmuck..stücke`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 2 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 9 × 3, Nr. 10 × 5, Nr. 15 × 5, Nr. 16 × 3, Nr. 19 × 1, Nr. 20 × 3, Nr. 21 × 1, Nr. 22 × 3, Nr. 24 × 5, Nr. 28 × 20. Weitere Stellen im Code: `Overlays/OVL262.CPP:dng06_brazoragh` (Orkfestung, Ebene 1: Feldereignisse; gibt/erzeugt); `Overlays/OVL262.CPP:dng06_straw` (Orkfestung, Ebene 1: Feldereignisse; gibt/erzeugt). Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL262.CPP:dng06_brazoragh`, `Quelle/Overlays/OVL262.CPP:dng06_straw`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-276"></a>
### 276. Orkbeil

- **Im Code:** Gegenstands-ID 276 (Rohname in ITEMS.LTX `Orkbeil..e`). ITEMS.DAT: Waffe; Gewicht 130 Unzen; Grundpreis 90 Silbertaler (= 900 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[69]`: TP 1W6+5, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 4, AT −5, PA −5. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-277"></a>
### 277. Gruufhai

- **Im Code:** Gegenstands-ID 277 (Rohname in ITEMS.LTX `Gruufhai..e`). ITEMS.DAT: Waffe; Gewicht 180 Unzen; Grundpreis 120 Silbertaler (= 1200 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[70]`: TP 1W6+6, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor 2, AT −2, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-278"></a>
### 278. Ringelpanzer

- **Im Code:** Gegenstands-ID 278 (Rohname in ITEMS.LTX `Ringelpanzer..`). ITEMS.DAT: Rüstung; Gewicht 280 Unzen; Grundpreis 30 Dukaten (= 3000 Heller). Rüstung, Tabelle `g_armors_table[24]`: RS 4, BE 3; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 13 × 1. Metallrüstung: Trägt jemand in der Gruppe diesen Gegenstand, löst das Rüstungsgeklirr im Gebirge (Reiseereignisse 145–151, Wege 140–154) beim ersten Mal eine Lawine aus (Schaden), beim zweiten Mal einen Kampf gegen Höhlenspinnen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL165.CPP:avalanche`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-279"></a>
### 279. Salamanderstein (echt) (`ITEM_SALAMANDER_STONE`)

- **Im Code:** Gegenstands-ID 279 (`ITEM_SALAMANDER_STONE`, Rohname in ITEMS.LTX `Salamanderstein..e`). ITEMS.DAT: nicht ablegbar, magisch; Gewicht 10 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Salamanderstein (echt): Hauptquest-Gegenstand. Entscheidet die Szene beim Schwarzmagier und das Spielende; nicht ablegbar, lässt sich aber weitergeben. Fundort: Gewölbe des Namenlosen-Kults (Dungeon 3), wo ihn ein Dieb stehlen kann; auch im Orkgefängnis. Weitere Stellen im Code: `Overlays/OVL017.CPP:place_event_041` (Ortsereignisse der Reisekarte; fragt ab); `Overlays/OVL017.CPP:place_event_100` (Ortsereignisse der Reisekarte; fragt ab); `Overlays/OVL031.CPP:Ev::eolan` (Ereignisorte in Lowangen; fragt ab); `Overlays/OVL031.CPP:Ev::ailian` (Ereignisorte in Lowangen; fragt ab); `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL085.CPP:pass_item` (Inventar: bewegen, ablegen, geben; fragt ab); `Overlays/OVL120.CPP:tevent_122` (Reiseereignisse der Wege 121 bis 138; fragt ab); `Overlays/OVL120.CPP:tevent_123` (Reiseereignisse der Wege 121 bis 138; fragt ab); `Overlays/OVL164.CPP:show_once_anim` (Sonderereignisse: Schrein, Führer, Begegnung; fragt ab); `Overlays/OVL215.CPP:travel_route` (Reiseschleife eines Weges; fragt ab); `Overlays/OVL222.C:debug_travel_events` (Testmenüs für Schlussszenen und Reiseereignisse; gibt/erzeugt); `Overlays/OVL251.CPP:tjolmar_dwarf_door` (Kartenereignisse in Tjolmar; fragt ab); `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL007.C:blackmage_scene`, `Quelle/Overlays/OVL131.CPP:dng03_fights`, `Quelle/Overlays/OVL131.CPP:dng03_stone_thief`, `Quelle/Overlays/OVL185.CPP:lowangen_arrival`, `Quelle/Overlays/OVL017.CPP:place_event_041`, `Quelle/Overlays/OVL017.CPP:place_event_100`, `Quelle/Overlays/OVL031.CPP:Ev::eolan`, `Quelle/Overlays/OVL031.CPP:Ev::ailian`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL085.CPP:pass_item`, `Quelle/Overlays/OVL120.CPP:tevent_122`, `Quelle/Overlays/OVL120.CPP:tevent_123`, `Quelle/Overlays/OVL164.CPP:show_once_anim`, `Quelle/Overlays/OVL215.CPP:travel_route`, `Quelle/Overlays/OVL222.C:debug_travel_events`, `Quelle/Overlays/OVL251.CPP:tjolmar_dwarf_door`, `Quelle/Overlays/OVL264.CPP:dng07_handler`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-280"></a>
### 280. Zwergengoldschlüssel

- **Im Code:** Gegenstands-ID 280 (Rohname in ITEMS.LTX `Zwergengoldschlüssel..`). ITEMS.DAT: magisch; Gewicht 2 Unzen; Grundpreis 15 Dukaten (= 1500 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-281"></a>
### 281. Kupferschlüssel

- **Im Code:** Gegenstands-ID 281 (Rohname in ITEMS.LTX `Kupferschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 32 × 1. Schlüssel für 2 Schlösser in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 15).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-282"></a>
### 282. Mondsichelamulett

- **Im Code:** Gegenstands-ID 282 (Rohname in ITEMS.LTX `Mondsichelamulett..e`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 20 Dukaten (= 2000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 26 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-283"></a>
### 283. Ork-Tuchrüstung

- **Im Code:** Gegenstands-ID 283 (Rohname in ITEMS.LTX `Ork-Tuchrüstung..en`). ITEMS.DAT: Rüstung; Gewicht 40 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Rüstung, Tabelle `g_armors_table[14]`: RS 2, BE 2; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Jäger, Krieger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Klassensperre: für fast alle Heldentypen gesperrt; der NSC mit der Nummer 1 darf ihn immer benutzen (`can_use_item`).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL077.C:can_use_item`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-284"></a>
### 284. Borndorn

- **Im Code:** Gegenstands-ID 284 (Rohname in ITEMS.LTX `Borndorn..e`). ITEMS.DAT: Waffe; Gewicht 30 Unzen; Grundpreis 30 Silbertaler (= 300 Heller). Waffe, Waffenart Wurfwaffe (Untertyp 8), Waffentabelle `g_weapons_table[71]`: TP 1W6+2, kein KK-Zuschlag, Bruchfaktor 4, AT −1, PA −3. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[10]`): Probe auf Wurfwaffen mit Grundzuschlag +4 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +1, +1, ±0, ±0, ±0, −1, außer Reichweite. Geworfene Waffen liegen nach dem Wurf am Boden und kommen nach dem Kampf zurück (höchstens 30 je Kampf); liegt eine gleiche Waffe in der linken Hand, rückt sie nach. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Hexe, Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 24 × 1. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-285"></a>
### 285. Ork-Lederrüstung

- **Im Code:** Gegenstands-ID 285 (Rohname in ITEMS.LTX `Ork-Lederrüstung..en`). ITEMS.DAT: Rüstung; Gewicht 200 Unzen; Grundpreis 1 Heller (= 1 Heller). Rüstung, Tabelle `g_armors_table[8]`: RS 3, BE 3; Platz: Körper (Platz 10). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Jäger, Krieger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 19 × 1. Klassensperre: für fast alle Heldentypen gesperrt; der NSC mit der Nummer 1 darf ihn immer benutzen (`can_use_item`).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL077.C:can_use_item`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-286"></a>
### 286. Asthenilring (`ITEM_ASTHENIL_RING`)

- **Im Code:** Gegenstands-ID 286 (`ITEM_ASTHENIL_RING`, Rohname in ITEMS.LTX `Asthenilring..e`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Anlegbar: Ring (Platz 4/13). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Irgendwo im Gepäck: halbiert den Schaden von Feuerwesen (Kampfgrafik 0x2b, Feuergeist), der Gegnerzauber Fulminictus und Ignifaxius und des Flächenangriffs im Sonderkampf. In Ingerimms Schmiede verhindert er (wie das Steinmedaillon) das Zurückweichen an den Glühplatten (sonst MU-Probe). In der Zwergenbinge am Altar/aus dem Kohlebecken zu holen. Weitere Stellen im Code: `Overlays/OVL000.CPP:dng10_altar` (Zwergenbinge (Dungeon 10): Ereignisse; fragt ab); `Overlays/OVL001.C:dng16_hot_plates` (Ingerimms Schmiede (Dungeon 16), Teil 1; fragt ab); `Overlays/OVL192.CPP:Enemy::attack_damage` (Gegnerklasse; fragt ab); `Overlays/OVL194.CPP:Spell::mon_spell_fulminictus` (Zauber der Gegner; fragt ab); `Overlays/OVL194.CPP:Spell::mon_spell_ignifaxius` (Zauber der Gegner; fragt ab). Fixes an diesen Stellen: Fix 361 (W): Volles Inventar: Asthenilring oder magischer Wasserschlauch weg.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL192.CPP:Enemy::attack_damage`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_ignifaxius`, `Quelle/Overlays/OVL141.CPP:sfight_area_attack`, `Quelle/Overlays/OVL001.C:dng16_plates_turn_back`, `Quelle/Overlays/OVL060.CPP:dng10_grab_ring`, `Quelle/Overlays/OVL000.CPP:dng10_altar`, `Quelle/Overlays/OVL001.C:dng16_hot_plates`, `Quelle/Overlays/OVL194.CPP:Spell::mon_spell_fulminictus`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-287"></a>
### 287. Edelsteine (grün)

- **Im Code:** Gegenstands-ID 287 (Rohname in ITEMS.LTX `Edelsteine (grün)..`). ITEMS.DAT: ohne Typ; Gewicht 20 Unzen; Grundpreis 2000 Dukaten (= 200000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-288"></a>
### 288. Münzen (grün)

- **Im Code:** Gegenstands-ID 288 (Rohname in ITEMS.LTX `Münzen (grün)..`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 300 Dukaten (= 30000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-289"></a>
### 289. Fisch (groß)

- **Im Code:** Gegenstands-ID 289 (Rohname in ITEMS.LTX `Fisch..e`). ITEMS.DAT: Nahrung, stapelbar; Gewicht 20 Unzen; Grundpreis 1 Heller (= 1 Heller). Nahrung (essen): Hunger −100. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL164.CPP:spring_event` (Sonderereignisse: Schrein, Führer, Begegnung; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL164.CPP:spring_event`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-290"></a>
### 290. Fisch (klein)

- **Im Code:** Gegenstands-ID 290 (Rohname in ITEMS.LTX `Fisch..e`). ITEMS.DAT: Nahrung, stapelbar; Gewicht 10 Unzen; Grundpreis 1 Heller (= 1 Heller). Nahrung (essen): Hunger −20. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL164.CPP:spring_event` (Sonderereignisse: Schrein, Führer, Begegnung; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL164.CPP:spring_event`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-291"></a>
### 291. Otterfell (`ITEM_OTTER_PELT`)

- **Im Code:** Gegenstands-ID 291 (`ITEM_OTTER_PELT`, Rohname in ITEMS.LTX `Otterfell..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL118.CPP:tevent_094` (Reiseereignisse der Wege 81 bis 99; gibt/erzeugt); `Overlays/OVL122.CPP:tevent_167` (Reiseereignisse der Wege 157 bis 190; fragt ab); `Overlays/OVL130.CPP:dng02_handler` (Keller des Namenlosen-Dieners (Dungeon 2); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL118.CPP:tevent_094`, `Quelle/Overlays/OVL122.CPP:tevent_167`, `Quelle/Overlays/OVL130.CPP:dng02_handler`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-292"></a>
### 292. Ring (schwarz)

- **Im Code:** Gegenstands-ID 292 (Rohname in ITEMS.LTX `Ring. (schwarz).e`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 5 Unzen; Grundpreis 30 Silbertaler (= 300 Heller). Anlegbar: Ring (Platz 4/13). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-293"></a>
### 293. Luchsohr

- **Im Code:** Gegenstands-ID 293 (Rohname in ITEMS.LTX `Luchsohr..en`). ITEMS.DAT: ohne Typ; Gewicht 3 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-294"></a>
### 294. Schlafsack

- **Im Code:** Gegenstands-ID 294 (Rohname in ITEMS.LTX `Schlafs.ack.äcke`). ITEMS.DAT: ohne Typ; Gewicht 120 Unzen; Grundpreis 65 Silbertaler (= 650 Heller). Handel: Sortimentswert 10 (Läden mit Stufe ≤ 10 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Im Lager (Wildnis): mit Schlafsack oder Decke +1 Erholung; ohne Schlafsack im Winter −2 und höheres Risiko für Frostschäden (mit Decke geringer).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-295"></a>
### 295. Kupferkessel (`ITEM_COPPER_KETTLE`)

- **Im Code:** Gegenstands-ID 295 (`ITEM_COPPER_KETTLE`, Rohname in ITEMS.LTX `Kupferkessel..`). ITEMS.DAT: ohne Typ; Gewicht 200 Unzen; Grundpreis 12 Silbertaler (= 120 Heller). Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Zutat für: Geldscheißer (1×). Im Lager wie Essgeschirr (+1 Erholung). Zählt zu den acht Metallgegenständen, die im Gebirge (Reiseereignisse 145–151) eine Lawine auslösen. Zutat für den Geldscheißer. Kann beim Händler mit Kiepe gekauft werden. Weitere Stellen im Code: `Overlays/OVL113.CPP:tevent_001` (Reiseereignisse der Wege 0 bis 8; gibt/erzeugt); `Overlays/OVL113.CPP:tevent_002` (Reiseereignisse der Wege 0 bis 8; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL072.CPP:camp_regenerate`, `Quelle/Overlays/OVL164.CPP:group_has_special_item`, `Quelle/Overlays/OVL113.CPP:tevent_001`, `Quelle/Overlays/OVL113.CPP:tevent_002`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-296"></a>
### 296. Superheiltrank

- **Im Code:** Gegenstands-ID 296 (Rohname in ITEMS.LTX `Superheiltr.ank.änke`). ITEMS.DAT: Trank/Gift; Gewicht 60 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Handel: Sortimentswert 5 (Läden mit Stufe ≤ 5 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 47 × 1. Trinken: LE +40 (höchstens bis zum Maximum), leere Bronzeflasche zurück.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-297"></a>
### 297. Dokument des Bannstrahlordens

- **Im Code:** Gegenstands-ID 297 (Rohname in ITEMS.LTX `Dokument des Bannstrahlordens..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Dokument des Bannstrahlordens: Belohnung nach dem Abendkampf; Herbergen prüfen es beim Schlafen. Weitere Stellen im Code: `Overlays/OVL166.CPP:Sites::evening_fight` (Sonderorte einer Stadt; gibt/erzeugt); `Overlays/OVL178.CPP:Inn::sleep` (Herberge; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL166.CPP:Sites::evening_fight`, `Quelle/Overlays/OVL178.CPP:Inn::sleep`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-298"></a>
### 298. Streitkolben (magisch) (`ITEM_MACE_12A`)

- **Im Code:** Gegenstands-ID 298 (`ITEM_MACE_12A`, Rohname in ITEMS.LTX `Streitkolben..`). ITEMS.DAT: Waffe, magisch; Gewicht 95 Unzen; Grundpreis 25 Dukaten (= 2500 Heller). Waffe, Waffenart Hiebwaffe (Untertyp 1), Waffentabelle `g_weapons_table[72]`: TP 1W6+4, KK-Zuschlag ab KK 13 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT ±0, PA −1. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Thorwaler, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL267.CPP:dng08_handler` (Orkfestung, Ebene 3 (Dungeon 8); gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL267.CPP:dng08_handler`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-299"></a>
### 299. Runendokument (`ITEM_RUNE_DOCUMENT`)

- **Im Code:** Gegenstands-ID 299 (`ITEM_RUNE_DOCUMENT`, Rohname in ITEMS.LTX `Runendokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Runendokument: Lesen mit Sprachen-Probe +2 (30 Minuten) entschlüsselt den Ingerimm-Vers; gebraucht am Ingerimm-Relief in der Zwergenbinge.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::read_special`, `Quelle/Overlays/OVL000.CPP:dng10_relief`, `Quelle/Overlays/OVL060.CPP:dng10_skeleton`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-300"></a>
### 300. Luchsschlüssel

- **Im Code:** Gegenstands-ID 300 (Rohname in ITEMS.LTX `Luchsschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 15 × 1. Passt an den Schlüsselbund (Fach 16).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-301"></a>
### 301. Bogenschlüssel (silbern)

- **Im Code:** Gegenstands-ID 301 (Rohname in ITEMS.LTX `Bogenschlüssel (silbern)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 17).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-302"></a>
### 302. Zangenschlüssel (`ITEM_PINCER_KEY`)

- **Im Code:** Gegenstands-ID 302 (`ITEM_PINCER_KEY`, Rohname in ITEMS.LTX `Zangenschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für die Truhe(n) Nr. 18 (CHEST.DAT). Passt an den Schlüsselbund (Fach 18). Weitere Stellen im Code: `Overlays/OVL266.C:dng07_pincer_key` (Orkgefängnis: feste Kämpfe; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL078.CPP:Chest::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL266.C:dng07_pincer_key`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-303"></a>
### 303. Zinnschlüssel

- **Im Code:** Gegenstands-ID 303 (Rohname in ITEMS.LTX `Zinnschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 19).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-304"></a>
### 304. Goldschlüssel (klein)

- **Im Code:** Gegenstands-ID 304 (Rohname in ITEMS.LTX `Goldschlüssel (klein)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 20).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-305"></a>
### 305. Silberschlüssel (klein)

- **Im Code:** Gegenstands-ID 305 (Rohname in ITEMS.LTX `Silberschlüssel (klein)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 21).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-306"></a>
### 306. Eisenschlüssel

- **Im Code:** Gegenstands-ID 306 (Rohname in ITEMS.LTX `Eisenschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für die Truhe(n) Nr. 26 (CHEST.DAT). Passt an den Schlüsselbund (Fach 22).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL078.CPP:Chest::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-307"></a>
### 307. Lowangen-Schlüssel (`ITEM_LOWANGEN_KEY`)

- **Im Code:** Gegenstands-ID 307 (`ITEM_LOWANGEN_KEY`, Rohname in ITEMS.LTX `Lowangen-Schlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Passt an den Schlüsselbund (Fach 23). Lowangen-Schlüssel: Übergabe im Gespräch (Agdan). Fix 375 (W): Hatte der erste Held keinen Platz, ging der Schlüssel im Original verloren.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL013.CPP:talk_give_lowangen_key`, `Quelle/Overlays/OVL125.CPP:place_event_103`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-308"></a>
### 308. Schlüssel (blau) (`ITEM_BLUE_KEY`)

- **Im Code:** Gegenstands-ID 308 (`ITEM_BLUE_KEY`, Rohname in ITEMS.LTX `Schlüssel (blau)..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Passt an den Schlüsselbund (Fach 24). Weitere Stellen im Code: `Overlays/OVL204.CPP:dng05_skeleton_key` (Phex-Tempel (Dungeon 5); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL204.CPP:dng05_skeleton_key`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-309"></a>
### 309. Vierblättrige Einbeere (trocken, gut)

- **Im Code:** Gegenstands-ID 309 (Rohname in ITEMS.LTX `Vierblättrige Einbeere. (trocken).n (trocken)`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 7 Silbertaler (= 70 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Essen: LE +2W6 (bis zum Maximum). Heilen Krankheiten: gegen Dumpfschädel. Entsteht auch durch den Zauber Abvenenum aus der giftigen Fassung ID 310. Weitere Stellen im Code: `Overlays/OVL090.CPP:has_herb_for_disease` (Heilkunde, Alchimie, Schätzen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL237.CPP:spell_abvenenum`, `Quelle/Overlays/OVL090.CPP:has_herb_for_disease`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-310"></a>
### 310. Vierblättrige Einbeere (trocken, giftig) (`ITEM_EINBEERE_DRIED`)

- **Im Code:** Gegenstands-ID 310 (`ITEM_EINBEERE_DRIED`, Rohname in ITEMS.LTX `Vierblättrige Einbeere. (trocken).n (trocken)`). ITEMS.DAT: Kraut, stapelbar; Gewicht 1 Unze; Grundpreis 7 Silbertaler (= 70 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Giftige Fassung mit gleichem Namen: Essen macht 2W6 Schaden. Der Zauber Abvenenum verwandelt alle Stück im Gepäck des Zaubernden in die gute Fassung ID 309. Weitere Stellen im Code: `Overlays/OVL124.CPP:tevent_234` (Reiseereignisse der Wege 225 bis 259; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::herb_effect`, `Quelle/Overlays/OVL237.CPP:spell_abvenenum`, `Quelle/Overlays/OVL124.CPP:tevent_234`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-311"></a>
### 311. Lederhose (`ITEM_LEATHER_TROUSERS`)

- **Im Code:** Gegenstands-ID 311 (`ITEM_LEATHER_TROUSERS`, Rohname in ITEMS.LTX `Lederhose..n`). ITEMS.DAT: Rüstung, magisch; Gewicht 50 Unzen; Grundpreis 3 Silbertaler (= 30 Heller). Rüstung, Tabelle `g_armors_table[4]`: RS 0, BE 0; Platz: Beine (Platz 5). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Ingerimms Schmiede: Lederhose, Lederstiefel und Lederwams schützen vor den Glühplatten und der Hitze der Esse; Truhe mit dem Lederzeug.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL001.C:dng16_hot_plates`, `Quelle/Overlays/OVL001.C:dng16_leather_chest`, `Quelle/Overlays/OVL002.C:dng16_forge_heat`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-312"></a>
### 312. Lederstiefel (`ITEM_LEATHER_BOOTS`)

- **Im Code:** Gegenstands-ID 312 (`ITEM_LEATHER_BOOTS`, Rohname in ITEMS.LTX `Lederstiefel..`). ITEMS.DAT: Rüstung, magisch; Gewicht 75 Unzen; Grundpreis 9 Silbertaler (= 90 Heller). Rüstung, Tabelle `g_armors_table[6]`: RS 0, BE 0; Platz: Füße (Platz 14). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schuhwerk auf Reisen (Platz 14 Füße): Wer keine Schuhe, Stiefel oder Lederstiefel trägt, verliert bei der Zustandsprüfung unterwegs 1 LE. Getragene Schuhe nutzen sich ab (Schuhe je Prüfung 1:80, Stiefel/Lederstiefel 1:120, nach 10 Abnutzungen gehen sie kaputt und verschwinden). Ingerimms Schmiede: Lederhose, Lederstiefel und Lederwams schützen vor den Glühplatten und der Hitze der Esse; Truhe mit dem Lederzeug. Weitere Stellen im Code: `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL216.CPP:travel_health_factor`, `Quelle/Overlays/OVL001.C:dng16_hot_plates`, `Quelle/Overlays/OVL001.C:dng16_leather_chest`, `Quelle/Overlays/OVL002.C:dng16_forge_heat`, `Quelle/Overlays/OVL084.CPP:print_item_description`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-313"></a>
### 313. Lederwams (`ITEM_LEATHER_JERKIN`)

- **Im Code:** Gegenstands-ID 313 (`ITEM_LEATHER_JERKIN`, Rohname in ITEMS.LTX `Lederw.ams.ämse`). ITEMS.DAT: Rüstung, magisch; Gewicht 120 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Rüstung, Tabelle `g_armors_table[14]`: RS 2, BE 2; Platz: Körper (Platz 10). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Ingerimms Schmiede: Lederhose, Lederstiefel und Lederwams schützen vor den Glühplatten und der Hitze der Esse; Truhe mit dem Lederzeug.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL001.C:dng16_hot_plates`, `Quelle/Overlays/OVL001.C:dng16_leather_chest`, `Quelle/Overlays/OVL002.C:dng16_forge_heat`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-314"></a>
### 314. Pergamente

- **Im Code:** Gegenstands-ID 314 (Rohname in ITEMS.LTX `Pergamente..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 26 × 1, Nr. 43 × 1. Pergamente: Lesen zeigt vier Texte und setzt einen Merker.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::read_special`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-315"></a>
### 315. Feuerpulver (`ITEM_FIRE_POWDER`)

- **Im Code:** Gegenstands-ID 315 (`ITEM_FIRE_POWDER`, Rohname in ITEMS.LTX `Feuerpulver..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[16]`: Hinweistext; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Zutat für: Geldscheißer (1×). Benutzbar: zeigt einen Hinweistext. Im Binge-Dungeon mit Feuerschlund in den Schlund zu werfen. Zutat für den Geldscheißer.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL252.CPP:ItemUse::show_note`, `Quelle/Overlays/OVL065.CPP:dng13_lava_shaft`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-316"></a>
### 316. Steinmedaillon (`ITEM_STONE_MEDAILLON`)

- **Im Code:** Gegenstands-ID 316 (`ITEM_STONE_MEDAILLON`, Rohname in ITEMS.LTX `Steinmedaillon..s`). ITEMS.DAT: Schmuck/Ausrüstung; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Steinmedaillon: verhindert in Ingerimms Schmiede das Zurückweichen an den Glühplatten (sonst MU-Probe; wie der Asthenilring); wird dem Golem gegeben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL001.C:dng16_plates_turn_back`, `Quelle/Overlays/OVL002.C:dng16_golem`, `Quelle/Overlays/OVL102.CPP:talk_special`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-317"></a>
### 317. Orkbogen

- **Im Code:** Gegenstands-ID 317 (Rohname in ITEMS.LTX `Orkbogen..`). ITEMS.DAT: Waffe; Gewicht 20 Unzen; Grundpreis 5 Heller (= 5 Heller). Waffe, Waffenart Schußwaffe (Untertyp 7), Waffentabelle `g_weapons_table[7]`: TP 1W6+3, kein KK-Zuschlag, Bruchfaktor 0, AT ±0, PA ±0. Fernkampf (Fernkampftabelle `g_ranged_weapons_table[3]`): Probe auf Schußwaffen mit Grundzuschlag +4 + 2 je Entfernungsstufe − 2 × Zielgröße; Schadenszuschlag je Entfernungsstufe (bis 2/4/6/9/15/20/über 20 Felder): +1, +1, ±0, ±0, ±0, −1, außer Reichweite. Braucht Pfeile (ID 10) in der linken Hand. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Krieger, Streuner, Thorwaler, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Kampfbeute (FIGHT.LST): FST152_3 (4×), FST152_4 (4×), FST250_4 (2×), FST250_3 (2×). Klassensperre: für fast alle Heldentypen gesperrt; der NSC mit der Nummer 1 darf ihn immer benutzen (`can_use_item`).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL077.C:can_use_item`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-318"></a>
### 318. Dämonenbuch

- **Im Code:** Gegenstands-ID 318 (Rohname in ITEMS.LTX `Dämonenb.uch.ücher`). ITEMS.DAT: benutzbar; Gewicht 30 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-319"></a>
### 319. Magistratsdokument (`ITEM_MAGISTRATE_DOC`)

- **Im Code:** Gegenstands-ID 319 (`ITEM_MAGISTRATE_DOC`, Rohname in ITEMS.LTX `Magistratsdokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Magistratsdokument: Belohnung (jeder Held eins); bei Abgabe im Gespräch günstiger. Lesen zeigt ein Vollbild. Weitere Stellen im Code: `Overlays/OVL013.CPP:talk_hand_over_weapons` (Dialog-Sonderfunktionen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL013.CPP:talk_reward`, `Quelle/Overlays/OVL013.CPP:talk_hand_over_items`, `Quelle/Overlays/OVL047.CPP:ItemUse::read_special`, `Quelle/Overlays/OVL013.CPP:talk_hand_over_weapons`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-320"></a>
### 320. Edelstein

- **Im Code:** Gegenstands-ID 320 (Rohname in ITEMS.LTX `Edelstein..e`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 31 × 1. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-321"></a>
### 321. Spiegelamulett (`ITEM_MIRROR_AMULET`)

- **Im Code:** Gegenstands-ID 321 (`ITEM_MIRROR_AMULET`, Rohname in ITEMS.LTX `Spiegelamulett..e`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Hals (Platz 8). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL264.CPP:dng07_handler` (Orkgefängnis (Dungeon 7); gibt/erzeugt); `Overlays/OVL265.CPP:dng07_straw` (Orkgefängnis: Türen und Regale; gibt/erzeugt). Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL264.CPP:dng07_handler`, `Quelle/Overlays/OVL265.CPP:dng07_straw`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-322"></a>
### 322. Wein

- **Im Code:** Gegenstands-ID 322 (Rohname in ITEMS.LTX `Wein..`). ITEMS.DAT: Nahrung, magisch; Gewicht 40 Unzen; Grundpreis 40 Dukaten (= 4000 Heller). Getränk: Durst −5. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Trinken: Durst auf 0, der Held wird betrunken; der Wein wird dabei nicht verbraucht. Weitere Stellen im Code: `Overlays/OVL253.CPP:ItemUse::consume` (Verzehren; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL253.CPP:ItemUse::consume`, `Quelle/Overlays/OVL083.CPP:hero_find_drink`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-323"></a>
### 323. Armreif (rot)

- **Im Code:** Gegenstands-ID 323 (Rohname in ITEMS.LTX `Armreif. (rot).en (rot)`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Armreif (Platz 2/11). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Angelegt (Armreifplatz): Höhenangst −3. Weitere Stellen im Code: `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-324"></a>
### 324. Armreif (grün)

- **Im Code:** Gegenstands-ID 324 (Rohname in ITEMS.LTX `Armreif. (grün).en (grün)`). ITEMS.DAT: magisch; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Anlegbar: Armreif (Platz 2/11). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Angelegt (Armreifplatz): Charisma +5. Weitere Stellen im Code: `Overlays/OVL083.CPP:unequip` (Inventar: verschieben, stapeln, Boni; fragt ab); `Overlays/OVL176.CPP:Save::check_hero` (Heldenimport aus DSA 1: Laden; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL083.CPP:add_equip_boni`, `Quelle/Overlays/OVL083.CPP:unequip`, `Quelle/Overlays/OVL176.CPP:Save::check_hero`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-325"></a>
### 325. Schlüsselbund (`ITEM_KEYRING`)

- **Im Code:** Gegenstands-ID 325 (`ITEM_KEYRING`, Rohname in ITEMS.LTX `Schlüsselb.und.ünde`). ITEMS.DAT: benutzbar; Gewicht 100 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 15 (Läden mit Stufe ≤ 15 führen ihn: Waffen/Rüstungen beim Waffenhändler, Kräuter/Tränke beim Kräuterhändler, alles andere beim Krämer). Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 45 × 1. Schlüsselbund mit 26 Fächern (Schlüssel der Liste `g_keyring_keys`). Einen Schlüssel mit dem Bund kombinieren hängt ihn an; den Bund allein benutzen nimmt einen ab. Schlösser finden Schlüssel auch am Bund (`hero_find_key`). Fix 14 (W): Absturz ab 18 Schlüsseln; Fix 15 (A): Meldung; Fix 362 (W): Schlüssel verschwand beim Abnehmen bei vollem Gepäck. Weitere Stellen im Code: `Overlays/OVL048.CPP:ItemUse::use_keyring` (Gegenstand benutzen, Sonderfälle; fragt ab); `Overlays/OVL048.CPP:ItemUse::on_keyring` (Gegenstand benutzen, Sonderfälle; fragt ab); `Overlays/OVL084.CPP:print_item_description` (Gegenstandsbeschreibung, Bruch, Startausrüstung; fragt ab); `Overlays/OVL203.C:group_take_item` (Gruppenschleifen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:ItemUse::use_keyring`, `Quelle/Overlays/OVL077.C:hero_find_key`, `Quelle/Overlays/OVL085.CPP:hero_take_key`, `Quelle/Overlays/OVL048.CPP:ItemUse::on_keyring`, `Quelle/Overlays/OVL084.CPP:print_item_description`, `Quelle/Overlays/OVL203.C:group_take_item`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-326"></a>
### 326. Sumpfrantze (`ITEM_SWAMP_RANTZE`)

- **Im Code:** Gegenstands-ID 326 (`ITEM_SWAMP_RANTZE`, Rohname in ITEMS.LTX `Sumpfrantze..n`). ITEMS.DAT: ohne Typ; Gewicht 500 Unzen; Grundpreis 5 Dukaten (= 500 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Sumpfrantze: mit dem Heidekraut (ID 334) benutzt, nachdem das Noctrux-Dokument gelesen wurde: Zwischensequenz, NSC 5 schließt sich an, 350 AP für die Gruppe; Sumpfrantze, Heidekraut und Dokument verschwinden. Im Altsvellt-Sumpf (Dungeon 4) jault sie an der richtigen Staude. Weitere Stellen im Code: `Overlays/OVL048.CPP:ItemUse::use_quest_items` (Gegenstand benutzen, Sonderfälle; fragt ab); `Overlays/OVL162.CPP:fig_use_item_enemy` (Gegenstand im Kampf einsetzen; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:ItemUse::use_quest_items`, `Quelle/Overlays/OVL195.CPP:dng04_handler`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-327"></a>
### 327. Helm (Phex)

- **Im Code:** Gegenstands-ID 327 (Rohname in ITEMS.LTX `Helm..e`). ITEMS.DAT: Rüstung, magisch; Gewicht 10 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Rüstung, Tabelle `g_armors_table[25]`: RS 3, BE 0; Platz: Kopf (Platz 0). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL129.CPP:area_events::dragon_claw` (Ereignisobjekt eines Dungeons; gibt/erzeugt). Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL129.CPP:area_events::dragon_claw`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-328"></a>
### 328. Drachenklaue

- **Im Code:** Gegenstands-ID 328 (Rohname in ITEMS.LTX `Drachenklaue..n`). ITEMS.DAT: ohne Typ; Gewicht 10 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Weitere Stellen im Code: `Overlays/OVL129.CPP:area_events::dragon_claw` (Ereignisobjekt eines Dungeons; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL129.CPP:area_events::dragon_claw`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-329"></a>
### 329. Kult-Dokument

- **Im Code:** Gegenstands-ID 329 (Rohname in ITEMS.LTX `Kult-Dokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-330"></a>
### 330. Päckchen (`ITEM_PARCEL`)

- **Im Code:** Gegenstands-ID 330 (`ITEM_PARCEL`, Rohname in ITEMS.LTX `Päckchen..`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Päckchen: Auftrag Dragans (Lowangen); im Gespräch abgegeben. Weitere Stellen im Code: `Overlays/OVL259.CPP:conv_scene_dragan_task` (Szenen in Gesprächen; gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL013.CPP:talk_check_parcel`, `Quelle/Overlays/OVL102.CPP:talk_special`, `Quelle/Overlays/OVL259.CPP:conv_scene_dragan_task`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-331"></a>
### 331. Dokument (Fassung A) (`ITEM_DOCUMENT_A`)

- **Im Code:** Gegenstands-ID 331 (`ITEM_DOCUMENT_A`, Rohname in ITEMS.LTX `Dokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 34 × 1. Weitere Stellen im Code: `Overlays/OVL013.CPP:talk_hand_over_document` (Dialog-Sonderfunktionen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL013.CPP:talk_hand_over_document`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-332"></a>
### 332. Dokument (Fassung B) (`ITEM_DOCUMENT_B`)

- **Im Code:** Gegenstands-ID 332 (`ITEM_DOCUMENT_B`, Rohname in ITEMS.LTX `Dokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 35 × 1. Weitere Stellen im Code: `Overlays/OVL013.CPP:talk_hand_over_document` (Dialog-Sonderfunktionen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL013.CPP:talk_hand_over_document`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-333"></a>
### 333. Sumpfrantzendokument

- **Im Code:** Gegenstands-ID 333 (Rohname in ITEMS.LTX `Sumpfrantzendokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 7 × 1. Weitere Stellen im Code: `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL162.CPP:fig_use_item_enemy` (Gegenstand im Kampf einsetzen; fragt ab). Fixes an diesen Stellen: Fix 76 (A): Sumpfrantzendokument gegen Gegner ohne Meldung.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-334"></a>
### 334. Heidekraut (richtige Staude) (`ITEM_HEATHER_MAGIC`)

- **Im Code:** Gegenstands-ID 334 (`ITEM_HEATHER_MAGIC`, Rohname in ITEMS.LTX `Heidekr.aut.äuter`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[18]`: Quest (Sumpfrantze/Heidekraut); Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Heidekraut (die richtige Staude): siehe Sumpfrantze (ID 326). Im Kampf nicht einsetzbar (Meldung). Weitere Stellen im Code: `Overlays/OVL048.CPP:ItemUse::use_quest_items` (Gegenstand benutzen, Sonderfälle; fragt ab); `Overlays/OVL162.CPP:fig_use_item_enemy` (Gegenstand im Kampf einsetzen; fragt ab). Fixes an diesen Stellen: Fix 76 (A): Sumpfrantzendokument gegen Gegner ohne Meldung.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:ItemUse::use_quest_items`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-335"></a>
### 335. Heidekraut (andere Staude) (`ITEM_HEATHER`)

- **Im Code:** Gegenstands-ID 335 (`ITEM_HEATHER`, Rohname in ITEMS.LTX `Heidekr.aut.äuter`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 10 Silbertaler (= 100 Heller). Benutzbar über `g_usable_table[18]`: Quest (Sumpfrantze/Heidekraut); Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Heidekraut (eine der falschen Stauden): mit der Sumpfrantze benutzt nur eine Meldung. Weitere Stellen im Code: `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL162.CPP:fig_use_item_enemy` (Gegenstand im Kampf einsetzen; fragt ab). Fixes an diesen Stellen: Fix 76 (A): Sumpfrantzendokument gegen Gegner ohne Meldung.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL048.CPP:ItemUse::use_quest_items`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-336"></a>
### 336. Noctrux-Dokument

- **Im Code:** Gegenstands-ID 336 (Rohname in ITEMS.LTX `Noctrux-Dokument..e`). ITEMS.DAT: benutzbar, magisch; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Noctrux-Dokument: Lesen setzt den Merker für die Heidekraut-Szene. Der Zauber Analüs erkennt es (mit Verwandlung beenden > −5). Weitere Stellen im Code: `Overlays/OVL048.CPP:ItemUse::use_quest_items` (Gegenstand benutzen, Sonderfälle; fragt ab); `Overlays/OVL162.CPP:fig_use_item_hero` (Gegenstand im Kampf einsetzen; fragt ab); `Overlays/OVL162.CPP:fig_use_item_enemy` (Gegenstand im Kampf einsetzen; fragt ab). Fixes an diesen Stellen: Fix 76 (A): Sumpfrantzendokument gegen Gegner ohne Meldung.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL047.CPP:ItemUse::read_special`, `Quelle/Overlays/OVL235.CPP:spell_analues`, `Quelle/Overlays/OVL048.CPP:ItemUse::use_quest_items`, `Quelle/Overlays/OVL162.CPP:fig_use_item_hero`, `Quelle/Overlays/OVL162.CPP:fig_use_item_enemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-337"></a>
### 337. Kristallkugel (gewöhnlich)

- **Im Code:** Gegenstands-ID 337 (Rohname in ITEMS.LTX `Kristallkugel..n`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 20 Silbertaler (= 200 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL102.CPP:talk_special` (Dialog-Sonderaktionen; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL102.CPP:talk_special`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-338"></a>
### 338. Rezept für Geldscheißer (`ITEM_RECIPE_GELDSCHEISSER`)

- **Im Code:** Gegenstands-ID 338 (`ITEM_RECIPE_GELDSCHEISSER`, Rohname in ITEMS.LTX `Rezept für Geldscheißer..`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[2]`: Rezept lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Rezept für Geldscheißer (`g_recipes`): Zutaten Kupferkessel, Holzkohle, Erzklumpen, Basiliskenzunge, Kristallkugel (Händlerware), Feuerpulver; AE-Kosten 40; Alchimie-Probe +15; Dauer -106 (als signed char gespeichert; gemeint vermutlich 150 Stunden, im Code dadurch „nicht über 8 Stunden“ und sofort gebraut). Mit Alchimieset; Rezepte über 8 Stunden nur in der Herberge mit Zimmer für genügend Tage. Misslingt die Probe, bekommt der Brauer nur die erste Zutat zurück. Sonderfall Geldscheißer: Gelingt das Brauen, verlässt der Held mit der höchsten Goldgier die Gruppe (Fix 363, W: nicht, wenn er der letzte wäre). Fundort: Phex-Tempel (Dungeon 5), alte Schriftrolle; dort lässt das Nehmen ein Gitter fallen. Lesen über „Benutzen“: Text 119.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL032.CPP:g_recipes`, `Quelle/Overlays/OVL090.CPP:plan_alchemy`, `Quelle/Overlays/OVL074.CPP:do_alchemy`, `Quelle/Overlays/OVL204.CPP:dng05_handler`, `Quelle/Overlays/OVL047.CPP:ItemUse::read_text`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-339"></a>
### 339. Geldscheißer

- **Im Code:** Gegenstands-ID 339 (Rohname in ITEMS.LTX `Geldscheißer..`). ITEMS.DAT: ohne Typ; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Brauen: aus dem Rezept für Geldscheißer. Kann im Spiel nicht entstehen: Das Rezept für Geldscheißer gibt bei Erfolg keinen Gegenstand, sondern lässt den Helden mit der höchsten Goldgier die Gruppe verlassen (`do_alchemy`, Sonderfall Ergebnis 0x153).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL074.CPP:do_alchemy`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-340"></a>
### 340. Schwert (reich verzierter Griff) (`ITEM_ORNATE_SWORD`)

- **Im Code:** Gegenstands-ID 340 (`ITEM_ORNATE_SWORD`, Rohname in ITEMS.LTX `Schwert..er`). ITEMS.DAT: Waffe, magisch; Gewicht 90 Unzen; Grundpreis 10 Dukaten (= 1000 Heller). Waffe, Waffenart Schwert (Untertyp 3), Waffentabelle `g_weapons_table[0]`: TP 1W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor 2, AT ±0, PA ±0. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Im Gepäck (irgendwo im Inventar): Schleichen −1 (`get_skill_value`) und 1 Bewegungspunkt weniger im Kampf (`calc_bp`, solange der Held mehr als 1 BP hätte). Fundort: Orkgefängnis, hinter dem Spinnennetz.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL006.CPP:get_skill_value`, `Quelle/Overlays/OVL077.C:calc_bp`, `Quelle/Overlays/OVL265.CPP:dng07_web_corpse`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-341"></a>
### 341. Phiole

- **Im Code:** Gegenstands-ID 341 (Rohname in ITEMS.LTX `Phiole..n`). ITEMS.DAT: Trank/Gift; Gewicht 10 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 18 × 3. Trinken: setzt ein Schutzbit des Helden (im Code `bd2`). Nur Helden mit diesem Bit überleben im Orkgefängnis die Höhlenspinnenkönigin; haben alle lebenden Helden es, wird sie besiegt. Die Beschreibung prüft Sprachen (+4) für einen Zusatztext.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL254.CPP:ItemUse::potion_effect`, `Quelle/Overlays/OVL264.CPP:dng07_spider_queen`, `Quelle/Overlays/OVL084.CPP:print_item_description`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-342"></a>
### 342. Wagenschmiere (`ITEM_AXLE_GREASE`)

- **Im Code:** Gegenstands-ID 342 (`ITEM_AXLE_GREASE`, Rohname in ITEMS.LTX `Wagenschmiere..`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 36 × 1. Weitere Stellen im Code: `Overlays/OVL063.CPP:dng12_mine_cart` (Binge-Stollen (Dungeon 12), Teil 1; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL063.CPP:dng12_mine_cart`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-343"></a>
### 343. Kurbel (`ITEM_CRANK`)

- **Im Code:** Gegenstands-ID 343 (`ITEM_CRANK`, Rohname in ITEMS.LTX `Kurbel..n`). ITEMS.DAT: ohne Typ; Gewicht 20 Unzen; Grundpreis 3 Silbertaler (= 30 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 36 × 1. Weitere Stellen im Code: `Overlays/OVL061.CPP:dng11_winch` (Binge (Dungeon 11), Teil 1; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL061.CPP:dng11_winch`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-344"></a>
### 344. Kette (`ITEM_CHAIN`)

- **Im Code:** Gegenstands-ID 344 (`ITEM_CHAIN`, Rohname in ITEMS.LTX `Kette..n`). ITEMS.DAT: ohne Typ; Gewicht 50 Unzen; Grundpreis 1 Silbertaler (= 10 Heller). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL061.CPP:dng11_winch` (Binge (Dungeon 11), Teil 1; fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL061.CPP:dng11_winch`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-345"></a>
### 345. Drachenkopfring

- **Im Code:** Gegenstands-ID 345 (Rohname in ITEMS.LTX `Drachenkopfring..e`). ITEMS.DAT: nicht ablegbar; Gewicht 10 Unzen; Grundpreis 50 Silbertaler (= 500 Heller). Anlegbar: Ring (Platz 4/13). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine Abfrage dieses Gegenstands im Code und kein Schloss in den Schlossdaten gefunden: Er hat nur Gewicht und Preis.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`
- **Deutung der KI:** Sieht so aus, als hätte dieser Gegenstand im Code keine Aufgabe außer Gewicht und Preis (vielleicht nur Handelsware oder Überbleibsel).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-346"></a>
### 346. Dokument (Tjolmar) (`ITEM_DOCUMENT_15A`)

- **Im Code:** Gegenstands-ID 346 (`ITEM_DOCUMENT_15A`, Rohname in ITEMS.LTX `Dokument..e`). ITEMS.DAT: benutzbar; Gewicht 5 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[3]`: Schriftstück lesen; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Weitere Stellen im Code: `Overlays/OVL132.CPP:dng01_document` (Gewölbe unter Tjolmar (Dungeon 1); gibt/erzeugt).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL132.CPP:dng01_document`
- **Deutung der KI:** Vermutlich ein Questgegenstand; seine Rolle ergibt sich aus den genannten Ereignissen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-347"></a>
### 347. Flammenschlüssel (`ITEM_FLAME_KEY`)

- **Im Code:** Gegenstands-ID 347 (`ITEM_FLAME_KEY`, Rohname in ITEMS.LTX `Flammenschlüssel..`). ITEMS.DAT: benutzbar; Gewicht 10 Unzen; Grundpreis 2 Silbertaler (= 20 Heller). Benutzbar über `g_usable_table[17]`: Schlüsselbund; Ladungen beim Erzeugen 1. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Schlüssel für 1 Schloss in DOOR.DAT (Schlossdaten, Klasse `Lock`). Schlüssel für die Truhe(n) Nr. 47 (CHEST.DAT). Passt an den Schlüsselbund (Fach 25). Flammenschlüssel (Gewölbe unter Tjolmar, Dungeon 1). Fix 203 (W, Exploit): im Original beliebig oft zu holen. Weitere Stellen im Code: `Overlays/OVL132.CPP:dng01_door` (Gewölbe unter Tjolmar (Dungeon 1); fragt ab).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL048.CPP:g_item_use_funcs`, `Quelle/Overlays/OVL108.CPP:Lock::try_open`, `Quelle/Overlays/OVL078.CPP:Chest::try_open`, `Quelle/Overlays/OVL048.CPP:g_keyring_keys`, `Quelle/Overlays/OVL132.CPP:dng01_thorn_tree`, `Quelle/Overlays/OVL132.CPP:dng01_ice_warrior`, `Quelle/Overlays/OVL132.CPP:dng01_door`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-348"></a>
### 348. Drachentöter

- **Im Code:** Gegenstands-ID 348 (Rohname in ITEMS.LTX `Drachentöter..`). ITEMS.DAT: Waffe, magisch; Gewicht 150 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[76]`: TP 1W6+3, KK-Zuschlag ab KK 15 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT −2, PA −4. Magisch: Der Inventarplatz bekommt das Magie-Bit; nur so verletzt sie magische Gegner (Heshthot, Spinnendämon, Zant, Feuergeist, Kampfmagier, Hexe). Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Gaukler, Jäger, Streuner, Zwerg, Hexe, Druide, Magier, Auelf, Firnelf, Waldelf. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 47 × 1. Zuschlag gegen Gegnerarten: +10 TP gegen den Arkandor (Gegner-ID 51, `enemy_type_check`).
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`, `Quelle/Overlays/OVL079.CPP:hero_attack_damage`, `Quelle/Overlays/OVL192.CPP:Enemy::type_check`
- **Deutung der KI:** Lohnt sich vor allem gegen die genannten Gegner.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-349"></a>
### 349. Zweihänder (2. Fassung)

- **Im Code:** Gegenstands-ID 349 (Rohname in ITEMS.LTX `Zweihänder..`). ITEMS.DAT: Waffe, nicht ablegbar; Gewicht 160 Unzen; Grundpreis 135 Silbertaler (= 1350 Heller). Waffe, Waffenart Zweihänder (Untertyp 6), Waffentabelle `g_weapons_table[58]`: TP 2W6+4, KK-Zuschlag ab KK 14 (je Punkt darüber +1 TP), Bruchfaktor unzerbrechlich (−99), AT −3, PA −4. Klassensperre (`g_forbidden_items_*`): nicht benutzbar für Druide, Magier. Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Keine eigene Abfrage dieses Gegenstands im Code: Er wirkt nur über die Werte oben.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_weapons_table`, `Quelle/Overlays/OVL032.CPP:g_forbidden_item_lists`
- **Deutung der KI:** Vermutlich ein gewöhnlicher Gegenstand, der nur über seine Tabellenwerte wirkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-350"></a>
### 350. Phexenhelm (`ITEM_PHEX_HELMET`)

- **Im Code:** Gegenstands-ID 350 (`ITEM_PHEX_HELMET`, Rohname in ITEMS.LTX `Phexenhelm..e`). ITEMS.DAT: Rüstung, magisch; Gewicht 10 Unzen; Grundpreis 50 Dukaten (= 5000 Heller). Rüstung, Tabelle `g_armors_table[25]`: RS 3, BE 0; Platz: Kopf (Platz 0). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 48 × 1. Phex-Tempel: Der Poltergeist holt Phexenhelm und Phexenschild zurück. Fix 354 (W, Exploit): im Original ließen sie sich vervielfachen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL204.CPP:dng05_poltergeist`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="item-351"></a>
### 351. Phexenschild (`ITEM_PHEX_SHIELD`)

- **Im Code:** Gegenstands-ID 351 (`ITEM_PHEX_SHIELD`, Rohname in ITEMS.LTX `Phexenschild..e`). ITEMS.DAT: Rüstung, magisch; Gewicht 200 Unzen; Grundpreis 25 Dukaten (= 2500 Heller). Rüstung, Tabelle `g_armors_table[1]`: RS 2, BE 1; Platz: Schildhand (Platz 3/12). Handel: Sortimentswert 0, nicht im normalen Ladensortiment. Beim ersten Fund schreibt das Spiel ihn ins Tagebuch. Liegt in Truhen (CHEST.DAT, Truhennummer × Anzahl): Nr. 48 × 1. Phex-Tempel: Der Poltergeist holt Phexenhelm und Phexenschild zurück. Fix 354 (W, Exploit): im Original ließen sie sich vervielfachen.
- **Codestellen:** `Quelle/Overlays/OVL182.CPP:Items::Items (ITEMS.DAT)`, `Quelle/Overlays/OVL032.CPP:g_armors_table`, `Quelle/Overlays/OVL204.CPP:dng05_poltergeist`
- **Deutung der KI:** Die Wirkung steht oben; die Werte gelten so, wie der Code sie rechnet.
- **Status:** im Code geprüft, im Spiel unbestätigt
