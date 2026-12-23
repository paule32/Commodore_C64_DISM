# Stage 786 – Zahlensysteme

Im Mathematik-Docking-Fenster steht „Zahlensysteme“ unter **Fakten → Grundwissen** direkt nach „Binärpräfixe“. Die rechte Seite vergleicht 13 Stellenwertsysteme. „Alle“ zeigt die gesamte Tabelle. Die drei weiteren Filter blenden jeweils einen Themenbereich ein.

| Bereich | Basen |
| --- | --- |
| Alltag und Informatik | 2, 8, 10, 16 |
| Weitere kleine Basen | 3, 4, 5, 6, 7, 9 |
| Größere Basen | 12, 20, 60 |

## Beispiele lesen

Alle Zeilen stellen denselben Wert dar. Die tiefgestellte Zahl gibt die Basis an. Unter der Darstellung steht die Rechnung in Dezimalzahlen. Stellen mit Ziffer 0 tragen nichts zur Summe bei und entfallen in der Rechnung.

- Im Binärsystem ergibt 1011010₂ die Summe 64 + 16 + 8 + 2 = 90.
- Im Hexadezimalsystem bedeutet 5A₁₆ genau 5 · 16 + 10 = 90. Im C64-Assembler lautet die Schreibweise `$5A`.
- Zur Basis 60 trennt der Doppelpunkt die Stellen. 1:30₆₀ entspricht 1 · 60 + 30 = 90, wie bei der Umrechnung von einer Stunde und 30 Minuten in Minuten.

## Dateien und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `number_systems_fact.py` berechnet die Ziffern und Stellenwerte mit ganzzahliger Division. Die gemeinsame Tabellenansicht in `math_constants_fact.py` nutzt MathJax aus `data/mathjax`. Ohne QtWebEngine stehen die Zahlen und Rechnungen als Text zur Verfügung.

Die fünf Tests in `python -m unittest test_stage786` prüfen Basen, Schreibweisen, Stellenwerte, MathJax-Einbindung und Textansicht.

## Fachliche Grundlagen

- [HTW Dresden – Stellenwertsysteme](https://www2.htw-dresden.de/~schwarzenberger/mathe1/content/04_zahlensysteme_rechnerarithmetik/01_stellenwertsysteme.html)
- [Universität Bielefeld – Namen von Stellenwertsystemen](https://www.math.uni-bielefeld.de/~hoffmann/zaehlen2/script.pdf#page=62)
