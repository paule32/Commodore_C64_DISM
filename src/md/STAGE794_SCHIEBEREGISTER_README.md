# Stage 794 – Schieberegister

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Schieberegister** direkt unter **Flipflops**. Über die Auswahlleiste lässt sich ein einzelner Typ anzeigen. „Alle“ zeigt wieder die gesamte Seite.

## Die vier Bits lesen

Die Wahrheitstabellen beschreiben den Übergang von Q = abcd zu Q⁺. Jeder Buchstabe steht für ein Bit. Der Zustand 1abc bedeutet beispielsweise, dass links eine 1 eingetreten ist und die vorherigen Bits a, b und c um eine Stelle nach rechts gerückt sind. Das bisherige rechte Bit d verlässt das Register.

Die vereinfachten Schaltzeichen zeigen die Anschlüsse des jeweiligen Modells. Das Dreieck kennzeichnet den Takteingang CLK. Die Tabellen verwenden ↑ für die steigende Taktflanke, – für alle anderen Fälle und * für einen beliebigen Wert. SI und SO stehen für den seriellen Eingang und Ausgang. P ist das parallele Eingangswort, Q der Registerinhalt. Eine schräge Markierung mit einer Zahl gibt die Anzahl der Leitungen an.

In den Beispielen steht Takt 0 für den Anfangszustand. Die letzte Zeile ist hervorgehoben.

| Typ | Beispiel |
| --- | --- |
| SISO | Eine einzelne 1 erreicht nach vier Flanken den seriellen Ausgang. |
| SIPO | Die Bitfolge 1, 1, 0, 1 erzeugt das LED-Muster 1011. |
| PISO | Nach dem Laden von 1011 liefert SO zuerst die rechte 1. Drei weitere Flanken liefern 1, 0, 1. |
| PIPO | Ein Parallelregister übernimmt ein Anzeigemuster oder hält es ohne Verschiebung. |
| Bidirektional | Ein Lichtpunkt bewegt sich zwei Schritte nach rechts und zwei zurück. |
| Universal | Zwei Steuerbits wählen Halten, Rechtsschieben, Linksschieben oder paralleles Laden. |
| Ringzähler | Eine einzelne 1 kehrt nach vier Takten an ihren Ausgangspunkt zurück. |
| Johnson-Zähler | Bei invertierter Rückführung durchläuft das Register ab 0000 acht Zustände. |

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `shift_registers_fact.py` erzeugt die Schaltzeichen als eingebettete SVG-Grafiken. Die Webansicht verwendet die lokalen MathJax-Dateien aus `data/mathjax`. Ohne QtWebEngine oder MathJax bleiben die Tabellen als Text lesbar.

`python -m unittest test_stage794` prüft die Zustandsübergänge für alle 16 Ausgangswerte, die 43 Beispielzeilen, die Schaltzeichen und die Ausgabe mit und ohne MathJax.
