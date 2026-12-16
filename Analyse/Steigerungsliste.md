# Automatische Steigerungen in Sternenschweif 1.6

Die Reihenfolge ist eine Priorität. Ein Versuch verbraucht einen Punkt, auch wenn er scheitert. Ein Eintrag wird bis zu einem Erfolg, drei Fehlschlägen oder zum Ende des Vorrats versucht. Bei Erfolg beginnt die Fehlerzählung neu. Ein Wert von 18 beendet die Steigerung. Bis einschließlich 10 muss eine Zufallszahl von 2 bis 12 über dem Wert liegen, danach eine von 3 bis 18. Angegeben ist der Grundvorrat vor einer Umverteilung.

## So liest man die Listen

- **Erschaffung im Anfängermodus (Nr. 116)** läuft die Talente einmal von oben nach unten ab. Die beiden Grenzen der Tabelle gelten erst beim Aufstieg. ALLES endet spätestens nach 25 Talent- und 45 Zaubereinträgen. Im Original fehlt diese Sicherung. Wiederholungen bleiben erhalten.
- **Automatischer Stufenanstieg** geht die Talente bis zu sechsmal durch. „Unter“ ist eine strikte Schwelle vor dem Versuch. 99 setzt keine weitere Grenze. „Plus“ begrenzt die erfolgreichen Erhöhungen pro Stufe auch bei Wiederholungen. Übrige Versuche gehen an zufällige Nummern 1 bis 51, auch jenseits der Listenschwelle.
- Bei Eigenschaften wird der Reihe nach mit W100 unter 75 ausgewählt. Gute Werte müssen unter 20, schlechte über 2 liegen. Zum Senken muss mindestens einer von drei W20 höchstens den Wert zeigen.
- **Zauber beim Aufstieg mit Nr. 161** laufen bis zu drei Runden. Hexe, Druide und Elfen versuchen eigene Sprüche unter 11 nach Nummer, dann die Zusatzliste ohne diese Grenze, dann noch einmal die eigenen unter 11. Magier versuchen Hausliste, Zusatzliste und noch einmal Hausliste, jeweils unter 11. Danach wählt W85. Die Grenze 11 gilt dabei nicht mehr.
- Pro Stufe ist ein Erfolg je Zauber möglich, zwei bei eigener Herkunft (Elfen bei allen elfischen Zaubern). Magier dürfen auch im angegebenen Akademiebereich zweimal und bei Hauszaubern dreimal steigern. Die Akademiebereiche beim Aufstieg und die Nummernfolgen bei der Erschaffung stammen aus verschiedenen Tabellen. 0 bezeichnet einen leeren Zauberplatz.

Die Nummern verweisen auf die Talent- und Zauberliste. Quellen sind BSKILLS.DAT, SCHOOL.DAT und GBSPELL.DAT sowie OVL032, 086, 087 und 167. Die Reihenfolge steht auch in der [JSON-Datei](Steigerungsliste.json).

## Gaukler

20 Talentversuche und 0 Zauberversuche. Gute Eigenschaften in der Reihenfolge GE → FF → MU → KK → KL → CH → IN, schlechte in der Reihenfolge AG → JZ → HA → RA → TA → GG → NG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 9 | Akrobatik | 11 | 2 |
| 2 | 11 | Körperbeherrschung | 11 | 2 |
| 3 | 2 | Stichwaffen | 99 | 1 |
| 4 | 47 | Musizieren | 11 | 2 |
| 5 | 0 | Waffenlos | 99 | 1 |
| 6 | 8 | Wurfwaffen | 99 | 1 |
| 7 | 16 | Tanzen | 99 | 2 |
| 8 | 9 | Akrobatik | 99 | 2 |
| 9 | 10 | Klettern | 11 | 2 |
| 10 | 11 | Körperbeherrschung | 99 | 2 |
| 11 | 43 | Falschspiel | 99 | 2 |
| 12 | 34 | Geographie | 99 | 3 |
| 13 | 40 | Sprachen | 11 | 3 |
| 14 | 13 | Schleichen | 99 | 2 |
| 15 | 20 | Betören | 99 | 2 |
| 16 | 24 | Menschenkenntnis | 99 | 2 |
| 17 | 22 | Gassenwissen | 99 | 2 |
| 18 | 46 | Heilen Wunden | 99 | 2 |
| 19 | 50 | Gefahrensinn | 99 | 1 |
| 20 | 15 | Selbstbeherrschung | 99 | 2 |
| 21 | 47 | Musizieren | 99 | 2 |
| 22 | 12 | Reiten | 99 | 2 |
| 23 | 27 | Fesseln | 99 | 2 |
| 24 | 36 | Götter/Kulte | 99 | 3 |
| 25 | 23 | Lügen | 99 | 2 |

## Jäger

20 Talentversuche und 0 Zauberversuche. Gute Eigenschaften in der Reihenfolge IN → GE → KK → FF → MU → KL → CH, schlechte in der Reihenfolge RA → HA → JZ → TA → GG → AG → NG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 7 | Schusswaffen | 99 | 1 |
| 2 | 5 | Speere | 99 | 1 |
| 3 | 26 | Fährtensuchen | 11 | 2 |
| 4 | 26 | Fährtensuchen | 99 | 2 |
| 5 | 0 | Waffenlos | 99 | 1 |
| 6 | 30 | Tierkunde | 11 | 2 |
| 7 | 31 | Wildnisleben | 11 | 2 |
| 8 | 28 | Orientierung | 11 | 2 |
| 9 | 29 | Pflanzenkunde | 99 | 2 |
| 10 | 13 | Schleichen | 11 | 2 |
| 11 | 11 | Körperbeherrschung | 99 | 2 |
| 12 | 17 | Verstecken | 99 | 2 |
| 13 | 15 | Selbstbeherrschung | 99 | 2 |
| 14 | 10 | Klettern | 99 | 2 |
| 15 | 1 | Hiebwaffen | 99 | 1 |
| 16 | 27 | Fesseln | 99 | 2 |
| 17 | 31 | Wildnisleben | 99 | 2 |
| 18 | 14 | Schwimmen | 99 | 2 |
| 19 | 30 | Tierkunde | 99 | 2 |
| 20 | 51 | Sinnesschärfe | 99 | 1 |
| 21 | 38 | Lesen | 5 | 3 |
| 22 | 50 | Gefahrensinn | 99 | 1 |
| 23 | 46 | Heilen Wunden | 99 | 2 |
| 24 | 41 | Abrichten | 99 | 2 |
| 25 | 13 | Schleichen | 99 | 2 |

## Krieger

20 Talentversuche und 0 Zauberversuche. Gute Eigenschaften in der Reihenfolge KK → MU → GE → FF → IN → CH → KL, schlechte in der Reihenfolge JZ → TA → GG → HA → RA → AG → NG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 3 | Schwerter | 99 | 1 |
| 2 | 6 | Zweihänder | 99 | 1 |
| 3 | 0 | Waffenlos | 99 | 1 |
| 4 | 1 | Hiebwaffen | 99 | 1 |
| 5 | 15 | Selbstbeherrschung | 11 | 2 |
| 6 | 11 | Körperbeherrschung | 11 | 2 |
| 7 | 7 | Schusswaffen | 99 | 1 |
| 8 | 12 | Reiten | 11 | 2 |
| 9 | 46 | Heilen Wunden | 11 | 2 |
| 10 | 30 | Tierkunde | 11 | 2 |
| 11 | 37 | Kriegskunst | 99 | 3 |
| 12 | 31 | Wildnisleben | 11 | 2 |
| 13 | 5 | Speere | 99 | 1 |
| 14 | 28 | Orientierung | 11 | 2 |
| 15 | 8 | Wurfwaffen | 99 | 1 |
| 16 | 50 | Gefahrensinn | 11 | 1 |
| 17 | 38 | Lesen | 5 | 3 |
| 18 | 51 | Sinnesschärfe | 99 | 1 |
| 19 | 15 | Selbstbeherrschung | 99 | 2 |
| 20 | 2 | Stichwaffen | 99 | 1 |
| 21 | 35 | Geschichte | 99 | 3 |
| 22 | 36 | Götter/Kulte | 99 | 3 |
| 23 | 12 | Reiten | 99 | 2 |
| 24 | 46 | Heilen Wunden | 99 | 2 |
| 25 | 10 | Klettern | 99 | 2 |

## Streuner

20 Talentversuche und 0 Zauberversuche. Gute Eigenschaften in der Reihenfolge GE → FF → KK → MU → IN → KL → CH, schlechte in der Reihenfolge GG → AG → RA → HA → TA → JZ → NG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 2 | Stichwaffen | 99 | 1 |
| 2 | 13 | Schleichen | 11 | 2 |
| 3 | 8 | Wurfwaffen | 99 | 1 |
| 4 | 49 | Taschendiebstahl | 11 | 2 |
| 5 | 0 | Waffenlos | 99 | 1 |
| 6 | 22 | Gassenwissen | 11 | 2 |
| 7 | 17 | Verstecken | 99 | 2 |
| 8 | 20 | Betören | 99 | 2 |
| 9 | 13 | Schleichen | 99 | 2 |
| 10 | 10 | Klettern | 11 | 2 |
| 11 | 48 | Schlösser | 11 | 2 |
| 12 | 22 | Gassenwissen | 99 | 2 |
| 13 | 11 | Körperbeherrschung | 99 | 2 |
| 14 | 21 | Feilschen | 99 | 2 |
| 15 | 49 | Taschendiebstahl | 99 | 2 |
| 16 | 50 | Gefahrensinn | 11 | 1 |
| 17 | 51 | Sinnesschärfe | 99 | 1 |
| 18 | 17 | Verstecken | 11 | 2 |
| 19 | 10 | Klettern | 99 | 2 |
| 20 | 46 | Heilen Wunden | 99 | 2 |
| 21 | 24 | Menschenkenntnis | 99 | 2 |
| 22 | 18 | Zechen | 99 | 2 |
| 23 | 48 | Schlösser | 99 | 2 |
| 24 | 22 | Gassenwissen | 99 | 2 |
| 25 | 38 | Lesen | 5 | 3 |

## Thorwaler

20 Talentversuche und 0 Zauberversuche. Gute Eigenschaften in der Reihenfolge KK → MU → GE → FF → CH → KL → IN, schlechte in der Reihenfolge AG → RA → NG → JZ → TA → GG → HA.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 4 | Äxte | 99 | 1 |
| 2 | 1 | Hiebwaffen | 99 | 1 |
| 3 | 0 | Waffenlos | 99 | 1 |
| 4 | 10 | Klettern | 11 | 2 |
| 5 | 15 | Selbstbeherrschung | 11 | 2 |
| 6 | 14 | Schwimmen | 11 | 2 |
| 7 | 18 | Zechen | 11 | 2 |
| 8 | 28 | Orientierung | 11 | 2 |
| 9 | 11 | Körperbeherrschung | 11 | 2 |
| 10 | 3 | Schwerter | 99 | 1 |
| 11 | 8 | Wurfwaffen | 99 | 1 |
| 12 | 51 | Sinnesschärfe | 11 | 1 |
| 13 | 10 | Klettern | 99 | 2 |
| 14 | 18 | Zechen | 99 | 2 |
| 15 | 38 | Lesen | 5 | 3 |
| 16 | 35 | Geschichte | 99 | 3 |
| 17 | 25 | Schätzen | 99 | 2 |
| 18 | 27 | Fesseln | 99 | 2 |
| 19 | 34 | Geographie | 99 | 3 |
| 20 | 40 | Sprachen | 99 | 3 |
| 21 | 46 | Heilen Wunden | 99 | 2 |
| 22 | 47 | Musizieren | 99 | 2 |
| 23 | 50 | Gefahrensinn | 99 | 1 |
| 24 | 20 | Betören | 99 | 2 |
| 25 | 24 | Menschenkenntnis | 99 | 2 |

## Zwerg

20 Talentversuche und 0 Zauberversuche. Gute Eigenschaften in der Reihenfolge KK → FF → MU → KL → IN → GE → CH, schlechte in der Reihenfolge RA → AG → NG → HA → TA → JZ → GG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 1 | Hiebwaffen | 99 | 1 |
| 2 | 18 | Zechen | 11 | 2 |
| 3 | 0 | Waffenlos | 99 | 1 |
| 4 | 10 | Klettern | 11 | 2 |
| 5 | 25 | Schätzen | 11 | 2 |
| 6 | 15 | Selbstbeherrschung | 11 | 2 |
| 7 | 7 | Schusswaffen | 99 | 1 |
| 8 | 10 | Klettern | 99 | 2 |
| 9 | 25 | Schätzen | 99 | 2 |
| 10 | 21 | Feilschen | 99 | 2 |
| 11 | 51 | Sinnesschärfe | 99 | 1 |
| 12 | 38 | Lesen | 5 | 3 |
| 13 | 8 | Wurfwaffen | 99 | 1 |
| 14 | 21 | Feilschen | 99 | 2 |
| 15 | 32 | Alchimie | 11 | 3 |
| 16 | 35 | Geschichte | 99 | 3 |
| 17 | 33 | Alte Sprachen | 99 | 3 |
| 18 | 43 | Falschspiel | 99 | 2 |
| 19 | 46 | Heilen Wunden | 99 | 2 |
| 20 | 13 | Schleichen | 99 | 2 |
| 21 | 44 | Heilen Gift | 99 | 2 |
| 22 | 50 | Gefahrensinn | 99 | 1 |
| 23 | 18 | Zechen | 99 | 2 |
| 24 | 17 | Verstecken | 99 | 2 |
| 25 | 42 | Fahrzeuge | 99 | 2 |

## Hexe

20 Talentversuche und 25 Zauberversuche. Gute Eigenschaften in der Reihenfolge IN → CH → KL → FF → GE → MU → KK, schlechte in der Reihenfolge HA → RA → AG → TA → JZ → GG → NG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 2 | Stichwaffen | 99 | 1 |
| 2 | 46 | Heilen Wunden | 11 | 2 |
| 3 | 45 | Heilen Krankheiten | 11 | 2 |
| 4 | 0 | Waffenlos | 99 | 1 |
| 5 | 8 | Wurfwaffen | 99 | 1 |
| 6 | 29 | Pflanzenkunde | 11 | 2 |
| 7 | 32 | Alchimie | 11 | 3 |
| 8 | 46 | Heilen Wunden | 99 | 2 |
| 9 | 44 | Heilen Gift | 11 | 2 |
| 10 | 20 | Betören | 11 | 2 |
| 11 | 38 | Lesen | 5 | 3 |
| 12 | 24 | Menschenkenntnis | 99 | 2 |
| 13 | 13 | Schleichen | 99 | 2 |
| 14 | 39 | Magiekunde | 99 | 3 |
| 15 | 5 | Speere | 99 | 1 |
| 16 | 51 | Sinnesschärfe | 99 | 1 |
| 17 | 50 | Gefahrensinn | 99 | 1 |
| 18 | 17 | Verstecken | 99 | 2 |
| 19 | 47 | Musizieren | 99 | 2 |
| 20 | 14 | Schwimmen | 99 | 2 |
| 21 | 31 | Wildnisleben | 99 | 2 |
| 22 | 45 | Heilen Krankheiten | 99 | 2 |
| 23 | 20 | Betören | 99 | 2 |
| 24 | 29 | Pflanzenkunde | 99 | 2 |
| 25 | 30 | Tierkunde | 99 | 2 |

**Erschaffung**  5 · 9 · 15 · 22 · 34 · 37 · 47 · 48 · 55 · 58 · 64 · 42 · 49 · 5 · 9 · 15 · 22 · 34 · 37 · 47 · 48 · 55 · 58 · 64 · 5 · 9 · 15 · 22 · 34 · 37 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0

**Aufstieg**  5 · 9 · 15 · 22 · 34 · 37 · 47 · 48 · 55 · 58 · 64

**Zusatzliste**  42 · 49

## Druide

20 Talentversuche und 25 Zauberversuche. Gute Eigenschaften in der Reihenfolge KL → MU → IN → FF → GE → KK → CH, schlechte in der Reihenfolge TA → AG → JZ → GG → NG → HA → RA.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 2 | Stichwaffen | 99 | 1 |
| 2 | 29 | Pflanzenkunde | 11 | 2 |
| 3 | 1 | Hiebwaffen | 99 | 1 |
| 4 | 39 | Magiekunde | 11 | 3 |
| 5 | 0 | Waffenlos | 99 | 1 |
| 6 | 32 | Alchimie | 11 | 3 |
| 7 | 23 | Lügen | 99 | 2 |
| 8 | 29 | Pflanzenkunde | 99 | 2 |
| 9 | 30 | Tierkunde | 11 | 2 |
| 10 | 31 | Wildnisleben | 99 | 2 |
| 11 | 26 | Fährtensuchen | 99 | 2 |
| 12 | 15 | Selbstbeherrschung | 99 | 2 |
| 13 | 46 | Heilen Wunden | 99 | 2 |
| 14 | 51 | Sinnesschärfe | 99 | 1 |
| 15 | 45 | Heilen Krankheiten | 11 | 2 |
| 16 | 44 | Heilen Gift | 99 | 2 |
| 17 | 32 | Alchimie | 99 | 3 |
| 18 | 13 | Schleichen | 99 | 2 |
| 19 | 14 | Schwimmen | 99 | 2 |
| 20 | 35 | Geschichte | 99 | 3 |
| 21 | 33 | Alte Sprachen | 99 | 3 |
| 22 | 41 | Abrichten | 99 | 2 |
| 23 | 28 | Orientierung | 99 | 2 |
| 24 | 45 | Heilen Krankheiten | 99 | 2 |
| 25 | 38 | Lesen | 5 | 3 |

**Erschaffung**  1 · 8 · 10 · 11 · 13 · 17 · 19 · 20 · 80 · 24 · 42 · 5 · 41 · 1 · 8 · 10 · 11 · 13 · 17 · 19 · 20 · 80 · 24 · 1 · 8 · 10 · 11 · 13 · 17 · 19 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0

**Aufstieg**  1 · 8 · 10 · 11 · 13 · 17 · 19 · 20 · 24 · 80

**Zusatzliste**  42 · 5 · 41

## Magier

15 Talentversuche und 40 Zauberversuche. Gute Eigenschaften in der Reihenfolge KL → CH → IN → KK → FF → GE → MU, schlechte in der Reihenfolge NG → JZ → TA → AG → HA → RA → GG.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 5 | Speere | 99 | 1 |
| 2 | 39 | Magiekunde | 11 | 3 |
| 3 | 2 | Stichwaffen | 99 | 1 |
| 4 | 32 | Alchimie | 11 | 3 |
| 5 | 33 | Alte Sprachen | 11 | 3 |
| 6 | 39 | Magiekunde | 99 | 3 |
| 7 | 32 | Alchimie | 99 | 3 |
| 8 | 29 | Pflanzenkunde | 11 | 2 |
| 9 | 40 | Sprachen | 11 | 3 |
| 10 | 8 | Wurfwaffen | 99 | 1 |
| 11 | 35 | Geschichte | 99 | 3 |
| 12 | 44 | Heilen Gift | 11 | 2 |
| 13 | 51 | Sinnesschärfe | 99 | 1 |
| 14 | 46 | Heilen Wunden | 99 | 2 |
| 15 | 50 | Gefahrensinn | 99 | 1 |
| 16 | 36 | Götter/Kulte | 99 | 3 |
| 17 | 25 | Schätzen | 99 | 2 |
| 18 | 33 | Alte Sprachen | 99 | 3 |
| 19 | 29 | Pflanzenkunde | 99 | 2 |
| 20 | 38 | Lesen | 99 | 3 |
| 21 | 40 | Sprachen | 99 | 3 |
| 22 | 13 | Schleichen | 99 | 2 |
| 23 | 44 | Heilen Gift | 99 | 2 |
| 24 | 23 | Lügen | 99 | 2 |
| 25 | 30 | Tierkunde | 99 | 2 |

### Antimagie

Akademiebereich beim Aufstieg 1 bis 5.

**Erschaffung**  1 · 2 · 3 · 4 · 5 · 42 · 1 · 2 · 3 · 4 · 5 · 82 · 49 · 53 · 33 · 79 · 1 · 2 · 3 · 4 · 5 · 42 · 1 · 2 · 3 · 4 · 5 · 42 und 17 × W85

**Aufstieg**  1 · 2 · 3 · 4 · 5 · 42

**Zusatzliste**  19 · 33 · 61 · 53 · 35 · 39 · 82 · 62 · 21 · 76

### Beherrschung

Akademiebereich beim Aufstieg 6 bis 17.

**Erschaffung**  7 · 12 · 14 · 16 · 44 · 6 · 7 · 8 · 9 · 10 · 11 · 12 · 13 · 14 · 15 · 16 · 17 · 82 · 49 · 53 · 33 · 79 · 7 · 12 · 14 · 16 · 44 · 7 · 12 · 14 · 16 · 44 und 13 × W85

**Aufstieg**  7 · 12 · 14 · 16 · 44

**Zusatzliste**  42 · 44 · 53 · 6 · 46 · 10 · 33 · 47 · 82 · 11 · 40

### Beschwörung

Akademiebereich beim Aufstieg 18 bis 26.

**Erschaffung**  18 · 19 · 21 · 23 · 24 · 59 · 18 · 19 · 20 · 21 · 22 · 23 · 82 · 49 · 53 · 33 · 79 · 18 · 19 · 21 · 23 · 24 · 59 · 18 · 19 · 21 · 23 · 24 · 59 und 16 × W85

**Aufstieg**  18 · 19 · 21 · 23 · 24 · 59

**Zusatzliste**  25 · 42 · 26 · 82 · 33 · 53 · 80 · 3 · 50 · 20 · 39

### Bewegung

Akademiebereich beim Aufstieg 27 bis 32.

**Erschaffung**  27 · 28 · 29 · 30 · 31 · 24 · 25 · 26 · 82 · 49 · 53 · 33 · 79 · 27 · 28 · 29 · 30 · 31 · 27 · 28 · 29 · 30 · 31 und 22 × W85

**Aufstieg**  27 · 28 · 29 · 30 · 31

**Zusatzliste**  33 · 53 · 82 · 43 · 79 · 26 · 42 · 54 · 74 · 75 · 32

### Heilung

Akademiebereich beim Aufstieg 33 bis 37.

**Erschaffung**  33 · 35 · 36 · 61 · 70 · 27 · 28 · 29 · 30 · 31 · 32 · 82 · 49 · 53 · 33 · 79 · 33 · 35 · 36 · 61 · 70 · 33 · 35 · 36 · 61 · 70 und 19 × W85

**Aufstieg**  33 · 35 · 36 · 61 · 70

**Zusatzliste**  76 · 42 · 40 · 62 · 3 · 49 · 37 · 68 · 82 · 51

### Hellsicht

Akademiebereich beim Aufstieg 38 bis 44.

**Erschaffung**  38 · 39 · 41 · 40 · 42 · 43 · 44 · 33 · 34 · 35 · 36 · 37 · 82 · 49 · 53 · 33 · 79 · 38 · 39 · 41 · 40 · 42 · 43 · 44 · 38 · 39 · 41 · 40 · 42 · 43 · 44 und 14 × W85

**Aufstieg**  38 · 39 · 41 · 40 · 42 · 43 · 44

**Zusatzliste**  33 · 82 · 14 · 53 · 7 · 62 · 61 · 3 · 12

### Kampf

Akademiebereich beim Aufstieg 49 bis 57.

**Erschaffung**  49 · 51 · 52 · 53 · 54 · 57 · 62 · 38 · 39 · 40 · 41 · 42 · 43 · 44 · 82 · 49 · 53 · 33 · 79 · 49 · 51 · 52 · 53 · 54 · 57 · 62 · 49 · 51 · 52 · 53 · 54 · 57 · 62 und 12 × W85

**Aufstieg**  49 · 51 · 52 · 53 · 54 · 57 · 62

**Zusatzliste**  3 · 33 · 72 · 82 · 50 · 12 · 80 · 56 · 42 · 18 · 61 · 68 · 66 · 70

### Verwandlung

Akademiebereich beim Aufstieg 60 bis 75.

**Erschaffung**  60 · 62 · 72 · 73 · 75 · 45 · 46 · 47 · 48 · 82 · 49 · 53 · 33 · 79 · 60 · 62 · 72 · 73 · 75 · 60 · 62 · 72 · 73 · 75 und 21 × W85

**Aufstieg**  60 · 62 · 72 · 73 · 75

**Zusatzliste**  33 · 35 · 53 · 82 · 68 · 61 · 66 · 50 · 74 · 42 · 40

### Veränderung

Akademiebereich beim Aufstieg 76 bis 85.

**Erschaffung**  76 · 78 · 79 · 80 · 82 · 83 · 84 · 49 · 50 · 51 · 52 · 53 · 54 · 55 · 56 · 57 · 82 · 49 · 53 · 33 · 79 · 76 · 78 · 79 · 80 · 82 · 83 · 84 · 76 · 78 · 79 · 80 · 82 · 83 · 84 und 10 × W85

**Aufstieg**  76 · 78 · 79 · 80 · 82 · 83 · 84

**Zusatzliste**  72 · 62 · 3 · 33 · 53 · 43 · 28 · 81 · 77 · 85 · 54 · 2

## Auelf

20 Talentversuche und 20 Zauberversuche. Gute Eigenschaften in der Reihenfolge CH → KK → GE → IN → KL → MU → FF, schlechte in der Reihenfolge GG → JZ → NG → AG → RA → HA → TA.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 7 | Schusswaffen | 99 | 1 |
| 2 | 2 | Stichwaffen | 99 | 1 |
| 3 | 3 | Schwerter | 99 | 1 |
| 4 | 47 | Musizieren | 11 | 2 |
| 5 | 31 | Wildnisleben | 11 | 2 |
| 6 | 13 | Schleichen | 99 | 2 |
| 7 | 20 | Betören | 11 | 2 |
| 8 | 30 | Tierkunde | 11 | 2 |
| 9 | 29 | Pflanzenkunde | 99 | 2 |
| 10 | 11 | Körperbeherrschung | 99 | 2 |
| 11 | 38 | Lesen | 5 | 3 |
| 12 | 14 | Schwimmen | 99 | 2 |
| 13 | 46 | Heilen Wunden | 99 | 2 |
| 14 | 16 | Tanzen | 99 | 2 |
| 15 | 15 | Selbstbeherrschung | 11 | 2 |
| 16 | 0 | Waffenlos | 99 | 1 |
| 17 | 51 | Sinnesschärfe | 11 | 1 |
| 18 | 23 | Lügen | 99 | 2 |
| 19 | 17 | Verstecken | 99 | 2 |
| 20 | 47 | Musizieren | 99 | 2 |
| 21 | 31 | Wildnisleben | 99 | 2 |
| 22 | 41 | Abrichten | 99 | 2 |
| 23 | 51 | Sinnesschärfe | 99 | 1 |
| 24 | 39 | Magiekunde | 99 | 3 |
| 25 | 40 | Sprachen | 99 | 3 |

**Erschaffung**  7 · 33 · 38 · 40 · 42 · 44 · 52 · 84 · 62 · 74 · 75 · 82 · 49 · 27 · 7 · 33 · 38 · 40 · 42 · 44 · 52 · 84 · 62 · 74 · 75 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0

**Aufstieg**  7 · 33 · 38 · 40 · 42 · 44 · 52 · 62 · 66 · 74 · 75 · 84

**Zusatzliste**  82 · 49 · 27 · 35 · 37 · 80

## Firnelf

20 Talentversuche und 20 Zauberversuche. Gute Eigenschaften in der Reihenfolge CH → KK → GE → IN → KL → MU → FF, schlechte in der Reihenfolge GG → JZ → NG → AG → RA → HA → TA.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 1 | Hiebwaffen | 99 | 1 |
| 2 | 26 | Fährtensuchen | 11 | 2 |
| 3 | 31 | Wildnisleben | 11 | 2 |
| 4 | 8 | Wurfwaffen | 99 | 1 |
| 5 | 2 | Stichwaffen | 99 | 1 |
| 6 | 31 | Wildnisleben | 99 | 2 |
| 7 | 0 | Waffenlos | 99 | 1 |
| 8 | 30 | Tierkunde | 11 | 2 |
| 9 | 26 | Fährtensuchen | 99 | 2 |
| 10 | 15 | Selbstbeherrschung | 11 | 2 |
| 11 | 11 | Körperbeherrschung | 11 | 2 |
| 12 | 47 | Musizieren | 11 | 2 |
| 13 | 13 | Schleichen | 99 | 2 |
| 14 | 10 | Klettern | 99 | 2 |
| 15 | 14 | Schwimmen | 99 | 2 |
| 16 | 28 | Orientierung | 99 | 2 |
| 17 | 46 | Heilen Wunden | 99 | 2 |
| 18 | 38 | Lesen | 5 | 3 |
| 19 | 30 | Tierkunde | 99 | 2 |
| 20 | 15 | Selbstbeherrschung | 99 | 2 |
| 21 | 17 | Verstecken | 99 | 2 |
| 22 | 7 | Schusswaffen | 99 | 1 |
| 23 | 27 | Fesseln | 99 | 2 |
| 24 | 11 | Körperbeherrschung | 99 | 2 |
| 25 | 40 | Sprachen | 99 | 3 |

**Erschaffung**  32 · 77 · 82 · 26 · 85 · 70 · 68 · 67 · 65 · 45 · 49 · 38 · 32 · 77 · 82 · 26 · 85 · 70 · 68 · 67 · 65 · 32 · 77 · 82 · 26 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0

**Aufstieg**  26 · 32 · 36 · 67 · 68 · 70 · 77 · 82 · 85

**Zusatzliste**  33 · 45 · 49 · 38 · 52 · 62 · 84 · 42 · 6 · 27 · 41

## Waldelf

20 Talentversuche und 20 Zauberversuche. Gute Eigenschaften in der Reihenfolge CH → KK → GE → IN → KL → MU → FF, schlechte in der Reihenfolge GG → JZ → NG → AG → RA → HA → TA.

| Rang | Nr. | Talent | Unter | Plus |
|---:|---:|---|---:|---:|
| 1 | 7 | Schusswaffen | 99 | 1 |
| 2 | 2 | Stichwaffen | 99 | 1 |
| 3 | 31 | Wildnisleben | 11 | 2 |
| 4 | 26 | Fährtensuchen | 11 | 2 |
| 5 | 0 | Waffenlos | 99 | 1 |
| 6 | 26 | Fährtensuchen | 99 | 2 |
| 7 | 31 | Wildnisleben | 99 | 2 |
| 8 | 30 | Tierkunde | 11 | 2 |
| 9 | 29 | Pflanzenkunde | 11 | 2 |
| 10 | 47 | Musizieren | 99 | 2 |
| 11 | 51 | Sinnesschärfe | 99 | 1 |
| 12 | 5 | Speere | 99 | 1 |
| 13 | 13 | Schleichen | 11 | 2 |
| 14 | 15 | Selbstbeherrschung | 11 | 2 |
| 15 | 11 | Körperbeherrschung | 11 | 2 |
| 16 | 10 | Klettern | 99 | 2 |
| 17 | 14 | Schwimmen | 99 | 2 |
| 18 | 38 | Lesen | 5 | 3 |
| 19 | 30 | Tierkunde | 99 | 2 |
| 20 | 29 | Pflanzenkunde | 99 | 2 |
| 21 | 46 | Heilen Wunden | 99 | 2 |
| 22 | 11 | Körperbeherrschung | 99 | 2 |
| 23 | 10 | Klettern | 99 | 2 |
| 24 | 13 | Schleichen | 99 | 2 |
| 25 | 20 | Betören | 99 | 2 |

**Erschaffung**  6 · 16 · 27 · 30 · 41 · 45 · 49 · 57 · 76 · 60 · 62 · 52 · 38 · 6 · 16 · 27 · 30 · 41 · 45 · 49 · 57 · 76 · 60 · 6 · 16 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0 · 0

**Aufstieg**  6 · 16 · 27 · 30 · 41 · 45 · 49 · 57 · 60 · 65 · 76

**Zusatzliste**  84 · 62 · 52 · 38 · 42 · 82

## Zauberschlüssel

1 – Beherrschung brechen  
2 – Destructibo Arcanitas  
3 – Gardianum Paradei  
4 – Illusionen zerstören  
5 – Verwandlung beenden  
6 – Band und Fessel  
7 – Bannbaladin  
8 – Böser Blick  
9 – Große Gier  
10 – Große Verwirrung  
11 – Herr über das Tierreich  
12 – Horriphobus  
13 – Magischer Raub  
14 – Respondami Veritar  
15 – Sanftmut  
16 – Somnigravis Tausendschlaf  
17 – Zwingtanz  
18 – Furor Blut und Sulphurdampf  
19 – Geister austreiben  
20 – Geister beschwören  
21 – Heptagon und Krötenei  
22 – Krähenruf  
23 – Skelettarius Kryptaduft  
24 – Elementare beschwören  
25 – Nihilatio Gravitas  
26 – Solidirid Farbenspiel  
27 – Axxeleratus Blitzgeschwind  
28 – Foramen Foraminor  
29 – Motoricus Motilitich  
30 – Spurlos trittlos fährtenlos  
31 – Transversalis Teleport  
32 – Über Eis und über Schnee  
33 – Balsam Salabunde  
34 – Hexenspeichel  
35 – Klarum Purum Kräutersud  
36 – Ruhe Körper, ruhe Geist  
37 – Tiere besprechen  
38 – Adleraug und Luchsenohr  
39 – Analüs Arcanstruktur  
40 – Eigenschaften seid gelesen  
41 – Exposami Creatur  
42 – Odem Arcanum  
43 – Penetrizzel Holz und Stein  
44 – Sensibar wahr und klar  
45 – Chamaelioni Mimikry  
46 – Duplicatus Doppelpein  
47 – Harmlose Gestalt  
48 – Hexenknoten  
49 – Blitz dich find  
50 – Ecliptifactus  
51 – Eisenrost und grüner Span  
52 – Fulminictus Donnerkeil  
53 – Ignifaxius Flammenstrahl  
54 – Plumbumbarum und Narretei  
55 – Radau  
56 – Saft, Kraft, Monstermacht  
57 – Scharfes Auge und sichre Hand  
58 – Hexenblick  
59 – Nekropathia modernd Leich  
60 – Adler, Wolf und Hammerhai  
61 – Arcano Psychostabilis  
62 – Armatrutz  
63 – Charisma steigern  
64 – Feuerbann  
65 – Fingerfertigkeit steigern  
66 – Gewandtheit steigern  
67 – Intuition steigern  
68 – Körperkraft steigern  
69 – Klugheit steigern  
70 – Mut steigern  
71 – Mutabili Hybridil  
72 – Paralü Paralein  
73 – Salander Mutanderer  
74 – In See und Fluss  
75 – Visibili Vanitar  
76 – Abvenenum Pest und Galle  
77 – Aeolitus Windgebraus  
78 – Brenne toter Stoff!  
79 – Claudibus Clavistibor  
80 – Dunkelheit  
81 – Weiches erstarre!  
82 – Flim Flam Funkel  
83 – Hartes schmelze!  
84 – Silentium Silentille  
85 – Sturmgebrüll besänft'ge dich  
