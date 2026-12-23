# Stage 824 – Mengen

Das vollständige Projekt basiert auf Stage 823. Das ZIP entpacken und wie
bisher mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten →
Grundwissen → Mathematik → Algebra → Mengen** die Übersicht oder einen
Unterknoten auswählen.

Die Übersicht, sieben Themeneinführungen und 47 Detailseiten ergeben 55
neue Lernseiten. Jede Seite bietet eine Definition, eine mathematische
Formel, ein durchgerechnetes Beispiel und eine Erläuterung.

| Zweig | Neue Detailseiten | Themen |
| --- | ---: | --- |
| Grundbegriffe und Schreibweisen | 6 | Zugehörigkeit, Aufzählen, Bedingungen, leere und einelementige Mengen, Grundmenge |
| Beziehungen zwischen Mengen | 5 | Inklusion, echte Teilmenge, Gleichheit, Disjunktheit, Partition |
| Mengenoperationen | 6 | Vereinigung, Schnitt, beide Differenzen, symmetrische Differenz, Komplement |
| Rechengesetze für Mengen | 7 | Kommutativität, Assoziativität, Distributivität, Idempotenz, Absorption, Komplemente, De Morgan |
| Mächtigkeit und Potenzmenge | 6 | Endliche Mengen, Potenzmenge, Teilmengen zählen, Ein- und Ausschluss, Bijektionen, Abzählbarkeit |
| Kartesische Produkte und Relationen | 5 | Geordnete Paare, Anzahl der Paare, Relationen, Funktionen, Bild und Urbild |
| Intervalle und Zahlenstrahl | 5 | Abgeschlossene, offene, halboffene und unbeschränkte Intervalle, Schnitt und Vereinigung |
| Zahlen Bereiche | 7 | Natürliche, ganze, rationale, irrationale, reelle, algebraische und transzendente sowie komplexe Zahlen |

Die Grafik unter **Zahlen Bereiche** bleibt direkt abrufbar. Die sieben
neuen Unterseiten erläutern einzelne Zahlenbereiche. In dieser Darstellung
beginnt ℕ bei 1 und ℕ₀ schließt die Null ein. **Zahlen Systeme** enthält
weiterhin die bisherigen Seiten zum Rechnen und Umrechnen.

## Beispiele zum Nachvollziehen

- Die sechs Venn-Diagramme zeigen dieselben Mengen A = {1, 2, 3} und
  B = {3, 4, 5} in U = {1, 2, 3, 4, 5, 6}. Die 3 liegt im Schnitt, die 6
  außerhalb beider Kreise. Das Komplement von A umfasst auch die 6.
- Die Tabelle unter **Anzahl der Teilmengen** ordnet jeder der acht
  Teilmengen von {a, b, c} eine Bitfolge zu. 101 steht für {a, c}.
- Die sechs Zahlenstrahlen markieren enthaltene Grenzen mit einem
  ausgefüllten Punkt und ausgeschlossene Grenzen mit einem offenen Punkt.

## Dateien und Prüfung

`set_facts.py` enthält die Lernseiten, elf Tabellen und die SVG-Grafiken.
`knowledge_tree.py` verbindet sie mit dem Faktenbaum. Der bisherige Ordner
„Mengen“ hat jetzt die eigene Seite `sets_overview`. Der Nachbarschaftstest
in `test_stage823.py` prüft diesen Schlüssel. Die ursprünglichen Schlüssel
für Zahlenbereiche und Zahlensysteme sind unverändert.

Mit `python -m unittest test_stage824` lassen sich die zehn neuen Tests
starten. Alle 311 Tests der Stages 776 bis 824 liefen erfolgreich. Der
mitgelieferte MathJax-Parser verarbeitete alle 110 Ausdrücke. Ein isolierter
Qt5-Test unter Linux prüfte die Navigation in beiden Farbmodi und die
Textdarstellung ohne WebEngine. Die zwölf Grafiken wurden mit QtSvg geprüft.
Die vollständige Windows-IDE und die visuelle MathJax-Ausgabe in QWebEngineView
wurden hier nicht getestet.
