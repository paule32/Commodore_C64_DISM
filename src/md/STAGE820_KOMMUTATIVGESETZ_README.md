# Stage 820 – Kommutativgesetz

Basis ist das vollständige Projekt aus Stage 819. Nach dem Entpacken wie bisher
mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten → Grundwissen
→ Mathematik → Algebra → Kommutativgesetz** den gewünschten Eintrag anklicken.

Die Übersicht enthält beide bisherigen Regeln und eine Vergleichstabelle.
Zusammen mit sechs Einführungen und 31 Detailseiten gibt es 38 Lernseiten.
Jede Seite enthält eine Definition, eine Formel, ein Beispiel und eine Erläuterung.

| Bereich | Detailseiten | Auswahl |
| --- | ---: | --- |
| Addition | 5 | Zahlenstrahl, negative Summanden, Brüche, Dezimalzahlen, Terme |
| Multiplikation | 5 | Punktefeld, Vorzeichen, Brüche, Dezimalzahlen, Variablen |
| Geschickt rechnen | 5 | Paare bilden, Gegenzahl, Umklammern, Ausmultiplizieren |
| Grenzen und Gegenbeispiele | 5 | Subtraktion, Division, Potenzen, Funktionen, Zeichenketten |
| Mengen und Logik | 5 | Vereinigung, Schnittmenge, UND, ODER, XOR |
| Vektoren und Matrizen | 6 | Vektoraddition, Skalar- und Kreuzprodukt, Matrizenaddition und -multiplikation, Diagonalmatrizen |

## Beispiele zum Vergleichen

- **Addition → Natürliche Zahlen am Zahlenstrahl** zeigt zwei Wege von 0 bis 7
  über die Zwischenwerte 2 und 5.
- **Multiplikation → Reihen und Spalten** stellt zwölf Punkte in zwei verschiedenen
  Anordnungen dar. Beim Vertauschen von Reihen und Spalten bleibt die Anzahl gleich.
- **Mengen und Logik** zeigt die vier möglichen Eingabepaare in den Wahrheitstabellen.
  Beide Reihenfolgen sind für jede Eingabe direkt vergleichbar.
- **Vektoren und Matrizen** zeigt die Vektoraddition am Parallelogramm. Ein
  Gegenbeispiel zur Vertauschbarkeit von Matrixprodukten und ein Beispiel mit
  Diagonalmatrizen erklären den Unterschied zwischen einer allgemein gültigen
  Regel und einer Gleichheit für ein bestimmtes Paar.

## Umsetzung und Tests

`knowledge_tree.py` behält den Schlüssel `law_commutative` und die Position im
Faktenbaum bei. `commutative_facts.py` enthält die Lernseiten, Tabellen und
SVG-Grafiken. Die Webansicht verwendet die lokalen MathJax-Dateien. Der
QTextBrowser zeigt Textformeln und die zu den Grafiken gehörenden Tabellen.

Die neun neuen Tests lassen sich mit `python -m unittest test_stage820` ausführen.
Die 269 Tests der Stages 776–820 waren erfolgreich. Der lokale MathJax-Parser
verarbeitete 76 Ausdrücke. Ein isolierter Linux-Qt5-Test prüfte die Navigation
im hellen und dunklen Modus mit QTextBrowser. Die drei Grafiken wurden mit
QtSvg geprüft. Die vollständige Windows-IDE und die visuelle MathJax-Ausgabe
in QWebEngineView wurden hier nicht getestet.
