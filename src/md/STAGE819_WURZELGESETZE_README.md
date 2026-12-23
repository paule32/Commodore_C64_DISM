# Stage 819 – Wurzelgesetze

Die vollständige Stage 819 baut auf Stage 818 auf. Das Archiv entpacken und
wie bisher mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten →
Grundwissen → Mathematik → Algebra → Wurzel Gesetze** die Übersicht oder einen
der sieben Themenzweige auswählen.

Die fünf bisherigen Regeln und Beispiele stehen auf der Einstiegsseite.
Zusammen mit den sieben Einführungen und 40 Detailseiten gibt es 48 Seiten
mit Definition, Formel, Aufgabe, Rechenweg und Erläuterung.

| Bereich | Detailseiten | Auswahl |
| --- | ---: | --- |
| Grundbegriffe | 6 | Quadratwurzel, Kubikwurzel, gerade und ungerade Grade |
| Wurzelgesetze | 6 | Produkt, Quotient, Betrag und verschachtelte Wurzeln |
| Wurzelterme vereinfachen | 6 | Teilweises Wurzelziehen, Summen, Differenzen und Variablen |
| Wurzeln und Bruchpotenzen | 6 | Erweitern, Kürzen und gemeinsame Wurzelgrade |
| Nenner rational machen | 4 | Konjugierter Ausdruck, zwei Quadratwurzeln und Kubikwurzeln |
| Wurzelgleichungen und Ungleichungen | 6 | Definitionsbereich, Isolieren und Probe |
| Wurzelfunktionen und Anwendungen | 6 | Graphen, Näherungswerte, Pythagoras und geometrisches Mittel |

## Beispiele

- **Wurzel aus einem Quadrat** zeigt anhand von fünf Zahlen, weshalb beim
  Wurzelziehen nach dem Quadrieren der Betrag benötigt wird.
- **Scheinlösungen und Probe** prüft beide Kandidaten der Gleichung
  √(x + 2) = x. Nur x = 2 erfüllt die Ausgangsgleichung.
- **Heron-Verfahren** stellt die Näherungen für √2 als Brüche und Dezimalzahlen
  gegenüber. Alle Schritte nutzen die ungerundeten Zwischenwerte.
- **Graphen der Quadrat- und Kubikwurzel** zeigt zwei SVG-Grafiken mit den
  Punkten der Wertetabelle. Die Achsen sind je nach Wertebereich skaliert.

## Dateien und Prüfung

`knowledge_tree.py` behält den Schlüssel `root_rules` und die Position im
Faktenbaum bei. `root_facts.py` enthält die Lernseiten im Bereich der reellen
Zahlen. Die Webansicht verwendet die lokalen MathJax-Dateien. Der QTextBrowser
zeigt Textformeln und die Wertetabellen auch ohne QtWebEngine.

Die zehn neuen Tests lassen sich mit `python -m unittest test_stage819` ausführen.
Alle 260 Tests der Stages 776–819 waren erfolgreich. Der lokale MathJax-Parser
verarbeitete 96 abgesetzte Ausdrücke und zehn Tabellenformeln. Ein isolierter
Qt5-Test unter Linux prüfte die Navigation im hellen und dunklen Modus mit
QTextBrowser. Die SVG-Graphen wurden mit QtSvg geprüft. Die vollständige
Windows-IDE und die visuelle Ausgabe in QWebEngineView wurden hier nicht getestet.
