# Stage 832 – Mathematische Konstanten

Entpacke das vollständige Projekt und starte es wie gewohnt mit
`python d64_dism.py`. Öffne im Mathematik-Dock
**Fakten → Grundwissen → Mathematik → Konstanten**.

## Nachschlagen

Die Übersicht enthält 48 Einträge. In der Webansicht kannst du oben
eine Gruppe auswählen. „Alle“ zeigt wieder die gesamte Tafel.
Der Zweig **Physik → Konstanten** bleibt unverändert.

Öffne eine Gruppe im Baum für die Einführung und eine Tabelle ihrer
sechs Konstanten. Wähle eine Konstante für Definition, Formel, Aufgabe,
Rechenweg und Erläuterung. Die 16 bisherigen Einträge enthalten jeweils
ein zusätzliches Beispiel. Die Dezimalwerte sind auf acht Nachkommastellen
gerundet. Für die imaginäre Einheit steht an dieser Stelle eine exakte
komplexe Darstellung.

| Gruppe | Beispiele |
| --- | --- |
| Geometrie | Kreiszahl π, Kreiszahl τ, Diagonalenverhältnisse |
| Algebra | Goldener und silberner Schnitt, imaginäre Einheit |
| Logarithmen und Wachstum | Eulersche Zahl, Verdopplungs- und Verdreifachungszeit |
| Reihen und Grenzwerte | Basler Summe, Apéry-Konstante, Catalan-Konstante |
| Trigonometrie und Winkelmaße | Gradmaß und Bogenmaß, Tangens von 22,5° |
| Flächen- und Volumenfaktoren | Kreis, regelmäßiges Sechseck, Kugel und Tetraeder |
| Wahrscheinlichkeit und Statistik | Gauß-Integral, Varianz der Standardgleichverteilung |
| Gleichungen und Fixpunkte | Plastische Zahl, Omega-Konstante und Dottie-Zahl |

## Zwei Beispiele zum Vergleichen

- Öffne **Kugelvolumen über den Radius** und danach **Kugelvolumen über den Durchmesser**.
  Die Faktoren 4π/3 und π/6 unterscheiden sich um den Faktor acht.
  Die Beispiele ergeben bei 3 cm Radius bzw. 6 cm Durchmesser beide 36π cm³.
- Vergleiche **Goldener Schnitt** mit **Kehrwert des goldenen Schnitts**.
  Im ersten Fall ist der längere Abschnitt 10 cm lang, im zweiten die gesamte Strecke.

## Darstellung und Tests

Die Webansicht nutzt die mitgelieferten MathJax-Dateien unter `data/mathjax`.
Auf 30 Seiten veranschaulichen SVG-Zeichnungen die Aufgaben.
„TeX für MathJax anzeigen“ öffnet die kopierbaren Formeln.
Ohne WebEngine oder lokale MathJax-Datei bleiben die Rechenwege in Textform lesbar.

Die Navigation ist in `knowledge_tree.py` eingebunden. Die Inhalte stehen in
`constant_facts.py` und `math_constants_fact.py`, die Zeichnungen in
`constant_diagrams.py`. Für die gezielte Prüfung im Projektordner genügt
`python -m unittest test_stage779 test_stage810 test_stage832`.

## Weiterführende Literatur zu den Gleichungen

- [Wolfram MathWorld – Plastic Constant](https://mathworld.wolfram.com/PlasticConstant.html)
- [Wolfram MathWorld – Omega Constant](https://mathworld.wolfram.com/OmegaConstant.html)
- [Wolfram MathWorld – Dottie Number](https://mathworld.wolfram.com/DottieNumber.html)
- [Wolfram MathWorld – Tribonacci Constant](https://mathworld.wolfram.com/TribonacciConstant.html)
