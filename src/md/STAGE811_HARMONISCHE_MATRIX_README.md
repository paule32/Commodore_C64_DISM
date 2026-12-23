# Stage 811 – Harmonische Matrix

Basis: d64_dism_stage810.zip (vollständiges Archiv). Der vorhandene Baumknoten
Fakten → Grundwissen → Mathematik → Matrizen → Arten von Matrizen →
Harmonische Matrix und dessen interner Schlüssel harmonic_matrix bleiben erhalten.

Die Fachseite enthält Definition, Fallunterscheidung, ein 4×4-Beispiel,
Berechnung von a₁₄ = 1/3, Eigenschaften und Quellenangabe. Der Begriff ist
nicht einheitlich definiert; verwendet wird die Definition als reziproke
Distanzmatrix eines Pfadgraphen nach Das und da Fonseca (2017), Gleichung (0.1):
https://doi.org/10.1515/auom-2017-0036.

Die Matrix wird exakt mit fractions.Fraction erzeugt. MathJax rendert die
Formeln und Matrix lokal über die bestehenden Dateien data/mathjax/config.js
und tex-svg-full.js. Ohne WebEngine oder bei fehlenden MathJax-Ressourcen
erscheinen lesbare Unicode-Formeln und eine HTML-Matrix. Hell-/Dunkelmodus
bleiben bestehen. Keine Änderungen an anderen Knoten oder Startprogramm.

Tests: 199 Tests der Stages 776–811, darunter die sechs neuen Stage-811-Tests.
Kein tatsächlicher Windows-/Qt5-GUI-Test in dieser Umgebung möglich.
Auch ein Chromium-Renderlauf war wegen fehlender Browser-Binärdatei nicht
möglich; MathJax-Einbindung, TeX-Ausgabe und Fallback wurden statisch geprüft.
