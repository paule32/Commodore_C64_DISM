# Stage 711 – Datei-Informationen: Dark-Mode, Breite, Editorwechsel

Basis: unverändertes Archiv `d64_dism_stage710.zip`.

## Änderungen

- Die dynamisch erzeugten Datei-GroupBoxes erhalten den Objekt-Namen
  `dbase_program_file_info_group`. Der globale Dark-Mode-Stylesheet setzt für
  genau diese GroupBoxes und deren `::title` die Schriftfarbe `#ffffff`.
  Beim Zurückwechseln in den Light-Mode wird wie bisher der ursprüngliche
  Anwendungs-Stylesheet wiederhergestellt. Auch bereits angezeigte Gruppen
  erhalten das neue Farbschema.
- Die feste anfängliche Breite von 360 Pixeln entfällt. Nach dem Qt-Layout-Pass
  wird die verfügbare Breite aus Zentralwidget und Datei-Dock ermittelt. Die
  gewünschte Datei-Dock-Breite ist `(central.width() + dock.width()) // 2`.
  Andere seitliche Docks und Separatoren werden so im normalen Layout bereits
  berücksichtigt. Bei verborgenem Zentralwidget gilt ersatzweise die Breite
  des Hauptfenster-Inhalts abzüglich des sichtbaren Projekt-Docks.
  `resizeDocks([dock], [target], Qt.Horizontal)` setzt die Zielbreite. Qt kann
  diese durch Mindest-/Maximalgrößen begrenzen. Die Breite wird beim Öffnen,
  Wieder-Andocken und Ändern der Hauptfenstergröße neu berechnet. Floating-Docks
  bleiben frei resizebar. Die bestehende Begrenzung des Projekt-Docks bleibt
  unverändert. Die bisherige horizontale Anordnung wird beibehalten.
- Beim Aktivieren eines dBASE-Quelldokuments (neuer Tab, vorhandener Tab,
  Projektblatt, ungespeichertes Modul oder Klick auf den bereits aktiven Tab)
  wird nur das Datei-Informationen-Dock mit `hide()` ausgeblendet. Es wird nicht
  gelöscht; erneutes Anklicken von Programme zeigt es wieder an. Andere
  Dokumenttypen und fehlgeschlagene Dateiöffnungen lösen die neue Aktion nicht
  aus. Die vorhandene Splash-/Preloader-Logik bleibt unverändert.

## Prüfung

71 Tests erfolgreich: 9 neue Stage-711-Tests und 62 bisherige Stage-710-,
699-, 698-, 697-, 614-, 692- und 696-Tests. Die Tests verwenden
Qt-unabhängige Attrappen sowie AST-Prüfungen; native Qt5-Darstellung,
Windows-Docking-Geometrie und Python 3.15 wurden in dieser Umgebung nicht
getestet (Python 3.13, kein installiertes PyQt5).

Geänderte Bestandsdateien: `d64_dism.py`, `test_stage710.py` (Testattrappen).
Neu: `test_stage711.py`, diese Dokumentation. Keine Compiler-/DLL-Änderungen.
