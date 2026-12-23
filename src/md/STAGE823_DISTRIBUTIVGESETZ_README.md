# Stage 823 – Distributivgesetz

Das Archiv enthält das vollständige Projekt auf Basis von Stage 822. Nach
dem Entpacken wie bisher mit `python d64_dism.py` starten. Im Mathematik-Dock
**Fakten → Grundwissen → Mathematik → Algebra → Distributivgesetz** öffnen.

Die Übersicht vergleicht zwei Rechenwege für sechs Schachteln mit jeweils
acht roten und zwei blauen Stiften. Die sieben Themeneinführungen und 38
Detailseiten ergänzen die Übersicht auf 46 Lernseiten. Jede Seite enthält
eine Definition, eine Formel, ein durchgerechnetes Beispiel und eine Erläuterung.

| Themenbereich | Detailseiten | Inhalt |
| --- | ---: | --- |
| Grundlagen und Klammern | 5 | Links- und Rechtsdistributivität, Differenzen, mehrere Summanden, Flächenmodell |
| Geschickt rechnen | 5 | Stellenwerte, runde Zahlen, Dezimalzahlen, Brüche, Summen im Zähler |
| Ausklammern | 6 | Größter gemeinsamer Teiler, Variablen, Potenzen, negative Faktoren, Klammern, Gruppieren |
| Klammerprodukte und binomische Formeln | 6 | Summen, Differenzen, drei binomische Formeln und Polynome |
| Terme und Gleichungen | 5 | Zusammenfassen, lineare Gleichungen, Nullprodukt und Summenzeichen |
| Vektoren, Matrizen, Mengen und Logik | 6 | Skalarmultiplikation, Skalarprodukt, Matrixprodukte, Mengen, Wahrheitstabelle und Bitmasken in Python |
| Grenzen und Fehlerquellen | 5 | Fehlender Faktor, Minusklammer, Summe im Nenner, Quadrat und Wurzel einer Summe |

## Beispiele zum Nachvollziehen

- **Flächenmodell** zerlegt ein Rechteck von 5 cm × 10 cm in zwei Teilflächen.
  Ihre Summe beträgt 35 cm² + 15 cm² = 50 cm².
- **Erste binomische Formel** zeigt an einem Quadrat mit Seitenlänge 5 + 2,
  weshalb das gemischte Produkt 5 · 2 zweimal vorkommt.
- **Ausklammern und Nullprodukt** zeigt, wie aus 3x² − 12x = 0 die Gleichung
  3x(x − 4) = 0 entsteht. Die Tabelle prüft beide Lösungen 0 und 4.
- **Aussagenlogik und Wahrheitstabelle** vergleicht beide Verteilungsgesetze
  für alle acht Belegungen von drei Aussagen.

## Umsetzung und Tests

`knowledge_tree.py` verwendet weiterhin den Schlüssel `law_distributive` an
derselben Stelle im Baum. `distributive_facts.py` enthält die Lernseiten,
zehn Tabellen und drei SVG-Flächenmodelle. Die Webansicht verwendet die
lokalen MathJax-Dateien. Der QTextBrowser zeigt Textformeln und Tabellen.

Die zehn neuen Tests lassen sich mit `python -m unittest test_stage823` starten.
Die 301 Tests der Stages 776 bis 823 liefen erfolgreich. Der lokale MathJax-Parser
verarbeitete alle 92 Ausdrücke. Ein isolierter Qt5-Test unter Linux prüfte die
Navigation im hellen und dunklen Modus mit QTextBrowser. Die drei Flächenmodelle
wurden mit QtSvg geprüft. Die vollständige Windows-IDE und die visuelle Ausgabe
von MathJax in QWebEngineView wurden hier nicht getestet.
