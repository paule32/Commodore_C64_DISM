# Stage 814 – Rechnen mit Matrizen

Basis ist das vollständige Projekt aus Stage 813. Das Startskript bleibt d64_dism.py.

Im Mathematik-Dock öffnet Fakten → Grundwissen → Mathematik → Matrizen →
Rechnen mit Matrizen die neue Übersicht mit der Zeile-mal-Spalte-Regel, einem
Beispiel und dem Verzeichnis aller 32 Unterknoten. „Multiplikation“ öffnet
weiterhin die interaktive Eingabe. „3D Verschieben“ öffnet die bisherige
Zeichnung der Rotationsmatrizen. Die Verschiebung eines Punktes wird im
neuen Blatt „3D-Translation mit homogenen Koordinaten“ erklärt.

## 30 neue Lernblätter

- Addition, Subtraktion, Multiplikation und Division mit einem Skalar,
  Linearkombination und Matrix-Vektor-Multiplikation
- Hadamard- und Kronecker-Produkt, Transponieren, adjungierte Matrix,
  Potenzieren, Spur und Frobeniusnorm
- Determinanten im Format 2 × 2, Sarrus und Laplace-Entwicklung
- Inverse, Matrixgleichungen, Zeilenumformungen, Rang, Gauß,
  Gauß-Jordan und Cramersche Regel
- Eigenwerte, Eigenvektoren, Diagonalisierung, LU- und QR-Zerlegung
- 3D-Skalierung und 3D-Translation

Jedes Blatt enthält die Regel, eine Formel, eine Aufgabe, Rechenschritte
und eine Erläuterung des Ergebnisses. Die Zahlenbeispiele sind fest vorgegeben.
Die interaktive Multiplikation ist unverändert. Die Formeln laufen über das
lokale MathJax. Im QTextBrowser trennen Semikola die Zeilen der Matrizen.

## Dateien und Prüfung

matrix_operations.py enthält die Daten und die Darstellung. knowledge_tree.py
bindet sie in den vorhandenen Baum ein. Die neuen Tests in test_stage814.py
lassen sich mit `python -m unittest test_stage814` ausführen.

216 Tests (Stages 776–814) waren erfolgreich. Der mitgelieferte TeX-Parser
verarbeitete 104 Ausdrücke auf 31 neuen Seiten. Der isolierte Qt5-Test unter
Linux prüfte 66 Klicks in beiden Farbschemata und den direkten Aufruf einer
Unterseite im eingeklappten Baum. Er verwendete den QTextBrowser sowie die
beiden bisherigen Qt-Ansichten. Die vollständige Windows-IDE und die visuelle
SVG-Darstellung im QWebEngineView wurden hier nicht getestet.
