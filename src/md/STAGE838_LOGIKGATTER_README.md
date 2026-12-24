# Stage 838 · Logikgatter

Das vollständige Projekt baut auf Stage 837 auf. Das Startskript bleibt `d64_dism.py`.

Öffne im Mathematik-Dock **Fakten → Grundwissen → Technik → Logikgatter**. In der Gesamtübersicht kannst du die Gatter nach Gruppen filtern. Wähle links eine Gruppe zum Vergleichen oder öffne eine einzelne Schaltung.

| Gruppe | Einzelseiten |
| --- | --- |
| UND / NAND | UND, NAND |
| ODER / NOR | ODER, NOR |
| XOR / XNOR | Exklusiv-ODER, Äquivalenz |
| Puffer / NICHT | Puffer, Inverter |
| Gatter mit drei Eingängen | UND, NAND, ODER, NOR |
| Schwelle und Parität | Mehrheit, genau eine Eins, ungerade und gerade Parität |
| Zusammengesetzte Gatter | AO21, AOI21, OA21, OAI21 |
| Nur mit NAND | NICHT, UND, ODER |
| Nur mit NOR | NICHT, ODER, UND |
| Tri-State-Treiber | Puffer und Inverter mit Freigabe bei 1 oder bei 0 |

## Zwei Beispiele zum Ausprobieren

**Nur mit NAND → ODER aus NAND** zeigt drei Gatter. Die ersten beiden invertieren die Eingänge. Das dritte verknüpft die Zwischensignale X und W. Bei A = 0 und B = 1 ergeben sich X = 1, W = 0 und Y = 1. Schalte B auf 0. Jetzt sind beide Zwischensignale 1 und der Ausgang fällt auf 0.

**Tri-State-Treiber → Tri-State-Inverter · aktiv Low** startet mit E = 1 und Y = Z. Der Ausgang ist hochohmig. Schalte E auf 0. Jetzt treibt der Inverter bei A = 1 den Ausgang auf 0. Mit „Beispiel zurücksetzen“ kehrst du zur Ausgangsbelegung zurück.

## Darstellung und Prüfung

Die Webansicht verwendet die lokalen MathJax-Dateien. Die Schalter ändern die Signale im Schaltbild und markieren die passende Tabellenzeile. Die Beispielrechnung bleibt zum Vergleich stehen. Die Textansicht enthält Formeln, statische Schaltbilder und vollständige Tabellen ohne JavaScript.

Die Beispiele zeigen ideale logische Zustände. Laufzeiten, Spannungen und das Zusammenschalten mehrerer aktiver Treiber auf einer Leitung werden nicht simuliert.

Die fachlichen Tests lassen sich im Projektverzeichnis ohne Qt ausführen.

~~~sh
python -m unittest test_stage792 test_stage836 test_stage837 test_stage838
~~~
