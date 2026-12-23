# Stage 800 – Addierer

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Addierer** direkt unter **Decoder**. Die Auswahlleiste zeigt eine einzelne Variante oder mit „Alle“ die gesamte Übersicht.

## Schaltzeichen und Beispiele

Jedes vereinfachte Schaltzeichen zeigt die Werte des Beispiels. A und B sind die Summanden, S ist die Summe ohne den letzten Übertrag. Cin bezeichnet den eingehenden und Cout den ausgehenden Übertrag. Die hervorgehobene Zeile in der Wahrheitstabelle zeigt das Ergebnis oder die letzte berechnete Stelle.

| Addierer | Rechnung | Was passiert mit dem Übertrag? |
| --- | --- | --- |
| Halbaddierer | 1 + 1 = 10 | Zwei Einsen erzeugen einen Übertrag. |
| Volladdierer | 1 + 1 + 1 = 11 | Der dritte Summand ist der Eingangsübertrag. |
| 2-Bit-Paralleladdierer | 11 + 10 = 101 | Die linke Stelle erzeugt den Übertrag. |
| Ripple-Carry | 1111 + 0001 = 10000 | Die vier Stufen reichen den Übertrag nacheinander weiter. |
| Carry-Lookahead | 1111 + 0001 = 10000 | Die Schaltung berechnet die Überträge aus den Signalen für Erzeugung und Weitergabe sowie dem Eingangsübertrag. |
| Serieller Addierer | 1011 + 0110 = 10001 | Das Flipflop speichert den Übertrag bis zum nächsten Takt. |
| BCD-Addierer | Dezimal 7 + 5 = 12 | Die Korrektur um 0110 ergibt einen Zehner und zwei Einer. Die BCD-Darstellung lautet 0001 0010. |

Die Binärbeispiele verwenden vorzeichenlose Zahlen. Die Berechnung beginnt mit Bit 0 ganz rechts. Für die beiden 4-Bit-Paralleladdierer gilt die Wahrheitstabelle pro Stelle, für den seriellen Addierer pro Takt. Der Rechenweg zeigt alle vier Schritte. Die BCD-Tabelle fasst Eingaben mit derselben Dezimalsumme T von 0 bis 19 zusammen.

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `adders_fact.py` berechnet die Tabellen und zeichnet die SVG-Schaltzeichen. Die gemeinsame Ansicht in `digital_facts.py` verwendet MathJax aus `data/mathjax`. Ohne MathJax bleiben die Gleichungen als Text lesbar.

`python -m unittest test_stage800` prüft die Eingabekombinationen, Rechenschritte, Tabellen, markierten Beispiele, SVG-Schaltzeichen und die Ausgabe mit und ohne MathJax.
