# Stage 795 – Zähler

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Zähler** direkt unter **Schieberegister**. Die Auswahlleiste zeigt einen einzelnen Zählertyp oder über „Alle“ die gesamte Übersicht.

## Wahrheitstabellen lesen

Q bezeichnet das aktuelle Bitmuster. Q⁺ ist das Bitmuster nach der nächsten steigenden Flanke am Takteingang CLK. Bei einem Richtungswechsel bestimmt DIR, welche der beiden Folgespalten gilt. Die Zahl am Schrägstrich gibt die Breite des Ausgangs an. In den Beispielen ist Takt 0 der Startwert. Die markierte Zeile in der Wahrheitstabelle erklärt den letzten Schritt im Beispiel.

| Typ | Beispiel |
| --- | --- |
| Synchroner Vorwärtszähler | Eine Lichtschranke zählt Teile in Achtergruppen. |
| Rückwärtszähler | Speicheradressen laufen von 2 über 1 und 0 zurück auf 7. |
| Vorwärts- und Rückwärtszähler | Ein Drehgeber wechselt die Richtung. |
| Asynchroner Binärzähler | Beim Übergang von 011 auf 100 schalten drei Flipflops nacheinander. |
| BCD-Zähler | Eine Stoppuhr zählt die Zehntelsekunden von 0 bis 9. |
| Modulo-6-Zähler | Die Zehnerstelle der Sekunden wechselt von 5 auf 0. |
| Gray-Zähler | Bei jeder neuen Winkelposition eines Drehgebers ändert sich genau ein Bit. |
| Ringzähler | Eine einzelne 1 läuft durch drei LED-Positionen. |
| Johnson-Zähler | Drei LEDs durchlaufen sechs Zustände. |

Die vereinfachten Schaltzeichen zeigen die jeweiligen Modelle. Die Tabellen führen sämtliche Bitmuster auf. Beim hier gewählten BCD- und Modulo-6-Modell führen unbenutzte Zustände beim nächsten Takt auf 0. Beim Ring- und Johnson-Zähler ergeben sich die weiteren Zustände aus der Rückführung. Beim asynchronen Zähler zeigt die Tabelle die stabilen Werte nach der Signallaufzeit.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Die Zählermodelle und Schaltzeichen stehen in `counters_fact.py`. Die Seiten „Zähler“ und „Schieberegister“ nutzen für Tabellen, Typauswahl und Layout das Modul `digital_facts.py`. MathJax wird aus `data/mathjax` geladen. Ohne QtWebEngine oder MathJax bleiben die Tabellen in Textform lesbar.

Mit `python -m unittest test_stage794 test_stage795` lassen sich beide Seiten prüfen. Die Zählertests kontrollieren die Übergänge, Zyklen, Beispiele, Schaltzeichen sowie die Web- und Textausgabe.
