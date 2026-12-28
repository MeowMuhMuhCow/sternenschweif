#!/usr/bin/env python3
"""probenlog.py - zeigt das Probenlog der Bugfix-Fassung (PROBEN.CSV) als Klartext.
   python3 probenlog.py PROBEN.CSV          ganze Datei ausgeben
   python3 probenlog.py --live PROBEN.CSV   laufend mitlesen (wie ein Konsolenfenster neben dem Spiel)
Das Spiel schreibt nur Zahlen; dieses Skript macht daraus lesbare Zeilen."""
import os, sys, time

SPIEL = 'Sternenschweif'
EIG = ["MU", "KL", "CH", "FF", "GE", "IN", "KK", "AG", "HA", "RA", "GG", "TA", "NG", "JZ"]
TALENT = ["Waffenlos", "Hiebwaffen", "Stichwaffen", "Schwerter", "Äxte", "Speere", "Zweihänder", "Schusswaffen", "Wurfwaffen", "Akrobatik", "Klettern", "Körperbeh.", "Reiten", "Schleichen", "Schwimmen", "Selbstbeh.", "Tanzen", "Verstecken", "Zechen", "Bekehren", "Betören", "Feilschen", "Gassenwissen", "Lügen", "Menschenkennt.", "Schätzen", "Fährtensuchen", "Fesseln", "Orientierung", "Pflanzenkunde", "Tierkunde", "Wildnisleben", "Alchimie", "Alte Sprachen", "Geographie", "Geschichte", "Götter/Kulte", "Kriegskunst", "Lesen", "Magiekunde", "Sprachen", "Abrichten", "Fahrzeuge", "Falschspiel", "Gift heilen", "Krankheit heilen", "Wunden heilen", "Musizieren", "Schlösser", "Taschendieb", "Gefahrensinn", "Sinnesschärfe"]
ZAUBER = ["-", "Beherrschung", "Destructibo", "Gardianum", "Illusionen", "Verwandlung", "Band und Fessel", "Bannbaladin", "Böser Blick", "Grosse Gier", "Gr. Verwirrung", "Herr der Tiere", "Horriphobus", "Magischer Raub", "Respondami", "Sanftmut", "Somnigravis", "Zwingtanz", "Furor Blut", "Geister bannen", "Geister rufen", "Heptagon", "Krähenruf", "Skelettarius", "Elementare", "Nihilatio", "Solidirid", "Axxeleratus", "Foramen", "Motoricus", "Spurlos", "Transversalis", "Über Eis", "Balsam", "Hexenspeichel", "Klarum Purum", "Ruhe Körper", "Tiere heilen", "Adleraug", "Analüs", "Eigenschaften", "Exposami", "Odem Arcanum", "Penetrizzel", "Sensibar", "Chamaelioni", "Duplicatus", "Harmlos", "Hexenknoten", "Blitz", "Ecliptifactus", "Eisenrost", "Fulminictus", "Ignifaxius", "Plumbumbarum", "Radau", "Saft Kraft", "Scharfes Auge", "Hexenblick", "Nekropathia", "Adler, Wolf", "Arcano", "Armatrutz", "CH steigern", "Feuerbann", "FF steigern", "GE steigern", "IN steigern", "KK steigern", "KL steigern", "MU steigern", "Mutabili", "Paralü", "Salander", "See und Fluss", "Visibili", "Abvenenum", "Aeolitus", "Brenne", "Claudibus", "Dunkelheit", "Erstarre", "Flim Flam", "Schmelze", "Silentium", "Sturmgebrüll"]
GEGNER = ["", "Oger", "Ork", "Goblin", "Heshthot", "Säbelzahntiger", "Skelett", "Waldschrat", "Mumie", "Harpyie", "Waldspinne", "Schröter (groß)", "Pirat", "Steuermann", "Kapitän", "Streuner", "Zombie", "Heshthot", "Druide", "Druide", "Thorwaler", "Thorwaler", "Thorwaler", "Thorwaler", "Goblin", "Goblin", "Ork", "Ork", "Pirat", "Pirat", "Streuner", "Streuner", "Streuner", "Skelett", "Folterknecht", "Grimwolf", "Grimwolf", "Höhlenspinne", "Höhlenspinne", "Höhlenspinne", "Krieger", "Gardist", "Gardist", "Gardist", "Krieger", "Mumie", "Magier", "Magier", "Zauberer", "Zauberer", "Zwerg", "Arkandor", "Mammut", "Kultist", "Kultist", "Kultist", "Kultist", "Priester", "Priester", "Hohepriester", "Estorik", "Piratenboss", "Pirat", "Magier", "Zwergenveteran", "Räuber", "Räuber", "Räuber", "Räuber", "Räuber", "Gorah", "Steppenhund", "Ork", "Pirat", "Gardist", "Waldlöwe", "Spinnendämon", "Heshthot", "Troll", "Ghul", "Zant", "Sumpfrantze", "Feuergeist", "Praioskrieger", "Kaufmann", "Edelmann", "Priester", "Räuberhauptmann", "Gardehauptmann", "Bettler", "Bettler", "Orkveteran", "Kriegsoger", "Skelettkrieger", "Kriegshund", "Zwerg (untot)", "Gargoyle", "Gargoyle", "Golem", "Kampfmagier", "Krieger", "Streuner", "Ritter", "Ritter", "Büttel", "Berglöwe", "Aventurier", "Aventurier", "Kampfhund", "Krieger", "Wolf", "Wolf", "Elf", "Elfenveteran", "Schlinger", "Zombie", "Skelett", "Jäger", "Jäger", "Jäger", "Orkveteran", "Ork", "Hexe", ""]
MONAT = ["", "Praios", "Rondra", "Efferd", "Travia", "Boron", "Hesinde", "Firun", "Tsa", "Phex", "Peraine",
         "Ingerimm", "Rahja", "Namenlose Tage"]

WAFFE = {1: "Schwert", 2: "Knüppel", 3: "Säbel", 4: "Messer", 5: "Speer", 6: "Kurzschwert", 8: "Kriegsbeil (alte Axt)", 9: "Kurzbogen", 10: "Pfeil", 11: "Streitaxt", 12: "Armbrust", 13: "Bolzen", 14: "Dolch", 16: "Wurfbeil", 17: "Wurfstern", 18: "Zweihänder", 19: "Langbogen", 20: "Morgenstern", 21: "Vulkanglasdolch", 33: "Wurfaxt", 44: "Pike", 66: "Streitkolben", 67: "Degen", 68: "Florett", 69: "Kampfstab", 71: "Peitsche", 98: "Wurfmesser", 99: "Sichel", 100: "Sense", 101: "Kriegshammer", 102: "Dreizack", 103: "Hellebarde", 104: "Dreschflegel", 105: "Zweililien", 106: "Ochsenherde", 107: "Basiliskenzunge", 108: "Ogerfänger", 109: "Mengbilar", 110: "Dolch (schwer)", 111: "Rondrakamm", 112: "Entermesser", 113: "Bastardschwert", 114: "Tuzakmesser", 115: "Rabenschnabel", 116: "Brabakbengel", 117: "Rapier", 118: "Khunchomer", 119: "Doppelkhunchomer", 133: "Zauberstab", 134: "Skraja", 135: "Kriegsbeil (Zwergengrab)", 136: "Orknase", 137: "Schneidzahn", 138: "Robbentöter", 139: "Wolfmesser", 140: "Hexenbesen", 158: "Bastardschwert (magisch)", 159: "Orknase (magisch)", 160: "Kurzschwert (magisch)", 161: "Sichel (magisch)", 172: "Säbel (magisch)", 178: "Zweihänder (magisch)", 179: "Asthenilmesser", 193: "Kukrisdolch", 199: "Schwert (magisch)", 200: "Kukrismengbilar", 214: "Silberstreitkolben", 216: "Speer (magisch)", 218: "Wurfdolch", 224: "Asthenil Dolch", 235: "Asthenilschwert", 255: "Schwert des Artherion", 256: "Bogen des Artherion", 257: "Schwere Armbrust", 258: "Wurfaxt (golden)", 274: "Orksäbel", 276: "Orkbeil", 277: "Gruufhai", 284: "Borndorn", 298: "Streitkolben (magisch)", 317: "Orkbogen", 340: "Schwert (reich verzierter Griff)", 348: "Drachentöter", 349: "Zweihänder (2. Fassung)"}
KAMPF = {0: "FST004", 1: "FST004_2", 2: "FST004_3", 3: "FST043", 4: "FST072", 5: "RFIGHT01", 6: "RFIGHT02", 7: "RFIGHT03", 8: "RFIGHT11", 9: "FST110", 10: "RFIGHT51", 11: "RFIGHT52", 12: "RFIGHT53", 13: "RFIGHT61", 14: "RFIGHT04", 15: "RFIGHT54", 16: "RFIGHT06", 17: "RFIGHT56", 18: "RFIGHT05", 19: "RFIGHT55", 20: "RFIGHT07", 21: "RFIGHT57", 22: "RFIGHT08", 23: "RFIGHT58", 24: "RFIGHT59", 25: "RFIGHT10", 26: "RFIGHT60", 27: "FST008_1", 28: "RFIGHT12", 29: "RFIGHT62", 30: "FST008_2", 31: "FST008_3", 32: "FST037", 33: "RFIGHT14", 34: "RFIGHT64", 35: "RFIGHT15", 36: "RFIGHT65", 37: "RFIGHT13", 38: "RFIGHT63", 39: "RFIGHT09", 40: "FST089", 41: "FST024", 42: "FST097", 43: "FST008_4", 44: "FST006_3", 45: "FST006_4", 46: "FST007_4", 47: "FST022_3", 48: "FST022_4", 49: "FST048_2", 50: "FST048_1", 51: "FST089_2", 52: "FST089_3", 53: "FST099_3", 54: "FST099_4", 55: "FST100_1", 56: "FST100_2", 57: "FST100_3", 58: "FST100_4", 59: "FST119_1", 60: "FST119_2", 61: "FST126_1", 62: "FST126_2", 63: "FST128_1", 64: "FST128_2", 65: "FST128_3", 66: "FST128_4", 67: "FST144_3", 68: "FST144_4", 69: "FST152_3", 70: "FST152_4", 71: "FST166_3", 72: "FST166_4", 73: "FST186_3", 74: "FST186_4", 75: "FST187_3", 76: "FST187_4", 77: "FST193", 78: "FST163_2", 79: "FST163_1", 80: "FST020_1", 81: "FST020_2", 82: "FST020_3", 83: "FST020_4", 84: "FST200_4", 85: "FST200_3", 86: "FST217_3", 87: "FST217_4", 88: "FST250_4", 89: "FST250_3", 90: "FST225_3", 91: "FST225_6", 92: "FST225_4", 93: "FST225_8", 94: "FRP197_1", 95: "FST225_7", 96: "FST225_1", 97: "FST225_2", 98: "FST225_5", 99: "RF09_1", 100: "RF59_2", 101: "RF59_1", 102: "RF11_1", 103: "RF11_2", 104: "RF11_3", 105: "RF11_4", 106: "RF51_2", 107: "RF51_1", 108: "RF53_1", 109: "RF53_2", 110: "RF53_3", 111: "RF53_4", 112: "RF54_2", 113: "RF54_1", 114: "RF56_1", 115: "RF56_2", 116: "RF56_3", 117: "RF56_4", 118: "RF55_2", 119: "RF55_1", 120: "RF57_2", 121: "RF57_1", 122: "RF57_4", 123: "RF57_3", 124: "RF58_1", 125: "RF58_2", 126: "RF60_1", 127: "RF60_2", 128: "FRP83_2A", 129: "FRP83_2B", 130: "FST004_1", 131: "FST000", 132: "FST179_1", 133: "FST179_2", 134: "RF61_1", 135: "RF61_2", 136: "RF62_1", 137: "RF62_2", 138: "RF67", 139: "RF63_1", 140: "RF63_2", 141: "RF65_1", 142: "RF65_2", 143: "RF64_1", 144: "RF64_2", 145: "RF66_1", 146: "RF66_2", 147: "RF52_1", 148: "RF52_2", 149: "NORDTOR", 150: "SUEDTOR", 151: "GEB60_V", 152: "GEB60_U", 153: "FST149", 154: "GEB56", 155: "SUMPF12", 156: "SUMPF10", 157: "HOLDUP", 158: "PATROL", 159: "FST048_B", 160: "MARKTHALLE", 161: "GEB52UNV", 162: "GEB52VER", 163: "GEB59UNV", 164: "GEB59VOR", 165: "ALTAR", 166: "FALLE22_3", 167: "CITYLOTH", 168: "TRAP1", 169: "HEXE_FIGHT", 170: "TROLL_FIGHT"}
GZAUBER = ["-", "Verwandlung beenden", "Bannbaladin", "Böser Blick", "Horriphobus", "Axxeleratus", "Balsam", "Blitz",
           "Eisenrost", "Fulminictus", "Ignifaxius", "Plumbumbarum", "Saft, Kraft, Monstermacht", "Armatrutz", "Paralü"]
KRANKHEIT = ["keine", "Wundfieber", "Dumpfschädel", "Blaue Keuche", "Paralyse", "Schlachtfeldfieber", "Frostschäden", "Tollwut"]
GOTT = ["ungenutzter Eintrag 0", "Praios", "Rondra", "Efferd", "Travia", "Boron", "Hesinde", "Firun", "Tsa", "Phex",
        "Peraine", "Ingerimm", "Rahja", "Swafnir", "Ifirn"]
GUNST_ANLASS = {2: "Spende im Tempel", 3: "Wunder erbeten (−10 je Bitte)",
    14: "Zwergenbinge: Spende am Ingerimm-Altar", 15: "Zwergenbinge: Grollen im Berg (Frevel)",
    16: "Zwergenbinge: Feuer am Ingerimm-Altar entzündet", 17: "Dungeon 16: Schatztruhe, Opfer",
    18: "Dungeon 16: Schatztruhe, Frevel", 19: "Dungeon 16: Wasserbecken", 20: "Phex-Finale: alle Götter",
    21: "Phex-Finale: Phex", 22: "Tsa-Opferschale: Spende", 23: "Tsa-Opferschale: nichts gegeben",
    24: "Tsa-Opferschale: nichts gegeben", 25: "Zwergengrab: Kriegsbeil genommen",
    26: "Zwergengrab: Kriegsbeil genommen", 27: "Zwergengrab: Frevel", 28: "Dungeon 13: Lavaschacht",
    29: "Leiche begraben", 30: "Leiche liegen gelassen (Boron)", 31: "Leiche liegen gelassen (Rondra)",
    32: "Reiseereignis 94", 33: "Spende an einem Schrein", 34: "Spende verweigert (alle Götter −3)",
    35: "Spende gegeben (alle Götter +1)", 36: "Orkfestung, Ebene 1", 37: "Statue des Brazoragh zerstört",
    38: "Brazoragh geopfert", 39: "Statue des Brazoragh nicht beachtet", 40: "Orkfestung, Ebene 3",
    41: "Orkfestung, Ebene 3 (Frevel)"}
LAGER = ["Wildnis", "Stadt", "Dungeon"]



def nm(liste, i):
    return liste[i] if 0 <= i < len(liste) else f'Nr. {i}'


def gegner(i):
    return f'Gegner Nr. {i}' if not (0 < i < len(GEGNER)) else GEGNER[i]


def zuschlag(z):
    return '' if z == 0 else (f' erschwert um {z}' if z > 0 else f' erleichtert um {-z}')


def ergebnis3(r):
    if r == -99:
        return 'PATZER (zweimal 20)'
    return f'gelungen, {r - 1} Punkte übrig' if r > 0 else f'misslungen, {1 - r} Punkte zu wenig'


def stufe(name, w):
    """Art 8: Wurf beim Stufenanstieg (Typ, Nr., alter Wert, Wurf, Ergebnis)"""
    typ, nr, alt = w[0], w[1], w[2]
    if typ in (1, 2):
        was = f'{nm(TALENT, nr)} (TaW {alt})' if typ == 1 else f'{nm(ZAUBER, nr)} (ZfW {alt})'
        t = f'{name}: Stufenanstieg, {was}: Steigerungswurf {w[3]} ({"3–18" if alt >= 11 else "2–12"}), muss über {alt} liegen'
        auf = {1: ', auf Attacke', 2: ', auf Parade'}.get(w[5], '') if typ == 1 and len(w) >= 6 else ''
        return t + (f' → gelungen, jetzt {alt + 1}{auf}' if w[4] else ' → misslungen')
    if typ == 3:
        return f'{name}: Stufenanstieg, {nm(EIG, nr)} +1 ({alt} → {alt + 1})'
    if typ == 4 and len(w) >= 7:
        e = nm(EIG, nr)
        t = f'{name}: Stufenanstieg, {e} senken ({e} {alt}): W20 = {w[3]}, {w[4]}, {w[5]}, einer muss höchstens {alt} sein'
        return t + (f' → gelungen, jetzt {alt - 1}' if w[6] else ' → misslungen')
    if typ == 5:
        if w[4] > w[3]:
            return f'{name}: Stufenanstieg, W6 = {w[3]} + 2 → {w[4]} Punkte für LE und AE (LE vorher {alt})'
        return f'{name}: Stufenanstieg, W6 = {w[3]} → LE {alt} → {alt + w[4]}'
    if typ == 6:
        return f'{name}: Stufenanstieg, 10 Zaubersteigerungen gegen AE getauscht: Wurf {w[3]} (3–8) → AE {alt} → {alt + w[4]}'
    return f'{name}: Stufenanstieg (Typ {typ})'


def wuerfelcode(c):
    """Schadenscode der Gegner: Anzahl, Seitencode, Zusatz (wie dice_code_roll)"""
    n, s, z = (c >> 12) & 15, (c >> 8) & 15, c & 0xFF
    z = z - 256 if z >= 128 else z
    seiten = {1: 6, 2: 20, 3: 3, 4: 4}.get(s, 100)
    return f'{n}W{seiten}' + (f'{z:+d}' if z else '')


def zahl32(hi, lo):
    v = ((hi & 0xFFFF) << 16) | (lo & 0xFFFF)
    return v - (1 << 32) if v >= (1 << 31) else v


def kampfname(i):
    return KAMPF.get(i, f'Nr. {i}')


def waffe(i):
    return WAFFE.get(i, f'Gegenstand {i}')


def ereignis(name, w):
    """Art 9 (Sternenschweif): Klartext je Typ (erster Wert); gleiche Texte in probenlog_fenster.ps1 und den HTML-Seiten"""
    typ = w[0]
    wer = f'{name}: ' if name else ''
    if typ == 1 and len(w) >= 5:
        return f'Kampf {kampfname(w[1])}: höchstens {w[2]} Gegner gewürfelt → {w[4]} von {w[3]} Gegnern der Kampfliste kämpfen mit'
    if typ == 2 and len(w) >= 8:
        t = f'Lager ({nm(LAGER, w[5])}, {w[6]} Std.)'
        if w[3]:
            return t + ': Travias Segen → kein Überfallwurf, kein Überfall'
        if w[7]:
            return t + f': Überfall vorgegeben → Überfall in der {w[4] + 1}. Wache'
        return (t + f': Überfallwurf W100 = {w[1]}, Überfall bei höchstens {w[2]} ({"ohne" if w[2] == 25 else "mit"} Wache) → '
                + (f'Überfall in der {w[4] + 1}. Wache' if w[4] >= 0 else 'kein Überfall'))
    if typ == 4 and len(w) >= 7 and w[1] > 1:
        return f'Reise, Weg {w[4]} (Gelände {w[5]}, Stufe {w[6]}) – W{w[2]} = {w[1]}, Begegnung bei 1 → keine Begegnung'
    if typ == 4 and len(w) >= 7 and w[3] == 1:
        return f'Reise, Weg {w[4]} (Gelände {w[5]}, Stufe {w[6]}) – W{w[2]} = {w[1]}, Begegnung bei 1 → Zufallsbegegnung'
    if typ == 4 and len(w) >= 7:
        return f'Reise, Weg {w[4]} (Gelände {w[5]}, Stufe {w[6]}) – W{w[2]} = {w[1]}, Begegnung bei 1 → entfällt wegen Wegereignis oder Gelände'
    if typ == 31 and len(w) >= 3:
        return f'Kampf {kampfname(w[1])} (ID {w[1]}), feste Kampfliste → {w[2]} Gegner'
    if typ == 32 and len(w) >= 3 and w[2] == 1:
        return f'Reise, Gefahr {w[1]}, Kampf ab 20 → KAMPF'
    if typ == 32 and len(w) >= 3:
        return f'Reise, Gefahr {w[1]}, Kampf ab 20 → kein Kampf'
    if typ == 33 and len(w) >= 7 and w[1] == 1 and w[6] < 0:
        return f'Wildnislager, W100 = {w[2]} → Kampf vorgegeben'
    if typ == 33 and len(w) >= 7 and w[1] == 1 and w[5] == 1:
        return f'Wildnislager, Besuch – W{w[3]} = {w[2]}, höchstens {w[4]} → Besucherauswahl'
    if typ == 33 and len(w) >= 7 and w[1] == 1:
        return f'Wildnislager, Besuch – W{w[3]} = {w[2]}, höchstens {w[4]} → Kampfzweig'
    if typ == 33 and len(w) >= 7 and w[1] == 2 and w[5] == 1:
        return f'Besuch am Weg {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → Auswahl möglich'
    if typ == 33 and len(w) >= 7 and w[1] == 2:
        return f'Besuch am Weg {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Besuch'
    if typ == 33 and len(w) >= 7 and w[1] == 3 and w[5] == 1:
        return f'Reise, Hinterhalt – W{w[3]} = {w[2]}, über {w[4]} → zweite Variante'
    if typ == 33 and len(w) >= 7 and w[1] == 3:
        return f'Reise, Hinterhalt – W{w[3]} = {w[2]}, über {w[4]} → erste Variante'
    if typ == 33 and len(w) >= 7 and w[1] == 4 and w[5] == 1:
        return f'Stadtereignis – W{w[3]} = {w[2]}, höchstens {w[4]} → Ereigniswurf gelungen'
    if typ == 33 and len(w) >= 7 and w[1] == 4:
        return f'Stadtereignis – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Zufallsereignis'
    if typ == 33 and len(w) >= 7 and w[1] == 5 and w[5] == 1:
        return f'Dungeon 3, Geheimtürverdacht – W{w[3]} = {w[2]}, höchstens {w[4]} → Verdacht'
    if typ == 33 and len(w) >= 7 and w[1] == 5:
        return f'Dungeon 3, Geheimtürverdacht – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Verdacht'
    if typ == 33 and len(w) >= 7 and w[1] == 6 and w[5] == 1:
        return f'Dungeon 6, Überfall – W{w[3]} = {w[2]}, höchstens {w[4]} → KAMPF'
    if typ == 33 and len(w) >= 7 and w[1] == 6:
        return f'Dungeon 6, Überfall – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Kampf'
    if typ == 33 and len(w) >= 7 and w[1] == 7 and w[5] == 1:
        return f'Reise, Weg {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → KAMPF'
    if typ == 33 and len(w) >= 7 and w[1] == 7:
        return f'Reise, Weg {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Kampf'
    if typ == 33 and len(w) >= 7 and w[1] == 8 and w[5] == 1:
        return f'Dungeon 7, Höhle – W{w[3]} = {w[2]}, höchstens {w[4]} → KAMPF'
    if typ == 33 and len(w) >= 7 and w[1] == 8:
        return f'Dungeon 7, Höhle – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Kampf'
    if typ == 33 and len(w) >= 7 and w[1] == 9 and w[5] == 1:
        return f'Dungeon 7, Feld {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → Gegner zugelost'
    if typ == 33 and len(w) >= 7 and w[1] == 9:
        return f'Dungeon 7, Feld {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → keine Zuteilung'
    if typ == 33 and len(w) >= 7 and w[1] == 10 and w[5] == 1:
        return f'Dungeon 8, Alarm – W{w[3]} = {w[2]}, höchstens {w[4]} → KAMPF'
    if typ == 33 and len(w) >= 7 and w[1] == 10:
        return f'Dungeon 8, Alarm – W{w[3]} = {w[2]}, höchstens {w[4]} → kein Kampf'
    if typ == 33 and len(w) >= 7 and w[1] == 11 and w[5] == 1:
        return f'Dungeon 8, Feld {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → Gegner zugelost'
    if typ == 33 and len(w) >= 7 and w[1] == 11:
        return f'Dungeon 8, Feld {w[6]} – W{w[3]} = {w[2]}, höchstens {w[4]} → keine Zuteilung'
    if typ == 38 and len(w) >= 5:
        return f'Kampf {w[1]} beendet – {w[2]} AP insgesamt, je {w[4]} AP · Empfänger {w[3]}'
    if typ == 37 and len(w) >= 6 and w[3] == 0 and w[4] == 0 and w[5] == 0:
        return f'Dungeon {w[1]}, Feld {w[2]} → kein Kampf'
    if typ == 37 and len(w) >= 6:
        return f'Dungeon {w[1]}, Feld {w[2]} → KAMPF (Gegner {w[3]}/{w[4]}/{w[5]})'
    if typ == 34 and len(w) >= 5 and w[1] == 1 and w[4] > 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 50/90 → Ersatztabelle W4 = {w[4]}, KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 1:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 50/90 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 4:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/50/70 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 5 and w[4] > 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 30/50/70 → Ersatztabelle W4 = {w[4]}, KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 5:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 30/50/70 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 6 and w[4] > 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/40/60/80 → Ersatztabelle W4 = {w[4]}, KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 6:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/40/60/80 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 7 and w[4] > 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/40/60/80 → Ersatztabelle W4 = {w[4]}, KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 7:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/40/60/80 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 8 and w[4] > 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/40/60/80 → Ersatztabelle W4 = {w[4]}, KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 8:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 20/40/60/80 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 10:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 40/60 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 11:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 40/60 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 12 and w[3] == 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 40 → kein Kampf'
    if typ == 34 and len(w) >= 5 and w[1] == 12:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 40 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[1] == 13:
        return f'Dungeonlager {w[1]}, W100 = {w[2]}, Grenzen 40/60 → KAMPF (Gruppe {w[3]})'
    if typ == 34 and len(w) >= 5 and w[3] == 0:
        return f'Dungeonlager {w[1]}, W100 = {w[2]} ohne Einfluss → kein Kampf'
    if typ == 34 and len(w) >= 5:
        return f'Dungeonlager {w[1]}, W100 = {w[2]} ohne Einfluss → W4 = {w[4]}, KAMPF (Gruppe {w[3]})'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 6:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → LE-Änderung {w[5]}, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 6:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → LE-Änderung {w[5]}, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[2] == -4:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → abgebrochen, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[2] == -4:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → abgebrochen, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[2] == -2:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → misslungen, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[2] == -2:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → misslungen, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 1 and w[5] == 1 and w[3] > 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Versteinerung aufgehoben, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 1 and w[5] == 1 and w[3] > 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Versteinerung aufgehoben, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 1 and w[5] == 2 and w[3] > 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Pilzverwandlung aufgehoben, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 1 and w[5] == 2 and w[3] > 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Pilzverwandlung aufgehoben, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 1 and w[5] == 1:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Aufhebung der Versteinerung versucht, AE aufgebraucht, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 1 and w[5] == 1:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Aufhebung der Versteinerung versucht, AE aufgebraucht, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 1 and w[5] == 2:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Aufhebung der Pilzverwandlung versucht, AE aufgebraucht, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 1 and w[5] == 2:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Aufhebung der Pilzverwandlung versucht, AE aufgebraucht, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 1:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel nicht verwandelt, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 1:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel nicht verwandelt, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 2 and w[5] == 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Kristallkugel schützt, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 2 and w[5] == 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Kristallkugel schützt, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 3 and w[5] == 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Kristallkugel schützt, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 3 and w[5] == 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Kristallkugel schützt, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 4 and w[5] == 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Kristallkugel schützt, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 4 and w[5] == 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Kristallkugel schützt, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 2:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel greift nicht mehr an, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 2:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel greift nicht mehr an, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 3:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel kämpft gegen die eigene Gruppe, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 3:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel kämpft gegen die eigene Gruppe, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 4:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel flieht verängstigt, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 4:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel flieht verängstigt, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 5:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Attacken +1, AT +1, PA +1, BP ×2, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 5:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Attacken +1, AT +1, PA +1, BP ×2, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 7:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → 3 Runden geblendet, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 7:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → 3 Runden geblendet, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 8 and w[5] == 1:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Waffe zerbrochen, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 8 and w[5] == 1:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Waffe zerbrochen, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 8:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → keine Waffe zerbrochen, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 8:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → keine Waffe zerbrochen, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 11:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → AT −3, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 11:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → AT −3, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 12:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → AT +5, PA −5, TP +5, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 12:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → AT +5, PA −5, TP +5, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 13:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → RS +{w[5]}, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 13:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → RS +{w[5]}, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0 and w[1] == 14:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel versteinert, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6 and w[1] == 14:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → Ziel versteinert, {w[3]} AE übrig'
    if typ == 35 and len(w) >= 6 and w[4] >= 0:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → ausgeführt, {w[3]} AE übrig, Gardianum {w[4]}'
    if typ == 35 and len(w) >= 6:
        return f'Gegnerzauber {nm(GZAUBER, w[1])} → ausgeführt, {w[3]} AE übrig'
    if typ == 36 and len(w) >= 3 and w[2] == 0:
        return f'Lager am Weg {w[1]} → kein Besuch'
    if typ == 36 and len(w) >= 3 and w[2] == 1:
        return f'Lager am Weg {w[1]} → Landstreicher'
    if typ == 36 and len(w) >= 3 and w[2] == 2:
        return f'Lager am Weg {w[1]} → Druide'
    if typ == 36 and len(w) >= 3 and w[2] == 3:
        return f'Lager am Weg {w[1]} → Gaukler'
    if typ == 36 and len(w) >= 3 and w[2] == 4:
        return f'Lager am Weg {w[1]} → Jäger'
    if typ == 9 and len(w) >= 5:
        return f'{wer}Krankheitsprobe {nm(KRANKHEIT, w[1])}: W100 = {w[2]}, bei höchstens {w[3]} → {"ANGESTECKT" if w[4] else "nicht angesteckt"}'
    if typ == 10 and len(w) >= 4:
        return f'{wer}Gardianum-Schild mit {w[1]} AE: +{w[2]} → Schild jetzt {w[3]}'
    if typ == 12 and len(w) >= 7:
        t = f'Reise, Art der Begegnung (Gelände {w[1]}, Stufe {w[4]}): W60 = {w[2]} → '
        if w[3] == 99:
            return t + 'keine Begegnung'
        return t + f'Begegnung Nr. {w[3]}, {w[5]} Gegner' + (' → KAMPF' if w[6] else ' → kein Kampf')
    if typ == 14 and len(w) >= 8:
        t = f'{wer}Regeneration im Schlaf (Lager {w[1]:+d}): W6 LE = {w[2]}, W6 AE = {w[3]}'
        if w[5]: t += f', Ruhe Körper +W10 = {w[5]}'
        if w[4]: t += f', Rastbonus {w[4]:+d}'
        return t + f' → LE {w[6]:+d}, AE {w[7]:+d}'
    if typ == 15 and len(w) >= 4:
        vorher = {-1: 'krank', 0: 'gesund', 1: 'Genesung'}.get(w[2], str(w[2]))
        return f'{wer}Wundfieber nach misslungener Wundheilung (vorher {vorher}): W20 = {w[1]}, bei höchstens 7 → {"neu begonnen" if w[3] else "kein neues Wundfieber"}'
    if typ == 16 and len(w) >= 10:
        if w[2] == 0:
            ziel = 'einen Helden' if w[4] == 1 else gegner(w[5])
            t = f'{wer}{nm(ZAUBER, w[1])} auf {ziel}: {w[6]} SP'
        else:
            ziel = (name or 'einen Helden') if w[4] == 1 else gegner(w[5])
            t = f'{gegner(w[3])} zaubert {nm(GZAUBER, w[1])} auf {ziel}: {w[6]} SP gewürfelt'
        if w[7]: t += f', Feuerbann/Schutzgegenstand −{w[7]}'
        if w[8]: t += f', Gardianum fängt {w[8]} ab'
        return t + f' → {w[9]} SP am Ziel'
    if typ == 17 and len(w) >= 18:
        return treffer_held(name, w)
    if typ == 18 and len(w) >= 11:
        return treffer_gegner(name, w)
    if typ == 19 and len(w) >= 5:
        return f'{wer}Tür/Schloss mit Gewalt öffnen ({w[4]}. Versuch): KK {w[1]} gegen nötig {w[2]} (kein Wurf) → {"aufgebrochen" if w[3] else "misslungen"}'
    if typ == 22 and len(w) >= 6:
        return krankheit(name, w)
    if typ == 23 and len(w) >= 7:
        alt, neu = zahl32(w[3], w[4]), zahl32(w[5], w[6])
        return f'Göttergunst {nm(GOTT, w[1])}: {alt} → {neu} ({neu - alt:+d}), Anlass: {GUNST_ANLASS.get(w[2], "Nr. " + str(w[2]))}'
    if typ == 24 and len(w) >= 7:
        t = f'{wer}Schaden durch ein Ereignis (Falle, Sturz, Steinschlag …): '
        t += f'{w[2]} bis {w[3]}, Wurf {w[4]}' if w[1] == 1 else f'W{w[2]}{w[3]:+d}, Wurf {w[4]}'
        if w[5]: t += f', RS −{w[5]}'
        return t + f' → {w[6]} LE'
    if typ == 25 and len(w) >= 6:
        return (f'Tempel ({nm(GOTT, w[1])}): Wunderwurf W100 = {w[2]}, Wunder bei höchstens {w[3]} → '
                + (f'Wunder, W{w[5]} = {w[4]}' if w[4] else 'kein Wunder'))
    if typ == 26 and len(w) >= 4:
        return f'Herberge: nächtlicher Dieb? W100 = {w[1]}, bei höchstens {w[2]} → {"DER DIEB KOMMT" if w[3] else "ruhige Nacht"}'
    if typ == 28 and len(w) >= 2:
        return f'Reiseroute Nr. {w[1]}'
    if typ == 29 and len(w) >= 2:
        return f'Dungeon/Ebene Nr. {w[1]}'
    if typ == 30 and len(w) >= 3:
        return f'{wer}Treffer mit {w[1]} SP, Klang Nr. {w[2]} angefordert'
    if typ == 27 and len(w) >= 5:
        wer_t = name if w[3] == 0 else gegner(w[4]) + (f' (gegen {name})' if name else '')
        folge = 'Waffe kann zerbrechen' if w[1] == 2 else ('freier Schlag für den Gegner' if w[1] <= 8 else ('Selbstverletzung (W6)' if w[1] <= 11 else 'keine Folge'))
        return f'{wer_t}: {"Attackepatzer" if w[2] == 1 else "Paradepatzer"}, Patzerfolge 2–12 = {w[1]} → {folge}'
    return f'Ereignis (Typ {typ})'


def krankheit(name, w):
    """Art 9, Typ 22: Krankheitsverlauf am Tag (O081)"""
    kr, ev, a, b, c = nm(KRANKHEIT, w[1]), w[2], w[3], w[4], w[5]
    wer = f'{name}: ' if name else ''
    if ev == 1:
        return f'{wer}{kr}, Tag {b}: Schaden → {a} LE'
    if ev == 2:
        return f'{wer}{kr}: Verschlimmerung zu Blauer Keuche W100 = {a}, bei höchstens {b} → {"JA, jetzt Blaue Keuche" if c else "nein"}'
    if ev == 3:
        return f'{wer}{kr}, Tag {a}: Krankheitsdauer {b} Tage → {"Genesung beginnt" if c else "noch krank"}'
    if ev == 4:
        return f'{wer}{kr}: Wurf auf das Ende W100 = {a}, bei höchstens {b} → {"die Krankheit endet" if c else "noch krank"}'
    if ev == 5:
        return f'{wer}{kr}: Todeswurf W100 = {a}, bei höchstens {b} → {"STIRBT" if c else "überlebt"}'
    if ev == 6:
        return f'{wer}{kr}: Wurf auf dauerhaften Schaden W100 = {a}, bei höchstens {b} → {"GE −1 dauerhaft" if c else "nein"}'
    if ev == 7:
        return f'{wer}{kr}: ganz überstanden'
    if ev == 8:
        return f'{wer}{kr} endet: KK −{c} und LE-Maximum −{a} dauerhaft → LE −{b}'
    if ev == 9:
        return f'{wer}{kr}: Verlust → GE −{a}, KK −{b}'
    if ev == 10:
        return f'{wer}{kr}, Tag {a}: die Wirkung beginnt → KK −{b}'
    if ev == 11:
        return f'{wer}{kr}, Tag {a}: Genesung, die Wirkung endet → KK +{b}'
    return f'{wer}{kr}: Ereignis {ev}'


def treffer_held(name, w):
    """Art 9, Typ 17: Schaden eines Helden-Treffers (O079)"""
    wf, art, n, c, wurf, z1, probe, gegen, saft, gift, ecl, rs, sonder, zart, ziel, sp, w10 = w[1:18]
    ziel_t = 'einen Helden' if zart == 1 else gegner(ziel)
    if art == 2:
        t = f'{name} mit bloßer Hand 1W6: Wurf {wurf}'
    else:
        t = f'{name} mit {waffe(wf)} {n}W6' + (f'{c:+d}' if c else '') + f': Wurf {wurf}'
    if art == 0 and z1:
        t += f' +{z1} KK'
    if art == 1:
        t += (', Fernkampfprobe gelungen' + (f' ({z1:+d} Entfernung)' if z1 else '')) if probe > 0 else ', Fernkampfprobe misslungen'
    if sonder == 4:
        t += f', Kukris ({gegen:+d})'
    elif gegen:
        t += f' +{gegen} gegen diese Gegnerart'
    if saft: t += f' +{saft} Saft, Kraft, Monstermacht'
    if gift: t += f' +{gift} Gift auf der Waffe'
    if ecl: t += ' ×2 Ecliptifactus'
    if w10: t += f' +W10 = {w10} (kritischer Treffer, ohne RS)'
    if rs: t += f', RS −{rs}'
    t += f' → {sp} SP auf {ziel_t}' if sp > 0 else f' → kein Schaden an {ziel_t}'
    return t + {1: ' (Ziel versteinert)', 2: ' (nur mit magischer Waffe verwundbar)', 3: ' (auf LE + 1 begrenzt: tödlicher Treffer)'}.get(sonder, '')


def treffer_gegner(name, w):
    """Art 9, Typ 18: Schaden eines Gegner-Treffers (O192)"""
    mon, art, code, wurf, rs, saft, mk, zart, ziel, sp = w[1:11]
    ziel_t = (name or 'einen Helden') if zart == 1 else gegner(ziel)
    if art == 0:
        t = f'{gegner(mon)} trifft {ziel_t}: {wuerfelcode(code)} = {wurf}'
        if saft: t += f' +{saft} Saft, Kraft, Monstermacht'
        if mk & 1: t += ', Feuer (RS zählt nicht, Schutz/Feuerbann halbieren)'
        elif rs: t += f', RS −{rs}'
        notiz = [x for b, x in ((64, 'Schutz gegen Untote −3'), (2, 'Amulett gegen Untote: kein Schaden'), (4, 'Ziel versteinert'),
                                (8, 'nur mit magischer Waffe verwundbar'), (16, 'Boron: Untote halbiert'), (32, 'Waffe zerbrochen: halbiert')) if mk & b]
        if notiz: t += ' (' + ', '.join(notiz) + ')'
        return t + f' → {sp} SP'
    if len(w) < 15:
        return f'{gegner(mon)}: Fernangriff'
    tw, at, aw, awert = w[11:15]
    t = f'{gegner(mon)} {"schießt" if art == 1 else "wirft"} auf {ziel_t}: W20 = {tw} gegen AT {at}'
    if tw > at:
        return t + ' → daneben'
    t += f', Ausweichen W20 = {aw} gegen {awert}'
    if aw <= awert:
        return t + ' → ausgewichen'
    t += f' → {wuerfelcode(code)} = {wurf}'
    if rs: t += f', RS −{rs}'
    if mk & 4: t += ' (Ziel versteinert)'
    return t + f' → {sp} SP'


def gegnerzauber(name, w):
    """Art 10: Gegnerzauber (O192): Gegner, Zauber, Zielart, Zielgegner, 3 Eig, 3 Werte, Zuschlag, 3 W20, Ergebnis"""
    mon, sp, ztyp, zid = w[0], w[1], w[2], w[3]
    if ztyp < 0:
        return f'{gegner(mon)} zaubert {nm(GZAUBER, sp)} → ohne Probe: Magie durch Rondra gesperrt'
    a, wv, z, d, r = w[4:7], w[7:10], w[10], w[11:14], w[14]
    ziel = 'auf sich selbst' if ztyp == 0 else (f'auf {name or "einen Helden"}' if ztyp == 1 else f'auf {gegner(zid)}')
    eig = '/'.join(nm(EIG, x) for x in a) + ' (' + '/'.join(str(x) for x in wv) + ')'
    wuerfe = ', '.join(str(x) for x in d)
    return f'{gegner(mon)} zaubert {nm(GZAUBER, sp)} {ziel} → Probe auf {eig}, gesamt{zuschlag(z) or " ohne Zuschlag"}: {wuerfe} → {ergebnis3(r)}'


class Leser:
    """macht aus Zahlenzeilen Klartext; eine Talent- oder Zauberzeile (Art 4/5) kuendigt die folgende Dreifachprobe an"""
    def __init__(self):
        self.vorspann = None   # (name, text) der angekuendigten Probe

    def zeile(self, roh):
        f = roh.strip().split(';')
        if len(f) < 6 or not f[0].lstrip('-').isdigit():
            return None
        try:
            art, tag, mon, jahr, minute = (int(x) for x in f[:5])
            name = f[5]
            w = [int(x) for x in f[6:] if x.strip() != '']
        except ValueError:
            return None
        zeit = f'{tag:2d}. {nm(MONAT, mon)} {jahr} Hal, {minute // 60:02d}:{minute % 60:02d}'
        txt = self.text(art, name, w)
        return None if txt is None else f'{zeit} | {txt}'

    def text(self, art, name, w):
        if art == 1 and len(w) >= 5:
            e, wert, z, wurf, r = w[:5]
            t = f'{name}: {nm(EIG, e)}-Probe{zuschlag(z)}: W20 = {wurf} gegen {nm(EIG, e)} {wert}'
            return t + (' → PATZER (20)' if r == -99 else (f' → gelungen ({r - 1} übrig)' if r > 0 else ' → misslungen'))
        if art == 3 and len(w) >= 11:
            a, wv, z, d, r = w[0:3], w[3:6], w[6], w[7:10], w[10]
            eig = '/'.join(nm(EIG, x) for x in a) + ' (' + '/'.join(str(x) for x in wv) + ')'
            wuerfe = ', '.join(str(x) for x in d if x)
            if self.vorspann and self.vorspann[0] == name:
                t = f'{self.vorspann[1]} → Probe auf {eig}, gesamt{zuschlag(z) or " ohne Zuschlag"}: {wuerfe} → {ergebnis3(r)}'
            else:
                t = f'{name}: Probe auf {eig}{zuschlag(z)}: {wuerfe} → {ergebnis3(r)}'
            self.vorspann = None
            return t
        if art == 4 and len(w) >= 6:
            ta, wert, z, fern, wurf, r = w[:6]
            if fern:
                self.vorspann = None
                t = f'{name}: {nm(TALENT, ta)}{zuschlag(z)}: W20 = {wurf} gegen Zielwert {wert}'
                if r == -1: return t + ' → PATZER (20)'
                if r == 99: return t + ' → Glückswurf (1)'
                return t + (f' → getroffen ({r - 1} übrig)' if r > 0 else ' → daneben')
            self.vorspann = (name, f'{name}: {nm(TALENT, ta)} (Talentwert {wert}){zuschlag(z)}')
            return None
        if art == 5 and len(w) >= 3:
            sp, zfw, z = w[:3]
            self.vorspann = (name, f'{name} zaubert {nm(ZAUBER, sp)} (Zauberfertigkeit {zfw}){zuschlag(z)}')
            return None
        if art in (6, 7) and len(w) >= 4:
            wert, wurf, mon, rtg = w[:4]
            self.vorspann = None
            kurz = 'AT' if art == 6 else 'PA'
            erf = ('trifft' if art == 6 else 'pariert') if (wurf <= wert and wurf != 20) else \
                  ('verfehlt' if art == 6 else 'pariert nicht')
            if wurf == 20: erf += ' (20: Patzer möglich)'
            probe = f'W20 = {wurf} gegen {kurz} {wert} → {erf}'
            if art == 6:
                if rtg == 0: wer = f'{name} attackiert {"einen Helden" if mon < 0 else gegner(mon)}'
                elif rtg == 1: wer = f'{gegner(mon)} attackiert {name}'
                elif rtg == 3: wer = f'{name} schlägt nach dem Patzer des Angreifers zurück (Gegenschlag)'
                elif rtg == 4: wer = f'{gegner(mon)} schlägt nach dem Patzer von {name} zurück (Gegenschlag)'
                else: wer = f'{gegner(mon)} attackiert einen anderen Gegner'
            else:
                if rtg == 0: wer = f'{name} pariert' if mon < 0 else f'{gegner(mon)} pariert gegen {name}'
                elif rtg == 1: wer = f'{name} pariert gegen {gegner(mon)}'
                else: wer = f'Ein Gegner pariert gegen {gegner(mon)}'
            return f'{wer}: {probe}'
        if art == 8 and len(w) >= 5:
            self.vorspann = None
            return stufe(name, w)
        if art == 9 and len(w) >= 1:
            self.vorspann = None
            return ereignis(name, w)
        if art == 10 and len(w) >= 15:
            self.vorspann = None
            return gegnerzauber(name, w)
        return f'{name}: unbekannte Zeile (Art {art})'


def main():
    a = sys.argv[1:]
    live = '--live' in a
    a = [x for x in a if x != '--live']
    if not a:
        sys.exit(__doc__)
    pfad = a[0]
    L = Leser()
    if not live:
        for roh in open(pfad, encoding='latin-1'):
            t = L.zeile(roh)
            if t: print(t)
        return
    print(f'Probenlog {SPIEL} - liest {pfad} mit (Strg+C beendet)\n')
    while not os.path.exists(pfad):
        time.sleep(0.5)
    with open(pfad, encoding='latin-1') as f:
        rest = ''
        while True:
            s = f.readline()
            if not s:
                time.sleep(0.3)
                continue
            rest += s
            if not rest.endswith('\n'):
                continue
            t = L.zeile(rest); rest = ''
            if t:
                print(t, flush=True)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
