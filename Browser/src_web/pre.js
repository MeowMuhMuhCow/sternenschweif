// pre.js – Emscripten Vorlauf für DSA 2: Sternenschweif (Browser-Edition)
var Module = typeof Module !== 'undefined' ? Module : {};

Module.noInitialRun = false;

Module.canvas = (function() {
    return document.getElementById('canvas');
})();

Module.print = function(text) {
    console.log('[Sternenschweif]', text);
};

Module.printErr = function(text) {
    console.warn('[Sternenschweif-Warnung]', text);
};

function dsaEnsureDir(FS, dirPath) {
    var parts = dirPath.split('/').filter(Boolean);
    var cur = '';
    for (var i = 0; i < parts.length; i++) {
        cur += '/' + parts[i];
        try {
            FS.mkdir(cur);
        } catch (e) {}
    }
}

function dsaIsSaveFile(name) {
    if (!name || name === '.' || name === '..') return false;
    var u = name.toUpperCase();
    return (
        u.endsWith('.GAM') ||
        u.endsWith('.CHR') ||
        u === 'CHARS1.DAT' ||
        u === 'LASTGAME' ||
        u === 'EMPTY' ||
        u === 'GAMES.TMP'
    );
}

var _dsaSyncInProgress = false;
var _dsaSyncQueued = false;

window.dsaSyncSavegames = function(cb) {
    if (typeof FS === 'undefined' || !FS.syncfs) {
        if (cb) cb();
        return;
    }
    try {
        var gameEntries = [];
        try {
            gameEntries = FS.readdir('/spiel/GAMES');
        } catch (e) {}
        var seen = {};
        for (var i = 0; i < gameEntries.length; i++) {
            var name = gameEntries[i];
            if (!dsaIsSaveFile(name)) continue;
            var u = name.toUpperCase();
            seen[u] = true;
            try {
                var data = FS.readFile('/spiel/GAMES/' + name);
                FS.writeFile('/spielstand_schweif/' + u, data);
            } catch (e) {}
        }
        var savedEntries = [];
        try {
            savedEntries = FS.readdir('/spielstand_schweif');
        } catch (e) {}
        for (var j = 0; j < savedEntries.length; j++) {
            var sname = savedEntries[j];
            if (!dsaIsSaveFile(sname)) continue;
            var su = sname.toUpperCase();
            if (!seen[su] && (su.endsWith('.GAM') || su.endsWith('.CHR'))) {
                try {
                    FS.unlink('/spielstand_schweif/' + sname);
                } catch (e) {}
            }
        }
    } catch (e) {
        console.warn('[Sternenschweif] Fehler beim Kopieren nach /spielstand_schweif:', e);
    }

    if (_dsaSyncInProgress) {
        _dsaSyncQueued = true;
        if (cb) cb();
        return;
    }
    _dsaSyncInProgress = true;
    FS.syncfs(false, function(err) {
        _dsaSyncInProgress = false;
        if (err) {
            console.warn('[Sternenschweif] IDBFS-Speichern fehlgeschlagen:', err);
        } else {
            window._dsaLastSaveSyncTime = Date.now();
        }
        if (cb) cb(err);
        if (_dsaSyncQueued) {
            _dsaSyncQueued = false;
            window.dsaSyncSavegames();
        }
    });
};

Module.preRun = Module.preRun || [];
Module.preRun.push(function() {
    addRunDependency('dsa_init_fs');

    try {
        if (typeof window !== 'undefined' && window.location && typeof ENV !== 'undefined') {
            var sp = new URLSearchParams(window.location.search);
            if (sp.get('testmenu')) {
                ENV.DSA_TESTMENU = sp.get('testmenu');
            }
        }
    } catch (e) {}

    dsaEnsureDir(FS, '/spiel');
    dsaEnsureDir(FS, '/spiel/DATA');
    dsaEnsureDir(FS, '/spiel/CD');
    dsaEnsureDir(FS, '/spiel/CD/DATA');
    dsaEnsureDir(FS, '/spiel/CD/GAMES');
    dsaEnsureDir(FS, '/spiel/DRIVERS');
    dsaEnsureDir(FS, '/spiel/GAMES');
    dsaEnsureDir(FS, '/spiel/TEMP');
    dsaEnsureDir(FS, '/spiel/CTEMP');
    dsaEnsureDir(FS, '/spiel/MUSIC');
    dsaEnsureDir(FS, '/spielstand_schweif');

    try {
        FS.mount(IDBFS, {}, '/spielstand_schweif');
    } catch (e) {
        console.warn('[Sternenschweif] IDBFS-Mount fehlgeschlagen:', e);
    }

    var files = window.DSA_GAME_FILES || {};
    var names = Object.keys(files);
    for (var i = 0; i < names.length; i++) {
        var rawName = names[i];
        var clean = rawName.replace(/\\/g, '/').replace(/^\/+/, '');
        var parts = clean.split('/').filter(Boolean);
        if (parts.length === 0) continue;
        var upperParts = parts.map(function(p) { return p.toUpperCase(); });
        var targetPath = '/spiel/' + upperParts.join('/');
        var parentDir = '/spiel' + (upperParts.length > 1 ? '/' + upperParts.slice(0, -1).join('/') : '');
        dsaEnsureDir(FS, parentDir);
        try {
            FS.writeFile(targetPath, files[rawName]);
        } catch (e) {
            console.warn('[Sternenschweif] Konnte Datei nicht schreiben:', targetPath, e);
        }
        delete files[rawName];
    }
    window.DSA_GAME_FILES = null;

    // Vollständige CD-Archive zwischen /spiel/CD/DATA/* und /spiel/DATA/* abgleichen
    var sharedArchives = ['STAR.DAT', 'SPEECH.DAT', 'FX.DAT', 'RAW.DAT'];
    for (var sa = 0; sa < sharedArchives.length; sa++) {
        var arc = sharedArchives[sa];
        var pData = '/spiel/DATA/' + arc;
        var pCd = '/spiel/CD/DATA/' + arc;
        var szData = -1;
        var szCd = -1;
        try { szData = FS.stat(pData).size; } catch (e) {}
        try { szCd = FS.stat(pCd).size; } catch (e) {}
        if (szCd > szData) {
            try { FS.writeFile(pData, FS.readFile(pCd)); szData = szCd; } catch (e) {}
        } else if (szData > 0 && szCd < 0) {
            try { FS.writeFile(pCd, FS.readFile(pData)); } catch (e) {}
        }
    }

    // Falls CD/GAMES/* vorhanden ist, fehlende Grunddateien nach /spiel/GAMES/ übernehmen
    try {
        var cdGames = FS.readdir('/spiel/CD/GAMES');
        for (var c = 0; c < cdGames.length; c++) {
            var cg = cdGames[c];
            if (cg === '.' || cg === '..') continue;
            var dstG = '/spiel/GAMES/' + cg.toUpperCase();
            try {
                FS.stat(dstG);
            } catch (e) {
                try {
                    FS.writeFile(dstG, FS.readFile('/spiel/CD/GAMES/' + cg));
                } catch (e2) {}
            }
        }
    } catch (e) {}

    // PATH.CFG sicherstellen ("D:\"), damit SEG005 CD-Dateien unter /spiel/CD/DATA findet
    try {
        FS.stat('/spiel/PATH.CFG');
    } catch (e) {
        try {
            FS.writeFile('/spiel/PATH.CFG', new Uint8Array([0x44, 0x3A, 0x5C])); // "D:\"
        } catch (e2) {}
    }

    // /spiel/DATA/SOUND.CFG (20 Bytes: CD-Musik 0xcdcd + Digital-DSP Port 0x0220 IRQ 7) sicherstellen
    try {
        var stCfg = FS.stat('/spiel/DATA/SOUND.CFG');
        if (!stCfg || stCfg.size !== 20) throw new Error('ungueltig');
    } catch (e) {
        try {
            var defCfg = new Uint8Array(20);
            defCfg[0] = 0xCD; defCfg[1] = 0xCD; // music_port = CD_PORT (0xcdcd)
            defCfg[2] = 0xCD; defCfg[3] = 0xCD; // music_irq  = CD_PORT (0xcdcd)
            defCfg[4] = 0x20; defCfg[5] = 0x02; // digi_port  = 0x0220 (544)
            defCfg[6] = 0x07; defCfg[7] = 0x00; // digi_irq   = 7
            FS.writeFile('/spiel/DATA/SOUND.CFG', defCfg);
        } catch (e2) {}
    }

    // /spiel/DATA/DIGI.ADV sicherstellen (damit Sound::init("DIGI.ADV", AIL_DSP_DRVR, ...) immer gelingt)
    try {
        FS.stat('/spiel/DATA/DIGI.ADV');
    } catch (e) {
        try {
            FS.writeFile('/spiel/DATA/DIGI.ADV', FS.readFile('/spiel/DRIVERS/SBDIG.ADV'));
        } catch (e2) {
            try {
                FS.writeFile('/spiel/DATA/DIGI.ADV', new Uint8Array(64));
            } catch (e3) {}
        }
    }

    try {
        FS.writeFile('/spiel/PROBEN.CSV', '');
    } catch (e) {}

    try {
        FS.chdir('/spiel');
    } catch (e) {}

    FS.syncfs(true, function(err) {
        if (err) {
            console.warn('[Sternenschweif] IDBFS-Laden fehlgeschlagen:', err);
        } else {
            try {
                var saved = FS.readdir('/spielstand_schweif');
                for (var j = 0; j < saved.length; j++) {
                    var sname = saved[j];
                    if (!dsaIsSaveFile(sname)) continue;
                    var data = FS.readFile('/spielstand_schweif/' + sname);
                    if (data && data.length > 0) {
                        FS.writeFile('/spiel/GAMES/' + sname.toUpperCase(), data);
                    }
                }
            } catch (e) {
                console.warn('[Sternenschweif] Spielstand-Übernahme:', e);
            }
        }
        removeRunDependency('dsa_init_fs');
    });
});
