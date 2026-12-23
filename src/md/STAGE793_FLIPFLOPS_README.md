# Stage 793 – Flipflops

Im Mathematik-Docking-Fenster öffnet **Fakten → Grundwissen → Flipflops** die neue Seite direkt unter **Logikgatter**. Mit den Schaltflächen RS, JK, D und T lässt sich jeweils ein Typ auswählen. „Alle“ zeigt wieder die ganze Seite.

## Die vier Speicher im Vergleich

Die Beispiele beschreiben Flipflops mit steigender Taktflanke und ohne asynchrone Zusatzeingänge. Jedes speichert ein Bit.

| Typ | Eingänge im Beispiel | Q vorher | Q danach | Anwendung |
| --- | --- | --- | --- | --- |
| RS | S = 1, R = 0 | 0 | 1 | Eine Störmeldung bleibt bis zur Quittierung gespeichert. |
| JK | J = K = 1 | 1 | 0 | Eine LED wechselt mit jedem Takt ihren Zustand. |
| D | D = 1 | 0 | 1 | Ein Register übernimmt ein Datenbit. |
| T | T = 1 | 0 | 1 | Ein Frequenzteiler erzeugt aus 8 Hz einen Takt von 4 Hz. |

Das Dreieck am Eingang CLK kennzeichnet die Flankensteuerung. Im Schaltzeichen stehen die Werte rechts für die beiden Ausgänge nach der Flanke. Der kleine Kreis kennzeichnet den invertierten Ausgang.

Die Wahrheitstabellen zeigen den alten Zustand Qₙ und den Folgezustand Qₙ₊₁. Die markierte Zeile entspricht dem Beispiel. ↑ steht für einen Taktwechsel von 0 auf 1. Ohne steigende Flanke (–) bleibt der Zustand bei beliebigen Datenwerten (∗) erhalten. Beim RS-Flipflop ist S = R = 1 an der steigenden Flanke verboten. Beim JK-Flipflop bewirkt J = K = 1 einen Wechsel des Zustands.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `flipflops_fact.py` berechnet die Zustände und zeichnet die Schaltzeichen als eingebettete SVG-Grafiken. Die Webansicht verwendet MathJax aus `data/mathjax`. Ohne QtWebEngine oder MathJax bleiben die Tabellen mit Textformeln lesbar.

`python -m unittest test_stage793` prüft die Zustandsübergänge, die Schaltzeichen und Beispielwerte sowie die Web- und Textausgabe.
