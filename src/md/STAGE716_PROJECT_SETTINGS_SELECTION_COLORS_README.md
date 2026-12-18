# Stage 716 - Projekt-Einstellungen: Auswahlfarben

Basis: d64_dism_stage715.zip.

Die Navigationsbaeume in WindowsCompilerDirectorySettingsPage (PE32/PE64)
und C64CompilerSettingsPage (68000/68010/68020/68030) erhalten ein lokales
Qt5-Stylesheet. Ausgewaehlte Knoten haben Navy (#000080) als Hintergrund
und Gelb (#ffff00) als Schriftfarbe. Die Regel ist nicht auf den Fokus oder
Light-/Dark-Mode beschraenkt. Nicht ausgewaehlte Knoten und andere Widgets
behalten ihre bestehenden Farben. Die Theme-Umschaltung des umgebenden
ProjectSettingsPanel bleibt unveraendert.

AMIGA besitzt in diesem Stand noch keinen Navigationsbaum. Compiler, Runtime
und Build-Skripte bleiben unveraendert. Die DLL-Anforderungen aus Stage 715
gelten weiterhin.

Tests: python -m pytest -q test_stage716.py test_stage604.py test_stage684.py
 test_stage663.py test_stage688.py
Ergebnis: 31 passed, 2 subtests passed. Die neuen Tests pruefen den lokal
installierten QSS-Code und die Theme-/Profilintegration ohne Qt. PyQt5 ist
in der Testumgebung nicht installiert, daher keine native GUI-Sichtpruefung.
