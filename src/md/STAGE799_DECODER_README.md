# Stage 799 – Decoder

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Decoder** direkt unter **Encoder**. Über die Auswahlleiste lässt sich jeder der neun Typen einzeln anzeigen. „Alle“ zeigt wieder die gesamte Übersicht.

## Schaltzeichen und Wahrheitstabellen

Die markierten Tabellenzeilen gehören zur Eingangsbelegung im Schaltzeichen. D0 und Y0 sind die jeweils rechten Bits der nummerierten Ein- und Ausgänge. Die vier Binärdecoder aktivieren genau die Leitung, deren Nummer das Eingangswort angibt.

| Typ | Eingang im Beispiel | Ergebnis |
| --- | --- | --- |
| 1:2-Binärdecoder | 1 | Y1 ist aktiv. |
| 2:4-Binärdecoder | 10 | Speicherbank 2 ist ausgewählt. |
| 3:8-Binärdecoder | 101 | Die LED an Y5 leuchtet. |
| 4:16-Binärdecoder | 1101 | Y13 ist aktiv. |
| BCD zu Dezimal | 0111 | Das Leuchtfeld für die Ziffer 7 ist aktiv. |
| BCD zu 7-Segment | 0101 | Die Segmente a, c, d, f und g bilden die Ziffer 5. |
| Gray zu Binär | 111 | Das Binärwort 101 bezeichnet Position 5. |
| 2:4 mit Freigabe | 11 und EN = 1 | Y3 ist aktiv. Bei EN = 0 bleiben alle Ausgänge auf 0. |
| 3:8 mit aktiven Low-Ausgängen | 101 | Y5 führt 0, alle anderen Ausgänge führen 1. |

Die beiden BCD-Modelle schalten bei den ungültigen Wörtern 1010 bis 1111 alle Ausgänge ab. Beim 7-Segment-Decoder bezeichnet die erste Stelle des Ausgangsworts das Segment a, die letzte das Segment g. Die Anzeige unter dem Schaltzeichen entsteht aus diesen sieben Ausgangswerten.

## Technik und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `decoders_fact.py` berechnet die Ausgangswörter und zeichnet die vereinfachten SVG-Schaltzeichen. Die gemeinsame Ansicht in `digital_facts.py` lädt MathJax lokal aus `data/mathjax`.

`python -m unittest test_stage798 test_stage799` prüft Encoder und Decoder. Die Tests umfassen die Zuordnung aller Eingangsbelegungen zu den Tabellenzeilen, die Beispiele, die Schaltzeichen, die Segmentanzeige, die Ausgabe mit und ohne MathJax sowie die Rückumwandlung der passenden Encoder-Codes.
