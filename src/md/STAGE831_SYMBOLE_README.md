# Stage 831 – Mathematische Symbole

Dieses Archiv enthält das vollständige Projekt auf Basis von Stage 830.
Entpacke es und starte wie bisher `python d64_dism.py`. Öffne im
Mathematik-Dock **Fakten → Grundwissen → Mathematik → Symbole**.

## Nachschlagen und Lernen

- **Symbole** öffnet die Tabelle mit 96 Einträgen. In der Webansicht
  filterst du die Tafel über die Gruppennamen. „Alle“ hebt den Filter auf.
- **Eine Gruppe** öffnet eine Einführung mit Definition, Formel,
  Beispiel und einer Liste der acht zugehörigen Zeichen.
- **Ein Zeichen** öffnet die Detailseite. Im Baum stehen Zeichen und
  Bezeichnung nebeneinander. Die Seite erklärt die Rechenregel und
  zeigt an einem konkreten Beispiel, wie sie angewendet wird.
- **TeX für MathJax anzeigen** blendet in der Webansicht den Quelltext
  ein. Markiere den gewünschten Ausdruck und kopiere ihn mit Strg+C.
  Die Ausdrücke stehen dort ohne die äußeren MathJax-Begrenzer.

Die acht bisherigen Gruppen umfassen weiterhin ihre 64 Zeichen.
Vier weitere Gruppen ergänzen 32 Einträge. Damit gibt es zwölf
Gruppenseiten und 96 Detailseiten.

| Gruppe | Beispiele |
| --- | --- |
| Rechnen | Malkreuz, Malpunkt, Bruchstrich, Prozentzeichen |
| Vergleiche | Gleichheit, Ungleichungen, Näherung, Proportionalität |
| Algebra | Potenz, Wurzel, Betrag, Fakultät, Logarithmus, Divisionsrest |
| Zahlbereiche | Natürliche bis komplexe Zahlen, Elementzeichen |
| Mengen | Teilmengen, Schnitt, Vereinigung, Differenz, Potenzmenge |
| Logik | Negation, Und, Oder, Implikation, Äquivalenz, Quantoren |
| Geometrie | Winkel, Parallelität, Senkrechtstellung, Ähnlichkeit, Kreiszahl |
| Analysis | Summe, Produkt, Grenzwert, Ableitung, Integral |
| Funktionen und Intervalle | Abbildung, Verkettung, Umkehrfunktion und Intervallgrenzen |
| Vektoren und Matrizen | Norm, Skalarprodukt, Kreuzprodukt, Determinante, Inverse |
| Wahrscheinlichkeit und Statistik | Ereignisse, bedingte Wahrscheinlichkeit, Mittelwert, Varianz |
| Zahlentheorie und Kombinatorik | Teilbarkeit, ggT, kgV, Kongruenz, Binomialkoeffizient, Rundung |

## Ein Beispiel zum Vergleichen

Öffne unter **Mengen** nacheinander **∪ Vereinigung**, **∩ Schnittmenge**
und **∖ Mengendifferenz**. Es gelten jeweils A = {1, 2, 3} und
B = {3, 4, 5}. Die blau markierte Fläche zeigt die jeweilige Auswahl.
A ∪ B enthält alle fünf Zahlen, A ∩ B nur die 3 und A ∖ B die Zahlen
1 und 2. Unter **Mächtigkeit** erklärt dieselbe Aufteilung, warum bei
der Addition der beiden Anzahlen die 3 einmal abgezogen wird.

## Umsetzung und Tests

`symbol_facts.py` enthält den erweiterten Katalog, die Fachseiten und
die Wahrheitstabelle. `symbol_diagrams.py` erzeugt SVG-Skizzen für 36
Seiten. `knowledge_tree.py` ergänzt die Unterknoten. Der Import in
`d64_dism.py` führt zur erweiterten Tafel. Die bisherige Darstellung
in `math_symbols_fact.py` akzeptiert dazu eine optionale Gruppenliste.

Die Webansicht verwendet die lokalen MathJax-Dateien. Ohne WebEngine
oder bei fehlendem MathJax bleiben die Formeln und Beispiele als Text
mit den Tabellen lesbar. Die SVG-Skizzen und der aufklappbare TeX-Text
gehören zur MathJax-Webansicht.

`python -m unittest test_stage831` startet zehn neue Tests. Der lokale
MathJax-Parser verarbeitete alle 600 Formeldarstellungen einschließlich
wiederholter Zeichen in den Übersichten. QtSvg renderte die Zeichnungen.
Ein isolierter Qt5-Test unter Linux prüfte die Navigation und die
Textansicht in beiden Farbmodi. Ein Lauf der vollständigen Windows-IDE
mit QWebEngineView steht aus.
