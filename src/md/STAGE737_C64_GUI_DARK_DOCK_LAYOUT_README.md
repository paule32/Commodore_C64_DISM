# Stage 737 - Tastatur-Panel, Dark-Mode und Projekt-Dock

Basis: d64_dism_stage736.zip.

## Tastatur-Panel
- Warten und Senden teilen sich eine QGridLayout-Spalte und erhalten damit dieselbe Breite. Die Dropdowns stehen ebenfalls in einer gemeinsamen Spalte.
- Beide Dropdowns zeichnen das Unicode-Zeichen U+25BC (TextOnly, NoArrow), bevorzugt mit Segoe UI Symbol, alternativ mit einem verfuegbaren geeigneten Font. Keine grafischen Icons fuer diese Pfeile.
- Die Dark-Mode-QSS-Regeln erfassen explizit beide Dropdowns, einschliesslich Hover, Pressed, Focus und Disabled. Das Light-Mode-Stylesheet bleibt unveraendert.
- Die ausgewaehlten ROM-Glyphen werden links in einem 16x16-Rechteck dargestellt. Der Beginn des Screen-Code-Textes ist genau 16 logische Pixel rechts vom Glyphenrechteck. Der native PushButton-Rahmen und die Klicklogik bleiben erhalten. Die Ausgangstexte bleiben unveraendert.
- Der aktuelle/ausgewaehlte Eintrag der Hardware-TreeList erhaelt Navy #000080 und Gelb #FFFF00, auch wenn der Fokus in das rechte Panel wechselt.

## Hauptfenster
- Die seitlich angedockte Projekt/Informationen-Breite ist auf die Haelfte der aktuellen Hauptfensterbreite (Ganzzahldivision) begrenzt. Bestehende Resize-/Restore-/Docking-Pfade verwenden die neue Grenze. Floating bleibt wie zuvor frei.
- Die aeusseren Layout-Margins des Projekt-Tabs wurden von (6,6,6,6) auf (4,4,4,4) reduziert; im Projektname-Grid von (6,5,6,5) auf (4,3,4,3). Gemeinsame Dock-Margins und der Informationen-Tab bleiben unveraendert.
- Dark-Mode-QSS fuer die Qt-internen Tab-Overflow-Buttons ScrollLeftButton / ScrollRightButton (normal, Hover, Pressed, Disabled). Die bereits erzeugten Dark-Mode-Scrollpfeil-Assets werden fuer die nativen Tab-Scrollpfeile wiederverwendet, nicht fuer die Tastatur-Dropdowns.

## Tests
- `pytest -q test_stage737.py test_stage733.py test_stage734.py test_stage735.py test_stage736.py`: 50 bestanden, 3 uebersprungen.
- `pytest -q test_stage606.py test_stage717.py test_stage727.py test_stage730.py test_stage731.py`: 50 bestanden, 3 uebersprungen.
- Jeweils die gemeldete pytest-Endzusammenfassung. PyQt5 ist in dieser Umgebung nicht installiert; native Qt5-Tests sind deshalb uebersprungen. Eine visuelle Windows-Pruefung ist weiterhin erforderlich.
- Die Tests pruefen u.a. die realen Width-Limit-Methoden mit verschiedenen Fensterbreiten und beiden Dock-Seiten, Glyphen-/Text-Rechtecke, die QSS-Regeln sowie unveraenderte Assembler- und Save-Funktionalitaet.

Nur d64_dism.py und c64_assembler_hardware.py wurden inhaltlich geaendert. Neue Dateien: dieses README und test_stage737.py. Alle anderen Eintraege behalten Inhalt und ZIP-Zeitstempel.
