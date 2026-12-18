@echo off
setlocal
cd /d "%~dp0"


where qmake >nul 2>nul
if errorlevel 1 (
    echo FEHLER: qmake wurde nicht im PATH gefunden.
    exit /b 1
)

where mingw32-make >nul 2>nul
if errorlevel 1 (
    echo FEHLER: mingw32-make wurde nicht im PATH gefunden.
    exit /b 1
)

rem Stage 213: ABI-/Ordinal-Hash immer aus der expliziten DEF-Tabelle regenerieren.
where python >nul 2>nul
if errorlevel 1 (
    echo FEHLER: python wurde fuer generate_runtime_abi.py nicht im PATH gefunden.
    exit /b 1
)
python generate_runtime_abi.py
if errorlevel 1 exit /b 1

rem Stage 722: independent verification of the exact native archive.
python -u prepare_native_runtime.py --rebuild
if errorlevel 1 exit /b 1

rem Never use the historical bundled qmake Makefiles.
for %%F in (Makefile Makefile.Release Makefile.Debug .qmake.stash) do if exist %%F del /f /q %%F


rem Stage 118: den geaenderten Bridge-Quelltext sicher neu kompilieren.
if exist release\d64qt5_bridge.o del /f /q release\d64qt5_bridge.o
if exist debug\d64qt5_bridge.o del /f /q debug\d64qt5_bridge.o
if exist release\libd64_qt5.dll del /f /q release\libd64_qt5.dll
if exist debug\libd64_qt5.dll del /f /q debug\libd64_qt5.dll

echo [1/3] qmake...
qmake d64qt5_bridge.pro CONFIG+=release
if errorlevel 1 exit /b 1

echo [2/3] Build...
mingw32-make -j4 release
if errorlevel 1 exit /b 1

echo [3/3] DLL-Exportpruefung...
if not exist release\libd64_qt5.dll (
    echo FEHLER: release\libd64_qt5.dll wurde nicht erzeugt.
    exit /b 1
)
python verify_runtime_exports.py release\libd64_qt5.dll
if errorlevel 1 exit /b 1
echo DLL: %CD%\release\libd64_qt5.dll
endlocal
