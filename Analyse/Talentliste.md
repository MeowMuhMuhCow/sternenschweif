# Talentliste – Sternenschweif (aus dem Quelltext)

> **Hinweis:** Diese Liste wurde von einer KI aus dem rekonstruierten Quelltext erstellt. „Im Code“ ist das, was das Programm tatsächlich rechnet. „Deutung der KI“ ist die Auslegung der KI und kann falsch sein. Wer im Spiel etwas anderes beobachtet oder es genauer weiß: bitte im Crystals-DSA-Forum melden.
>
> **Stand:** Bugfix-Fassung 1.5 (11.12.2026) zur deutschen GOG-Fassung C1.02. Alle Angaben gelten für das Originalverhalten. Wo ein Fix des Patches etwas ändert, steht die Fix-Nummer dabei, mit Stufe W (in WICHTIG und ALLES) oder A (nur in ALLES); Liste aller Fixes: `BUGFIXES.md`.

- **Grundlage:** Quelltext `Quelle/` (Talentprobe `Quelle/Overlays/OVL076.CPP:test_skill`, alle Aufrufe von `test_skill`, `count_failed_skill` und `bargain`, dazu die Heldenwahl über `get_best_hero_skill`/`get_worst_hero_skill`), die Tabellen im Datensegment (`g_skill_attribs`, `g_skills_index`, Lager-, Schloss-, Gift- und Krankheitstabellen) und die Spieldatei `BSKILLS.DAT` (automatisches Steigern). Wege- und Ortsnummern sind die Nummern im Code (`tevent_NNN` = Weg NNN, `place_event_NNN` = Ort NNN); Ortsnamen der Wege ließen sich aus dem Code nicht sicher zuordnen.
- **Felder in Dungeons:** als (x,y) wie auf der Karte im Spiel (im Code Position 0xXXYY: x im höherwertigen, y im niederwertigen Byte). Bis Fassung 1.9 standen x und y hier vertauscht.
- **Prüfstand:** Jede Angabe unter „Im Code“ wurde gegen die genannte Codestelle nachgelesen („Status: im Code geprüft“). „Im Spiel bestätigt“ setzen wir erst, wenn Spieler es im Spiel nachgeprüft haben.

## Inhaltsverzeichnis

1. [Allgemeine Talentmechanik im Quelltext](#1-allgemeine-talentmechanik-im-quelltext)
2. [Übersichtstabelle aller 52 Talente](#2-übersichtstabelle-aller-52-talente)
3. [Alle 52 Talente im Detail](#3-alle-52-talente-im-detail)

---

## 1. Allgemeine Talentmechanik im Quelltext

### Die Talentprobe (`Quelle/Overlays/OVL076.CPP:test_skill`)

- **Im Code:**
  - **Nahkampftalente** (Waffenlos bis Zweihänder) haben keine Probe: `test_skill()` gibt sofort `0` zurück.
  - **Schusswaffen und Wurfwaffen** benutzen eine eigene Fernkampfprobe: Zielwert = (KL + GE + KK) / 4 (ganzzahlig, jeweils aktueller Wert + Modifikator) + TaW − Zuschlag. Ein W20 muss kleiner oder gleich dem Zielwert sein. Eine 1 gelingt immer (Ergebnis 99), eine 20 misslingt immer (Ergebnis −1).
  - **Alle anderen Talente** würfeln eine **Summenprobe** auf die drei Eigenschaften des Talents (`Quelle/Overlays/OVL076.CPP:test_attrib3`): Die drei W20 werden addiert, dazu kommt Zuschlag − TaW. Ergebnis = Summe der drei Eigenschaftswerte − (Würfel + Zuschlag − TaW) + 1. Zwei Zwanzigen sind immer ein Patzer (Ergebnis −99); zwei Einsen haben keine Sonderwirkung. Die Eigenschaften stehen in `g_skill_attribs` (`Quelle/Overlays/OVL032.CPP`), sie sind dieselben wie in der Schicksalsklinge.
  - **Vorzeichen:** Ein positiver Zuschlag macht die Probe schwerer („+4“), ein negativer leichter („−4“).
  - **Ergebnis 0:** Die Abfragestellen sind nicht einheitlich. Die meisten verlangen ein Ergebnis über 0, viele Dungeon-Stellen, Schlösser, Truhen, Schätzen und alle Gruppenproben (`count_failed_skill`: Misserfolg erst unter 0) lassen schon 0 gelten. In den Tabellen steht dann „ab 0“ bzw. in der JSON-Datei `gelingt_ab: ">= 0"`. Das macht diese Proben um einen Punkt leichter.
  - **Probenlog:** In den Bugfix-Fassungen mit Probenlog erscheint jede Talentprobe als Zeile (Art 4, bei Summenproben danach die Würfe als Art 3).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Wer würfelt?

- **Im Code:** Jede Abfragestelle legt selbst fest, wer die Probe macht:
  - **Erster handlungsfähiger Held** (`get_first_active_hero`): alle Dungeon-Handler (Sinnesschärfe, Schlösser, Fallen), einige Reiseereignisse. Wer vorne steht, würfelt – nicht der beste.
  - **Bester bzw. schlechtester Held** (`Quelle/Overlays/OVL088.CPP:get_best_hero_skill`/`get_worst_hero_skill`): gewertet wird die Summe aus den drei Probe-Eigenschaften und dem TaW. Der beste Held sucht an den Kräuterstellen der Wege; der schlechteste ist an mehreren Stellen ohne jede Probe das Opfer (Nashorn, Steinschlag, Bär, Pfeil).
  - **Jeder Held einzeln:** Gruppenproben (`Quelle/Overlays/OVL203.C:count_failed_skill`) zählen die Misserfolge; meist reicht ein Misserfolg für die Folge.
  - **Vom Spieler gewählt:** Talent anwenden, Lager, Handel, einige Ereignisse; dabei markiert das Spiel oft den besten Helden vor (`Quelle/Overlays/OVL058.CPP:preselect_best_skill`).
  - **Schlösser und Truhen:** der Held, der die Dietriche trägt (ist er handlungsunfähig, ein zufälliger Held).
- **Deutung der KI:** Für Dungeons lohnt es sich, den besten Sinnesschärfe- und Schlösser-Helden an die **erste Stelle** zu setzen und die Dietriche ihm zu geben.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Steigern (`Quelle/Overlays/OVL087.CPP:Lvl::inc_skill`, `Lvl::inc_skill_auto`; `Quelle/Overlays/OVL086.CPP:Lvl::inc_points`)

- **Im Code:**
  - Pro Stufenanstieg bekommt jeder Held **20 Talentsteigerungsversuche** (Magier 15, `g_lvl_skill_incs`); nicht verbrauchte bleiben erhalten. Zauberkundige bekommen zusätzlich Zauberversuche (Hexe und Druide 25, Magier 40, Elfen 20); Hexe, Druide und Magier dürfen bis zu 5 davon zwischen Talenten und Zaubern umschichten.
  - Jeder Versuch kostet einen Punkt. Pro Stufe darf ein Talent höchstens so oft steigen, wie „Steig./Stufe“ angibt (Kampf und Intuition 1, Wissen 3, alle anderen 2). Nach **drei Fehlversuchen** in Folge ist das Talent für diesen Aufstieg gesperrt. Höchstwert 18.
  - Der Wurf ist **gleichverteilt**: bei TaW bis 10 eine Zahl von 2 bis 12, ab TaW 11 von 3 bis 18. Die Steigerung gelingt, wenn der TaW kleiner ist.
  - **Nahkampftalente:** `add_skill_value` verteilt eine Änderung halb auf Attacke, halb auf Parade, der ungerade Rest geht auf die Attacke. Ein Steigerungspunkt gibt darum **immer +1 Attacke und nie Parade**, auch im Profimodus gibt es keine Wahl (Fehler Nr. 371, ab Version 1.9 in WICHTIG behoben: von Hand wählt man Attacke oder Parade, die Automatik erhöht den niedrigeren Wert).
  - **Anfängermodus** (und Wahl „automatisch“): Das Spiel geht bis zu sechsmal die Liste des Heldentyps aus `BSKILLS.DAT` durch (25 Einträge, siehe unten) und steigert jedes Talent, das unter dem Zielwert liegt, bis zu einem Erfolg. Übrige Versuche gehen auf zufällige Talente 1–51 (Waffenlos nie). Im Original zählt das automatische Steigern die Erfolge nicht mit; die Grenze je Stufe gilt dort nicht, und nach einem Erfolg stehen schon zwei weitere Fehlversuche bis zur Sperre aus (**Fix 2 W**: Grenze und Zähler wie im Profimodus).

| TaW vorher | Chance pro Versuch |
|---:|---:|
| 1 oder weniger | 100 % |
| 2 | 91 % |
| 4 | 73 % |
| 6 | 55 % |
| 8 | 36 % |
| 10 | 18 % |
| 11 | 44 % |
| 13 | 31 % |
| 15 | 19 % |
| 17 | 6 % |
| 18 | 0 % |

Automatische Steigerung (`BSKILLS.DAT`, Reihenfolge der Liste; Zielwert in Klammern, ohne Angabe bis 18):

| Heldentyp | Talente |
|---|---|
| Gaukler | Akrobatik (11), Körperbeherrschung (11), Stichwaffen, Musizieren (11), Waffenlos, Wurfwaffen, Tanzen, Akrobatik, Klettern (11), Körperbeherrschung, Falschspiel, Geographie, Sprachen (11), Schleichen, Betören, Menschenkenntnis, Gassenwissen, Heilen Wunden, Gefahrensinn, Selbstbeherrschung, Musizieren, Reiten, Fesseln, Götter/Kulte, Lügen |
| Jäger | Schusswaffen, Speere, Fährtensuchen (11), Fährtensuchen, Waffenlos, Tierkunde (11), Wildnisleben (11), Orientierung (11), Pflanzenkunde, Schleichen (11), Körperbeherrschung, Verstecken, Selbstbeherrschung, Klettern, Hiebwaffen, Fesseln, Wildnisleben, Schwimmen, Tierkunde, Sinnesschärfe, Lesen (5), Gefahrensinn, Heilen Wunden, Abrichten, Schleichen |
| Krieger | Schwerter, Zweihänder, Waffenlos, Hiebwaffen, Selbstbeherrschung (11), Körperbeherrschung (11), Schusswaffen, Reiten (11), Heilen Wunden (11), Tierkunde (11), Kriegskunst, Wildnisleben (11), Speere, Orientierung (11), Wurfwaffen, Gefahrensinn (11), Lesen (5), Sinnesschärfe, Selbstbeherrschung, Stichwaffen, Geschichte, Götter/Kulte, Reiten, Heilen Wunden, Klettern |
| Streuner | Stichwaffen, Schleichen (11), Wurfwaffen, Taschendiebstahl (11), Waffenlos, Gassenwissen (11), Verstecken, Betören, Schleichen, Klettern (11), Schlösser (11), Gassenwissen, Körperbeherrschung, Feilschen, Taschendiebstahl, Gefahrensinn (11), Sinnesschärfe, Verstecken (11), Klettern, Heilen Wunden, Menschenkenntnis, Zechen, Schlösser, Gassenwissen, Lesen (5) |
| Thorwaler | Äxte, Hiebwaffen, Waffenlos, Klettern (11), Selbstbeherrschung (11), Schwimmen (11), Zechen (11), Orientierung (11), Körperbeherrschung (11), Schwerter, Wurfwaffen, Sinnesschärfe (11), Klettern, Zechen, Lesen (5), Geschichte, Schätzen, Fesseln, Geographie, Sprachen, Heilen Wunden, Musizieren, Gefahrensinn, Betören, Menschenkenntnis |
| Zwerg | Hiebwaffen, Zechen (11), Waffenlos, Klettern (11), Schätzen (11), Selbstbeherrschung (11), Schusswaffen, Klettern, Schätzen, Feilschen, Sinnesschärfe, Lesen (5), Wurfwaffen, Feilschen, Alchimie (11), Geschichte, Alte Sprachen, Falschspiel, Heilen Wunden, Schleichen, Heilen Gift, Gefahrensinn, Zechen, Verstecken, Fahrzeuge |
| Hexe | Stichwaffen, Heilen Wunden (11), Heilen Krankheiten (11), Waffenlos, Wurfwaffen, Pflanzenkunde (11), Alchimie (11), Heilen Wunden, Heilen Gift (11), Betören (11), Lesen (5), Menschenkenntnis, Schleichen, Magiekunde, Speere, Sinnesschärfe, Gefahrensinn, Verstecken, Musizieren, Schwimmen, Wildnisleben, Heilen Krankheiten, Betören, Pflanzenkunde, Tierkunde |
| Druide | Stichwaffen, Pflanzenkunde (11), Hiebwaffen, Magiekunde (11), Waffenlos, Alchimie (11), Lügen, Pflanzenkunde, Tierkunde (11), Wildnisleben, Fährtensuchen, Selbstbeherrschung, Heilen Wunden, Sinnesschärfe, Heilen Krankheiten (11), Heilen Gift, Alchimie, Schleichen, Schwimmen, Geschichte, Alte Sprachen, Abrichten, Orientierung, Heilen Krankheiten, Lesen (5) |
| Magier | Speere, Magiekunde (11), Stichwaffen, Alchimie (11), Alte Sprachen (11), Magiekunde, Alchimie, Pflanzenkunde (11), Sprachen (11), Wurfwaffen, Geschichte, Heilen Gift (11), Sinnesschärfe, Heilen Wunden, Gefahrensinn, Götter/Kulte, Schätzen, Alte Sprachen, Pflanzenkunde, Lesen, Sprachen, Schleichen, Heilen Gift, Lügen, Tierkunde |
| Auelf | Schusswaffen, Stichwaffen, Schwerter, Musizieren (11), Wildnisleben (11), Schleichen, Betören (11), Tierkunde (11), Pflanzenkunde, Körperbeherrschung, Lesen (5), Schwimmen, Heilen Wunden, Tanzen, Selbstbeherrschung (11), Waffenlos, Sinnesschärfe (11), Lügen, Verstecken, Musizieren, Wildnisleben, Abrichten, Sinnesschärfe, Magiekunde, Sprachen |
| Firnelf | Hiebwaffen, Fährtensuchen (11), Wildnisleben (11), Wurfwaffen, Stichwaffen, Wildnisleben, Waffenlos, Tierkunde (11), Fährtensuchen, Selbstbeherrschung (11), Körperbeherrschung (11), Musizieren (11), Schleichen, Klettern, Schwimmen, Orientierung, Heilen Wunden, Lesen (5), Tierkunde, Selbstbeherrschung, Verstecken, Schusswaffen, Fesseln, Körperbeherrschung, Sprachen |
| Waldelf | Schusswaffen, Stichwaffen, Wildnisleben (11), Fährtensuchen (11), Waffenlos, Fährtensuchen, Wildnisleben, Tierkunde (11), Pflanzenkunde (11), Musizieren, Sinnesschärfe, Speere, Schleichen (11), Selbstbeherrschung (11), Körperbeherrschung (11), Klettern, Schwimmen, Lesen (5), Tierkunde, Pflanzenkunde, Heilen Wunden, Körperbeherrschung, Klettern, Schleichen, Betören |

- **Deutung der KI:** Der Schritt von 10 auf 11 ist der schwerste (18 %). Waffentalente zu steigern bringt nur Attacke.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Talent anwenden (`Quelle/Overlays/OVL006.CPP:use_skill`, `select_skill`)

- **Im Code:** Über das Talentmenü lassen sich nur wenige Talente direkt anwenden, der Zuschlag ist immer 0:

| Ort | Talente |
|---|---|
| überall | Heilen Gift, Heilen Krankheiten, Heilen Wunden |
| Heldenbogen | zusätzlich Schätzen |
| Schenke, nur bei Andrang (zufällig nach Tageszeit und Schenke) | zusätzlich Akrobatik, Falschspiel, Taschendiebstahl, Musizieren, Tanzen |
| Lager (Wildnis, Stadt, Dungeon), Herberge | zusätzlich Alchimie |
| Laden | zusätzlich Taschendiebstahl (Marktstand auch Akrobatik) |

  Akrobatik, Musizieren und Tanzen sind danach je 8 Stunden gesperrt. Misslingen Falschspiel oder Taschendiebstahl, gibt es Hausverbot (Schenke bzw. Laden). In der Herberge (`Quelle/Overlays/OVL179.CPP:inn_apply_skill`) gäbe ein Rückgabewert −1 Hausverbot; dort ist aber kein Talent wählbar, das ihn liefert (laut Code ohne Wirkung).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Wildlager: Wasser, Nahrung, Kräuter (`Quelle/Overlays/OVL071.CPP:Camp::find_food`, `Camp::gather_herbs`)

- **Im Code:**
  - **Wasser und Nahrung:** Ein gewählter (oder für die Rast eingeteilter) Held macht erst eine Wildnisleben-Probe (Wasser für alle), dann eine Fährtensuchen-Probe (kein Hunger, 1–4 Proviantpakete). Höchstens zwei Suchen je Lager. Zuschlag = 5 (`g_camp_food_mod`) + Jahreszeit + Gelände des Weges. Bei Regen gibt es Wasser ohne Probe (8 % Dumpfschädel); Efferd- bzw. Firun-Wunder ersetzen die jeweilige Probe.
  - **Kräuter:** Der Held sucht 1–6 Stunden (bis zum Abend). Für jedes Kraut wird erst die Fundchance gewürfelt, dann Pflanzenkunde mit Krautzuschlag − (Stunden − 1) + Jahreszeit + Gelände. Grundzuschlag 0 (`g_camp_herb_mod`). Ein „Ortskraut“ (`g_loc_herb`, +10 % Fundchance, +1 Höchstzahl) wird im Code nie gesetzt.
  - Ein „guter Lagerplatz“ (Wert 99, Zuschlag +99) wird im Code ebenfalls nie gesetzt.
  - Fix 370 W: Eingeteilte Rastaufträge setzten im Original den Merker falsch (1 + 1 = 0), so dass Helden mehrfach suchen konnten.

|  | Winter | Frühling | Sommer | Herbst |
|---|---|---|---|---|
| Wasser | −9 | +3 | +10 | +3 |
| Nahrung | +10 | +5 | +10 | +5 |
| Kräuter | +20 | +5 | +12 | +10 |

Geländezuschläge (Gelände des aktuellen bzw. letzten Weges, `g_camp_*_weather`, liegt auf `Travel.terrain`):

|  | Steppe | Wald | Flussau | Sumpf | Gebirge | Bergtal |
|---|---|---|---|---|---|---|
| Wasser | −2 | −2 | −15 | +5 | ±0 | −3 |
| Nahrung | −2 | ±0 | −7 | +5 | +6 | +2 |
| Kräuter | +5 | +2 | ±0 | +10 | +8 | +5 |

Kräuter (`g_gather_herbs_table`):

| Kraut | Fundchance | höchstens | Zuschlag |
|---|---:|---:|---:|
| Alraune | 5 % | 1 | +15 |
| Belmart | 12 % | 3 | +8 |
| Donfstengel | 10 % | 2 | +9 |
| Gulmond | 15 % | 3 | +8 |
| Jorugawurzel | 15 % | 1 | +10 |
| Kairanhalm | 1 % | 1 | +18 |
| Shurinknolle | 12 % | 2 | +8 |
| Tarnele | 45 % | 5 | +4 |
| Thonnysblüte | 3 % | 1 | +15 |
| Vierblättrige Einbeere | 40 % | 4 | +8 |
| Wirselkraut | 30 % | 2 | +4 |
| Eitriger Krötenschemel | 20 % | 2 | +4 |

- **Deutung der KI:** Die Jahreszeit- und Geländezuschläge sind hoch; im Winter ist Wasser leicht, Kräuter fast unmöglich. Die Namen der Tabellen im Quelltext sprechen von „Wetter“, gemeint ist das Gelände.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Kräuterstellen an den Wegen

- **Im Code:** An zwölf Wegen gibt es eine feste Kräuterstelle. Der beste Pflanzenkundige würfelt mit Zuschlag Zähler × 3 + 5; der Zähler (`g_routes[Weg].event`, Startwert 1, also +8) steigt bei jedem Vorbeikommen, die Stelle wird also mit jedem Besuch schwerer (bis 40, dann +125).
  - Wege 63, 84, 127 und 140 lesen für die Probe den Zähler von **Weg 3**, zählen aber ihren eigenen hoch. Solange man Weg 3 nicht benutzt, bleiben sie immer gleich leicht. Für diese vier Stellen gibt es **keinen Fix** (Weg 201: Fix 63 WX, Weg 165: Fix 45 WX mit demselben Muster über Weg 153).
  - Wege 153 und 185 zählen bis 41. Der Zuschlag 41 × 3 + 5 = 128 passt nicht in das Byte des Zuschlags; ab dem 41. Besuch schwankt die Probe je nach TaW zwischen fast sicher und unmöglich (dasselbe Muster wie Fix 101 A an Weg 41 und Fix 119 W an Weg 36; für 153 und 185 **kein Fix**).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Feilschen (`Quelle/Overlays/OVL074.CPP:bargain`)

- **Im Code:** Beim Einkauf im Laden, beim fahrenden Händler und bei der Reparatur beim Schmied würfelt ein gewählter Held (Vorauswahl: bester). Zuschlag:
  - Anzahl verschiedener Waren: 1 → +2, 2 → +1, 3–4 → 0, 5–8 → −1, ab 9 → −2 (Schmied: immer 1 → +2)
  - Gesamtpreis in Hellern: unter 100 → +2, unter 500 → +1, unter 1000 → 0, unter 2000 → −1, sonst −2
  - immer +1 (Prozentanteil 0 / 5 + 1)
  - **Das Ergebnis der Probe ist der Rabatt in Prozent**, begrenzt auf 0 bis 30. Ein Patzer (zwei Zwanzigen) gibt Hausverbot.
- **Deutung der KI:** Anders als in der Schicksalsklinge zählt jeder Punkt Überschuss direkt als Rabatt; ein guter Feilscher spart bis 30 %.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Heilkunde und Alchimie (`Quelle/Overlays/OVL090.CPP`, `Quelle/Overlays/OVL074.CPP:do_alchemy`)

- **Im Code:** Zuschläge der zweiten Heilprobe (`g_poison_prices`, `g_disease_prices`, jeweils noch −5):

| Gift | Zuschlag | Krankheit | Zuschlag |
|---|---|---|---|
| Shurinknolle | +6 | Wundfieber | +6 (nicht heilbar mit Talent) |
| Arax | +5 | Dumpfschädel | +4 |
| Angstgift | +4 | Blaue Keuche | +9 (nicht heilbar mit Talent) |
| Schlafgift | +5 | Paralyse | +8 |
| Goldleim | +5 | Schlachtfeldfieber | +8 |
| Krötenschemel | +4 | Frostschäden | +7 |
| Lotusgift | +10 | Tollwut | +10 |
| Kukris | +12 |  |  |
| Bannstaub | +15 |  |  |

Alchimie-Rezepte (`g_recipes`, Zuschlag der Alchimie-Probe und AE-Kosten):

| Rezept für | Zuschlag | AE |
|---|---:|---:|
| Expurgicum | +8 | 0 |
| Vomicum | +5 | 0 |
| Gegengift | +5 | 10 |
| Hylailer Feuer | +5 | 0 |
| Kraftelixier | +8 | 15 |
| Mutelixier | +7 | 12 |
| Zaubertrank | +8 | 7 |
| Heiltrank | +2 | 5 |
| Starker Heiltrank | +5 | 12 |
| Schlaftrunk | +2 | 2 |
| Starker Zaubertrank | +12 | 15 |
| Miasthmaticum | +6 | 0 |
| Wunderkur | +10 | 25 |
| Geldscheißer | +15 | 40 |

  Beim Geldscheißer entfernt ein Erfolg den Helden mit der höchsten Goldgier aus der Gruppe (Fix 363 W: nicht den letzten Helden).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Schlösser und Truhen (`Quelle/Overlays/OVL108.CPP:Lock::pick`, `Quelle/Overlays/OVL078.CPP:Chest::pick`)

- **Im Code:** Zuschlag der Schlösser-Probe nach Schlossart (`g_lock_types`) bzw. Truhenart (`g_chest_types`), gleiche Werte: Art 0: ±0, 1: +3, 2: +6, 3: +4, 4: +8, 5: +12, 6: +5, 7: +10, 8: +15, 9: +6, 10: +10, 11: +18, 12: +30, 13–15: +99 (praktisch unmöglich); Truhenart 16: +157. Mit Claudibus versiegelte Schlösser haben doppelte Werte. Nach einem Fehlschlag kann eine Jähzorn-Probe des Helden eine Falle auslösen (W3 bis W9 LE).
- **Status:** im Code geprüft, im Spiel unbestätigt

### Lärm in der Orkfestung (Dungeons 6–8)

- **Im Code:** Auf vielen Feldern würfelt jeder Held Schleichen; die Misserfolge erhöhen einen Lärmzähler (`g_dng06_noise`, `g_dng07_noise`). Nach jeder Erhöhung steht nur ein leerer Aufruf (`blut_nop`). Die Prüfung `blut_noise_check` (W100 < Lärm → Lärm 100) wird nur an wenigen anderen Stellen aufgerufen, und den Wert 100 liest danach keine Stelle im Code. Wirkung haben nur die Felder mit direktem Kampf (Dungeon 6 (27,4) und (14,17), Dungeon 8 Blick in die Halle) und die Steinschläge.
- **Deutung der KI:** Sieht so aus, als sei eine Alarm-Mechanik geplant und nicht fertig geworden. Die Lärmfelder sind laut Code folgenlos. Unklar, weil nicht im Spiel geprüft.
- **Status:** im Code geprüft, Deutung unklar

### Was Talentwerte verändert

- **Im Code:**

| Quelle | Talent | Wirkung |
|---|---|---|
| Kristallkugel (im Gepäck) | Gefahrensinn | +2 je Kugel |
| Sichel (im Gepäck) | Pflanzenkunde | +3 je Sichel |
| Gegenstand 340, Schwert mit reich verziertem Griff (im Gepäck) | Schleichen | −1 bei jeder Abfrage |
| Atmonblüte (gegessen) | alle 10 Körpertalente | +2 für 5 Stunden (Fix 369 W: Kräuterwirkungen verfallen sonst teils nicht) |
| Zauber Adleraug und Luchsenohr | Sinnesschärfe | +7 für 6 Minuten |
| Zauber Scharfes Auge | Schusswaffen, Wurfwaffen | +5 für 45 Zeittakte |
| Zauber Silentium | Schleichen (ganze Gruppe) | +10 für 5 Minuten |
| Rondra-Wunder | Schwerter (+ Schwert-Attacke) | +1 für 3 Tage |
| Efferd-Wunder | Schwimmen | +2 für 4 Tage |
| Phex-Wunder | Taschendiebstahl und Schlösser, oder Feilschen | +1 für 3 Tage |
| Rahja-Wunder | Tanzen und Betören | +2 für 7 Tage, oder +1 dauerhaft |
| Reiseereignis Weg 66 (Bärenjunges) | Tierkunde | +2 dauerhaft |
| Reiseereignis Weg 143 (Luchse) | Tierkunde | +1 dauerhaft |

- **Status:** im Code geprüft, im Spiel unbestätigt

### Talente ohne jede Abfrage

- **Im Code:** Waffenlos, Hiebwaffen, Stichwaffen, Schwerter, Äxte, Speere, Zweihänder, Reiten, Selbstbeherrschung, Verstecken, Bekehren, Betören, Lügen, Menschenkenntnis, Fesseln, Geographie, Geschichte, Kriegskunst, Lesen, Magiekunde, Abrichten werden nirgends mit einer Probe geprüft. Die sieben Nahkampftalente wirken nur über die Attackepunkte beim Steigern; Verstecken wählt nur einmal das Opfer eines Pfeils aus; Tanzen wird nur mit Fix 214 geprüft.
- **Deutung der KI:** Steigerungspunkte in diesen Talenten sind im Spiel verschenkt, mit Ausnahme der Nahkampftalente.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Auffälligkeiten ohne Fix

- **Im Code:**
  - Kräuterstellen Wege 63, 84, 127, 140 (Zähler von Weg 3) und Wege 153, 185 (Byte-Überlauf), siehe oben.
  - Lowangen, Einbruch ins Schauhaus (`Quelle/Overlays/OVL184.CPP:Ev::count_sneak_fails`): nur die Ergebnisse 0 (+1 Lärm) und −1 (sofort ertappt) zählen; deutlichere Misserfolge (−2 und schlechter, auch Patzer) gelten als leise. Vermutlich ein Originalfehler.
  - Lowangen, Straßengespräch (`Quelle/Overlays/OVL101.CPP:talk_format`): misslingt Gassenwissen, werden die Gegner weniger (Hälfte + 1). Unklar, ob vertauscht.
  - Orkgefängnis, Schacht: die zweite Kletterprobe endet bei Gelingen und Misslingen im Fehlschlag.
  - Orkfestung: Lärmfelder ohne Wirkung; zwei Lärmfelder sind unerreichbare Doppel ((9,15) in Dungeon 7, (19,8) in Dungeon 8).
  - Heilen Wunden würfelt zweimal (Nr. 117): als Fehler erfasst, im Patch nicht geändert. Steigern von Kampftalenten gibt nur Attacke (Nr. 371): ab Version 1.9 in WICHTIG behoben.
- **Status:** im Code geprüft, im Spiel unbestätigt

---

## 2. Übersichtstabelle aller 52 Talente

„Proben“ zählt die Stellen im Quelltext, an denen eine Talentprobe gewürfelt wird (eine Stelle kann im Spiel mehrfach vorkommen). Stellen, an denen das Talent nur zur Wahl eines Helden dient, zählen nicht mit.

| ID | Talent | Gruppe | Probe | Steig./Stufe | Proben | Wo |
|---:|---|---|---|---:|---:|---|
| 0 | [Waffenlos](#talent-0) | Kampf | keine | 1 | 0 | – |
| 1 | [Hiebwaffen](#talent-1) | Kampf | keine | 1 | 0 | – |
| 2 | [Stichwaffen](#talent-2) | Kampf | keine | 1 | 0 | – |
| 3 | [Schwerter](#talent-3) | Kampf | keine | 1 | 0 | – |
| 4 | [Äxte](#talent-4) | Kampf | keine | 1 | 0 | – |
| 5 | [Speere](#talent-5) | Kampf | keine | 1 | 0 | – |
| 6 | [Zweihänder](#talent-6) | Kampf | keine | 1 | 0 | – |
| 7 | [Schusswaffen](#talent-7) | Kampf | Fernkampf | 1 | 2 | Kampf, Reiseereignis |
| 8 | [Wurfwaffen](#talent-8) | Kampf | Fernkampf | 1 | 2 | Kampf, Reiseereignis |
| 9 | [Akrobatik](#talent-9) | Körper | MU / GE / KK | 2 | 1 | Talent anwenden, Reiseereignis |
| 10 | [Klettern](#talent-10) | Körper | MU / GE / KK | 2 | 3 | Reiseereignis, Dungeon |
| 11 | [Körperbeherrschung](#talent-11) | Körper | MU / IN / GE | 2 | 2 | Dungeon, Reiseereignis |
| 12 | [Reiten](#talent-12) | Körper | CH / GE / KK | 2 | 0 | – |
| 13 | [Schleichen](#talent-13) | Körper | MU / IN / GE | 2 | 42 | Reiseereignis, Stadt, Dungeon |
| 14 | [Schwimmen](#talent-14) | Körper | MU / GE / KK | 2 | 3 | Dungeon, Stadt |
| 15 | [Selbstbeherrschung](#talent-15) | Körper | MU / KK / KK | 2 | 0 | – |
| 16 | [Tanzen](#talent-16) | Körper | MU / IN / GE | 2 | 1 | Talent anwenden |
| 17 | [Verstecken](#talent-17) | Körper | CH / GE / GE | 2 | 0 | Ortsereignis der Reisekarte |
| 18 | [Zechen](#talent-18) | Körper | KL / IN / KK | 2 | 1 | Schenke, Ortsereignis der Reisekarte |
| 19 | [Bekehren](#talent-19) | Gesellschaft | KL / IN / CH | 2 | 0 | – |
| 20 | [Betören](#talent-20) | Gesellschaft | IN / CH / CH | 2 | 0 | – |
| 21 | [Feilschen](#talent-21) | Gesellschaft | MU / KL / CH | 2 | 3 | Handel |
| 22 | [Gassenwissen](#talent-22) | Gesellschaft | KL / IN / CH | 2 | 2 | Stadt |
| 23 | [Lügen](#talent-23) | Gesellschaft | MU / IN / CH | 2 | 0 | – |
| 24 | [Menschenkenntnis](#talent-24) | Gesellschaft | KL / IN / CH | 2 | 0 | – |
| 25 | [Schätzen](#talent-25) | Gesellschaft | KL / IN / IN | 2 | 1 | Talent anwenden |
| 26 | [Fährtensuchen](#talent-26) | Natur | KL / IN / GE | 2 | 1 | Wildlager |
| 27 | [Fesseln](#talent-27) | Natur | FF / GE / KK | 2 | 0 | – |
| 28 | [Orientierung](#talent-28) | Natur | KL / IN / FF | 2 | 1 | Reiseereignis |
| 29 | [Pflanzenkunde](#talent-29) | Natur | KL / IN / IN | 2 | 14 | Wildlager, Reiseereignis, Dungeon, Gegenstand |
| 30 | [Tierkunde](#talent-30) | Natur | MU / KL / IN | 2 | 1 | Dungeon, Reiseereignis |
| 31 | [Wildnisleben](#talent-31) | Natur | IN / FF / GE | 2 | 2 | Wildlager, Reiseereignis |
| 32 | [Alchimie](#talent-32) | Wissen | MU / KL / FF | 3 | 1 | Talent anwenden |
| 33 | [Alte Sprachen](#talent-33) | Wissen | KL / KL / IN | 3 | 1 | Dungeon |
| 34 | [Geographie](#talent-34) | Wissen | KL / KL / IN | 3 | 0 | – |
| 35 | [Geschichte](#talent-35) | Wissen | KL / KL / IN | 3 | 0 | – |
| 36 | [Götter/Kulte](#talent-36) | Wissen | KL / IN / CH | 3 | 2 | Stadt, Dungeon |
| 37 | [Kriegskunst](#talent-37) | Wissen | MU / KL / CH | 3 | 0 | – |
| 38 | [Lesen](#talent-38) | Wissen | KL / KL / FF | 3 | 0 | – |
| 39 | [Magiekunde](#talent-39) | Wissen | KL / KL / FF | 3 | 0 | – |
| 40 | [Sprachen](#talent-40) | Wissen | KL / IN / CH | 3 | 2 | Gegenstand |
| 41 | [Abrichten](#talent-41) | Handwerk | MU / IN / CH | 2 | 0 | – |
| 42 | [Fahrzeuge](#talent-42) | Handwerk | IN / CH / FF | 2 | 2 | Reiseereignis |
| 43 | [Falschspiel](#talent-43) | Handwerk | MU / CH / FF | 2 | 1 | Talent anwenden |
| 44 | [Heilen Gift](#talent-44) | Handwerk | MU / KL / IN | 2 | 3 | Talent anwenden |
| 45 | [Heilen Krankheiten](#talent-45) | Handwerk | MU / KL / CH | 2 | 3 | Talent anwenden, Krankheit |
| 46 | [Heilen Wunden](#talent-46) | Handwerk | KL / CH / FF | 2 | 2 | Talent anwenden |
| 47 | [Musizieren](#talent-47) | Handwerk | KL / IN / FF | 2 | 2 | Talent anwenden, Dungeon |
| 48 | [Schlösser](#talent-48) | Handwerk | IN / FF / FF | 2 | 9 | Türen, Truhen, Stadt, Dungeon |
| 49 | [Taschendiebstahl](#talent-49) | Handwerk | MU / IN / FF | 2 | 1 | Talent anwenden |
| 50 | [Gefahrensinn](#talent-50) | Intuition | KL / IN / IN | 1 | 1 | Reiseereignis, Gegenstand |
| 51 | [Sinnesschärfe](#talent-51) | Intuition | KL / IN / IN | 1 | 35 | Dungeon, Reiseereignis, Zauber |

---

## 3. Alle 52 Talente im Detail

### Gruppe Kampf

<a id="talent-0"></a>
#### 0. Waffenlos

- **Konstante:** `TA_WAFFENLOS` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt.
- **Deutung der KI:** Nahkampftalent: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-1"></a>
#### 1. Hiebwaffen

- **Konstante:** `TA_HIEBWAFFEN` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt.
- **Deutung der KI:** Nahkampftalent: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-2"></a>
#### 2. Stichwaffen

- **Konstante:** `TA_STICHWAFFEN` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt.
- **Deutung der KI:** Nahkampftalent: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-3"></a>
#### 3. Schwerter

- **Konstante:** `TA_SCHWERTER` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt. Rondra-Wunder: +1 Schwerter und +1 Schwert-Attacke für 3 Tage.
- **Deutung der KI:** Wie alle Nahkampftalente: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-4"></a>
#### 4. Äxte

- **Konstante:** `TA_AEXTE` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt.
- **Deutung der KI:** Nahkampftalent: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-5"></a>
#### 5. Speere

- **Konstante:** `TA_SPEERE` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt.
- **Deutung der KI:** Nahkampftalent: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-6"></a>
#### 6. Zweihänder

- **Konstante:** `TA_ZWEIHAENDER` · **Probe:** keine (Nahkampftalent) · **Steigerungen je Stufe:** 1 · **Proben im Code:** 0
- **Im Code:** Keine Talentprobe: test_skill() gibt für Nahkampftalente sofort 0 zurück. Beim Steigern geht jeder gelungene Punkt auf die Attacke dieser Waffenart (siehe Steigern), die Parade steigt dabei nie. Wird im Quelltext nirgends abgefragt.
- **Deutung der KI:** Nahkampftalent: zählt nur über den Attackepunkt beim Steigern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-7"></a>
#### 7. Schusswaffen

- **Konstante:** `TA_SCHUSSWAFFEN` · **Probe:** Fernkampf · **Steigerungen je Stufe:** 1 · **Proben im Code:** 2
- **Im Code:** Fernkampfprobe (siehe Abschnitt 1). Im Kampf ist das Talent der Waffe maßgeblich (Untertyp der Waffe: Wurfwaffe oder Schusswaffe). Zauber Scharfes Auge: +5 für 45 Zeittakte. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Kampf | Fernkampfangriff eines Helden (Schuss- bzw. Wurfwaffe nach Waffenart) | Waffenzuschlag + 2 × Entfernungsstufe − 2 × Zielgröße | der Schütze | Gelingen: Schaden + Entfernungsbonus der Waffe; Misslingen: kein Schaden | `Quelle/Overlays/OVL079.CPP:hero_attack_damage` |
| Reiseereignis | Rehjagd (deer_hunt) auf den Wegen 64, 87 und 141, nach gelungenem Schleichen; mit Bogen oder Armbrust | +10 | vom Spieler gewählter Jäger (Vorauswahl nach Schleichen + Schusswaffen) | Pfeil bzw. Bolzen geht verloren; Gelingen: Reh erlegt, 2 Stunden, Proviant | `Quelle/Overlays/OVL163.CPP:deer_hunt` |
| Reiseereignis | Steppenrinder, Wege 83 und 136 (Ereignis 2): aus sicherer Entfernung schießen | keine Probe | bester Held der Gruppe (Summe) | keine Probe: der Held mit der höchsten Summe aus Eigenschaften und TaW wird im Text genannt; Erfolg hängt nur an Bogen/Armbrust und Munition | `Quelle/Overlays/OVL118.CPP:tevent_083` |
| Reiseereignis | Steppenrinder, Weg 136 | keine Probe | bester Held der Gruppe (Summe) | wie Weg 83 | `Quelle/Overlays/OVL120.CPP:tevent_136` |

- **Deutung der KI:** Wichtig für jeden Fernkämpfer, im Kampf bei jedem Schuss gewürfelt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-8"></a>
#### 8. Wurfwaffen

- **Konstante:** `TA_WURFWAFFEN` · **Probe:** Fernkampf · **Steigerungen je Stufe:** 1 · **Proben im Code:** 2
- **Im Code:** Fernkampfprobe wie Schusswaffen. Zauber Scharfes Auge: +5 für 45 Zeittakte. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Kampf | Fernkampfangriff eines Helden (Schuss- bzw. Wurfwaffe nach Waffenart) | Waffenzuschlag + 2 × Entfernungsstufe − 2 × Zielgröße | der Schütze | Gelingen: Schaden + Entfernungsbonus der Waffe; Misslingen: kein Schaden | `Quelle/Overlays/OVL079.CPP:hero_attack_damage` |
| Reiseereignis | Rehjagd (deer_hunt) auf den Wegen 64, 87 und 141, nach gelungenem Schleichen; mit Speer | +10 | vom Spieler gewählter Jäger | Gelingen: Reh erlegt, 2 Stunden, Proviant | `Quelle/Overlays/OVL163.CPP:deer_hunt` |

- **Deutung der KI:** Wichtig für jeden Werfer, im Kampf bei jedem Wurf gewürfelt.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Körper

<a id="talent-9"></a>
#### 9. Akrobatik

- **Konstante:** `TA_AKROBATIK` · **Probe:** MU / GE / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Atmonblüte: +2 für 5 Stunden. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Schenke (nur bei Andrang) oder Marktstand | ±0 | vom Spieler gewählter Held | Gelingen: 10–200 Heller; Misslingen: nichts; danach 8 Stunden gesperrt | `Quelle/Overlays/OVL006.CPP:skill_acrobatics` |
| Reiseereignis | Weg 31: Warzennashorn angreifen | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: der ungeschickteste Held nimmt 3W6 + 2 − RS Schaden, mindestens 5 (Fix 119 W: ein Wurf statt zwei) | `Quelle/Overlays/OVL114.CPP:tevent_031` |

- **Deutung der KI:** Nur als Geldquelle in der Schenke von Nutzen.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-10"></a>
#### 10. Klettern

- **Konstante:** `TA_KLETTERN` · **Probe:** MU / GE / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 3
- **Im Code:** Atmonblüte: +2 für 5 Stunden. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Reiseereignis | Weg 257: Steilwand im Gebirge | W20 − 5 × Absturzzähler | schlechtester Held der Gruppe (Summe) | Misslingen: Absturz. Angeseilt: Held überlebt, verliert linke Hand, zu 40 % rechte Hand, Wasserschlauch und zwei Rucksackplätze; nicht angeseilt: Held tot und aus der Gruppe. Jeder Absturz erhöht den Zähler (bis 40), die Probe wird danach leichter | `Quelle/Overlays/OVL124.CPP:tevent_257` |
| Dungeon 7: Orkgefängnis | Schacht in der Decke (30,24), hinaufklettern | +8 | jeder Held einzeln | Alle gelingen: Ausbruch nach Dungeon 8 (Gruppe für einige Zeit geschwächt) | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Schacht in der Decke, zweite Probe nach Misslingen der ersten | +2 | jeder Held einzeln | Gelingt sie allen: alle stürzen (1–3 LE); misslingt sie einem: erster Held rutscht ab (2 LE), dann alle 1–3 LE. Beide Ausgänge sind Fehlschläge (Logik wirkt vertauscht, unklar) | `Quelle/Overlays/OVL264.CPP:dng07_handler` |

- **Deutung der KI:** Selten, aber an Weg 257 lebensgefährlich (ohne Seil tödlich). Anseilen lohnt sich.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-11"></a>
#### 11. Körperbeherrschung

- **Konstante:** `TA_KOERPERBEHERRSCHUNG` · **Probe:** MU / IN / GE · **Steigerungen je Stufe:** 2 · **Proben im Code:** 2
- **Im Code:** Atmonblüte: +2 für 5 Stunden. Die Vorauswahl „gewandtester Held“ (preselect_agile_hero) rechnet mit Körperbeherrschung, MU und GE. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Dungeon 10: Zwergenbinge | Ring aus der glühenden Kohle greifen (Kohlebecken) | ±0 | Held, der den Ring entdeckt hat, bei weiteren Versuchen vom Spieler gewählt (Vorauswahl: gewandtester Held) | Misslingen: 2–3 LE; danach MU-Probe +4 und GE-Probe +4 (Erfolg: Asthenilring; Fix 361 W bei vollem Gepäck) | `Quelle/Overlays/OVL060.CPP:dng10_grab_ring` |
| Dungeon 1: Gewölbe unter Tjolmar | Schlüssel aus dem Dornenbaum nehmen | +10 | vom Spieler gewählter Held (Vorauswahl: bester) | Misslingen: Gift (Arax) und 3 LE; den Flammenschlüssel gibt es in beiden Fällen | `Quelle/Overlays/OVL132.CPP:dng01_thorn_tree` |
| Reiseereignis | Weg 110: alter Stollen | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: der ungeschickteste Held löst den Einsturz aus (1 bzw. 3 Stunden Graben) | `Quelle/Overlays/OVL119.CPP:tevent_110` |
| Reiseereignis | Weg 198: Bär | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: bei Flucht stolpert der ungeschickteste Held (4 LE), im Kampf trifft ihn der Bär | `Quelle/Overlays/OVL123.CPP:tevent_198` |

- **Deutung der KI:** Selten gebraucht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-12"></a>
#### 12. Reiten

- **Konstante:** `TA_REITEN` · **Probe:** CH / GE / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft. Nur die Atmonblüte verändert den Wert (+2 für 5 Stunden).
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-13"></a>
#### 13. Schleichen

- **Konstante:** `TA_SCHLEICHEN` · **Probe:** MU / IN / GE · **Steigerungen je Stufe:** 2 · **Proben im Code:** 42
- **Im Code:** Atmonblüte +2 (5 Stunden), Zauber Silentium +10 für die ganze Gruppe (450 Zeittakte = 5 Minuten). Trägt ein Held den Gegenstand 340 (Schwert mit reich verziertem Griff), zählt sein Schleichen bei jeder Abfrage 1 Punkt weniger (get_skill_value). Die Lärmfelder der Orkfestung siehe Abschnitt 1. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Reiseereignis | Rehjagd (deer_hunt) auf den Wegen 64, 87 und 141 | +8 | vom Spieler gewählter Jäger | Misslingen: Reh flieht; Gelingen: Schuss bzw. Wurf mit +10 | `Quelle/Overlays/OVL163.CPP:deer_hunt` |
| Reiseereignis | Weg 193: Lager der Bewaffneten belauschen | RS × 2 + 5 | vom Spieler gewählter Held (Vorauswahl: bester) | Gelingen (ab 0): Gespräch belauscht; Misslingen: entdeckt | `Quelle/Overlays/OVL123.CPP:tevent_193` |
| Reiseereignis | Weg 246: großes Orklager leise passieren | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: der schlechteste Schleicher wird im Text genannt, die Gruppe kommt immer vorbei | `Quelle/Overlays/OVL124.CPP:tevent_246` |
| Stadt: Lowangen | Einbruch ins Schauhaus, Halle (nachts) | ±0 | jeder handlungsfähige Held | Ergebnis 0: +1 Lärmpunkt, Ergebnis −1: sofort 99 Lärmpunkte (ertappt); andere Misserfolge zählen nicht (siehe Besonderheiten); ab 5 Lärmpunkten ertappt | `Quelle/Overlays/OVL184.CPP:Ev::count_sneak_fails` |
| Stadt: Lowangen | Einbruch ins Schauhaus, Holztreppe | +4 | jeder handlungsfähige Held | wie in der Halle | `Quelle/Overlays/OVL184.CPP:Ev::count_sneak_fails` |
| Stadt: Lowangen | Verfolgung des Gavron, letzte Etappe | +2 | jeder handlungsfähige Held | Misslingen bei allen oder mehr als zwei Helden: Gavron bemerkt Euch, Verfolgung vorbei | `Quelle/Overlays/OVL185.CPP:Ev::gavron_chase` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Schreibtisch schon durchsucht | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: Nörgel-Text des schlechtesten Schleichers | `Quelle/Overlays/OVL131.CPP:dng03_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (27,4), (28,4), (27,5), (28,5) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1; einmalig Kampf gegen Orks, wenn einer misslingt) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (21,5) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (4,4) | +1 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (11,5) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (15,5) | +1 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (18,9) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×3) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (19,23) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×3) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (22,25) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (20,27) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (24,26), (24,27), (25,25), (25,26) | +1 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (11,20) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×5) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Lärmfeld (14,17) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (+3; einmalig Kampf gegen Orks, wenn einer misslingt) | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Steinschlag (3,7), (7,9), (3,12) (nur bei mehr als 3 Helden) | −5 | jeder Held einzeln | misslingt einem: Steinschlag, 1–3 LE für alle (nach misslungener GE-Probe 5–10), einmalig | `Quelle/Overlays/OVL262.CPP:blut_rockfall` |
| Dungeon 6: Orkfestung, Ebene 1 | Steinschlag (3,10), (6,12) (nur bei mehr als 1 Held) | −1 | jeder Held einzeln | misslingt einem: Steinschlag, 2–5 LE für alle (nach misslungener GE-Probe 8–12), einmalig | `Quelle/Overlays/OVL262.CPP:blut_rockfall` |
| Dungeon 7: Orkgefängnis | Lärmfeld (16,13), (18,13), (20,13), (3,7), (3,23) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Lärmfeld (7,27) | −2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Lärmfeld (11,15), (9,15) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×3) | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Lärmfeld (10,15) | +4 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×10; das Feld (9,15) steht auch hier, wird aber schon im Zweig davor behandelt) | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Steinschlag (22,22) (nur bei mehr als 3 Helden) | −4 | jeder Held einzeln | misslingt einem: Steinschlag, 1–3 LE für alle (nach misslungener GE-Probe 5–10), einmalig | `Quelle/Overlays/OVL262.CPP:blut_rockfall` |
| Dungeon 7: Orkgefängnis | Steinschlag (26,26), (28,29) (nur bei mehr als 3 Helden) | −2 | jeder Held einzeln | misslingt einem: Steinschlag, 2–4 LE für alle (nach misslungener GE-Probe 6–12), einmalig | `Quelle/Overlays/OVL262.CPP:blut_rockfall` |
| Dungeon 7: Orkgefängnis | Steinschlag (14,34) (nur bei mehr als 3 Helden) | −4 | jeder Held einzeln | misslingt einem: Steinschlag, 1–4 LE für alle (nach misslungener GE-Probe 5–8), einmalig | `Quelle/Overlays/OVL262.CPP:blut_rockfall` |
| Dungeon 7: Orkgefängnis | Steinschlag (10,39), (11,39) (nur bei mehr als 3 Helden) | −4 | jeder Held einzeln | misslingt einem: Steinschlag, 8 LE für alle (nach misslungener GE-Probe 8–15), einmalig | `Quelle/Overlays/OVL262.CPP:blut_rockfall` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (28,17), (21,24), (16,27) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (7,10), (9,10), (7,24) | −2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (19,8), (2,17) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×4) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (19,8) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×3; unerreichbar, (19,8) wird schon im Zweig davor behandelt) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (24,3) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (2,15) | +2 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×6) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (15,14) | +3 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (15,15), (15,16), (15,19) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×1) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (25,5) | +3 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×3) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (16,25) | +1 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (10,21), (6,21), (10,13), (6,13) | +6 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×4) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (6,22), (7,22), (9,22), (10,22), (6,12), (7,12), (9,12), (10,12) | +3 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×5) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Lärmfeld (8,22), (8,12) | ±0 | jeder Held einzeln | Misserfolge erhöhen den Lärmzähler (×2) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Blick in die große Halle (12,21) | ±0 | jeder Held einzeln | misslingt einem: Lärm ×10, die Orks werden aufmerksam (100 Minuten, zu 5 % Alarm mit Kampf) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Blick in die große Halle (4,21) | ±0 | jeder Held einzeln | wie (12,21) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |

- **Deutung der KI:** Das meistgeprüfte Talent der Orkfestung; dort wirken die Lärmpunkte aber laut Code nicht (siehe Abschnitt 1).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-14"></a>
#### 14. Schwimmen

- **Konstante:** `TA_SCHWIMMEN` · **Probe:** MU / GE / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 3
- **Im Code:** Atmonblüte +2 (5 Stunden), Efferd-Wunder +2 (4 Tage). Der Zauber In See und Fluss schützt bei den Wasserfeldern vor dem Schaden. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Dungeon 14: Binge mit Wasserbecken | Durch das Becken schwimmen | ±0 | jeder Held einzeln | Zwerge weigern sich immer; wer misslingt, bleibt am Beckenrand zurück (eigene Gruppe) | `Quelle/Overlays/OVL066.C:dng14_swim` |
| Stadt | Wasserfeld einer Stadt (Feldart 3, Hafenstadt und Stadt mit Sonderorten) | ±0 | jeder Held einzeln | misslingt einem: der schlechteste Schwimmer (ohne In See und Fluss) nimmt W20 Schaden, auch tödlich | `Quelle/Overlays/OVL183.CPP:Town::swim_check` |
| Dungeon 4: Altsvellt-Sumpf | Tiefes Wasser | ±0 | jeder Held einzeln | misslingt einem: der schlechteste Schwimmer (ohne In See und Fluss) nimmt W20 Schaden, auch tödlich | `Quelle/Overlays/OVL195.CPP:dng04_deep_water` |

- **Deutung der KI:** Gefährlich an Wasserfeldern: der schlechteste Schwimmer kann sterben.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-15"></a>
#### 15. Selbstbeherrschung

- **Konstante:** `TA_SELBSTBEHERRSCHUNG` · **Probe:** MU / KK / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft. Nur die Atmonblüte verändert den Wert (+2 für 5 Stunden).
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-16"></a>
#### 16. Tanzen

- **Konstante:** `TA_TANZEN` · **Probe:** MU / IN / GE · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Atmonblüte +2 (5 Stunden), Rahja-Wunder +2 (7 Tage) oder +1 dauerhaft. Geprüft wird es nur mit Fix 214. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Schenke bei Andrang: Tanzen für Geld (mit Fix 214 WX) | ±0 | vom Spieler gewählter Held | Gelingen: 100–300 Heller; danach 8 Stunden gesperrt. Im Original wird hier Musizieren geprüft (siehe dort) | `Quelle/Overlays/OVL006.CPP:skill_dance` |

- **Deutung der KI:** Im Original verschenkt, mit Fix 214 eine Geldquelle in der Schenke.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-17"></a>
#### 17. Verstecken

- **Konstante:** `TA_VERSTECKEN` · **Probe:** CH / GE / GE · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Atmonblüte +2 (5 Stunden). Keine Probe; nur einmal zur Wahl des Opfers verwendet. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Ortsereignis der Reisekarte | Ort 83: Pfeilhagel aus dem Hinterhalt (Fall 5) | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: der schlechteste Versteckspieler wird Ziel eines Pfeils, 2W6 LE | `Quelle/Overlays/OVL017.CPP:place_event_083` |

- **Deutung der KI:** Steigerungen sind praktisch verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-18"></a>
#### 18. Zechen

- **Konstante:** `TA_ZECHEN` · **Probe:** KL / IN / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Atmonblüte +2 (5 Stunden). Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Schenke | Nach jeder Runde Getränke | Runden × 5 − 20 | jeder noch nüchterne Held | Misslingen: betrunken | `Quelle/Overlays/OVL240.CPP:Tavern::drink_test` |
| Ortsereignis der Reisekarte | Ort 189: verödete Landschaft | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: dem schwächsten Zecher wird übel, 2 LE | `Quelle/Overlays/OVL125.CPP:place_event_189` |

- **Deutung der KI:** Nützlich gegen Rausch in der Schenke.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Gesellschaft

<a id="talent-19"></a>
#### 19. Bekehren

- **Konstante:** `TA_BEKEHREN` · **Probe:** KL / IN / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-20"></a>
#### 20. Betören

- **Konstante:** `TA_BETOEREN` · **Probe:** IN / CH / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft. Rahja-Wunder: +2 für 7 Tage oder +1 dauerhaft.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-21"></a>
#### 21. Feilschen

- **Konstante:** `TA_FEILSCHEN` · **Probe:** MU / KL / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 3
- **Im Code:** Phex-Wunder: +1 für 3 Tage. Zuschlag und Rabatt siehe Abschnitt 1 (Feilschen). Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Handel | Laden: Einkauf | nach Anzahl und Preis, +1 (siehe Feilschen) | vom Spieler gewählter Held (Vorauswahl: bester) | Ergebnis = Rabatt in Prozent (0 bis 30); Patzer: Hausverbot | `Quelle/Overlays/OVL226.CPP:Shop::trade` |
| Handel | Fahrender Händler: Einkauf | nach Anzahl und Preis, +1 (siehe Feilschen) | vom Spieler gewählter Held (Vorauswahl: bester) | Ergebnis = Rabatt in Prozent (0 bis 30); Patzer: Hausverbot | `Quelle/Overlays/OVL069.CPP:Peddler::trade` |
| Handel | Schmied: Reparatur | nach Anzahl und Preis, +1 (siehe Feilschen) | vom Spieler gewählter Held (Vorauswahl: bester) | Ergebnis = Rabatt in Prozent (0 bis 30); Patzer: Hausverbot | `Quelle/Overlays/OVL231.CPP:smith_repair` |

- **Deutung der KI:** Lohnend: jeder Punkt über der Probe ist ein Prozent Rabatt, bis 30 %.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-22"></a>
#### 22. Gassenwissen

- **Konstante:** `TA_GASSENWISSEN` · **Probe:** KL / IN / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 2
- **Im Code:** Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Stadt: Lowangen | Gespräch auf der Straße (L_STREET), Zahl der Schläger | +12 | erster handlungsfähiger Held | Misslingen: Zahl der Gegner halbiert sich + 1 (unklar, ob vertauscht) | `Quelle/Overlays/OVL101.CPP:talk_format` |
| Stadt: Lowangen | Verfolgung des Gavron | +5 | letzter handlungsfähiger Held der Gruppe | Misslingen: dieser Held (bei mehr als zwei Helden mit dem NSC) verliert den Anschluss | `Quelle/Overlays/OVL185.CPP:Ev::gavron_chase` |

- **Deutung der KI:** Nur in Lowangen gebraucht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-23"></a>
#### 23. Lügen

- **Konstante:** `TA_LUEGEN` · **Probe:** MU / IN / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-24"></a>
#### 24. Menschenkenntnis

- **Konstante:** `TA_MENSCHENKENNTNIS` · **Probe:** KL / IN / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft. Nur die Heldenerschaffung gibt einem Heldentyp +1.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-25"></a>
#### 25. Schätzen

- **Konstante:** `TA_SCHAETZEN` · **Probe:** KL / IN / IN · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Nur über „Talent anwenden“ im Heldenbogen. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Heldenbogen: Gegenstand schätzen | ±0 | der Held des Heldenbogens | Gelingen (ab 0): halber Grundpreis ± (10 − Ergebnis) × 2 %, mindestens ± 2 %; Misslingen: ± bis 80 %; Patzer: keine Angabe (Fix 152 A: Mindestpreis 1) | `Quelle/Overlays/OVL090.CPP:skill_appraise` |

- **Deutung der KI:** Reine Information, ohne Spielwirkung.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Natur

<a id="talent-26"></a>
#### 26. Fährtensuchen

- **Konstante:** `TA_FAEHRTENSUCHEN` · **Probe:** KL / IN / GE · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Lagerzuschläge siehe Abschnitt 1. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Wildlager | Nahrung suchen (Jagd) | Platz +5, Jahreszeit, Wetter | gewählter bzw. eingeteilter Held | Gelingen oder Firun-Wunder: kein Hunger, 1–4 Proviantpakete | `Quelle/Overlays/OVL071.CPP:Camp::find_food` |

- **Deutung der KI:** Wichtig für die Versorgung im Lager.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-27"></a>
#### 27. Fesseln

- **Konstante:** `TA_FESSELN` · **Probe:** FF / GE / KK · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-28"></a>
#### 28. Orientierung

- **Konstante:** `TA_ORIENTIERUNG` · **Probe:** KL / IN / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Reiseereignis | Weg 82: Dickicht | +6 | erster handlungsfähiger Held | Misslingen: 12 Stunden im Kreis gelaufen, Reise neu; Gelingen (ab 0): weiter | `Quelle/Overlays/OVL118.CPP:tevent_082` |

- **Deutung der KI:** Nur an einer Stelle gebraucht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-29"></a>
#### 29. Pflanzenkunde

- **Konstante:** `TA_PFLANZENKUNDE` · **Probe:** KL / IN / IN · **Steigerungen je Stufe:** 2 · **Proben im Code:** 14
- **Im Code:** Sichel im Gepäck +3. Lager und Kräuterstellen siehe Abschnitt 1. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Wildlager | Kräuter suchen (je Kraut nach gelungenem Fundwurf) | Krautzuschlag − (Stunden − 1), Jahreszeit, Wetter | gewählter bzw. eingeteilter Held | Gelingen: 1 bis Höchstzahl des Krauts | `Quelle/Overlays/OVL071.CPP:Camp::gather_herbs` |
| Reiseereignis | Kräuterstelle an Weg 3 | Zähler von Weg 3 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: W6 Wirselkraut. Zähler von Weg 3 steigt bei jedem Vorbeikommen () | `Quelle/Overlays/OVL113.CPP:tevent_003` |
| Reiseereignis | Kräuterstelle an Weg 16 | Zähler von Weg 16 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: W3 Wirselkraut, W2 weitere. Zähler von Weg 16 steigt bei jedem Vorbeikommen (Zähler bis 40 nur mit Fix 119 W) | `Quelle/Overlays/OVL114.CPP:tevent_016` |
| Reiseereignis | Kräuterstelle an Weg 36 | Zähler von Weg 36 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: W3 Wirselkraut. Zähler von Weg 36 steigt bei jedem Vorbeikommen (Fix 119 W: Zähler bis 40) | `Quelle/Overlays/OVL114.CPP:tevent_036` |
| Reiseereignis | Kräuterstelle an Weg 41 | Zähler von Weg 41 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 1 Wirselkraut. Zähler von Weg 41 steigt bei jedem Vorbeikommen (Fix 101 A: Zähler begrenzt) | `Quelle/Overlays/OVL115.CPP:tevent_041` |
| Reiseereignis | Kräuterstelle an Weg 63 | Zähler von Weg 3 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 1 Wirselkraut. Zähler von Weg 63 steigt bei jedem Vorbeikommen (liest den Zähler von Weg 3, kein Fix) | `Quelle/Overlays/OVL116.CPP:tevent_063` |
| Reiseereignis | Kräuterstelle an Weg 84 | Zähler von Weg 3 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 3 Wirselkraut. Zähler von Weg 84 steigt bei jedem Vorbeikommen (liest den Zähler von Weg 3, kein Fix) | `Quelle/Overlays/OVL118.CPP:tevent_084` |
| Reiseereignis | Kräuterstelle an Weg 127 | Zähler von Weg 3 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 3 Wirselkraut. Zähler von Weg 127 steigt bei jedem Vorbeikommen (liest den Zähler von Weg 3, kein Fix) | `Quelle/Overlays/OVL120.CPP:tevent_127` |
| Reiseereignis | Kräuterstelle an Weg 140 | Zähler von Weg 3 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 2 Einbeeren. Zähler von Weg 140 steigt bei jedem Vorbeikommen (liest den Zähler von Weg 3, kein Fix) | `Quelle/Overlays/OVL121.CPP:tevent_140` |
| Reiseereignis | Kräuterstelle an Weg 153 | Zähler von Weg 153 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 3 Tarnelen. Zähler von Weg 153 steigt bei jedem Vorbeikommen (Zähler bis 41: Byte-Überlauf, kein Fix) | `Quelle/Overlays/OVL121.CPP:tevent_153` |
| Reiseereignis | Kräuterstelle an Weg 165 | Zähler von Weg 153 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 2 Wirselkraut, 3 Einbeeren, 1 Alraune. Zähler von Weg 165 steigt bei jedem Vorbeikommen (liest den Zähler von Weg 153; Fix 45 WX) | `Quelle/Overlays/OVL122.CPP:tevent_165` |
| Reiseereignis | Kräuterstelle an Weg 185 | Zähler von Weg 185 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 2 Wirselkraut. Zähler von Weg 185 steigt bei jedem Vorbeikommen (Zähler bis 41: Byte-Überlauf, kein Fix) | `Quelle/Overlays/OVL122.CPP:tevent_185` |
| Reiseereignis | Kräuterstelle an Weg 201 | Zähler von Weg 3 × 3 + 5 | bester Held der Gruppe (Summe) | Gelingen: 1 Wirselkraut. Zähler von Weg 201 steigt bei jedem Vorbeikommen (liest den Zähler von Weg 3; Fix 63 WX) | `Quelle/Overlays/OVL123.CPP:tevent_201` |
| Dungeon 4: Altsvellt-Sumpf | Belmart (20,9) | +5 | erster handlungsfähiger Held | Gelingen (ab 0): 1 Belmart, einmalig | `Quelle/Overlays/OVL195.CPP:dng04_handler` |
| Dungeon 4: Altsvellt-Sumpf | Einbeeren (45,29) | keine Probe | bester Held der Gruppe (Summe) | keine Probe: 5 Einbeeren, einmalig | `Quelle/Overlays/OVL195.CPP:dng04_handler` |
| Gegenstand | Sichel im Gepäck | keine Probe | Träger | +3 Pflanzenkunde, solange getragen (je Sichel) | `Quelle/Overlays/OVL085.CPP:give_hero_new_item` |

- **Deutung der KI:** Wichtig für Kräuter im Lager und an den Kräuterstellen der Wege.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-30"></a>
#### 30. Tierkunde

- **Konstante:** `TA_TIERKUNDE` · **Probe:** MU / KL / IN · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Zwei Reiseereignisse erhöhen das Talent dauerhaft (Weg 66: +2, Weg 143: +1). Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Dungeon 7: Orkgefängnis | Spinnengeruch (17,24) | +6 | jeder Held einzeln | Original: Warnung vor Höhlenspinnen, sobald einer misslingt; mit Fix 366 A, sobald einer es schafft | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Reiseereignis | Weg 66: Bärenjunges einfangen | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: Biss 2 LE, Tollwut 5 %, Wundfieber 45 %, danach +2 Tierkunde dauerhaft | `Quelle/Overlays/OVL117.CPP:tevent_066` |
| Reiseereignis | Weg 143: Luchse | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: schwere Verletzung, CH −3 für 2 Tage, 10 AP und +1 Tierkunde dauerhaft | `Quelle/Overlays/OVL121.CPP:tevent_143` |
| Dungeon (Ereignisobjekt) | Drachenklaue | keine Probe | bester Held der Gruppe (Summe) | keine Probe: Nennung im Text | `Quelle/Overlays/OVL129.CPP:dragon_claw` |

- **Deutung der KI:** Fast nur im Orkgefängnis gebraucht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-31"></a>
#### 31. Wildnisleben

- **Konstante:** `TA_WILDNISLEBEN` · **Probe:** IN / FF / GE · **Steigerungen je Stufe:** 2 · **Proben im Code:** 2
- **Im Code:** Lagerzuschläge siehe Abschnitt 1. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Wildlager | Wasser suchen | Platz +5, Jahreszeit, Wetter | gewählter bzw. eingeteilter Held | Gelingen, Efferd-Wunder oder Regen: Wasser für alle (bei Regen 8 % Dumpfschädel) | `Quelle/Overlays/OVL071.CPP:Camp::find_food` |
| Reiseereignis | Quelle mit Fischen (spring_event), Wege 67 und 132; nur mit Angelhaken oder Netz | ±0 | bester Held der Gruppe (Summe) | Gelingen: 2–10 Fische, bei 11/12 ein besonderer Fisch | `Quelle/Overlays/OVL164.CPP:spring_event` |

- **Deutung der KI:** Wichtig für Wasser im Lager.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Wissen

<a id="talent-32"></a>
#### 32. Alchimie

- **Konstante:** `TA_ALCHIMIE` · **Probe:** MU / KL / FF · **Steigerungen je Stufe:** 3 · **Proben im Code:** 1
- **Im Code:** Rezepte und Zuschläge siehe Abschnitt 1. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Brauen nach Rezept (Lager, Herberge) | je Rezept (siehe Tabelle) | vom Spieler gewählter Held | Gelingen: Trank; Misslingen: erste Zutat zurück, Rest und AE verbraucht | `Quelle/Overlays/OVL074.CPP:do_alchemy` |

- **Deutung der KI:** Lohnend für Tränke.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-33"></a>
#### 33. Alte Sprachen

- **Konstante:** `TA_ALTE_SPRACHEN` · **Probe:** KL / KL / IN · **Steigerungen je Stufe:** 3 · **Proben im Code:** 1
- **Im Code:** Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Dungeon 12: Binge-Stollen | Altarinschrift | 4 − Zahl der Zwerge | bester Held der Gruppe (Summe) | Gelingen: Inschrift entziffert | `Quelle/Overlays/OVL064.CPP:dng12_altar_inscription` |
| Dungeon 10: Zwergenbinge | Runeninschrift ohne Runendokument | keine Probe | bester Held der Gruppe (Summe) | keine Probe: kann sie nicht lesen | `Quelle/Overlays/OVL000.CPP:dng10_relief` |

- **Deutung der KI:** Nur an einer Stelle gebraucht; Zwerge in der Gruppe erleichtern.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-34"></a>
#### 34. Geographie

- **Konstante:** `TA_GEOGRAPHIE` · **Probe:** KL / KL / IN · **Steigerungen je Stufe:** 3 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-35"></a>
#### 35. Geschichte

- **Konstante:** `TA_GESCHICHTE` · **Probe:** KL / KL / IN · **Steigerungen je Stufe:** 3 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-36"></a>
#### 36. Götter/Kulte

- **Konstante:** `TA_GOETTER_KULTE` · **Probe:** KL / IN / CH · **Steigerungen je Stufe:** 3 · **Proben im Code:** 2
- **Im Code:** Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Stadt | Vision in der Herberge (Sonderort) | +3 | bester Held der Gruppe (Summe) | Gelingen: Vision gedeutet (Merker g_sites_vision_ok), sonst g_sites_vision_failed | `Quelle/Overlays/OVL166.CPP:Sites::inn_vision` |
| Dungeon 8: Orkfestung, Ebene 3 | Gravesh-Schrein | +4 | erster handlungsfähiger Held | Gelingen: Hinweis, dass hier Ingerimm verehrt wird (den Streitkolben nehmen verärgert Ingerimm) | `Quelle/Overlays/OVL267.CPP:dng08_handler` |

- **Deutung der KI:** Zwei Stellen mit reiner Informationswirkung.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-37"></a>
#### 37. Kriegskunst

- **Konstante:** `TA_KRIEGSKUNST` · **Probe:** MU / KL / CH · **Steigerungen je Stufe:** 3 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft (in Sternenschweif auch nicht auf Reisen). Nur die Heldenerschaffung gibt einem Heldentyp +1.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-38"></a>
#### 38. Lesen

- **Konstante:** `TA_LESEN` · **Probe:** KL / KL / FF · **Steigerungen je Stufe:** 3 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert. Die automatische Steigerung (BSKILLS.DAT) hebt es bei allen Heldentypen bis 5.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-39"></a>
#### 39. Magiekunde

- **Konstante:** `TA_MAGIEKUNDE` · **Probe:** KL / KL / FF · **Steigerungen je Stufe:** 3 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-40"></a>
#### 40. Sprachen

- **Konstante:** `TA_SPRACHEN` · **Probe:** KL / IN / CH · **Steigerungen je Stufe:** 3 · **Proben im Code:** 2
- **Im Code:** Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Gegenstand | Runendokument lesen | +2 | der lesende Held | Gelingen: Text übersetzt (30 Minuten) | `Quelle/Overlays/OVL047.CPP:ItemUse::read_special` |
| Gegenstand | Beschreibung des Gegenstands 341 (0x155) | +4 | jeder Held einzeln | misslingt einem: andere Beschreibung | `Quelle/Overlays/OVL084.CPP:print_item_description` |

- **Deutung der KI:** Zwei Stellen, beide nur Text.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Handwerk

<a id="talent-41"></a>
#### 41. Abrichten

- **Konstante:** `TA_ABRICHTEN` · **Probe:** MU / IN / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 0
- **Im Code:** Wird nirgends geprüft und von nichts verändert.
- **Deutung der KI:** Steigerungen sind verschenkt.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-42"></a>
#### 42. Fahrzeuge

- **Konstante:** `TA_FAHRZEUGE` · **Probe:** IN / CH / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 2
- **Im Code:** Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Reiseereignis | Weg 10: Floß/Boot, erste Probe | ±0 | bester Held und ein zufälliger zweiter | beide gelingen: gut durch | `Quelle/Overlays/OVL114.CPP:tevent_010` |
| Reiseereignis | Weg 10: zweite Probe nach Misslingen | +3 | dieselben beiden | vorher: der zweite verliert alle Proviantpakete und je ein Gepäckstück | `Quelle/Overlays/OVL114.CPP:tevent_010` |

- **Deutung der KI:** Nur an einer Stelle gebraucht.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-43"></a>
#### 43. Falschspiel

- **Konstante:** `TA_FALSCHSPIEL` · **Probe:** MU / CH / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Nur über „Talent anwenden“ in der Schenke, wenn sie voll ist (Andrang). Misslingen: Hausverbot in dieser Schenke. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Schenke bei Andrang | ±0 | vom Spieler gewählter Held | Gelingen: 500–1000 Heller; Misslingen: Hausverbot in dieser Schenke | `Quelle/Overlays/OVL006.CPP:skill_cheat` |

- **Deutung der KI:** Gute Geldquelle mit Risiko (Hausverbot).
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-44"></a>
#### 44. Heilen Gift

- **Konstante:** `TA_HEILEN_GIFT` · **Probe:** MU / KL / IN · **Steigerungen je Stufe:** 2 · **Proben im Code:** 3
- **Im Code:** Giftzuschläge siehe Abschnitt 1. Sperre: 6 Stunden je Patient. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Gift erkennen | ±0 | vom Spieler gewählter Held | entfällt, wenn schon erkannt; Misslingen: Gift nicht erkannt | `Quelle/Overlays/OVL090.CPP:skill_cure_poison` |
| Talent anwenden | Gift heilen | Giftzuschlag − 5 | vom Spieler gewählter Held | Gelingen: Gift entfernt | `Quelle/Overlays/OVL090.CPP:skill_cure_poison` |
| Talent anwenden | danach LE heilen | gewünschte LE − 5 | vom Spieler gewählter Held | Gelingen: so viele LE; Misslingen: 3 LE Schaden (nie tödlich) | `Quelle/Overlays/OVL090.CPP:skill_cure_poison` |

- **Deutung der KI:** Wichtig, wenn kein Heiler erreichbar ist.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-45"></a>
#### 45. Heilen Krankheiten

- **Konstante:** `TA_HEILEN_KRANKHEITEN` · **Probe:** MU / KL / CH · **Steigerungen je Stufe:** 2 · **Proben im Code:** 3
- **Im Code:** Krankheitszuschläge siehe Abschnitt 1. Benötigt das passende Heilkraut. Sperre: 6 Stunden je Patient. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Krankheit erkennen | −5 | vom Spieler gewählter Held | entfällt, wenn schon erkannt | `Quelle/Overlays/OVL090.CPP:skill_cure_disease` |
| Talent anwenden | Krankheit heilen (nur mit passendem Kraut) | Krankheitszuschlag − 5 | vom Spieler gewählter Held | Gelingen: geheilt, Ergebnis = geheilte LE, Kraut verbraucht; Misslingen: 3 LE Schaden. Wundfieber und Blaue Keuche lassen sich so nicht heilen | `Quelle/Overlays/OVL090.CPP:skill_cure_disease` |
| Krankheit | Tollwutanfall eines Helden | +10 − 5 (ohne Erkennen) | vom Spieler gewählter Heiler | wie oben | `Quelle/Overlays/OVL082.CPP:rabies_effect` |

- **Deutung der KI:** Wichtig, wenn kein Heiler erreichbar ist.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-46"></a>
#### 46. Heilen Wunden

- **Konstante:** `TA_HEILEN_WUNDEN` · **Probe:** KL / CH / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 2
- **Im Code:** Zwei Proben hintereinander (beide −5). Der Fehler „Probe doppelt gewürfelt“ ist bekannt (Nr. 117), im Patch aber nicht umgesetzt. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Wunden heilen, erste Probe | −5 | vom Spieler gewählter Held | Misslingen: zu 35 % Wundfieber; Sperre 36 Stunden je Patient | `Quelle/Overlays/OVL006.CPP:skill_heal_wounds` |
| Talent anwenden | Wunden heilen, zweite Probe | −5 | vom Spieler gewählter Held | Gelingen: TaW an LE; Misslingen: 3 LE Schaden. Die doppelte Probe ist als Fehler gemeldet (Nr. 117), im Patch nicht geändert | `Quelle/Overlays/OVL006.CPP:skill_heal_wounds` |

- **Deutung der KI:** Nützlich, aber wegen der zwei Proben riskanter als nötig.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-47"></a>
#### 47. Musizieren

- **Konstante:** `TA_MUSIZIEREN` · **Probe:** KL / IN / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 2
- **Im Code:** Braucht Harfe, Laute oder Flöte (zuerst beim Helden, sonst in der Gruppe). Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Schenke bei Andrang (Harfe, Laute oder Flöte nötig) | ±0 | vom Spieler gewählter Held | Gelingen: 100–300 Heller; danach 8 Stunden gesperrt | `Quelle/Overlays/OVL006.CPP:skill_music` |
| Talent anwenden | Tanzen für Geld (Original, ohne Fix 214) | ±0 | vom Spieler gewählter Held | Original würfelt hier Musizieren statt Tanzen (Fix 214 WX) | `Quelle/Overlays/OVL006.CPP:skill_dance` |
| Dungeon 12: Binge-Stollen | Schmiede: Zange am Amboss | keine Probe | bester Held der Gruppe (Summe) | keine Probe: Nennung im Text | `Quelle/Overlays/OVL063.CPP:dng12_forge` |

- **Deutung der KI:** Geldquelle in der Schenke.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-48"></a>
#### 48. Schlösser

- **Konstante:** `TA_SCHLOESSER` · **Probe:** IN / FF / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 9
- **Im Code:** Phex-Wunder: +1 für 3 Tage. Schloss- und Truhenarten siehe Abschnitt 1. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Türen | Schloss mit Dietrichen öffnen | Schlossart 0 bis +30 (gesperrt 99); versiegelt doppelt | Held, der die Dietriche trägt (handlungsunfähig: zufälliger Held) | Gelingen (ab 0): offen; Misslingen: Fallenfolge bzw. Meldung | `Quelle/Overlays/OVL108.CPP:Lock::pick` |
| Truhen | Truhe mit Dietrichen öffnen | Truhenart 0 bis +30 (gesperrt 99, Art 16: +157) | Held, der die Dietriche trägt | Gelingen (ab 0): offen | `Quelle/Overlays/OVL078.CPP:Chest::pick` |
| Stadt: Lowangen | Einbruch ins Schauhaus: Fensterläden (nachts) | +10 | erster handlungsfähiger Held | Gelingen: leise offen; Misslingen: +1 Lärmpunkt | `Quelle/Overlays/OVL031.CPP:Ev::showhouse` |
| Dungeon 2: Keller des Namenlosen-Dieners | Geheimer Schalter (5,2) | +20 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür offen | `Quelle/Overlays/OVL130.CPP:dng02_handler` |
| Dungeon 2: Keller des Namenlosen-Dieners | Schlüsselloch (18,17) | +10 | erster handlungsfähiger Held | Gelingen (ab 0) und Bronzeschlüssel: Wand öffnet sich | `Quelle/Overlays/OVL130.CPP:dng02_handler` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Schreibtisch (1,5), Geheimfach | +15 | erster handlungsfähiger Held | Misslingen: Giftnadel | `Quelle/Overlays/OVL131.CPP:dng03_handler` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Geheimtür (17,14) | +12 | erster handlungsfähiger Held | Gelingen (ab 0): Tür geöffnet | `Quelle/Overlays/OVL131.CPP:dng03_handler` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Geheimtür (12,11) | +12 | erster handlungsfähiger Held | Gelingen (ab 0): Tür geöffnet | `Quelle/Overlays/OVL131.CPP:dng03_handler` |
| Dungeon 8: Orkfestung, Ebene 3 | Bolzenfalle entschärfen (21,0) bzw. (2,19) | +3 bzw. +5 | vom Spieler gewählter Held (Vorauswahl: bester) | Gelingen (ab 0): entschärft; Misslingen: 8–15 LE, Lärm | `Quelle/Overlays/OVL267.CPP:dng08_bolt_trap` |
| Dungeon 11: Binge | Kurbel der Fallblock-Mechanik | keine Probe | bester Held der Gruppe (Summe) | keine Probe: Nennung im Text | `Quelle/Overlays/OVL061.CPP:dng11_winch` |
| Dungeon 14: Binge mit Wasserbecken | Bodenplatte ohne Werkzeug | keine Probe | bester Held der Gruppe (Summe) | keine Probe: Nennung im Text | `Quelle/Overlays/OVL066.C:dng14_floor_plate` |

- **Deutung der KI:** Wichtig für Türen, Truhen und Fallen; der Held mit den Dietrichen würfelt, nicht der beste.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-49"></a>
#### 49. Taschendiebstahl

- **Konstante:** `TA_TASCHENDIEBSTAHL` · **Probe:** MU / IN / FF · **Steigerungen je Stufe:** 2 · **Proben im Code:** 1
- **Im Code:** Phex-Wunder: +1 für 3 Tage. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Talent anwenden | Schenke bei Andrang oder Laden | ±0 | vom Spieler gewählter Held | Gelingen: 500–1000 Heller; Misslingen: die Gruppe verliert ALLES Geld, Hausverbot und hinaus | `Quelle/Overlays/OVL006.CPP:skill_pickpocket` |

- **Deutung der KI:** Hohe Strafe: Misslingen kostet das ganze Geld der Gruppe.
- **Status:** im Code geprüft, im Spiel unbestätigt

### Gruppe Intuition

<a id="talent-50"></a>
#### 50. Gefahrensinn

- **Konstante:** `TA_GEFAHRENSINN` · **Probe:** KL / IN / IN · **Steigerungen je Stufe:** 1 · **Proben im Code:** 1
- **Im Code:** Kristallkugel im Gepäck +2. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Reiseereignis | Weg 111: Steinschlag in der Schlucht | +2 | erster handlungsfähiger Held | Misslingen: Held verschüttet, LE bis auf 1; Weg versperrt | `Quelle/Overlays/OVL119.CPP:tevent_111` |
| Reiseereignis | Weg 142: lockerer Stein | keine Probe | schlechtester Held der Gruppe (Summe) | keine Probe: Sturz, angeseilt 2W6 LE (nicht unter 3), sonst schwerer | `Quelle/Overlays/OVL121.CPP:tevent_142` |
| Gegenstand | Kristallkugel im Gepäck | keine Probe | Träger | +2 Gefahrensinn, solange getragen (je Kugel) | `Quelle/Overlays/OVL085.CPP:give_hero_new_item` |

- **Deutung der KI:** Nur an einer Stelle geprüft.
- **Status:** im Code geprüft, im Spiel unbestätigt

<a id="talent-51"></a>
#### 51. Sinnesschärfe

- **Konstante:** `TA_SINNESSCHAERFE` · **Probe:** KL / IN / IN · **Steigerungen je Stufe:** 1 · **Proben im Code:** 35
- **Im Code:** Zauber Adleraug und Luchsenohr +7 (6 Minuten). Häufigste Probe in den Dungeons. Stellen siehe Tabelle.

| Bereich | Ort | Zuschlag | Wer | Wirkung | Codestelle |
|---|---|---|---|---|---|
| Dungeon 16: Ingerimms Schmiede | Steinplatte entdecken | +5 | jeder handlungsfähige Held der Reihe nach, bis einer sie findet | Gelingen: Platte gefunden | `Quelle/Overlays/OVL001.C:dng16_stone_plate` |
| Dungeon 10: Zwergenbinge | Kohlebecken durchsuchen | ±0 | bester Held der Gruppe (Summe) | Gelingen: Ring entdeckt, dann Körperbeherrschung | `Quelle/Overlays/OVL060.CPP:dng10_coal_basin` |
| Dungeon 11: Binge | Bolzenfallen 1–3 entdecken | 8 − 3/2/2 je schon gefundener Falle | erster handlungsfähiger Held | Gelingen: Falle entdeckt | `Quelle/Overlays/OVL061.CPP:dng11_bolt_trap` |
| Dungeon 12: Binge-Stollen | morsche Deckenbalken | +6 | jeder handlungsfähige Held der Reihe nach | Gelingen: Warnung, 10 AP | `Quelle/Overlays/OVL064.CPP:dng12_rotten_beams` |
| Dungeon 2: Keller des Namenlosen-Dieners | Regal mit Gartengeräten (zweiter Besuch) | +5 | erster handlungsfähiger Held | Gelingen (ab 0): Bronzeschlüssel im Stiefel | `Quelle/Overlays/OVL130.CPP:dng02_handler` |
| Dungeon 2: Keller des Namenlosen-Dieners | Krüge (9,7) (zweiter Besuch) | +5 | erster handlungsfähiger Held | Gelingen (ab 0): Trockenwirselkraut | `Quelle/Overlays/OVL130.CPP:dng02_handler` |
| Dungeon 2: Keller des Namenlosen-Dieners | Papiere (5,27) | +5 | erster handlungsfähiger Held | Gelingen (ab 0): Rezept für Schlaftrunk | `Quelle/Overlays/OVL130.CPP:dng02_handler` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Schreibtisch (1,5) | +5 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimfach, dann Schlösser +15 | `Quelle/Overlays/OVL131.CPP:dng03_handler` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Hinweise auf das Losungswort (vier Felder) | +10 | erster handlungsfähiger Held | Gelingen (ab 0), solange das Losungswort ungelöst ist: Buchstaben bemerkt | `Quelle/Overlays/OVL129.CPP:area_events::notice` |
| Dungeon 3: Gewölbe des Namenlosen-Kults | Zahlenschloss | keine Probe | bester Held der Gruppe (Summe) | keine Probe: Nennung im Text | `Quelle/Overlays/OVL131.CPP:dng03_handler` |
| Dungeon 1: Gewölbe unter Tjolmar | Totenkopf-Ornament, erster Blick | +8 | zufälliger Held | Gelingen: etwas stimmt nicht | `Quelle/Overlays/OVL132.CPP:dng01_skull_ornament` |
| Dungeon 1: Gewölbe unter Tjolmar | Totenkopf-Ornament, zweiter Blick | +12 | zufälliger Held | Gelingen: Mechanismus entdeckt | `Quelle/Overlays/OVL132.CPP:dng01_skull_ornament` |
| Dungeon 4: Altsvellt-Sumpf | Gestrüpp (1,22) | +5 | erster handlungsfähiger Held | Gelingen (ab 0): Durchgang erkannt | `Quelle/Overlays/OVL195.CPP:dng04_handler` |
| Dungeon 4: Altsvellt-Sumpf | Kvillotter (vier Felder, erstes Betreten sicher, sonst 15 %) | +3 | erster handlungsfähiger Held | Gelingen (ab 0): Schlange erschlagen; Misslingen: Biss | `Quelle/Overlays/OVL195.CPP:dng04_snake` |
| Dungeon 5: Phex-Tempel | Fallgrube (2,20) (einmalig) | +7 | erster handlungsfähiger Held | Gelingen (ab 0): Grube erkannt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (6,26) | +15 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (4,2) | +20 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (4,24) | +10 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (7,13) | +15 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (21,2) | +15 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (26,8) | +20 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (17,6) | +10 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 5: Phex-Tempel | Geheimtür (12,23) | +20 | erster handlungsfähiger Held | Gelingen (ab 0): Geheimtür entdeckt | `Quelle/Overlays/OVL204.CPP:dng05_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Stolperdraht (24,25) | +4 | erster handlungsfähiger Held | Gelingen (ab 0): entdeckt; Misslingen: Draht ausgelöst | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Wand mit Schlüsselloch (10,20) | +10 | erster handlungsfähiger Held | Gelingen (ab 0): Tür erkannt, mit passendem Schlüssel offen | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Wand mit Schlüsselloch (11,14) | +10 | erster handlungsfähiger Held | wie oben | `Quelle/Overlays/OVL261.CPP:dng06_handler` |
| Dungeon 6: Orkfestung, Ebene 1 | Klappgruben (19,5), (21,25), nicht scharf | +4 | erster handlungsfähiger Held | Gelingen (ab 0): Hinweis | `Quelle/Overlays/OVL262.CPP:dng06_pit` |
| Dungeon 6: Orkfestung, Ebene 1 | Klappgruben, scharf | +4 | erster handlungsfähiger Held | Gelingen (ab 0): Warnung; Misslingen: Sturz | `Quelle/Overlays/OVL262.CPP:dng06_pit` |
| Dungeon 6: Orkfestung, Ebene 1 | Schrötergrube (8,20) | +6 | erster handlungsfähiger Held | Gelingen (ab 0): erkannt; Misslingen: 8–15 LE für alle | `Quelle/Overlays/OVL262.CPP:dng06_beetle_pit` |
| Dungeon 7: Orkgefängnis | Fallgrube (13,24) (ohne Alarm) | +4 | erster handlungsfähiger Held | Gelingen: Grube erkannt | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Fallgrube (3,18) (ohne Alarm) | +4 | erster handlungsfähiger Held | Gelingen: Grube erkannt | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Fallgrube (3,12) (ohne Alarm) | +4 | erster handlungsfähiger Held | Gelingen: Grube erkannt | `Quelle/Overlays/OVL264.CPP:dng07_handler` |
| Dungeon 7: Orkgefängnis | Regal mit Orkrüstungen | +6 | erster handlungsfähiger Held | Gelingen: verdächtiges Regal | `Quelle/Overlays/OVL265.CPP:dng07_shelves` |
| Dungeon 7: Orkgefängnis | Wand hinter dem Regal | +4 | erster handlungsfähiger Held | Gelingen: Loch in der Wand gefunden | `Quelle/Overlays/OVL265.CPP:dng07_shelves` |
| Dungeon 8: Orkfestung, Ebene 3 | Klappgrube (14,21), nicht scharf | +4 | erster handlungsfähiger Held | Gelingen (ab 0): Hinweis | `Quelle/Overlays/OVL268.CPP:dng08_pit` |
| Dungeon 8: Orkfestung, Ebene 3 | Klappgrube, scharf (nur bei Alarm) | +4 | erster handlungsfähiger Held | Gelingen (ab 0): Warnung; Misslingen: Sturz | `Quelle/Overlays/OVL268.CPP:dng08_pit` |
| Reiseereignis | Weg 7 (Elfen), Weg 48 (Waffenklirren), Weg 110 (Stolleneingang) | keine Probe | bester Held der Gruppe (Summe) | keine Probe: der aufmerksamste Held wird im Text genannt | `Quelle/Overlays/OVL113.CPP:tevent_007` |
| Zauber | Adleraug und Luchsenohr | keine Probe | Zaubernder | +7 für 540 Zeittakte (6 Minuten) | `Quelle/Overlays/OVL235.CPP` |

- **Deutung der KI:** Das wichtigste Dungeon-Talent; meist würfelt der erste Held der Gruppe.
- **Status:** im Code geprüft, im Spiel unbestätigt
