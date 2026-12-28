# probenlog_fenster.ps1 - zeigt das Probenlog der Bugfix-Fassung live als Klartext (Konsolenfenster neben dem Spiel).
# Aufruf ueber die *_MIT_PROBENLOG.bat. Das Spiel schreibt nur Zahlen nach PROBEN.CSV, dieses Fenster liest mit.
# Laeuft mit Windows PowerShell 5.1 und PowerShell 7.
param([Parameter(Mandatory=$true)][string]$Datei, [string]$Spiel = 'Sternenschweif')
$ErrorActionPreference = 'Stop'
try { $Host.UI.RawUI.WindowTitle = "Probenlog $Spiel" } catch {}
$EIG = @('MU', 'KL', 'CH', 'FF', 'GE', 'IN', 'KK', 'AG', 'HA', 'RA', 'GG', 'TA', 'NG', 'JZ')
$TALENT = @('Waffenlos', 'Hiebwaffen', 'Stichwaffen', 'Schwerter', 'Äxte', 'Speere', 'Zweihänder', 'Schusswaffen', 'Wurfwaffen', 'Akrobatik', 'Klettern', 'Körperbeh.', 'Reiten', 'Schleichen', 'Schwimmen', 'Selbstbeh.', 'Tanzen', 'Verstecken', 'Zechen', 'Bekehren', 'Betören', 'Feilschen', 'Gassenwissen', 'Lügen', 'Menschenkennt.', 'Schätzen', 'Fährtensuchen', 'Fesseln', 'Orientierung', 'Pflanzenkunde', 'Tierkunde', 'Wildnisleben', 'Alchimie', 'Alte Sprachen', 'Geographie', 'Geschichte', 'Götter/Kulte', 'Kriegskunst', 'Lesen', 'Magiekunde', 'Sprachen', 'Abrichten', 'Fahrzeuge', 'Falschspiel', 'Gift heilen', 'Krankheit heilen', 'Wunden heilen', 'Musizieren', 'Schlösser', 'Taschendieb', 'Gefahrensinn', 'Sinnesschärfe')
$ZAUBER = @('-', 'Beherrschung', 'Destructibo', 'Gardianum', 'Illusionen', 'Verwandlung', 'Band und Fessel', 'Bannbaladin', 'Böser Blick', 'Grosse Gier', 'Gr. Verwirrung', 'Herr der Tiere', 'Horriphobus', 'Magischer Raub', 'Respondami', 'Sanftmut', 'Somnigravis', 'Zwingtanz', 'Furor Blut', 'Geister bannen', 'Geister rufen', 'Heptagon', 'Krähenruf', 'Skelettarius', 'Elementare', 'Nihilatio', 'Solidirid', 'Axxeleratus', 'Foramen', 'Motoricus', 'Spurlos', 'Transversalis', 'Über Eis', 'Balsam', 'Hexenspeichel', 'Klarum Purum', 'Ruhe Körper', 'Tiere heilen', 'Adleraug', 'Analüs', 'Eigenschaften', 'Exposami', 'Odem Arcanum', 'Penetrizzel', 'Sensibar', 'Chamaelioni', 'Duplicatus', 'Harmlos', 'Hexenknoten', 'Blitz', 'Ecliptifactus', 'Eisenrost', 'Fulminictus', 'Ignifaxius', 'Plumbumbarum', 'Radau', 'Saft Kraft', 'Scharfes Auge', 'Hexenblick', 'Nekropathia', 'Adler, Wolf', 'Arcano', 'Armatrutz', 'CH steigern', 'Feuerbann', 'FF steigern', 'GE steigern', 'IN steigern', 'KK steigern', 'KL steigern', 'MU steigern', 'Mutabili', 'Paralü', 'Salander', 'See und Fluss', 'Visibili', 'Abvenenum', 'Aeolitus', 'Brenne', 'Claudibus', 'Dunkelheit', 'Erstarre', 'Flim Flam', 'Schmelze', 'Silentium', 'Sturmgebrüll')
$GEGNER = @('', 'Oger', 'Ork', 'Goblin', 'Heshthot', 'Säbelzahntiger', 'Skelett', 'Waldschrat', 'Mumie', 'Harpyie', 'Waldspinne', 'Schröter (groß)', 'Pirat', 'Steuermann', 'Kapitän', 'Streuner', 'Zombie', 'Heshthot', 'Druide', 'Druide', 'Thorwaler', 'Thorwaler', 'Thorwaler', 'Thorwaler', 'Goblin', 'Goblin', 'Ork', 'Ork', 'Pirat', 'Pirat', 'Streuner', 'Streuner', 'Streuner', 'Skelett', 'Folterknecht', 'Grimwolf', 'Grimwolf', 'Höhlenspinne', 'Höhlenspinne', 'Höhlenspinne', 'Krieger', 'Gardist', 'Gardist', 'Gardist', 'Krieger', 'Mumie', 'Magier', 'Magier', 'Zauberer', 'Zauberer', 'Zwerg', 'Arkandor', 'Mammut', 'Kultist', 'Kultist', 'Kultist', 'Kultist', 'Priester', 'Priester', 'Hohepriester', 'Estorik', 'Piratenboss', 'Pirat', 'Magier', 'Zwergenveteran', 'Räuber', 'Räuber', 'Räuber', 'Räuber', 'Räuber', 'Gorah', 'Steppenhund', 'Ork', 'Pirat', 'Gardist', 'Waldlöwe', 'Spinnendämon', 'Heshthot', 'Troll', 'Ghul', 'Zant', 'Sumpfrantze', 'Feuergeist', 'Praioskrieger', 'Kaufmann', 'Edelmann', 'Priester', 'Räuberhauptmann', 'Gardehauptmann', 'Bettler', 'Bettler', 'Orkveteran', 'Kriegsoger', 'Skelettkrieger', 'Kriegshund', 'Zwerg (untot)', 'Gargoyle', 'Gargoyle', 'Golem', 'Kampfmagier', 'Krieger', 'Streuner', 'Ritter', 'Ritter', 'Büttel', 'Berglöwe', 'Aventurier', 'Aventurier', 'Kampfhund', 'Krieger', 'Wolf', 'Wolf', 'Elf', 'Elfenveteran', 'Schlinger', 'Zombie', 'Skelett', 'Jäger', 'Jäger', 'Jäger', 'Orkveteran', 'Ork', 'Hexe', '')
$MONAT = @('', 'Praios', 'Rondra', 'Efferd', 'Travia', 'Boron', 'Hesinde', 'Firun', 'Tsa', 'Phex', 'Peraine', 'Ingerimm', 'Rahja', 'Namenlose Tage')
$GZAUBER = @('-', 'Verwandlung beenden', 'Bannbaladin', 'Böser Blick', 'Horriphobus', 'Axxeleratus', 'Balsam', 'Blitz', 'Eisenrost', 'Fulminictus', 'Ignifaxius', 'Plumbumbarum', 'Saft, Kraft, Monstermacht', 'Armatrutz', 'Paralü')
$KRANKHEIT = @('keine', 'Wundfieber', 'Dumpfschädel', 'Blaue Keuche', 'Paralyse', 'Schlachtfeldfieber', 'Frostschäden', 'Tollwut')
$GOTT = @('ungenutzter Eintrag 0', 'Praios', 'Rondra', 'Efferd', 'Travia', 'Boron', 'Hesinde', 'Firun', 'Tsa', 'Phex', 'Peraine', 'Ingerimm', 'Rahja', 'Swafnir', 'Ifirn')
$LAGER = @('Wildnis', 'Stadt', 'Dungeon')
$GUNST_ANLASS = @{ 2 = 'Spende im Tempel'; 3 = 'Wunder erbeten (−10 je Bitte)'; 14 = 'Zwergenbinge: Spende am Ingerimm-Altar'; 15 = 'Zwergenbinge: Grollen im Berg (Frevel)'; 16 = 'Zwergenbinge: Feuer am Ingerimm-Altar entzündet'; 17 = 'Dungeon 16: Schatztruhe, Opfer'; 18 = 'Dungeon 16: Schatztruhe, Frevel'; 19 = 'Dungeon 16: Wasserbecken'; 20 = 'Phex-Finale: alle Götter'; 21 = 'Phex-Finale: Phex'; 22 = 'Tsa-Opferschale: Spende'; 23 = 'Tsa-Opferschale: nichts gegeben'; 24 = 'Tsa-Opferschale: nichts gegeben'; 25 = 'Zwergengrab: Kriegsbeil genommen'; 26 = 'Zwergengrab: Kriegsbeil genommen'; 27 = 'Zwergengrab: Frevel'; 28 = 'Dungeon 13: Lavaschacht'; 29 = 'Leiche begraben'; 30 = 'Leiche liegen gelassen (Boron)'; 31 = 'Leiche liegen gelassen (Rondra)'; 32 = 'Reiseereignis 94'; 33 = 'Spende an einem Schrein'; 34 = 'Spende verweigert (alle Götter −3)'; 35 = 'Spende gegeben (alle Götter +1)'; 36 = 'Orkfestung, Ebene 1'; 37 = 'Statue des Brazoragh zerstört'; 38 = 'Brazoragh geopfert'; 39 = 'Statue des Brazoragh nicht beachtet'; 40 = 'Orkfestung, Ebene 3'; 41 = 'Orkfestung, Ebene 3 (Frevel)' }
$KAMPF = @{ 0 = 'FST004'; 1 = 'FST004_2'; 2 = 'FST004_3'; 3 = 'FST043'; 4 = 'FST072'; 5 = 'RFIGHT01'; 6 = 'RFIGHT02'; 7 = 'RFIGHT03'; 8 = 'RFIGHT11'; 9 = 'FST110'; 10 = 'RFIGHT51'; 11 = 'RFIGHT52'; 12 = 'RFIGHT53'; 13 = 'RFIGHT61'; 14 = 'RFIGHT04'; 15 = 'RFIGHT54'; 16 = 'RFIGHT06'; 17 = 'RFIGHT56'; 18 = 'RFIGHT05'; 19 = 'RFIGHT55'; 20 = 'RFIGHT07'; 21 = 'RFIGHT57'; 22 = 'RFIGHT08'; 23 = 'RFIGHT58'; 24 = 'RFIGHT59'; 25 = 'RFIGHT10'; 26 = 'RFIGHT60'; 27 = 'FST008_1'; 28 = 'RFIGHT12'; 29 = 'RFIGHT62'; 30 = 'FST008_2'; 31 = 'FST008_3'; 32 = 'FST037'; 33 = 'RFIGHT14'; 34 = 'RFIGHT64'; 35 = 'RFIGHT15'; 36 = 'RFIGHT65'; 37 = 'RFIGHT13'; 38 = 'RFIGHT63'; 39 = 'RFIGHT09'; 40 = 'FST089'; 41 = 'FST024'; 42 = 'FST097'; 43 = 'FST008_4'; 44 = 'FST006_3'; 45 = 'FST006_4'; 46 = 'FST007_4'; 47 = 'FST022_3'; 48 = 'FST022_4'; 49 = 'FST048_2'; 50 = 'FST048_1'; 51 = 'FST089_2'; 52 = 'FST089_3'; 53 = 'FST099_3'; 54 = 'FST099_4'; 55 = 'FST100_1'; 56 = 'FST100_2'; 57 = 'FST100_3'; 58 = 'FST100_4'; 59 = 'FST119_1'; 60 = 'FST119_2'; 61 = 'FST126_1'; 62 = 'FST126_2'; 63 = 'FST128_1'; 64 = 'FST128_2'; 65 = 'FST128_3'; 66 = 'FST128_4'; 67 = 'FST144_3'; 68 = 'FST144_4'; 69 = 'FST152_3'; 70 = 'FST152_4'; 71 = 'FST166_3'; 72 = 'FST166_4'; 73 = 'FST186_3'; 74 = 'FST186_4'; 75 = 'FST187_3'; 76 = 'FST187_4'; 77 = 'FST193'; 78 = 'FST163_2'; 79 = 'FST163_1'; 80 = 'FST020_1'; 81 = 'FST020_2'; 82 = 'FST020_3'; 83 = 'FST020_4'; 84 = 'FST200_4'; 85 = 'FST200_3'; 86 = 'FST217_3'; 87 = 'FST217_4'; 88 = 'FST250_4'; 89 = 'FST250_3'; 90 = 'FST225_3'; 91 = 'FST225_6'; 92 = 'FST225_4'; 93 = 'FST225_8'; 94 = 'FRP197_1'; 95 = 'FST225_7'; 96 = 'FST225_1'; 97 = 'FST225_2'; 98 = 'FST225_5'; 99 = 'RF09_1'; 100 = 'RF59_2'; 101 = 'RF59_1'; 102 = 'RF11_1'; 103 = 'RF11_2'; 104 = 'RF11_3'; 105 = 'RF11_4'; 106 = 'RF51_2'; 107 = 'RF51_1'; 108 = 'RF53_1'; 109 = 'RF53_2'; 110 = 'RF53_3'; 111 = 'RF53_4'; 112 = 'RF54_2'; 113 = 'RF54_1'; 114 = 'RF56_1'; 115 = 'RF56_2'; 116 = 'RF56_3'; 117 = 'RF56_4'; 118 = 'RF55_2'; 119 = 'RF55_1'; 120 = 'RF57_2'; 121 = 'RF57_1'; 122 = 'RF57_4'; 123 = 'RF57_3'; 124 = 'RF58_1'; 125 = 'RF58_2'; 126 = 'RF60_1'; 127 = 'RF60_2'; 128 = 'FRP83_2A'; 129 = 'FRP83_2B'; 130 = 'FST004_1'; 131 = 'FST000'; 132 = 'FST179_1'; 133 = 'FST179_2'; 134 = 'RF61_1'; 135 = 'RF61_2'; 136 = 'RF62_1'; 137 = 'RF62_2'; 138 = 'RF67'; 139 = 'RF63_1'; 140 = 'RF63_2'; 141 = 'RF65_1'; 142 = 'RF65_2'; 143 = 'RF64_1'; 144 = 'RF64_2'; 145 = 'RF66_1'; 146 = 'RF66_2'; 147 = 'RF52_1'; 148 = 'RF52_2'; 149 = 'NORDTOR'; 150 = 'SUEDTOR'; 151 = 'GEB60_V'; 152 = 'GEB60_U'; 153 = 'FST149'; 154 = 'GEB56'; 155 = 'SUMPF12'; 156 = 'SUMPF10'; 157 = 'HOLDUP'; 158 = 'PATROL'; 159 = 'FST048_B'; 160 = 'MARKTHALLE'; 161 = 'GEB52UNV'; 162 = 'GEB52VER'; 163 = 'GEB59UNV'; 164 = 'GEB59VOR'; 165 = 'ALTAR'; 166 = 'FALLE22_3'; 167 = 'CITYLOTH'; 168 = 'TRAP1'; 169 = 'HEXE_FIGHT'; 170 = 'TROLL_FIGHT' }
$WAFFE = @{ 1 = 'Schwert'; 2 = 'Knüppel'; 3 = 'Säbel'; 4 = 'Messer'; 5 = 'Speer'; 6 = 'Kurzschwert'; 8 = 'Kriegsbeil (alte Axt)'; 9 = 'Kurzbogen'; 10 = 'Pfeil'; 11 = 'Streitaxt'; 12 = 'Armbrust'; 13 = 'Bolzen'; 14 = 'Dolch'; 16 = 'Wurfbeil'; 17 = 'Wurfstern'; 18 = 'Zweihänder'; 19 = 'Langbogen'; 20 = 'Morgenstern'; 21 = 'Vulkanglasdolch'; 33 = 'Wurfaxt'; 44 = 'Pike'; 66 = 'Streitkolben'; 67 = 'Degen'; 68 = 'Florett'; 69 = 'Kampfstab'; 71 = 'Peitsche'; 98 = 'Wurfmesser'; 99 = 'Sichel'; 100 = 'Sense'; 101 = 'Kriegshammer'; 102 = 'Dreizack'; 103 = 'Hellebarde'; 104 = 'Dreschflegel'; 105 = 'Zweililien'; 106 = 'Ochsenherde'; 107 = 'Basiliskenzunge'; 108 = 'Ogerfänger'; 109 = 'Mengbilar'; 110 = 'Dolch (schwer)'; 111 = 'Rondrakamm'; 112 = 'Entermesser'; 113 = 'Bastardschwert'; 114 = 'Tuzakmesser'; 115 = 'Rabenschnabel'; 116 = 'Brabakbengel'; 117 = 'Rapier'; 118 = 'Khunchomer'; 119 = 'Doppelkhunchomer'; 133 = 'Zauberstab'; 134 = 'Skraja'; 135 = 'Kriegsbeil (Zwergengrab)'; 136 = 'Orknase'; 137 = 'Schneidzahn'; 138 = 'Robbentöter'; 139 = 'Wolfmesser'; 140 = 'Hexenbesen'; 158 = 'Bastardschwert (magisch)'; 159 = 'Orknase (magisch)'; 160 = 'Kurzschwert (magisch)'; 161 = 'Sichel (magisch)'; 172 = 'Säbel (magisch)'; 178 = 'Zweihänder (magisch)'; 179 = 'Asthenilmesser'; 193 = 'Kukrisdolch'; 199 = 'Schwert (magisch)'; 200 = 'Kukrismengbilar'; 214 = 'Silberstreitkolben'; 216 = 'Speer (magisch)'; 218 = 'Wurfdolch'; 224 = 'Asthenil Dolch'; 235 = 'Asthenilschwert'; 255 = 'Schwert des Artherion'; 256 = 'Bogen des Artherion'; 257 = 'Schwere Armbrust'; 258 = 'Wurfaxt (golden)'; 274 = 'Orksäbel'; 276 = 'Orkbeil'; 277 = 'Gruufhai'; 284 = 'Borndorn'; 298 = 'Streitkolben (magisch)'; 317 = 'Orkbogen'; 340 = 'Schwert (reich verzierter Griff)'; 348 = 'Drachentöter'; 349 = 'Zweihänder (2. Fassung)' }
function Nm($liste, [int]$i) { if ($i -ge 0 -and $i -lt $liste.Count) { $liste[$i] } else { "Nr. $i" } }
function Gegner([int]$i) { if ($i -gt 0 -and $i -lt $GEGNER.Count) { $GEGNER[$i] } else { "Gegner Nr. $i" } }
function Zuschlag([int]$z) { if ($z -gt 0) { " erschwert um $z" } elseif ($z -lt 0) { " erleichtert um $(-$z)" } else { '' } }
function Erg3([int]$r) { if ($r -eq -99) { 'PATZER (zweimal 20)' } elseif ($r -gt 0) { "gelungen, $($r - 1) Punkte übrig" } else { "misslungen, $(1 - $r) Punkte zu wenig" } }
# ab 1.5: Art 6 Richtung 3/4, Art 9 (Ereignisse, Schaden), Art 10 (Gegnerzauber) - gleiche Texte wie probenlog.py
function Vz([int]$x) { if ($x -ge 0) { "+$x" } else { "$x" } }
function Z32([int]$hi, [int]$lo) { $v = ([long]($hi -band 0xFFFF) * 65536) + ($lo -band 0xFFFF); if ($v -ge 2147483648) { $v - 4294967296 } else { $v } }
function Kampfname([int]$i) { if ($KAMPF.ContainsKey($i)) { $KAMPF[$i] } else { "Nr. $i" } }
function Waffe([int]$i) { if ($WAFFE.ContainsKey($i)) { $WAFFE[$i] } else { "Gegenstand $i" } }
function Wuerfelcode([int]$c) {
    $n = ($c -shr 12) -band 15; $s = ($c -shr 8) -band 15; $z = $c -band 0xFF; if ($z -ge 128) { $z -= 256 }
    $seiten = switch ($s) { 1 { 6 } 2 { 20 } 3 { 3 } 4 { 4 } default { 100 } }
    $t = "${n}W$seiten"; if ($z) { $t += (Vz $z) }; $t
}
function Krankheit([string]$name, $w) {
    $kr = Nm $KRANKHEIT $w[1]; $ev = $w[2]; $a = $w[3]; $b = $w[4]; $c = $w[5]; $wer = if ($name) { "${name}: " } else { '' }
    switch ($ev) {
        1 { return "$wer$kr, Tag ${b}: Schaden → $a LE" }
        2 { return "$wer${kr}: Verschlimmerung zu Blauer Keuche W100 = $a, bei höchstens $b → $(if ($c) { 'JA, jetzt Blaue Keuche' } else { 'nein' })" }
        3 { return "$wer$kr, Tag ${a}: Krankheitsdauer $b Tage → $(if ($c) { 'Genesung beginnt' } else { 'noch krank' })" }
        4 { return "$wer${kr}: Wurf auf das Ende W100 = $a, bei höchstens $b → $(if ($c) { 'die Krankheit endet' } else { 'noch krank' })" }
        5 { return "$wer${kr}: Todeswurf W100 = $a, bei höchstens $b → $(if ($c) { 'STIRBT' } else { 'überlebt' })" }
        6 { return "$wer${kr}: Wurf auf dauerhaften Schaden W100 = $a, bei höchstens $b → $(if ($c) { 'GE −1 dauerhaft' } else { 'nein' })" }
        7 { return "$wer${kr}: ganz überstanden" }
        8 { return "$wer$kr endet: KK −$c und LE-Maximum −$a dauerhaft → LE −$b" }
        9 { return "$wer${kr}: Verlust → GE −$a, KK −$b" }
        10 { return "$wer$kr, Tag ${a}: die Wirkung beginnt → KK −$b" }
        11 { return "$wer$kr, Tag ${a}: Genesung, die Wirkung endet → KK +$b" }
    }
    "$wer${kr}: Ereignis $ev"
}
function TrefferHeld([string]$name, $w) {
    $wf = $w[1]; $art = $w[2]; $n = $w[3]; $c = $w[4]; $wurf = $w[5]; $z1 = $w[6]; $probe = $w[7]; $gegen = $w[8]; $saft = $w[9]
    $gift = $w[10]; $ecl = $w[11]; $rs = $w[12]; $sonder = $w[13]; $zart = $w[14]; $ziel = $w[15]; $sp = $w[16]; $w10 = $w[17]
    $zielT = if ($zart -eq 1) { 'einen Helden' } else { Gegner $ziel }
    if ($art -eq 2) { $t = "$name mit bloßer Hand 1W6: Wurf $wurf" } else { $t = "$name mit $(Waffe $wf) ${n}W6"; if ($c) { $t += (Vz $c) }; $t += ": Wurf $wurf" }
    if ($art -eq 0 -and $z1) { $t += " +$z1 KK" }
    if ($art -eq 1) { if ($probe -gt 0) { $t += ', Fernkampfprobe gelungen'; if ($z1) { $t += " ($(Vz $z1) Entfernung)" } } else { $t += ', Fernkampfprobe misslungen' } }
    if ($sonder -eq 4) { $t += ", Kukris ($(Vz $gegen))" } elseif ($gegen) { $t += " +$gegen gegen diese Gegnerart" }
    if ($saft) { $t += " +$saft Saft, Kraft, Monstermacht" }
    if ($gift) { $t += " +$gift Gift auf der Waffe" }
    if ($ecl) { $t += ' ×2 Ecliptifactus' }
    if ($w10) { $t += " +W10 = $w10 (kritischer Treffer, ohne RS)" }
    if ($rs) { $t += ", RS −$rs" }
    if ($sp -gt 0) { $t += " → $sp SP auf $zielT" } else { $t += " → kein Schaden an $zielT" }
    switch ($sonder) { 1 { $t += ' (Ziel versteinert)' } 2 { $t += ' (nur mit magischer Waffe verwundbar)' } 3 { $t += ' (auf LE + 1 begrenzt: tödlicher Treffer)' } }
    $t
}
function TrefferGegner([string]$name, $w) {
    $mon = $w[1]; $art = $w[2]; $code = $w[3]; $wurf = $w[4]; $rs = $w[5]; $saft = $w[6]; $mk = $w[7]; $zart = $w[8]; $ziel = $w[9]; $sp = $w[10]
    $zielT = if ($zart -eq 1) { if ($name) { $name } else { 'einen Helden' } } else { Gegner $ziel }
    if ($art -eq 0) {
        $t = "$(Gegner $mon) trifft ${zielT}: $(Wuerfelcode $code) = $wurf"
        if ($saft) { $t += " +$saft Saft, Kraft, Monstermacht" }
        if ($mk -band 1) { $t += ', Feuer (RS zählt nicht, Schutz/Feuerbann halbieren)' } elseif ($rs) { $t += ", RS −$rs" }
        $notiz = @()
        foreach ($p in @(@(64, 'Schutz gegen Untote −3'), @(2, 'Amulett gegen Untote: kein Schaden'), @(4, 'Ziel versteinert'), @(8, 'nur mit magischer Waffe verwundbar'), @(16, 'Boron: Untote halbiert'), @(32, 'Waffe zerbrochen: halbiert'))) { if ($mk -band $p[0]) { $notiz += $p[1] } }
        if ($notiz.Count) { $t += ' (' + ($notiz -join ', ') + ')' }
        return "$t → $sp SP"
    }
    if ($w.Count -lt 15) { return "$(Gegner $mon): Fernangriff" }
    $tw = $w[11]; $at = $w[12]; $aw = $w[13]; $awert = $w[14]
    $wie = if ($art -eq 1) { 'schießt' } else { 'wirft' }
    $t = "$(Gegner $mon) $wie auf ${zielT}: W20 = $tw gegen AT $at"
    if ($tw -gt $at) { return "$t → daneben" }
    $t += ", Ausweichen W20 = $aw gegen $awert"
    if ($aw -le $awert) { return "$t → ausgewichen" }
    $t += " → $(Wuerfelcode $code) = $wurf"
    if ($rs) { $t += ", RS −$rs" }
    if ($mk -band 4) { $t += ' (Ziel versteinert)' }
    "$t → $sp SP"
}
function Ereignis([string]$name, $w) {
    $typ = $w[0]; $wer = if ($name) { "${name}: " } else { '' }
    if ($typ -eq 1 -and $w.Count -ge 5) { return "Kampf $(Kampfname $w[1]): höchstens $($w[2]) Gegner gewürfelt → $($w[4]) von $($w[3]) Gegnern der Kampfliste kämpfen mit" }
    if ($typ -eq 2 -and $w.Count -ge 8) {
        $t = "Lager ($(Nm $LAGER $w[5]), $($w[6]) Std.)"
        if ($w[3]) { return "${t}: Travias Segen → kein Überfallwurf, kein Überfall" }
        if ($w[7]) { return "${t}: Überfall vorgegeben → Überfall in der $($w[4] + 1). Wache" }
        $mit = if ($w[2] -eq 25) { 'ohne' } else { 'mit' }
        $e = if ($w[4] -ge 0) { "Überfall in der $($w[4] + 1). Wache" } else { 'kein Überfall' }
        return "${t}: Überfallwurf W100 = $($w[1]), Überfall bei höchstens $($w[2]) ($mit Wache) → $e"
    }
    if ($typ -eq 4 -and $w.Count -ge 7 -and $w[1] -gt 1) { return "Reise, Weg $($w[4]) (Gelände $($w[5]), Stufe $($w[6])) – W$($w[2]) = $($w[1]), Begegnung bei 1 → keine Begegnung" }
    if ($typ -eq 4 -and $w.Count -ge 7 -and $w[3] -eq 1) { return "Reise, Weg $($w[4]) (Gelände $($w[5]), Stufe $($w[6])) – W$($w[2]) = $($w[1]), Begegnung bei 1 → Zufallsbegegnung" }
    if ($typ -eq 4 -and $w.Count -ge 7) { return "Reise, Weg $($w[4]) (Gelände $($w[5]), Stufe $($w[6])) – W$($w[2]) = $($w[1]), Begegnung bei 1 → entfällt wegen Wegereignis oder Gelände" }
    if ($typ -eq 31 -and $w.Count -ge 3) { return "Kampf $(Kampfname $w[1]) (ID $($w[1])), feste Kampfliste → $($w[2]) Gegner" }
    if ($typ -eq 32 -and $w.Count -ge 3 -and $w[2] -eq 1) { return "Reise, Gefahr $($w[1]), Kampf ab 20 → KAMPF" }
    if ($typ -eq 32 -and $w.Count -ge 3) { return "Reise, Gefahr $($w[1]), Kampf ab 20 → kein Kampf" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 1 -and $w[6] -lt 0) { return "Wildnislager, W100 = $($w[2]) → Kampf vorgegeben" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 1 -and $w[5] -eq 1) { return "Wildnislager, Besuch – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Besucherauswahl" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 1) { return "Wildnislager, Besuch – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Kampfzweig" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 2 -and $w[5] -eq 1) { return "Besuch am Weg $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Auswahl möglich" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 2) { return "Besuch am Weg $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Besuch" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 3 -and $w[5] -eq 1) { return "Reise, Hinterhalt – W$($w[3]) = $($w[2]), über $($w[4]) → zweite Variante" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 3) { return "Reise, Hinterhalt – W$($w[3]) = $($w[2]), über $($w[4]) → erste Variante" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 4 -and $w[5] -eq 1) { return "Stadtereignis – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Ereigniswurf gelungen" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 4) { return "Stadtereignis – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Zufallsereignis" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 5 -and $w[5] -eq 1) { return "Dungeon 3, Geheimtürverdacht – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Verdacht" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 5) { return "Dungeon 3, Geheimtürverdacht – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Verdacht" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 6 -and $w[5] -eq 1) { return "Dungeon 6, Überfall – W$($w[3]) = $($w[2]), höchstens $($w[4]) → KAMPF" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 6) { return "Dungeon 6, Überfall – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Kampf" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 7 -and $w[5] -eq 1) { return "Reise, Weg $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → KAMPF" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 7) { return "Reise, Weg $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Kampf" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 8 -and $w[5] -eq 1) { return "Dungeon 7, Höhle – W$($w[3]) = $($w[2]), höchstens $($w[4]) → KAMPF" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 8) { return "Dungeon 7, Höhle – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Kampf" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 9 -and $w[5] -eq 1) { return "Dungeon 7, Feld $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Gegner zugelost" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 9) { return "Dungeon 7, Feld $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → keine Zuteilung" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 10 -and $w[5] -eq 1) { return "Dungeon 8, Alarm – W$($w[3]) = $($w[2]), höchstens $($w[4]) → KAMPF" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 10) { return "Dungeon 8, Alarm – W$($w[3]) = $($w[2]), höchstens $($w[4]) → kein Kampf" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 11 -and $w[5] -eq 1) { return "Dungeon 8, Feld $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → Gegner zugelost" }
    if ($typ -eq 33 -and $w.Count -ge 7 -and $w[1] -eq 11) { return "Dungeon 8, Feld $($w[6]) – W$($w[3]) = $($w[2]), höchstens $($w[4]) → keine Zuteilung" }
    if ($typ -eq 38 -and $w.Count -ge 5) { return "Kampf $($w[1]) beendet – $($w[2]) AP insgesamt, je $($w[4]) AP · Empfänger $($w[3])" }
    if ($typ -eq 37 -and $w.Count -ge 6 -and $w[3] -eq 0 -and $w[4] -eq 0 -and $w[5] -eq 0) { return "Dungeon $($w[1]), Feld $($w[2]) → kein Kampf" }
    if ($typ -eq 37 -and $w.Count -ge 6) { return "Dungeon $($w[1]), Feld $($w[2]) → KAMPF (Gegner $($w[3])/$($w[4])/$($w[5]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 1 -and $w[4] -gt 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 50/90 → Ersatztabelle W4 = $($w[4]), KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 1) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 50/90 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 4) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/50/70 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 5 -and $w[4] -gt 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 30/50/70 → Ersatztabelle W4 = $($w[4]), KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 5) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 30/50/70 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 6 -and $w[4] -gt 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/40/60/80 → Ersatztabelle W4 = $($w[4]), KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 6) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/40/60/80 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 7 -and $w[4] -gt 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/40/60/80 → Ersatztabelle W4 = $($w[4]), KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 7) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/40/60/80 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 8 -and $w[4] -gt 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/40/60/80 → Ersatztabelle W4 = $($w[4]), KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 8) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 20/40/60/80 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 10) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 40/60 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 11) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 40/60 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 12 -and $w[3] -eq 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 40 → kein Kampf" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 12) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 40 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[1] -eq 13) { return "Dungeonlager $($w[1]), W100 = $($w[2]), Grenzen 40/60 → KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 34 -and $w.Count -ge 5 -and $w[3] -eq 0) { return "Dungeonlager $($w[1]), W100 = $($w[2]) ohne Einfluss → kein Kampf" }
    if ($typ -eq 34 -and $w.Count -ge 5) { return "Dungeonlager $($w[1]), W100 = $($w[2]) ohne Einfluss → W4 = $($w[4]), KAMPF (Gruppe $($w[3]))" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 6) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → LE-Änderung $($w[5]), $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 6) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → LE-Änderung $($w[5]), $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[2] -eq -4) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → abgebrochen, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[2] -eq -4) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → abgebrochen, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[2] -eq -2) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → misslungen, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[2] -eq -2) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → misslungen, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 1 -and $w[5] -eq 1 -and $w[3] -gt 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Versteinerung aufgehoben, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 1 -and $w[5] -eq 1 -and $w[3] -gt 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Versteinerung aufgehoben, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 1 -and $w[5] -eq 2 -and $w[3] -gt 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Pilzverwandlung aufgehoben, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 1 -and $w[5] -eq 2 -and $w[3] -gt 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Pilzverwandlung aufgehoben, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 1 -and $w[5] -eq 1) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Aufhebung der Versteinerung versucht, AE aufgebraucht, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 1 -and $w[5] -eq 1) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Aufhebung der Versteinerung versucht, AE aufgebraucht, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 1 -and $w[5] -eq 2) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Aufhebung der Pilzverwandlung versucht, AE aufgebraucht, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 1 -and $w[5] -eq 2) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Aufhebung der Pilzverwandlung versucht, AE aufgebraucht, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 1) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel nicht verwandelt, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 1) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel nicht verwandelt, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 2 -and $w[5] -eq 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Kristallkugel schützt, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 2 -and $w[5] -eq 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Kristallkugel schützt, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 3 -and $w[5] -eq 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Kristallkugel schützt, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 3 -and $w[5] -eq 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Kristallkugel schützt, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 4 -and $w[5] -eq 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Kristallkugel schützt, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 4 -and $w[5] -eq 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Kristallkugel schützt, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 2) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel greift nicht mehr an, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 2) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel greift nicht mehr an, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 3) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel kämpft gegen die eigene Gruppe, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 3) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel kämpft gegen die eigene Gruppe, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 4) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel flieht verängstigt, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 4) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel flieht verängstigt, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 5) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Attacken +1, AT +1, PA +1, BP ×2, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 5) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Attacken +1, AT +1, PA +1, BP ×2, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 7) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → 3 Runden geblendet, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 7) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → 3 Runden geblendet, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 8 -and $w[5] -eq 1) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Waffe zerbrochen, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 8 -and $w[5] -eq 1) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Waffe zerbrochen, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 8) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → keine Waffe zerbrochen, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 8) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → keine Waffe zerbrochen, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 11) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → AT −3, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 11) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → AT −3, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 12) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → AT +5, PA −5, TP +5, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 12) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → AT +5, PA −5, TP +5, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 13) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → RS +$($w[5]), $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 13) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → RS +$($w[5]), $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0 -and $w[1] -eq 14) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel versteinert, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[1] -eq 14) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → Ziel versteinert, $($w[3]) AE übrig" }
    if ($typ -eq 35 -and $w.Count -ge 6 -and $w[4] -ge 0) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → ausgeführt, $($w[3]) AE übrig, Gardianum $($w[4])" }
    if ($typ -eq 35 -and $w.Count -ge 6) { return "Gegnerzauber $(Nm $GZAUBER $w[1]) → ausgeführt, $($w[3]) AE übrig" }
    if ($typ -eq 36 -and $w.Count -ge 3 -and $w[2] -eq 0) { return "Lager am Weg $($w[1]) → kein Besuch" }
    if ($typ -eq 36 -and $w.Count -ge 3 -and $w[2] -eq 1) { return "Lager am Weg $($w[1]) → Landstreicher" }
    if ($typ -eq 36 -and $w.Count -ge 3 -and $w[2] -eq 2) { return "Lager am Weg $($w[1]) → Druide" }
    if ($typ -eq 36 -and $w.Count -ge 3 -and $w[2] -eq 3) { return "Lager am Weg $($w[1]) → Gaukler" }
    if ($typ -eq 36 -and $w.Count -ge 3 -and $w[2] -eq 4) { return "Lager am Weg $($w[1]) → Jäger" }
    if ($typ -eq 9 -and $w.Count -ge 5) { $e = if ($w[4]) { 'ANGESTECKT' } else { 'nicht angesteckt' }; return "${wer}Krankheitsprobe $(Nm $KRANKHEIT $w[1]): W100 = $($w[2]), bei höchstens $($w[3]) → $e" }
    if ($typ -eq 10 -and $w.Count -ge 4) { return "${wer}Gardianum-Schild mit $($w[1]) AE: +$($w[2]) → Schild jetzt $($w[3])" }
    if ($typ -eq 12 -and $w.Count -ge 7) {
        $t = "Reise, Art der Begegnung (Gelände $($w[1]), Stufe $($w[4])): W60 = $($w[2]) → "
        if ($w[3] -eq 99) { return "${t}keine Begegnung" }
        $k = if ($w[6]) { ' → KAMPF' } else { ' → kein Kampf' }
        return "${t}Begegnung Nr. $($w[3]), $($w[5]) Gegner$k"
    }
    if ($typ -eq 14 -and $w.Count -ge 8) {
        $t = "${wer}Regeneration im Schlaf (Lager $(Vz $w[1])): W6 LE = $($w[2]), W6 AE = $($w[3])"
        if ($w[5]) { $t += ", Ruhe Körper +W10 = $($w[5])" }
        if ($w[4]) { $t += ", Rastbonus $(Vz $w[4])" }
        return "$t → LE $(Vz $w[6]), AE $(Vz $w[7])"
    }
    if ($typ -eq 15 -and $w.Count -ge 4) {
        $vorher = switch ($w[2]) { -1 { 'krank' } 0 { 'gesund' } 1 { 'Genesung' } default { "$($w[2])" } }
        $e = if ($w[3]) { 'neu begonnen' } else { 'kein neues Wundfieber' }
        return "${wer}Wundfieber nach misslungener Wundheilung (vorher $vorher): W20 = $($w[1]), bei höchstens 7 → $e"
    }
    if ($typ -eq 16 -and $w.Count -ge 10) {
        if ($w[2] -eq 0) { $z = if ($w[4] -eq 1) { 'einen Helden' } else { Gegner $w[5] }; $t = "$wer$(Nm $ZAUBER $w[1]) auf ${z}: $($w[6]) SP" }
        else {
            $z = if ($w[4] -eq 1) { if ($name) { $name } else { 'einen Helden' } } else { Gegner $w[5] }
            $t = "$(Gegner $w[3]) zaubert $(Nm $GZAUBER $w[1]) auf ${z}: $($w[6]) SP gewürfelt"
        }
        if ($w[7]) { $t += ", Feuerbann/Schutzgegenstand −$($w[7])" }
        if ($w[8]) { $t += ", Gardianum fängt $($w[8]) ab" }
        return "$t → $($w[9]) SP am Ziel"
    }
    if ($typ -eq 17 -and $w.Count -ge 18) { return TrefferHeld $name $w }
    if ($typ -eq 18 -and $w.Count -ge 11) { return TrefferGegner $name $w }
    if ($typ -eq 19 -and $w.Count -ge 5) { $e = if ($w[3]) { 'aufgebrochen' } else { 'misslungen' }; return "${wer}Tür/Schloss mit Gewalt öffnen ($($w[4]). Versuch): KK $($w[1]) gegen nötig $($w[2]) (kein Wurf) → $e" }
    if ($typ -eq 22 -and $w.Count -ge 6) { return Krankheit $name $w }
    if ($typ -eq 23 -and $w.Count -ge 7) {
        $alt = Z32 $w[3] $w[4]; $neu = Z32 $w[5] $w[6]
        $an = if ($GUNST_ANLASS.ContainsKey([int]$w[2])) { $GUNST_ANLASS[[int]$w[2]] } else { "Nr. $($w[2])" }
        return "Göttergunst $(Nm $GOTT $w[1]): $alt → $neu ($(Vz ($neu - $alt))), Anlass: $an"
    }
    if ($typ -eq 24 -and $w.Count -ge 7) {
        $t = "${wer}Schaden durch ein Ereignis (Falle, Sturz, Steinschlag …): "
        if ($w[1] -eq 1) { $t += "$($w[2]) bis $($w[3]), Wurf $($w[4])" } else { $t += "W$($w[2])$(Vz $w[3]), Wurf $($w[4])" }
        if ($w[5]) { $t += ", RS −$($w[5])" }
        return "$t → $($w[6]) LE"
    }
    if ($typ -eq 25 -and $w.Count -ge 6) { $e = if ($w[4]) { "Wunder, W$($w[5]) = $($w[4])" } else { 'kein Wunder' }; return "Tempel ($(Nm $GOTT $w[1])): Wunderwurf W100 = $($w[2]), Wunder bei höchstens $($w[3]) → $e" }
    if ($typ -eq 26 -and $w.Count -ge 4) { $e = if ($w[3]) { 'DER DIEB KOMMT' } else { 'ruhige Nacht' }; return "Herberge: nächtlicher Dieb? W100 = $($w[1]), bei höchstens $($w[2]) → $e" }
    if ($typ -eq 28 -and $w.Count -ge 2) { return "Reiseroute Nr. $($w[1])" }
    if ($typ -eq 29 -and $w.Count -ge 2) { return "Dungeon/Ebene Nr. $($w[1])" }
    if ($typ -eq 30 -and $w.Count -ge 3) { return "${wer}Treffer mit $($w[1]) SP, Klang Nr. $($w[2]) angefordert" }
    if ($typ -eq 27 -and $w.Count -ge 5) {
        if ($w[3] -eq 0) { $werT = $name } else { $werT = Gegner $w[4]; if ($name) { $werT += " (gegen $name)" } }
        $folge = if ($w[1] -eq 2) { 'Waffe kann zerbrechen' } elseif ($w[1] -le 8) { 'freier Schlag für den Gegner' } elseif ($w[1] -le 11) { 'Selbstverletzung (W6)' } else { 'keine Folge' }
        $pa = if ($w[2] -eq 1) { 'Attackepatzer' } else { 'Paradepatzer' }
        return "${werT}: $pa, Patzerfolge 2–12 = $($w[1]) → $folge"
    }
    "Ereignis (Typ $typ)"
}
function Gegnerzauber([string]$name, $w) {
    $mon = $w[0]; $sp = $w[1]; $ztyp = $w[2]; $zid = $w[3]
    if ($ztyp -lt 0) { return "$(Gegner $mon) zaubert $(Nm $GZAUBER $sp) → ohne Probe: Magie durch Rondra gesperrt" }
    $eig = ((Nm $EIG $w[4]), (Nm $EIG $w[5]), (Nm $EIG $w[6])) -join '/'
    $eig += " ($($w[7])/$($w[8])/$($w[9]))"
    $ziel = if ($ztyp -eq 0) { 'auf sich selbst' } elseif ($ztyp -eq 1) { if ($name) { "auf $name" } else { 'auf einen Helden' } } else { "auf $(Gegner $zid)" }
    $zs = Zuschlag $w[10]; if (-not $zs) { $zs = ' ohne Zuschlag' }
    "$(Gegner $mon) zaubert $(Nm $GZAUBER $sp) $ziel → Probe auf $eig, gesamt${zs}: $($w[11]), $($w[12]), $($w[13]) → $(Erg3 $w[14])"
}
$script:vor = $null
function Zeile([string]$roh) {
    $f = $roh.Trim().Split(';')
    if ($f.Count -lt 6) { return $null }
    $n = @(); foreach ($x in $f) { $n += 0 }
    try { for ($i = 0; $i -lt 5; $i++) { $n[$i] = [int]$f[$i] } } catch { return $null }
    $art = $n[0]; $name = $f[5]
    $w = @(); for ($i = 6; $i -lt $f.Count; $i++) { if ($f[$i] -ne '') { $w += [int]$f[$i] } }
    $min = $n[4]
    $zeit = ('{0,2}. {1} {2} Hal, {3:00}:{4:00}' -f $n[1], (Nm $MONAT $n[2]), $n[3], [math]::Floor($min / 60), ($min % 60))
    $t = $null; $farbe = 'Gray'
    if ($art -eq 1 -and $w.Count -ge 5) {
        $e = Nm $EIG $w[0]; $r = $w[4]
        $t = "${name}: $e-Probe$(Zuschlag $w[2]): W20 = $($w[3]) gegen $e $($w[1])"
        if ($r -eq -99) { $t += ' → PATZER (20)'; $farbe = 'Magenta' } elseif ($r -gt 0) { $t += " → gelungen ($($r - 1) übrig)"; $farbe = 'Green' } else { $t += ' → misslungen'; $farbe = 'Red' }
    } elseif ($art -eq 3 -and $w.Count -ge 11) {
        $eig = ((Nm $EIG $w[0]), (Nm $EIG $w[1]), (Nm $EIG $w[2])) -join '/'
        $eig += " ($($w[3])/$($w[4])/$($w[5]))"
        $wue = (@($w[7], $w[8], $w[9]) | Where-Object { $_ -ne 0 }) -join ', '
        $r = $w[10]
        if ($script:vor -and $script:vor[0] -eq $name) {
            $zs = Zuschlag $w[6]; if (-not $zs) { $zs = ' ohne Zuschlag' }
            $t = "$($script:vor[1]) → Probe auf $eig, gesamt${zs}: $wue → $(Erg3 $r)"
        } else { $t = "${name}: Probe auf $eig$(Zuschlag $w[6]): $wue → $(Erg3 $r)" }
        $script:vor = $null
        if ($r -eq -99) { $farbe = 'Magenta' } elseif ($r -gt 0) { $farbe = 'Green' } else { $farbe = 'Red' }
    } elseif ($art -eq 4 -and $w.Count -ge 6) {
        $ta = Nm $TALENT $w[0]
        if ($w[3] -ne 0) {
            $script:vor = $null; $r = $w[5]
            $t = "${name}: $ta$(Zuschlag $w[2]): W20 = $($w[4]) gegen Zielwert $($w[1])"
            if ($r -eq -1) { $t += ' → PATZER (20)'; $farbe = 'Magenta' } elseif ($r -eq 99) { $t += ' → Glückswurf (1)'; $farbe = 'Green' } elseif ($r -gt 0) { $t += " → getroffen ($($r - 1) übrig)"; $farbe = 'Green' } else { $t += ' → daneben'; $farbe = 'Red' }
        } else { $script:vor = @($name, "${name}: $ta (Talentwert $($w[1]))$(Zuschlag $w[2])"); return $null }
    } elseif ($art -eq 5 -and $w.Count -ge 3) {
        $script:vor = @($name, "$name zaubert $(Nm $ZAUBER $w[0]) (Zauberfertigkeit $($w[1]))$(Zuschlag $w[2])"); return $null
    } elseif (($art -eq 6 -or $art -eq 7) -and $w.Count -ge 4) {
        $script:vor = $null
        $wert = $w[0]; $wurf = $w[1]; $mon = $w[2]; $rtg = $w[3]
        $kurz = if ($art -eq 6) { 'AT' } else { 'PA' }
        $ok = ($wurf -le $wert -and $wurf -ne 20)
        if ($art -eq 6) { $erf = if ($ok) { 'trifft' } else { 'verfehlt' } } else { $erf = if ($ok) { 'pariert' } else { 'pariert nicht' } }
        if ($wurf -eq 20) { $erf += ' (20: Patzer möglich)' }
        if ($art -eq 6) {
            if ($rtg -eq 0) { $wer = if ($mon -lt 0) { "$name attackiert einen Helden" } else { "$name attackiert $(Gegner $mon)" }; $farbe = if ($ok) { 'Green' } else { 'Red' } }
            elseif ($rtg -eq 1) { $wer = "$(Gegner $mon) attackiert $name"; $farbe = if ($ok) { 'Red' } else { 'Green' } }
            elseif ($rtg -eq 3) { $wer = "$name schlägt nach dem Patzer des Angreifers zurück (Gegenschlag)"; $farbe = if ($ok) { 'Green' } else { 'Red' } }
            elseif ($rtg -eq 4) { $wer = "$(Gegner $mon) schlägt nach dem Patzer von $name zurück (Gegenschlag)"; $farbe = if ($ok) { 'Red' } else { 'Green' } }
            else { $wer = "$(Gegner $mon) attackiert einen anderen Gegner" }
        } else {
            if ($rtg -eq 0) { $wer = if ($mon -lt 0) { "$name pariert" } else { "$(Gegner $mon) pariert gegen $name" }; $farbe = if ($ok) { 'Red' } else { 'Green' } }
            elseif ($rtg -eq 1) { $wer = "$name pariert gegen $(Gegner $mon)"; $farbe = if ($ok) { 'Green' } else { 'Red' } }
            else { $wer = "Ein Gegner pariert gegen $(Gegner $mon)" }
        }
        $t = "${wer}: W20 = $wurf gegen $kurz $wert → $erf"
    } elseif ($art -eq 8 -and $w.Count -ge 5) {
        $script:vor = $null; $typ = $w[0]; $nr = $w[1]; $alt = $w[2]; $farbe = 'Cyan'
        if ($typ -eq 1 -or $typ -eq 2) {
            if ($typ -eq 1) { $was = "$(Nm $TALENT $nr) (TaW $alt)" } else { $was = "$(Nm $ZAUBER $nr) (ZfW $alt)" }
            $ber = if ($alt -ge 11) { '3–18' } else { '2–12' }
            $t = "${name}: Stufenanstieg, ${was}: Steigerungswurf $($w[3]) ($ber), muss über $alt liegen"
            $auf = if ($typ -eq 1 -and $w.Count -ge 6) { if ($w[5] -eq 1) { ', auf Attacke' } elseif ($w[5] -eq 2) { ', auf Parade' } else { '' } } else { '' }
            if ($w[4]) { $t += " → gelungen, jetzt $($alt + 1)$auf"; $farbe = 'Green' } else { $t += ' → misslungen'; $farbe = 'Red' }
        } elseif ($typ -eq 3) { $t = "${name}: Stufenanstieg, $(Nm $EIG $nr) +1 ($alt → $($alt + 1))" }
        elseif ($typ -eq 4 -and $w.Count -ge 7) {
            $e = Nm $EIG $nr
            $t = "${name}: Stufenanstieg, $e senken ($e $alt): W20 = $($w[3]), $($w[4]), $($w[5]), einer muss höchstens $alt sein"
            if ($w[6]) { $t += " → gelungen, jetzt $($alt - 1)"; $farbe = 'Green' } else { $t += ' → misslungen'; $farbe = 'Red' }
        } elseif ($typ -eq 5) {
            if ($w[4] -gt $w[3]) { $t = "${name}: Stufenanstieg, W6 = $($w[3]) + 2 → $($w[4]) Punkte für LE und AE (LE vorher $alt)" }
            else { $t = "${name}: Stufenanstieg, W6 = $($w[3]) → LE $alt → $($alt + $w[4])" }
        } elseif ($typ -eq 6) { $t = "${name}: Stufenanstieg, 10 Zaubersteigerungen gegen AE getauscht: Wurf $($w[3]) (3–8) → AE $alt → $($alt + $w[4])" }
        else { $t = "${name}: Stufenanstieg (Typ $typ)" }
    } elseif ($art -eq 9 -and $w.Count -ge 1) {
        $script:vor = $null; $t = Ereignis $name $w
        $farbe = if ($w[0] -in @(16, 17, 18, 27, 30, 35, 38)) { 'Yellow' } else { 'DarkCyan' }
    } elseif ($art -eq 10 -and $w.Count -ge 15) {
        $script:vor = $null; $t = Gegnerzauber $name $w; $farbe = 'Yellow'
    } else { $t = "${name}: unbekannte Zeile (Art $art)" }
    if ($t) { return @("$zeit | $t", $farbe) }
    return $null
}
Write-Host "Probenlog $Spiel - jede Probe erscheint hier, sobald im Spiel gewuerfelt wird."
Write-Host "Gruen = gelungen fuer die Helden, Rot = misslungen, Violett = Patzer, Tuerkis = Stufenanstieg, Gelb = Schaden, Gegnerzauber und Kampf-AP, Dunkeltuerkis = Ereignisse. Fenster schliessen beendet nur das Log."
Write-Host ''
try { $enc = [System.Text.Encoding]::GetEncoding(437) } catch { $enc = [System.Text.Encoding]::GetEncoding(28591) }
while (-not (Test-Path -LiteralPath $Datei)) { Start-Sleep -Milliseconds 500 }
$fs = [System.IO.File]::Open($Datei, 'Open', 'Read', 'ReadWrite, Delete')
$sr = New-Object System.IO.StreamReader($fs, $enc)
$rest = ''
while ($true) {
    $s = $sr.ReadToEnd()
    if ($s.Length -eq 0) { Start-Sleep -Milliseconds 300; continue }
    $rest += $s
    $teile = $rest -split "`n"
    $rest = $teile[-1]
    for ($i = 0; $i -lt $teile.Count - 1; $i++) {
        $z = Zeile $teile[$i]
        if ($z) { Write-Host $z[0] -ForegroundColor $z[1] }
    }
}
