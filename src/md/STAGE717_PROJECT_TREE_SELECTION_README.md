# Stage 717 - Auswahlfarben im Projektbaum

Basis: d64_dism_stage716.zip. Der Projektbaum im Dock Projekt / Informationen
verwendet jetzt Navy (#000080) und Gelb (#ffff00) fuer ausgewaehlte Elemente.
Die QSS-Regeln sind auf QTreeWidget#project_tree beschraenkt und werden bei
Erstellung des Baums und beim Wechsel des Anwendungsthemas hinzugefuegt.
Es werden keine Item-Rollen oder Schriftarten geaendert. Abgewaehlte Elemente
werden daher mit ihrer bisherigen Formatierung dargestellt; die Fettschrift
ungespeicherter Dateien, Checkboxen und Kopfzeilen bleiben erhalten. Die
vorhandene Strg-/Shift-Mehrfachauswahl bleibt bestehen. Eingebettete separate
Projektzuordnungs-Buttons behalten ihre eigenen Stylesheets.

Tests: 79 bestanden, 2 Subtests bestanden (Stage 606, 697-699, 710-712,
716-717). Vier neue Tests pruefen QSS, Themenwechsel, bestehende Stile und
Mehrfachauswahl. Stage 606 hatte bereits in Stage 716 fuenf Fehler wegen eines
fehlenden currentItemChanged-Signals in der Testattrappe; dieses Signal und
die neue Stylesheet-Methode wurden in der Testattrappe ergaenzt.
Native Windows/PyQt5-Darstellung nicht getestet (PyQt5 nicht installiert).
Compiler und Runtime-DLL unveraendert.
