@echo off
rem ============================================================
rem  SCHWEIF_TEST_CHANCEN_STARTEN.bat - startet die TESTFASSUNG
rem  Build\SCHWEIF_TEST_CHANCEN.EXE: alle Fehlerbehebungen wie ALLES, aber
rem  seltene Ereignisse viel haeufiger, damit man sie pruefen kann:
rem    Zufallsbegegnung auf Reisen 1:10 je Wegpunkt statt 1:200 (Nr. 8),
rem    Geheimtuer-Vermutung in Dungeon 3 zu 50 % statt 2 % (Nr. 102),
rem    Fund beim Tauchen fast immer (Nr. 361), naechtlicher Dieb in der
rem    Herberge zu 90 % statt 20 % (Nr. 4, 51), Stadtereignis zu 50 % statt
rem    2 % je Schritt (Nr. 206 u. a.), Tollwut nach Tierbiss sicher (Nr. 215).
rem  NUR ZUM PRUEFEN, NICHT ZUM NORMALEN SPIELEN. Das Probenlog ist immer an.
rem  Spielstaende landen in Build\Testspielstaende_Test_Chancen. Beim Start
rem  kommen die Spielstaende der ALLES-Fassung dazu (nur fehlende Dateien),
rem  so laesst sich ein ALLES-Spielstand direkt laden; zurueck geht nichts.
rem  Gebaut wird sie mit Bauen\BAUEN.bat test (oder PATCHEN.bat).
rem  Den Spielordner findet SPIELPFAD_SUCHEN.cmd (oder fragt nach).
rem ============================================================

set "HIER=%~dp0"
set "BUILD=%HIER%Build"
set "SAVES=%BUILD%\Testspielstaende_Test_Chancen"
set "ALLES_SAVES=%BUILD%\Testspielstaende_Fix_Alles"
set "PROBENLOG=1"
set "FIXEXE=%BUILD%\SCHWEIF_TEST_CHANCEN.EXE"
set "RUN=%BUILD%\Test_Chancen"
set "CONF=%TEMP%\dosbox_schweif_test_chancen.conf"

if not exist "%FIXEXE%" goto keinexe
call "%HIER%SPIELPFAD_SUCHEN.cmd"
if not defined SPIEL goto keinspiel
set "GOG=%SPIEL%"
if not exist "%SAVES%" mkdir "%SAVES%"
rem --- Spielstaende der ALLES-Fassung mitnehmen (nur fehlende Dateien; vorhandene Test-Spielstaende bleiben)
if exist "%ALLES_SAVES%\GAMES" robocopy "%ALLES_SAVES%\GAMES" "%SAVES%\GAMES" /E /XC /XN /XO /R:1 /W:1 >nul
rem --- Spielordner in den Spielstand-Ordner spiegeln: nur fehlende Dateien, vorhandene (Spielstaende) bleiben.
rem     Der Bugfix-Ordner selbst und Build sind ausgeschlossen, falls das Paket im Spielordner liegt
rem     (sonst wuerde es sich selbst immer tiefer hineinkopieren).
rem     Die DOSBox 0.74 von GOG kennt keine Overlay-Laufwerke, deshalb ist dieser Ordner das ganze Laufwerk C:.
rem     Alte Spielstaende des Originals (Windows-VirtualStore) kommen mit.
robocopy "%GOG%" "%SAVES%" /E /XC /XN /XO /R:1 /W:1 /XD "%HIER:~0,-1%" "%BUILD%" Build DOSBOX MUSIC __support cloud_saves /XF *.gog *.ins *.inst *.pdf *.jpg *.zip *.lnk *.ico *.dll *.ini *.info *.hashdb *.script unins000.* goggame* >nul
set "VSTORE=%LOCALAPPDATA%\VirtualStore%GOG:~2%"
if exist "%VSTORE%" robocopy "%VSTORE%" "%SAVES%" /E /XC /XN /XO /R:1 /W:1 /XD Build >nul
if not exist "%RUN%" mkdir "%RUN%"
copy /y "%FIXEXE%" "%RUN%\SCHWEIF.EXE" >nul

rem --- Probenlog (Zusatzfunktion): in der Testfassung immer an.
rem     Das Spiel schreibt nur, wenn PROBEN.CSV da ist. Ein altes Log wandert nach Build\Probenlogs.
if exist "%SAVES%\PROBEN.CSV" for %%A in ("%SAVES%\PROBEN.CSV") do if %%~zA==0 del "%SAVES%\PROBEN.CSV"
if exist "%SAVES%\PROBEN.CSV" (
  if not exist "%BUILD%\Probenlogs" mkdir "%BUILD%\Probenlogs"
  for /f %%t in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd_HH-mm-ss"') do move /y "%SAVES%\PROBEN.CSV" "%BUILD%\Probenlogs\PROBEN_Test_Chancen_%%t.CSV" >nul
)
if "%PROBENLOG%"=="1" (
  type nul > "%SAVES%\PROBEN.CSV"
  start "Probenlog" powershell -NoProfile -ExecutionPolicy Bypass -File "%HIER%Probenlog\probenlog_fenster.ps1" -Datei "%SAVES%\PROBEN.CSV"
)

rem --- DOSBox-Startbefehle in eine kleine Zusatz-Konfiguration schreiben
rem     C: = Spielstand-Ordner (Kopie des Spielordners, dort landen auch die Spielstaende)
rem     D: = CD-Abbild von GOG (fuer die CD-Pruefung cd_check)
rem     E: = Build\Test_Chancen (die Test-EXE als SCHWEIF.EXE)
> "%CONF%" echo [sdl]
>>"%CONF%" echo fullscreen=false
>>"%CONF%" echo [autoexec]
>>"%CONF%" echo @echo off
>>"%CONF%" echo mount C "%SAVES%"
if exist "%GOG%\gamea.ins" >>"%CONF%" echo imgmount D "%GOG%\gamea.ins" "%GOG%\gameb.ins" -t iso
>>"%CONF%" echo mount E "%RUN%"
>>"%CONF%" echo C:
>>"%CONF%" echo cls
>>"%CONF%" echo E:\SCHWEIF.EXE
>>"%CONF%" echo echo.
>>"%CONF%" echo echo SCHWEIF_TEST_CHANCEN.EXE (Testfassung) wurde beendet. Taste druecken zum Schliessen.
>>"%CONF%" echo pause
>>"%CONF%" echo exit

rem --- Einstellungen des Spielordners (Grafik, Sound), falls vorhanden, plus unsere Startbefehle
cd /d "%GOG%\DOSBOX"
if exist "..\dosbox_realms2.conf" start "" DOSBox.exe -conf "..\dosbox_realms2.conf" -conf "%CONF%" -noconsole
if not exist "..\dosbox_realms2.conf" start "" DOSBox.exe -conf "%CONF%" -noconsole
exit /b

:keinspiel
echo Ohne den Spielordner von Sternenschweif (GOG) kann das Spiel nicht starten.
pause
exit /b

:keinexe
echo Build\SCHWEIF_TEST_CHANCEN.EXE fehlt. Erst PATCHEN.bat ausfuehren (ohne Compiler) oder Bauen\BAUEN.bat test.
pause
exit /b
