# Stage 803 – Dividierer

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Dividierer** direkt unter **Multiplizierer**. Die Auswahlleiste zeigt eine einzelne Schaltung oder mit „Alle“ die gesamte Übersicht.

## Schaltzeichen und Wahrheitstabellen

A ist der Dividend, B der Divisor. Für den ganzzahligen Quotienten Q und den Rest R gilt bei gültigen Eingaben **A = B × Q + R**. Der Betrag des Rests ist kleiner als der Betrag des Divisors. Die Zahlen an den schrägen Strichen geben die Busbreite in Bits an. CLK bezeichnet den Takteingang.

Bei den Schaltungen mit variablem Divisor zeigt der zweistellige Fehlerausgang E den Status an. Diese Codierung gilt für die hier gezeigten Modelle.

| E | Bedeutung |
| --- | --- |
| 00 | Q und R sind gültig. |
| 01 | Division durch null, einschließlich 0 geteilt durch 0. |
| 10 | Überlauf im Zweierkomplement. Der Quotient von −8 und −1 ist 8 und passt nicht in vier vorzeichenbehaftete Bits. |

Bei einem Fehler steht in den Spalten Q und R ein Strich. Die Division mit Vorzeichen rundet Q in Richtung null. Ein Rest ungleich null hat das Vorzeichen von A.

## Beispiele

| Schaltung | A | B | Q | R | Eingabekombinationen |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1-Bit-Dividierer | 1 | 1 | 1 | 0 | 4 |
| 2-Bit-Paralleldividierer | 3 | 2 | 1 | 1 | 16 |
| Konstantendividierer | 13 | 4 | 3 | 1 | 16 |
| Wiederholte Subtraktion | 13 | 3 | 4 | 1 | 256 |
| Rückstellende Division | 13 | 3 | 4 | 1 | 256 |
| Nicht rückstellende Division | 13 | 3 | 4 | 1 | 256 |
| Division im Zweierkomplement | −7 | 3 | −2 | −1 | 256 |

Die vier 4-Bit-Schaltungen mit zwei Eingängen bieten je 16 Schaltflächen für A. Jede Auswahl zeigt alle 16 möglichen Werte von B mit den zugehörigen Ausgängen. Die Schaltzeichen und Rechenwege behalten die Beispielwerte. Die Ansicht ohne WebEngine zeigt sämtliche Zeilen untereinander.

Bei der rückstellenden Division gibt die Spalte „Rechnung“ die Probesubtraktion an. In der Spalte R steht der Rest nach einer eventuellen Rückstellung. Bei der nicht rückstellenden Division darf R zwischenzeitlich negativ sein. Im Beispiel korrigiert der letzte Takt −2 auf 1.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `dividers_fact.py` berechnet die Tabellen und Rechenwege und zeichnet die vereinfachten SVG-Schaltzeichen. Die bestehende Ansicht in `digital_facts.py` lädt MathJax lokal aus `data/mathjax`.

`python -m unittest test_stage803` prüft alle 1.060 Eingabekombinationen, Teilreste, Fehlerfälle, Schaltzeichen, Beispielmarkierungen und die Ausgabe mit und ohne MathJax.
