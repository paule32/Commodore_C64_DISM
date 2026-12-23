# Stage 797 – Demultiplexer

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Demultiplexer** direkt unter **Multiplexer**. Die Auswahlleiste zeigt einen einzelnen Typ oder mit „Alle“ alle sechs Varianten.

## Signalwege und Wahrheitstabellen

Die Binärzahl S wählt den Ausgang, der den Eingangswert D übernimmt. Die anderen Ausgänge führen 0. Der farbige Signalweg, die markierte Zeile der Wahrheitstabelle und die markierte Beispielzeile zeigen dieselbe Auswahl. Das rechte Bit des Ausgangsworts gehört zu Y0.

| Typ | Auswahl im Beispiel | Ergebnis |
| --- | --- | --- |
| 1:2 | S = 1 | Die Lampe an Y1 leuchtet. |
| 1:4 | S = 10 | Der Impuls erreicht Y2. |
| 1:8 | S = 101 | Die LED an Y5 leuchtet. |
| 1:16 | S = 1101 | Y13 erhält eine 1. Das Ausgangswort ist 00100000 00000000. |
| 1:4 mit Freigabe | EN = 1, S = 11 | Bei D = 1 leuchtet die Lampe an Y3. EN = 0 sperrt alle Ausgänge. |
| 1:2 für einen 4-Bit-Bus | S = 0 | Y0 übernimmt 1010, Y1 erhält 0000. |

Bei 1:8 und 1:16 fasst die erste Tabellenzeile alle Adressen für D = 0 zusammen. Der Stern bedeutet „beliebig“. Der Strich in der Spalte „Aktiv“ zeigt an, dass kein Ausgang auf 1 steht. Ein D in einer Ausgangsspalte bedeutet, dass der Eingangswert übernommen wird.

## Technik und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `demultiplexers_fact.py` berechnet die Ausgangswerte und erzeugt die Beispiele. `routing_symbols.py` zeichnet die Schaltzeichen für Multiplexer und Demultiplexer als eingebettete SVG-Grafiken. Die Webansicht verwendet MathJax aus `data/mathjax`.

Mit `python -m unittest test_stage796 test_stage797` lassen sich beide Seiten prüfen.
