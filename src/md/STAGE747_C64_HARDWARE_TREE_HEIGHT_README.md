# Stage 747 – Hardware-TreeList und Statusleiste

Basis: Stage 746. Die bisherige gemeinsame QScrollArea um beide Spalten
und die Mindesthöhe von 220 Pixeln entfallen. Der horizontale Splitter
liegt direkt im höhenbegrenzten Hardware-Panel. Die TreeList nutzt ihre
native Scrollbar; nur die rechte Eigenschaftsseite liegt in einer eigenen
QScrollArea. Ihre Inhaltsmindestgröße beeinflusst die TreeList-Höhe nicht.
Die bestehende Dokument-/Statusleisten-Geometrie und Codegenerierung bleiben
unverändert. Kein Eingriff in die globale Projekt-TreeList.

Tests: statische Layout-Prüfung sowie bisherige Hardware-Tests; optionaler
Qt-Test für die tatsächliche Geometrie bei unterschiedlichen Panelhöhen und
Seitenwechseln. Native Qt-Tests werden in dieser Arbeitsumgebung gemäß
Vereinbarung nicht ausgeführt; keine erneute Verfügbarkeitsprüfung.
