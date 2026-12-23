# Stage 822 – Assoziativgesetz Multiplikation

Stage 822 enthält das vollständige Projekt aus Stage 821. Nach dem Entpacken
wie bisher mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten →
Grundwissen → Mathematik → Algebra → Assoziativgesetz Multiplikation** die
Übersicht oder einen Unterknoten auswählen.

Die Übersicht enthält die bisherige Grundformel. Mit sechs Themeneinführungen
und 32 Detailseiten gibt es 39 Lernseiten. Jede Seite enthält eine Definition,
eine Formel, eine durchgerechnete Aufgabe und eine Erläuterung.

| Themenbereich | Detailseiten | Auswahl |
| --- | ---: | --- |
| Grundlagen und Klammern | 5 | Teilprodukte, Rechenbäume, Gruppen und fünf Klammerungen mit vier Faktoren |
| Zahlenbereiche | 6 | Natürliche Zahlen, Vorzeichen, Brüche, Dezimalzahlen, reelle und komplexe Zahlen |
| Geschickt rechnen | 5 | Zehnerpotenzen, Kehrwerte, Zerlegen, Paarbildung und Vertauschen |
| Terme und Produkte | 5 | Koeffizienten, Potenzen, Polynome, Funktionen und Produktzeichen |
| Weitere Anwendungen | 6 | Vektoren, Matrizen, Matrixketten, Prozentänderungen, Restklassen und bitweises UND |
| Grenzen und Fehlerquellen | 5 | Division, gemischte Rechenarten, Potenztürme, Kreuzprodukt und Python-Float |

## Beispiele zum Nachvollziehen

- **Grundlagen und Klammern → Rechenbäume** vergleicht die Teilprodukte
  6 und 12 bei 2 · 3 · 4. Beide Rechenwege liefern 24.
- **Weitere Anwendungen → Rechenaufwand bei Matrixketten** zeigt, wie die
  Klammerung bei Matrizen der Größen 10 × 2, 2 × 20 und 20 × 3 die Anzahl
  der klassischen Zahlenmultiplikationen von 1 000 auf 180 reduziert.
  Die Reihenfolge der drei Matrizen und das Ergebnis bleiben gleich.
- **Grenzen und Fehlerquellen → Gleitkommamultiplikation in Python** zeigt
  zwei Python-Ausdrücke mit unterschiedlichen Rundungsergebnissen.
  Bei exakter Dezimalrechnung liefern beide Klammerungen 0,006.

## Implementierung und Prüfung

`knowledge_tree.py` behält den Schlüssel `law_associative_multiply` und die
Position im Faktenbaum bei. `associative_multiplication_facts.py` enthält die
Lernseiten, neun Tabellen und drei SVG-Grafiken. Die Webansicht lädt MathJax
lokal. Der QTextBrowser stellt die Formeln in Textform und die Tabellen dar.

Mit `python -m unittest test_stage822` lassen sich die zwölf neuen Tests starten.
Die 291 Tests der Stages 776–822 liefen erfolgreich. Der lokale MathJax-Parser
verarbeitete 78 Ausdrücke. Ein isolierter Linux-Qt5-Test prüfte die Navigation
im hellen und dunklen Modus mit QTextBrowser. Die Grafiken wurden mit QtSvg
geprüft. Die vollständige Windows-IDE und die visuelle MathJax-Ausgabe in
QWebEngineView wurden hier nicht getestet.
