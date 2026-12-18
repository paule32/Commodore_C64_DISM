# Stage 699 - dBASE Programme: Preloader beim Öffnen

Verbindliche Basis: `d64_dism_stage698.zip`.

Der Einfachklick auf ein Dateiblatt unter `dBASE Programme -> Programme`
verwendet jetzt denselben bestehenden `run_with_operation_prelude`-Ablauf
wie `Module`. Der Splash zeigt den Dateinamen, den animierten Preloader oben
rechts (Original-GIF oder bestehendes Fallback-GIF) und den unbestimmten
Fortschrittsbalken. Das Laden startet nach dem ersten Paint-Zyklus; nach
Aktivierung des dBASE-Editors wird der Splash beendet. Fehler beenden den
Vorspann ebenfalls. Fehlende Dateien werden wie bisher vorab gemeldet.
Bereits geöffnete Dateien werden als bestehende dBASE-Tabs aktiviert; die
mehrdeutige zusätzliche Suche allein nach Pfad entfällt. `open_document`
aktualisiert die zuletzt verwendeten Dateien bereits selbst.

Die gemeinsame Methode behält aus Kompatibilitätsgründen ihren bisherigen
Namen `_open_dbase_module_leaf_with_prelude`. Der Stage-696-Animationsprozess,
GIF-Dateien, Modul-CheckBoxen und Stage-698-Speicherlogik bleiben unverändert.
Es wird keine zusätzliche künstliche Mindestanzeigedauer eingeführt.

Prüfung: 7 neue Qt-unabhängige Tests mit extrahierten Originalmethoden und
simulierten Qt-Ereignissen; 35 bestehende Tests (Stages 614, 692, 696, 697,
698); insgesamt 42 erfolgreich. Python-Syntaxprüfung unter Python 3.13 mit
nur temporär normalisierten Python-3.15-lazy-Imports. Kein nativer Windows-/
PyQt5-/Python-3.15-GUI-Test und kein PyInstaller-Build in dieser Umgebung.
