# Stage 807 – CPU

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → CPU** direkt unter **FPU**. „Alle“ zeigt die gesamte Übersicht. Über die Wortbreite lässt sich ein Modell einzeln auswählen.

## Beispielprogramme

Die fünf vereinfachten Lernprozessoren verwenden eigene Befehlscodes. Die Wortbreite beschreibt die Breite eines Datenworts. Alle Modelle verwenden je 256 Adressen für Befehle und Daten. Programm und Datenspeicher sind getrennt. Für jede ausgeführte Anweisung erscheint eine Zeile im Beispiel. Ein Schritt entspricht einem Befehl und kann in einer realen CPU mehrere Takte benötigen.

| Modell | Beispiel | Speicher nach HLT |
| --- | --- | --- |
| 4-Bit-Akkumulator | 14 + 2 setzt das Nullflag. JZ springt von Adresse 2 zu 4 und überspringt LDI 9. | M[12] = 0 |
| 8 Bit mit Speicheroperand | ADDM addiert den Wert 12 aus M[40] zu 5. JZ führt keinen Sprung aus. | M[41] = 17 |
| 16-Bit-Stapelprozessor | SUB berechnet 7 − 3. DUP legt eine Kopie der 4 auf den Stapel. ADD addiert beide Werte. | M[20] = 8 |
| 32-Bit-Registerprozessor | R0 enthält 10 und R1 enthält 6. SUB speichert die Differenz in R0. | M[80] = 4 |
| 64 Bit mit Schiebeeinheit | SHL verschiebt das Wort 8000000000000001 nach links und ORI setzt das niedrigste Bit. | M[65] = 3 |

**Start** markiert den ersten ausgeführten Befehl. **Zurück** und **Weiter** wechseln zwischen den Schritten. Eine Zeile lässt sich auch direkt per Mausklick oder mit der Eingabe- bzw. Leertaste auswählen. Die Markierung in der Wahrheitstabelle folgt dem gewählten Befehl. Unter dem Beispiel stehen seine Wirkung und die Registerwerte danach. Ohne WebEngine bleiben die Tabellen mit dem ausgewählten Beispielschritt statisch sichtbar.

## Schaltzeichen und Wahrheitstabelle

CLK bezeichnet den Takt, RESET den Rücksetzeingang. PC liefert die Befehlsadresse. S und K stehen für den dreistelligen binären Befehlscode und das Argument. ADR adressiert den Datenspeicher M. DATA ist der bidirektionale Datenbus. RD und WR sind die Leitungen zum Lesen und Schreiben. Die Zahlen an den schrägen Strichen geben die Busbreite in Bits an.

Die Wahrheitstabelle beschreibt das Steuerwerk eines laufenden Prozessors. Eingänge sind S und das Nullflag Z **vor** der Ausführung. Ein Stern fasst beide möglichen Werte von Z zusammen. Bei JZ werden beide Fälle einzeln gezeigt. Die fünf Ausgangssignale stehen in der Reihenfolge DRWJH.

| Signal | Bedeutung bei 1 |
| --- | --- |
| D | Ein Register oder der Stapel erhält einen Wert. Z wird entsprechend aktualisiert. |
| R | Die CPU liest aus dem Datenspeicher. |
| W | Die CPU schreibt in den Datenspeicher. |
| J | Der nächste PC erhält die Sprungadresse. |
| H | Die CPU hält an. PC bleibt auf dem Haltebefehl. |

In der Beispielspalte steht PC für die aktuelle Befehlsadresse. A, T oder R0 sowie Z und PC+ zeigen den Zustand **nach** dem Befehl. Beim Stapel steht der oberste Eintrag rechts. Unbelegte Speicherstellen liefern in den Lernmodellen 0.

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `cpu_fact.py` berechnet die Programme, Steuersignale und Schaltzeichen. `data/cpu.js` steuert die Schrittauswahl lokal. Die Formeln verwenden MathJax aus `data/mathjax`.

`python -m unittest test_stage807` prüft die 80 Kombinationen aus Modell, Befehlscode und Nullflag, die fünf Programme, Register- und Speicheränderungen, die Schaltzeichen und die Ausgabe mit und ohne MathJax.
