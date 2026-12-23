# Stage 815 – Arten von Matrizen

Basis ist das vollständige Projekt aus Stage 814. Das Startskript bleibt d64_dism.py.

Im Mathematik-Dock unter Fakten → Grundwissen → Mathematik → Matrizen →
Arten von Matrizen besitzen alle 39 bisherigen Einträge eine Lernseite mit
Definition, Formel und Beispiel. Die Baumreihenfolge und die Schlüssel bleiben
erhalten. Die 38 neuen Seiten erklären jeweils an einer Beispielmatrix,
wie sich das kennzeichnende Merkmal überprüfen lässt. Die harmonische Matrix
verwendet weiterhin das Fachblatt aus Stage 811 mit dessen Begriffsabgrenzung.

Die Webansicht verwendet die lokalen MathJax-Dateien. Der QTextBrowser zeigt
Formeln in Textform und die Beispielmatrix als Tabelle. Die Daten für beide
Darstellungen kommen aus denselben Matrixeinträgen. Der Blockmatrix sind
zusätzliche Trennlinien zugeordnet. Die stochastische Matrix verwendet die
Zeilenkonvention. Dünne und dichte Besetzung werden über die Besetzungsdichte
erläutert, ohne eine allgemeine Prozentgrenze anzunehmen.

## Dateien

- matrix_types_fact.py enthält Inhalte, Daten und Darstellung der 38 ergänzten Seiten.
- knowledge_tree.py registriert die bisherigen Schlüssel für die Webansicht.
- test_stage815.py prüft Baumzuordnung, Ausgabe und mathematische Eigenschaften.
  Ausführung mit python -m unittest test_stage815 im Projektordner.

## Prüfung

224 Tests der Stages 776–815 erfolgreich. Der lokale MathJax-TeX-Parser
verarbeitete 119 Ausdrücke einschließlich der harmonischen Matrix.
Ein isolierter Linux-Qt5-Test mit den Methoden des Mathematik-Docks öffnete
alle 39 Seiten im hellen und dunklen Modus im QTextBrowser. Auch die direkte
Navigation bei eingeklapptem Baum funktionierte. Die vollständige Windows-IDE
und die visuelle SVG-Ausgabe in QWebEngineView wurden hier nicht getestet.
