# Stage 698 – dBASE Programme: Blattname nach Speichern unter

Verbindliche Basis: `d64_dism_stage697(1).zip`.

## Korrektur

Die Stage-697-Speicherfunktion aktualisierte bisher nur den Zweig `Module`. Der Zweig `Programme` wird jetzt anhand des bisherigen absoluten Editorpfades aufgelöst, unabhängig vom aktuell ausgewählten Baumblatt. Erst nach erfolgreichem und verifiziertem Schreiben werden Blattname (Dateiname mit Erweiterung), interner Pfad, Tooltip, Icon, Editorname und Projektzuordnung aktualisiert. Das bestehende Blatt wird weiterverwendet; die `.pro`-Datei wird über die vorhandene Speicherfunktion aktualisiert. Die Zuordnungs-ComboBox behält ihre Auswahl. Abbruch, Schreibfehler, ungültige Erweiterung und Kollision mit einem anderen Blatt ändern weder Blattname noch Projektzuordnung.

Die vorhandene Kategorie `Programme` erlaubt beim Import und Wiederherstellen `.prg`. Deshalb bietet der Speichern-unter-Dialog für zugeordnete Programme genau dieses Format an und ergänzt `.prg`, wenn keine Erweiterung angegeben wurde. Freie dBASE-Dokumente behalten ihre bisherigen Dateifilter. Die normale Speicherfunktion ohne Pfadänderung verändert keine benutzerdefinierten Blattnamen. Wenn ein und dieselbe Datei sowohl unter `Module` als auch unter `Programme` eingetragen ist, werden beide Verweise aktualisiert; der Startdatei-CheckBox-Zustand bleibt unverändert.

Die bisherige Anlage von Programmdateien unter `Programme` bleibt unverändert (anders als die RAM-only-Module). Speichern unter löscht die ursprüngliche Datei nicht automatisch, auch nicht `unbenannt.prg`. Die Änderung betrifft das Projektblatt und den aktiven Editorpfad, nicht das physische Umbenennen oder Entfernen der Originaldatei.

## Prüfung

- `test_stage698.py`: 9 erfolgreiche Testfälle, darunter Zielblatt bei abweichender Selektion, Erhalt der Projektzuordnung, Abbruch, Schreibfehler, Kollision, Dateiendung, INI-Rundlauf, gleicher Pfad, Dialogverhalten und gemeinsam referenzierte Quelldatei (parametrisierte Fälle insgesamt 9).
- `test_stage614.py`, `test_stage697.py`, `test_stage692.py`, `test_stage696.py`: 26 erfolgreiche bestehende Tests. Die Stage-614-Testattrappe wurde lediglich um die neue Pfadauflösungsmethode ergänzt.
- Gesamt: 35 erfolgreiche Tests. Qt-unabhängige Ausführung extrahierter Originalmethoden mit Testattrappen. Kein Windows-/PyQt5-/Python-3.15-Laufzeittest; kein PyInstaller-Build.
- Die Python-3.15-`lazy`-Syntax bleibt im Quelltext erhalten. Syntaxprüfung unter Python 3.13 mit ausschließlich temporär ersetzter `lazy`-Importsyntax.
