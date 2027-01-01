# Sternenschweif – rekonstruierter Quelltext

## 259 Fehler behoben

**Inoffizielle Bugfix-Fassung · spielbar ohne Compiler · das Original bleibt unangetastet · [gleich loslegen](#schnellstart-bugfix-fassung-spielen-ohne-compiler)**

**Im Browser spielen:** https://meowmuhmuhcow.github.io/sternenschweif/, der Quelltext dieser Fassung liegt in [`Browser/`](Browser/LIESMICH.md).

**Neu in Windows 1.2, Linux 1.0.4 und im Browser** · Diese Fassungen haben bisher falsch gewürfelt, in allen Stufen. Ein W20 zeigte zum Beispiel nie 3, 7, 11, 15 oder 19. Jetzt fällt jede Zahl wie unter DOS. **Die DOS-Fassung war nie betroffen**, vorhandene Spielstände laden weiter.

**Neu in Version 1.12 · Windows 1.4 · Linux 1.0.6 · Browser** – Beim Laden bleiben die Blickrichtung im Dungeon und die Rastdaten erhalten. Nach dem Ladebefehl im Reisekampf endet die alte Reise sofort. Auch die Antworten zur Mühle, die Pelzwände und das Portal der Zwergenbinge sind korrigiert.

Nur in der DOS-Testfassung liegt die Schwelle für den Überfallwurf mit und ohne Wache bei 100. Esc beendet auch die zusätzlichen Filmszenen.

**Neu in Version 1.11 · Windows 1.3 · Linux 1.0.5 · Browser** – Dragan, Kampfhunde und verärgerte Gesprächspartner. Die Ports wechseln auch bei gleicher Titelnummer auf die andere CD.

**Neu in Version 1.10** sind 16 Korrekturen, fast alle nach Hinweisen von Andrean. Darunter: Zauber auf das hintere Feld großer Gegner, Kobold und Rattenloch in der Binge, der Tollwutanfall, Umkehren kurz vor dem Ziel und die Routenplanung über Orte mit mehreren Toren. Die Liste [Dungeonkaempfe.md](Analyse/Dungeonkaempfe.md) nennt alle Kämpfe je Dungeon, der Probenlog zeigt dort Feld und Gegner.

**Neu in Version 1.9** wählt man beim Stufenanstieg ab WICHTIG selbst, ob ein Nahkampftalent die Attacke oder die Parade erhöht. Das automatische Steigern gleicht den niedrigeren Wert an. Der Probenlog zeigt das Schlachtfeldfieber von der Ansteckung bis zur Genesung.

**Neu in Version 1.8** prüft der Speerwurf in ALLES auf Wurfwaffen. Ab WICHTIG lässt sich Eigenschaften seid gelesen auf beiden Feldern eines Verbündeten anwenden. Der Probenlog zeigt die verteilten Kampf-AP. TEST maximiert die gewürfelte Gegnerzahl bei Zufallskämpfen.

**Neu in Version 1.7** sind die Zauberproben für Blitz dich find und Spurlos in ALLES. Der Aufstieg nach einem Typwechsel ist nachgebessert. Das [Probenlog](Probenlog/VERGLEICH_SCHICKSALSKLINGE.md) zeigt auch verfehlte Begegnungswürfe, feste Kampfnummern und die Wirkung von Gegnerzaubern. Die [Zauberliste](Analyse/Zauberliste.md) erklärt die Wahl der Elfen.

**Neu in Version 1.6** sind Shurin bei erneuter Einnahme, Selbstziele im Kampf und die Keuchechance. Korrigiert wurden auch Warenauswahl und Gardianum. Das Probenlog nennt Wege, Dungeons und Kampfklänge. Die [Steigerungsliste](Analyse/Steigerungsliste.md) zeigt Reihenfolge und Grenzen je Heldentyp. [Teststand](BUGFIXES.md#teststand) mit 29 Bestätigungen von Andrean.

**Neu in Version 1.5: Prüfanleitungen, Probenlog wie in der Schicksalsklinge, Listen, Testfassung.** Für die Testrunde von Andrean im Crystals-Forum: „So prüfst du es“ bei jeder Nummer in [BUGFIXES.md](BUGFIXES.md) mit [Teststand](BUGFIXES.md#teststand); das Probenlog zeigt jetzt auch jeden Treffer mit Schaden, Zauberschaden mit Feuerbann und Gardianum, Gegnerzauber, Gegenschlag und Patzerfolge, Lager, Reisebegegnungen, Krankheiten, Regeneration, Göttergunst, Fallen und Stürze (würfelgleich mit dem Original); Listen der [Talente](Analyse/Talentliste.md), [Zauber](Analyse/Zauberliste.md), [Gegenstände](Analyse/Gegenstandsliste.md) und [Kämpfe](Analyse/Kampfliste.md); Testfassung `SCHWEIF_TEST_CHANCEN` für seltene Ereignisse. Neu behoben: Spielmodus beim Import (Nr. 379), Umschalttaste bei Namenseingaben (Nr. 380, Komfort), Pelz abfackeln in der Zwergenbinge (Nr. 381); berichtigt: 131, 165, 197, 120, 15.

**Neu in Version 1.4: Original mit Probenlog.** Das Spiel ganz ohne Fehlerbehebungen, nur mit Probenlog, würfelgleich mit dem Original: `SCHWEIF_ORIGINAL_MIT_PROBENLOG_STARTEN.bat` nach `PATCHEN.bat` (Linux: `bash Linux/starten.sh original`). Wunsch von Andrean im Crystals-Forum, wie in der Schicksalsklinge 1.5n.

**Neu in Version 1.3: Das Probenlog zeigt jetzt auch den Stufenanstieg**, also jeden Steigerungswurf für Talente und Zauber, die Eigenschaften, den LE-Wurf und beim Magier den AE-Tausch (Wunsch von Andrean im Crystals-Forum, wie in der Schicksalsklinge 1.5). Gerade beim automatischen Steigern sieht man so erstmals, was passiert.

**Neu in Version 1.2: Probenlog** (wie in der Schicksalsklinge 1.3). Jede Probe, die das Spiel würfelt (Eigenschaften, Talente, Zauber, Attacke und Parade), erscheint live in einem Fenster neben dem Spiel, mit jedem einzelnen Würfel. Starten mit `SCHWEIF_FIX_WICHTIG_MIT_PROBENLOG_STARTEN.bat` (Linux: `bash Linux/starten.sh wichtig log`), hinterher ansehen mit `Probenlog/Probenlog_Sternenschweif.html`. Beschreibung: [Probenlog/LIESMICH.md](Probenlog/LIESMICH.md).

**Neu in Version 1.1.1:** läuft jetzt auch unter **Linux** (`bash Linux/patchen.sh`, `bash Linux/starten.sh wichtig`), die Bugfix-EXEs sind dieselben wie in 1.1.

**Neu in Version 1.1:** **Visibili macht die ganze Gruppe unsichtbar** (alle unsichtbar = kein Kampf), wie das Lösungsbuch zur Schicksalsklinge den Zauber beschreibt, und **Gardianum** fängt jetzt feindliche Kampfzauber ab. Details in [BUGFIXES.md](BUGFIXES.md).

> **Zum ersten Mal seit 1994:** Nach der Gefangennahme durch die Orks liegt eure Ausrüstung wirklich in den Truhen,
> statt für immer zu verschwinden. Das Lagerhaus frisst euer Vermögen nicht mehr, Händler kassieren nur noch, was
> sie auch liefern, der Horriphobus-Kampf endet, und zwei Gespräche geben endlich den großen AP-Bonus, den Attic
> vorgesehen hatte. → [alle 236 Änderungen](BUGFIXES.md)

**Zusammen mit der [Schicksalsklinge](https://github.com/MeowMuhMuhCow/schicksalsklinge): 508 Bugfixes für DSA 1 und DSA 2.**

**Das Schwarze Auge 2: Sternenschweif** (Attic, 1994), deutsche CD-Fassung C1.02, vollständig als C/C++-Quelltext
rekonstruiert. Borland C++ 3.1 baut daraus eine `SCHWEIF.EXE`, die **Byte für Byte dem Original gleicht**
(MD5 `da3b59ce86a82e4b8bb14d36ed37d4d0`).

> **Passt zur GOG-Fassung:** Grundlage ist die deutsche `SCHWEIF.EXE` (CD-Version C1.02), wie sie in **„Realms of Arkania 2 - Star Trail Classic“ bei GOG** enthalten ist (MD5 `da3b59ce86a82e4b8bb14d36ed37d4d0`). Andere Fassungen (Diskette, englisch, andere Patchstände) ergeben eine andere EXE. Vor dem Bauen die eigene EXE mit dieser Prüfsumme vergleichen.

*English: Complete source reconstruction of the 1994 DOS RPG "Realms of Arkania: Star Trail" (German CD version 1.02, as sold by GOG).
Rebuilds a byte-identical executable with the original Borland C++ 3.1 compiler. Includes an unofficial bug-fix build (200+ original bugs fixed,
savegame compatible) behind compile-time switches. Documentation is in German.*

| | |
|---|---|
| Code | 301 Module in C/C++ (rund 119.000 Zeilen), 16 Module in Attics eigenem Assembler, alle kommentiert |
| Namen | alle 3.215 Funktionen und 1.941 Datenobjekte benannt (unsere Namen, Attics sind nicht erhalten) |
| Daten | jedes Modul trägt seine Daten selbst, so wie bei Attic |
| Fehler im Original | 270 dokumentiert, 18 kritisch, 22 Exploits ([Fehlerliste](Analyse/Fehlerliste_Sternenschweif.pdf)) |
| Fehlerbehebung | per Schalter `FIX_BUGS` 1 (wichtig) / 2 (alles), `FIX_EXPLOITS`, jeder Fehler einzeln. Ohne Schalter bytegleich ([FIXES.md](Bauen/FIXES.md)) |

## Schnellstart: Bugfix-Fassung spielen, ohne Compiler

**Alle Änderungen als übersichtliche Liste: [BUGFIXES.md](BUGFIXES.md).** Das fertige Paket zum Herunterladen gibt es unter **Releases** (rechts).

Für alle, die nur spielen wollen. Nötig sind Windows und Sternenschweif von GOG, sonst nichts: kein Python, kein Compiler. (Linux: siehe unten.)

1. Rechts unter **Releases** das Paket `…_Bugfix_1.12.zip` herunterladen (oder oben **Code → Download ZIP**) und irgendwohin entpacken.
2. **`PATCHEN.bat`** doppelklicken. Es findet den GOG-Spielordner (oder fragt danach), prüft per Prüfsumme, ob die
   eigene EXE genau die passende ist, und erzeugt daraus `Build\SCHWEIF_FIX_WICHTIG.EXE` und `Build\SCHWEIF_FIX_ALLES.EXE`.
   **Die Original-EXE wird nicht verändert**, das Spiel bleibt wie es ist.
3. **`SCHWEIF_FIX_WICHTIG_STARTEN.bat`** (wichtige Fehler) oder **`SCHWEIF_FIX_ALLES_STARTEN.bat`** (alle) doppelklicken.
   Das Spiel startet mit den GOG-Daten. Die Spielstände landen in eigenen Ordnern unter `Build\`, die echten bleiben unberührt.

**Mit Probenlog:** statt Schritt 3 `SCHWEIF_FIX_WICHTIG_MIT_PROBENLOG_STARTEN.bat` doppelklicken, dann erscheint jede Probe live in einem zweiten Fenster. Zum Vergleich mit dem unveränderten Spiel: `SCHWEIF_ORIGINAL_MIT_PROBENLOG_STARTEN.bat` startet das Original ohne jede Behebung, nur mit Probenlog (würfelt genau wie das Original).

**Linux:** genauso mit `bash Linux/patchen.sh` und `bash Linux/starten.sh wichtig` (bzw. `alles`, mit Probenlog: `wichtig log`, Original mit Probenlog: `original`). Nötig sind Python 3 und DOSBox, Anleitung: [Linux/LIESMICH.md](Linux/LIESMICH.md).

**Funktionieren meine Spielstände weiter?** Ja. Die Bugfix-Fassung ändert das Speicherformat nicht, kein Feld, keine
Größe. Eure alten Spielstände aus dem GOG-Ordner erscheinen beim Laden automatisch und lassen sich weiterspielen.
Was ihr mit der Bugfix-Fassung neu speichert, landet in einem eigenen Ordner unter `Build\`. Eure Original-Spielstände
werden dabei nie überschrieben. Und weil das Format gleich bleibt, kann man jederzeit zurück zum Original. Speichern und Laden sind im Spiel getestet.

Der Patch (`Patch\*.ndp`, je 35–60 KB) enthält nur die geänderten Bytes, kein Originalprogramm. Ohne gekauftes
Spiel lässt sich damit nichts anfangen.

## Danke

Dieses Projekt (und schon sein Vorgehen) steht auf den Schultern von Menschen, die sich jahrelang, unbezahlt und aus reiner Liebe zu diesen
Spielen durch Maschinencode gearbeitet haben. **Ohne sie gäbe es das hier nicht.**

| | |
|---|---|
| **Henne** | Er hat im Projekt **[Bright-Eyes](https://github.com/Henne/Bright-Eyes)** die Pionierarbeit für die Nordlandtrilogie geleistet: Die Schicksalsklinge Funktion für Funktion aus dem Maschinencode in binäräquivalenten Code zurückgewonnen, dazu die Werkzeuge und den Weg, den historischen Borland-Compiler in DOSBox anzusteuern. Über viele Jahre, größtenteils allein, mit einem Stundenaufwand, der sich kaum ermessen lässt. Er hat den Rohdiamanten ausgegraben. Seine native Fassung für Windows und Linux ohne DOSBox entsteht in [BrightEyes](https://github.com/Henne/BrightEyes). |
| **siebenstreich** | hat Bright-Eyes weitergeführt, den C-Code geschliffen und das Projekt am Leben gehalten ([github.com/siebenstreich/BrightEyes](https://github.com/siebenstreich/BrightEyes)), und hat unsere Fragen geduldig und offen beantwortet. |
| **cmfrydos** | entschlüsselt mit dem **Riva HD Viewer** die Datenformate der Nordlandtrilogie (Dungeons, Ereigniszonen, Dialoge, Kampfsystem) und teilt seine Ergebnisse offen im Forum und im Wiki. |
| **Das Crystals-DSA-Forum** | Seit 2006 sammeln die Spielerinnen und Spieler dort Fehler, Beobachtungen und Rätsel der Nordlandtrilogie, im Thread „Bugs in Sternenschweif“, in den Truhenpatch-Threads, in Tipps-Sammlungen und in der Technischen Werkstatt. Viele Einträge unserer Fehlerlisten gehen auf ihre Meldungen zurück und sind dort zuerst beschrieben worden. Danke an alle, die dort über die Jahre geschrieben, gemessen und nachgespielt haben, und an die Forenbetreiber, die das alles erhalten. |
| **Alle Beteiligten an Bright-Eyes, am BrightEyes-Wiki und an den Reverse-Engineering-Projekten der Nordlandtrilogie** | für Karten, Datenformate, Dokumentation und den langen Atem. |
| **Attic Entertainment Software** | für diese Spiele. 30 Jahre später lohnt es sich immer noch, jeden Winkel davon zu verstehen. |

Fehler in diesem Repository sind unsere eigenen. Alles, was gut daran ist, beruht auf ihrer Vorarbeit.

## Bugfix-Fassung: Sternenschweif ohne die Fehler von 1994

Neben dem originalgetreuen Bau gibt es eine **inoffizielle Fehlerbehebung**: über 200 Fehler aus dem Original
lassen sich per Schalter beheben, von Abstürzen über verlorene Ausrüstung bis zu falschen Händlerpreisen.

| | |
|---|---|
| Stufe „wichtig“ | kritische und mittlere Fehler (u. a. Lagerhaus mit explodierendem Warenwert, Orks werfen Ausrüstung weg, Ware bezahlt aber nicht erhalten, Kräuterwirkungen verfallen nicht, Horriphobus-Kampf endet nie, Absturz am Schlüsselbund) |
| Stufe „alles“ | zusätzlich viele kleine Fehler ohne große Spielwirkung |
| Exploits | standardmäßig mit behoben (z. B. Geld aus der Spende, endlose Truhe). Wer sie behalten will: `FIX_EXPLOITS 0` |
| Spielstände | **kompatibel**, das Speicherformat ist unverändert. Alte Spielstände lassen sich weiterspielen |
| Bauen | `Bauen\BAUEN.bat wichtig` oder `Bauen\BAUEN.bat alles` → `Build\SCHWEIF_FIX_WICHTIG.EXE` bzw. `SCHWEIF_FIX_ALLES.EXE` |
| Spielen | `SCHWEIF_FIX_WICHTIG_STARTEN.bat` bzw. `SCHWEIF_FIX_ALLES_STARTEN.bat` (eigene Spielstand-Ordner) |
| Stand | statisch vollständig geprüft; Teststand in [BUGFIXES.md](BUGFIXES.md#teststand): 75 von 259 Korrekturen von Andrean im Spiel getestet, 78 offen, 106 nicht gezielt prüfbar. **Tester willkommen** – Anleitung je Nummer unter „So prüfst du es“ |

Welcher Fehler wie behoben ist und was bewusst nicht geändert wurde (Spielstandformat, Absicht unklar): [Bauen/FIXES.md](Bauen/FIXES.md).
Alle Fehler verständlich beschrieben, mit Cheat-Liste: [Fehlerliste](Analyse/Fehlerliste_Sternenschweif.pdf).

## Bauen (Windows)

Kurzfassung, ausführlich in [START_HIER.md](START_HIER.md):

1. Python 3 installieren.
2. Borland C++ 3.1 besorgen (z. B. https://archive.org/details/bcpp31) und nach `Compiler\` kopieren (`BIN`, `INCLUDE`, `LIB`).
3. Die eigene `SCHWEIF.EXE` aus der GOG-Installation nach `Original\` kopieren (nur zum Vergleich).
4. `Bauen\BAUEN.bat` starten → „BYTEGLEICH mit dem Original“. Mit `BAUEN.bat wichtig` bzw. `alles` zusätzlich die Fassung mit Fehlerbehebungen.
5. `SCHWEIF_STARTEN.bat` bzw. `SCHWEIF_FIX_WICHTIG_STARTEN.bat` startet das Spiel mit den GOG-Daten.

## Aufbau

| Ordner | Inhalt |
|---|---|
| `Quelle/` | der Quelltext: residente Module, `Overlays/`, Header in `inc/` (`schweif.h`) |
| `Bauen/` | Bau-Paket für Windows (`BAUEN.bat`, `bauen.py`) |
| `Analyse/` | Fehlerliste, Quelltextkarte (`Quelltextkarte.html`), Berichte (3D-Engine, Audio, Kopierschutz, Datensegment) |
| `Werkzeuge/` | die Werkzeuge der Rekonstruktion |

Lesereihenfolge und Begriffe: [LIESMICH.md](LIESMICH.md). Gesamtbericht: [ABSCHLUSSBERICHT.md](ABSCHLUSSBERICHT.md).

## Wie es gemacht wurde

Das Originalprogramm wurde in Module zerlegt und als Assembler wieder bytegleich zusammengebaut. Danach wurde jede
Funktion in C/C++ neu geschrieben und mit dem Original-Compiler gegen den Assembler geprüft, bis das Ergebnis
übereinstimmte. Der Compiler ist dabei der Schiedsrichter: gleich oder nicht gleich.

## Rechte

Kein Originalprogramm, keine Spieldaten, kein Compiler in diesem Repository. Rechte am Spiel bei den Rechteinhabern.
Details: [RECHTE.md](RECHTE.md).

MooMoo mit Claude, Oktober 2026.
