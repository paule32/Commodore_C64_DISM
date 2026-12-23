# Stage 806 – FPU

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → FPU** direkt unter **ALU**. Die Auswahlleiste zeigt alle fünf Gleitkommaformate zusammen oder ein einzelnes Modell.

## Die Tabelle ausprobieren

Wähle A und B aus je elf vorgegebenen Werten. „Min+“ bezeichnet die kleinste positive subnormale Zahl, „Max“ die größte endliche Zahl des jeweiligen Formats. Die Wahrheitstabelle zeigt für dieses Paar alle acht Belegungen der drei Steuerbits S. Ein Klick auf eine Zeile oder die Eingabetaste zeigt unter der Tabelle den Dezimalwert und das vollständige Bitmuster des Ergebnisses in Hexadezimalschreibweise.

Das Schaltzeichen und das beschriebene Beispiel bleiben beim Ausprobieren unverändert. „Beispiel laden“ stellt beide Eingaben und die markierte Zeile wieder her. Ohne WebEngine ist die Tabelle mit den Beispielwerten statisch lesbar.

| S | Operation | Berechnung |
| --- | --- | --- |
| 000 | ADD | A plus B |
| 001 | SUB | A minus B |
| 010 | MUL | A mal B |
| 011 | DIV | A geteilt durch B |
| 100 | SQRT | Quadratwurzel aus A |
| 101 | ABS | Betrag von A |
| 110 | MIN | Kleinerer Wert von A und B |
| 111 | MAX | Größerer Wert von A und B |

## Bitfelder und Beispiele

V ist das Vorzeichenbit. E ist der gespeicherte Exponent in Dezimalschreibweise. M ist das gespeicherte Bruchfeld in hexadezimaler Schreibweise. Bei normalen Zahlen ergibt E abzüglich des Bias den tatsächlichen Exponenten. Die führende Eins der normalisierten Mantisse ist in M nicht enthalten.

| Modell | Bits für V / E / M | Bias | Beispiel | ST |
| --- | --- | ---: | --- | --- |
| FP16 | 1 / 5 / 10 | 15 | 1,5 + 0,5 = 2 | – |
| BFloat16 | 1 / 8 / 7 | 127 | 256 + 1 wird auf 256 gerundet | NX |
| FP32 | 1 / 8 / 23 | 127 | 1 geteilt durch 3 ergibt ungefähr 0,333333343 | NX |
| FP64 | 1 / 11 / 52 | 1023 | Die Wurzel aus 2 ist ungefähr 1,4142135623730951 | NX |
| FP128 | 1 / 15 / 112 | 16383 | 1,5 − 2 = −0,5 | – |

## Statusbits

Die Spalte ST zeigt die aktiven Statusbits der jeweiligen Zeile. Gerundet wird zum nächsten darstellbaren Wert. Bei gleichem Abstand gewinnt der Wert, dessen letztes Bit 0 ist.

| Kürzel | Bedeutung | Zum Ausprobieren |
| --- | --- | --- |
| NV | Ungültige Operation | SQRT mit A = −1 oder DIV mit A = B = 0 |
| DZ | Division durch null | DIV mit A = 1 und B = 0 |
| OF | Überlauf | MUL mit A = Max und B = 2 |
| UF | Nach Rundung zu kleines und ungenaues Ergebnis | DIV mit A = Min+ und B = 2 |
| NX | Ergebnis nicht exakt darstellbar | DIV mit A = 1 und B = 3 |

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `fpu_fact.py` berechnet die Ergebnisse mit rationalen Zahlen und ganzzahligen Rundungsschritten. Für die Quadratwurzel wird die Rundungsgrenze durch Quadrieren geprüft. So wird auch FP128 ohne Zwischenrundung auf FP64 berechnet. Die Dezimalanzeige kann kürzer als der exakte Dezimalbruch sein. Maßgeblich ist das Hex-Bitmuster.

`data/fpu.js` zeigt die vorberechneten Ergebnisse lokal an. Die Formeln verwenden MathJax aus `data/mathjax`. Die Lernmodelle verwenden endliche Eingabewerte und einen festen Rundungsmodus.

`python -m unittest test_stage806` prüft alle 4.840 auswählbaren Fälle, Rundungsgrenzen, Sonderwerte, Statusbits, Schaltzeichen und die Ausgabe mit und ohne MathJax.
