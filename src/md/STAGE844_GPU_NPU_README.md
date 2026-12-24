# Stage 844 – GPU und NPU

Basis: vollständiges Stage-843-ZIP. Je sechs neue Unterknoten für GPU und NPU, entsprechend den vorhandenen didaktischen Modellen. Definitionen, MathJax-Formeln, Beispiele, SVG und Steuertabellen. Die bisherigen Übersichten einschließlich der GPU-Pixelinteraktion bleiben erhalten; die neuen Einzelansichten sind statisch. Keine Änderung der eigentlichen Hardwaremodelle.

Tests: python -m unittest test_stage841 test_stage842 test_stage843 test_stage844 (13 erfolgreich). 48 HTML-Varianten der neuen Seiten geprüft. Syntaxprüfung der neuen Module erfolgreich. Native Qt5- und visuelle MathJax-Prüfung nicht durchgeführt.
