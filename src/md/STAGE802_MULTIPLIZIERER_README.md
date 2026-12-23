# Stage 802 – Multiplizierer

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Multiplizierer** direkt unter **Subtrahierer**. Die Auswahlleiste zeigt eine Variante oder mit „Alle“ die gesamte Übersicht.

## Schaltzeichen, Wahrheitstabellen und Beispiele

A und B sind die Faktoren, P ist das Produkt. Die Zahlen an den schrägen Strichen geben die Busbreite in Bits an. Das Dreieck am Eingang CLK kennzeichnet den Takteingang. Die Markierungen zeigen die Tabellenzeile zum Beispiel und den letzten Rechenschritt.

| Schaltung | Beispiel in Dezimalschreibweise | Ausgang P | Eingabekombinationen |
| --- | --- | --- | ---: |
| 1-Bit-Multiplizierer | 1 × 1 = 1 | `1` | 4 |
| 2-Bit-Parallelmultiplizierer | 3 × 3 = 9 | `1001` | 16 |
| 2 Bit im Zweierkomplement | (−2) × (−1) = 2 | `0010` | 16 |
| Konstantenmultiplizierer | 6 × 5 = 30 | `011110` | 8 |
| 4-Bit-Matrixmultiplizierer | 13 × 11 = 143 | `10001111` | 256 |
| Serieller 4-Bit-Multiplizierer | 13 × 11 = 143 | `10001111` | 256 |
| 4-Bit-Booth-Multiplizierer | 5 × (−3) = −15 | `11110001` | 256 |

Bei den 4-Bit-Varianten zeigt die Webansicht jeweils die 16 Zeilen für den gewählten Faktor A. Alle 16 Bitmuster für A lassen sich über der Tabelle anklicken. Die Wahl ändert nur die Wahrheitstabelle. Schaltzeichen und Rechenweg behalten ihre Beispielwerte. Die Textansicht ohne WebEngine zeigt alle Eingabepaare untereinander.

Beim Matrixmultiplizierer entstehen die Bitprodukte parallel. Die Reihenfolge im Rechenweg zeigt ihre Stellenwerte. Beim seriellen Multiplizierer ist jede Zeile ein Takt. Das Booth-Beispiel zeigt die Auswertung zweier benachbarter Bits des zweiten Faktors im Zweierkomplement.

## Technik und Tests

Startskript bleibt `d64_dism.py`. Das Modul `multipliers_fact.py` erzeugt die Schaltzeichen, Bitmuster und Rechenschritte. Die Ansicht in `digital_facts.py` verwendet MathJax aus `data/mathjax` für die Formeln. Die großen Tabellen zeigen ihre Bitmuster in Festbreitenschrift.

`python -m unittest test_stage802` prüft alle 812 Eingabekombinationen der sieben Schaltungen, die Teilprodukte und Beispiele, die SVG-Schaltzeichen, die Auswahlgruppen und die Ausgabe mit und ohne MathJax.
