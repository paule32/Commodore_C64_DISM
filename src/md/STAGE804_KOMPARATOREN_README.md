# Stage 804 – Komparatoren

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Komparatoren** direkt unter **Dividierer**. Die Auswahlleiste zeigt eine einzelne Schaltung oder mit „Alle“ die gesamte Übersicht.

## Ausgänge und Beispiele

Der Größenkomparator setzt genau einen Ausgang auf 1. L bedeutet kleiner, E gleich und G größer. Die Schaltzeichen zeigen die Eingaben und Ausgänge des Beispiels. Die Markierungen verbinden die passende Zeile der Wahrheitstabelle mit dem Ergebnis im Beispiel.

| Schaltung | Beispiel mit Bitmustern | Ergebnis |
| --- | --- | --- |
| Gleichheit mit XNOR | 1 und 1 | E = 1 |
| Ungleichheit mit XOR | 1 und 0 | U = 1 |
| 1-Bit-Größenkomparator | 0 und 1 | L = 1 |
| 2-Bit-Größenkomparator | 11 und 10 | G = 1 |
| Fensterkomparator | 1001 | W = 1, der Wert 9 liegt noch im Fenster von 4 bis 9. |
| Wortgleichheit | 1011 und 1001 | E = 0, die XOR-Maske 0010 zeigt die Abweichung an Bit 1. |
| 4 Bit ohne Vorzeichen | 1101 und 0101 | G = 1, denn 13 ist größer als 5. |
| 4 Bit im Zweierkomplement | 1101 und 0101 | L = 1, denn −3 ist kleiner als 5. |
| Zwei kaskadierte 2-Bit-Stufen | 1010 und 1001 | G = 1, die unteren Bitpaare entscheiden bei gleichen oberen Paaren. |

Bei den vier Schaltungen mit zwei 4-Bit-Eingängen kann man über der Wahrheitstabelle den Wert von A auswählen. Jede Auswahl zeigt die 16 möglichen Werte von B und die zugehörigen Ausgänge. Das Schaltzeichen und der Rechenweg behalten die Beispielwerte. Die Textansicht ohne WebEngine zeigt alle Eingabepaare untereinander.

Bei einem mehrstelligen Größenvergleich beginnt der Rechenweg links. Nach dem ersten Unterschied steht das Ergebnis fest. Das Schaltzeichen der Kaskade zeigt die drei Signalleitungen, über die die Stufe für Bit 1 und 0 ihr Ergebnis an die Stufe für Bit 3 und 2 übergibt.

## Technik und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `comparators_fact.py` berechnet die Tabellen und zeichnet vereinfachte SVG-Schaltzeichen. Die bestehende Ansicht in `digital_facts.py` lädt MathJax lokal aus `data/mathjax`.

`python -m unittest test_stage804` prüft alle 1.068 Tabellenzeilen, die Zwischenergebnisse, den Vergleich mit Vorzeichen, die Fenstergrenzen, die Schaltzeichen sowie die Darstellung mit und ohne MathJax.
