# Stage 818 – Potenzen

Das vollständige Projekt baut auf Stage 817 auf. Nach dem Entpacken wie bisher
mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten → Grundwissen
→ Mathematik → Algebra → Potenzen** die Übersicht oder einen Unterknoten wählen.

Die Einstiegsseite behält die fünf bisherigen Regeln in einer Tabelle. Jede
der sechs Themenseiten und jede der 36 Detailseiten enthält eine Definition,
eine Formel, eine durchgerechnete Aufgabe und eine Erläuterung.

| Bereich | Detailseiten | Beispiele |
| --- | ---: | --- |
| Grundbegriffe | 5 | Quadrate, Kubikzahlen, Basis null und Exponent eins |
| Arten von Exponenten | 7 | Null, negative Zahlen, Brüche, Wurzeln, irrationale Exponenten |
| Potenzgesetze | 7 | Gleiche Basis, gleicher Exponent, Ausklammern |
| Vorzeichen und Klammern | 5 | Gerade und ungerade Exponenten, Potenztürme, Summen |
| Zehnerpotenzen | 6 | Stellenwert, Einheiten, wissenschaftliche Schreibweise |
| Funktionen und Gleichungen | 6 | Symmetrie, Potenzgleichungen, Logarithmen, Wachstum |

## Beispiele zum Ausprobieren

- Unter **Vorzeichen und Klammern** stehen (−3)² und −3² nebeneinander.
  Die Wertetabelle zeigt, für welche Exponenten die Ergebnisse übereinstimmen.
- Unter **Arten von Exponenten → Negative Basis bei Bruchpotenzen** wird
  der Exponent 4/6 zuerst auf 2/3 gekürzt. Diese Seiten rechnen im Reellen.
  Bei negativen Basen verwenden sie die reelle Wurzeldefinition mit ungeradem
  Nenner. Die Einführung lässt 0⁰ undefiniert und erwähnt die Konvention aus
  der Kombinatorik.
- Unter **Funktionen und Gleichungen → Symmetrie von Potenzfunktionen**
  stehen die Werte von x² und x³ für x von −2 bis 2. Die Webansicht zeigt
  beide Graphen mit den zugehörigen Punkten. Die y-Achsen sind unterschiedlich
  skaliert, damit alle Punkte gut erkennbar bleiben.

## Umsetzung und Tests

`knowledge_tree.py` registriert die Seiten aus `power_facts.py`. Der bestehende
Schlüssel `powers_rules` öffnet jetzt die MathJax-Übersicht. Die übrigen
Knoten, das Startskript und die lokalen MathJax-Dateien bleiben unverändert.
Der QTextBrowser zeigt Textformeln und die Wertetabellen auch ohne WebEngine.

`python -m unittest test_stage818` prüft Navigation, beide Darstellungen,
Zahlenbeispiele, Tabellen und Kurven. Die 250 Tests der Stages 776–818 liefen
erfolgreich. Der lokale MathJax-Parser verarbeitete 86 abgesetzte Ausdrücke
und fünf Tabellenformeln. Ein isolierter Qt5-Test unter Linux öffnete alle
43 Seiten im hellen und dunklen Modus im QTextBrowser. Die beiden Graphen
wurden mit QtSvg geprüft. Die vollständige Windows-IDE und die visuelle
MathJax-Ausgabe in QWebEngineView wurden hier nicht getestet.
