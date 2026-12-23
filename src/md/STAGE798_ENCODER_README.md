# Stage 798 – Encoder

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Encoder** direkt unter **Demultiplexer**. Die Auswahlleiste zeigt einen einzelnen Typ oder mit „Alle“ alle acht Varianten.

## Schaltzeichen und Wahrheitstabellen

Die Eingänge D sind bei 1 aktiv. Die rechte Stelle der Bitmuster gehört zu D0 bzw. Y0. Die gezeigten Modelle besitzen einen zusätzlichen Gültigkeitsausgang V. Bei V = 0 wird das Codewort Y nicht ausgewertet. Das unterscheidet den Fall ohne aktiven Eingang von einem gültigen Nullcode für D0.

| Typ | Aktive Eingänge im Beispiel | Y |
| --- | --- | --- |
| 2:1-Binärencoder | D1 | 1 |
| 4:2-Binärencoder | D2 | 10 |
| 8:3-Binärencoder | D5 | 101 |
| 16:4-Binärencoder | D13 | 1101 |
| 10:4-Dezimal-zu-BCD-Encoder | D7 | 0111 |
| 8:3-Gray-Encoder | D5 | 111 |
| 4:2-Prioritätsencoder | D1 und D3 | 11 |
| 8:3-Prioritätsencoder | D0, D2 und D6 | 110 |

Die Binär-, BCD- und Gray-Encoder erwarten genau einen aktiven Eingang. Die Sammelzeile „≥ 2 Einsen“ erfasst alle mehrdeutigen Eingabemuster. Bei den Prioritätsencodern entscheidet die höchste aktive Eingangsnummer. Ein Stern steht für einen beliebigen Bitwert. Das Muster 01****** wählt also D6 unabhängig von D0 bis D5.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `encoders_fact.py` berechnet die Codewörter und erstellt die vereinfachten SVG-Schaltzeichen. Die gemeinsame Ansicht in `digital_facts.py` verwendet MathJax aus `data/mathjax`.

`python -m unittest test_stage798` prüft alle 67.364 Eingangsbelegungen der acht Modelle, die Zuordnung zu den Tabellenzeilen, die Beispiele, die Schaltzeichen und die Ausgabe mit und ohne MathJax.
