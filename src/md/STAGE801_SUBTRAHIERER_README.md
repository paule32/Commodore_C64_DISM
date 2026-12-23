# Stage 801 – Subtrahierer

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Subtrahierer** direkt unter **Addierer**. Die Auswahlleiste blendet einzelne Schaltungen ein. „Alle“ zeigt wieder die gesamte Übersicht.

## So liest man die Beispiele

A und B sind vorzeichenlose Eingänge. Die Schaltung zieht B und gegebenenfalls das Leihbit Bin von A ab. D enthält die verfügbaren Differenzbits. Bei einem ausgehenden Leihbit Bout = 1 muss die nächste Stelle eine Einheit abgeben. Bei n Binärstellen entspricht diese Einheit dem Wert 2ⁿ. Deshalb gilt für das vollständige Ergebnis

**A − B − Bin = D − 2ⁿ · Bout**.

Für eine BCD-Ziffer ersetzt man 2ⁿ durch 10. Das Schaltzeichen zeigt die Werte der Beispielrechnung. Die farbige Zeile markiert die zugehörige Eingabe oder den letzten Schritt.

| Variante | Beispiel | Ergebnis |
| --- | --- | --- |
| Halbsubtrahierer | 0 − 1 | D = 1 und Bout = 1 ergeben 1 − 2 = −1. |
| Vollsubtrahierer | 0 − 1 − 1 | D = 0 und Bout = 1 ergeben 0 − 2 = −2. |
| 2-Bit-Parallelsubtrahierer | 10 − 01 | Die Differenz ist 01, das ausgehende Leihbit ist 0. |
| Ripple-Borrow | 1000 − 0001 | Das Leihbit läuft von rechts nach links. Die Differenz ist 0111. |
| Borrow-Lookahead | 1000 − 0001 | Erzeugung G und Weitergabe P bestimmen die Leihbits im Voraus. Die Differenz ist ebenfalls 0111. |
| Serieller Subtrahierer | 0101 − 0111 | Nach vier Takten ist D = 1110 und Bout = 1. Dezimal ergibt das 14 − 16 = −2. |
| BCD-Subtrahierer | Einerstelle von 23 − 7 | Die geliehene 10 macht aus −4 eine 6. Zusammen mit einem verbleibenden Zehner ergibt das 16. |

Die Wahrheitstabellen der 4-Bit-Schaltungen beschreiben eine Stufe oder einen Takt. Der Rechenweg beginnt mit dem niedrigsten Bit und enthält alle vier Schritte. Die BCD-Tabelle fasst die 200 gültigen Eingabekombinationen nach der Differenz T von −10 bis 9 zusammen.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `subtractors_fact.py` berechnet die Beispiele und Tabellen. Addierer und Subtrahierer verwenden dieselbe SVG-Zeichenfunktion in `digital_facts.py`. MathJax wird aus `data/mathjax` geladen.

`python -m unittest test_stage800 test_stage801` prüft beide Seiten einschließlich der Rechenwege, Schaltzeichen und Darstellung mit und ohne MathJax.
