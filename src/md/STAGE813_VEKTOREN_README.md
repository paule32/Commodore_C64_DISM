# Stage 813 – Vektorarten und Vektorrechnung

Basis ist das vollständige Archiv der Stage 812. Das Startskript bleibt d64_dism.py.

Im Mathematik-Dock unter Fakten → Grundwissen → Mathematik → Vektoren
öffnet der Hauptknoten die Übersicht. Beide Zweige besitzen eine eigene
Inhaltsübersicht und lassen sich unabhängig aufklappen.

- „Arten von Vektoren“ enthält die 30 bisherigen Lernseiten mit unveränderten
  Schlüsseln. Die Seite vector_cross heißt jetzt „Flächenvektor (Kreuzprodukt)“.
- „Rechnen mit Vektoren“ enthält 16 neue Lernseiten. Jede Seite erläutert
  die Rechenregel, zeigt die Formel, setzt konkrete Werte ein und erklärt
  das Ergebnis. Die Seite zum Kreuzprodukt verwendet ein eigenes Beispiel.

Die Operationen stehen in vector_operations.py. Für jede Formel gibt es TeX
für das lokale MathJax und eine Textfassung für den QTextBrowser.
vector_facts.py erstellt die Übersichten und Lernseiten. knowledge_tree.py
baut die beiden Zweige aus denselben Einträgen auf.

## Prüfung

Die Tests für Stage 812 berücksichtigen jetzt die zusätzliche Baumebene.
Die Tests für Stage 813 prüfen beide Zweige, die 16 Rechenseiten, die
Ersatzdarstellung und die Ergebnisse. Ausführbar mit
`python -m unittest test_stage812 test_stage813`.

Die 209 Tests der Stages 776–813 waren erfolgreich. Der TeX-Parser des
mitgelieferten MathJax hat 111 Ausdrücke im gesamten Vektorbereich verarbeitet.
Ein isolierter Linux-Qt5-Test hat im QTextBrowser 100 Klicks in beiden
Farbschemata sowie die direkte Navigation bei eingeklapptem Baum geprüft.
Die vollständige Windows-IDE und die visuelle SVG-Ausgabe in QWebEngineView
wurden in dieser Umgebung nicht getestet.
