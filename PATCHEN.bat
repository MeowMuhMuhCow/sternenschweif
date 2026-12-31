@echo off
rem ============================================================
rem  PATCHEN.bat - erzeugt die Bugfix-Fassungen OHNE Compiler aus
rem  der eigenen SCHWEIF.EXE der GOG-Fassung (Sternenschweif).
rem  Die Original-EXE wird nur gelesen und NICHT veraendert.
rem  Ergebnis: Build\SCHWEIF_FIX_WICHTIG.EXE und Build\SCHWEIF_FIX_ALLES.EXE,
rem  dazu Build\SCHWEIF_ORIGINAL_PROBENLOG.EXE (Original ohne Behebungen, nur Probenlog)
rem  und Build\SCHWEIF_TEST_CHANCEN.EXE (Testfassung: wie ALLES, seltene Ereignisse und hohe Nahkampftreffer)
rem  Danach spielen mit SCHWEIF_FIX_WICHTIG_STARTEN.bat bzw. _ALLES_STARTEN.bat
rem  Den Spielordner findet SPIELPFAD_SUCHEN.cmd (oder fragt nach).
rem ============================================================
setlocal
title Sternenschweif - Bugfix-Patch
call "%~dp0SPIELPFAD_SUCHEN.cmd"
if not defined SPIEL goto keinspiel
echo Spielordner: %SPIEL%
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Patch\patchen.ps1" -Spiel "%SPIEL%" -Name SCHWEIF.EXE -Ziel "%~dp0Build"
if errorlevel 1 goto fehler
echo.
echo Jetzt spielen: SCHWEIF_FIX_WICHTIG_STARTEN.bat (kritische + mittlere Fehler behoben)
echo          oder: SCHWEIF_FIX_ALLES_STARTEN.bat   (alle behebbaren Fehler)
echo          oder: SCHWEIF_ORIGINAL_MIT_PROBENLOG_STARTEN.bat (Original, nur mit Probenlog)
echo Nur zum Pruefen: SCHWEIF_TEST_CHANCEN_STARTEN.bat (seltene Ereignisse haeufiger)
echo Version 1.10 - 60 von 254 im Spiel getestet. Teststand in BUGFIXES.md.
echo.
pause
exit /b 0
:fehler
echo.
echo Patch nicht moeglich (siehe Meldung oben).
pause
exit /b 1
:keinspiel
echo Ohne den GOG-Spielordner geht es nicht.
pause
exit /b 1
