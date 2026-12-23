# Stage 792 – Logikgatter

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Logikgatter** direkt unter **Wahrheitstabellen**.

Zu jedem der acht Gatter zeigt die Seite das rechteckige IEC-Schaltzeichen, die logische Formel, eine kurze Erklärung, ein Beispiel und die vollständige Wahrheitstabelle. Die Signalwerte im Schaltzeichen entsprechen der hervorgehobenen Tabellenzeile. Der kleine Kreis am Ausgang kehrt das Ergebnis um.

## Gatter vergleichen

Über der ersten Tabelle lässt sich jeweils ein Paar auswählen. „Alle“ zeigt wieder sämtliche Gatter. Beide Gatter eines Paares erhalten im Beispiel dieselben Eingangswerte.

| Paar | Zeichen im Rechteck | Eingänge im Beispiel | Y ohne Kreis | Y mit Kreis |
| --- | :---: | --- | :---: | :---: |
| UND und NAND | & | A = 1, B = 0 | 0 | 1 |
| ODER und NOR | ≥1 | A = 0, B = 1 | 1 | 0 |
| XOR und XNOR | =1 | A = 1, B = 1 | 0 | 1 |
| Puffer und NICHT | 1 | A = 0 | 0 | 1 |

Beim ODER genügt mindestens eine 1. Beim XOR muss genau ein Eingang den Wert 1 haben. Bei zwei Einsen liefert daher ODER eine 1 und XOR eine 0.

## Technik und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `logic_gates_fact.py` erzeugt die Schaltzeichen als eingebettete SVG-Grafiken. Die Berechnung der Wahrheitswerte und die Ausgabe der Tabellen verwenden dieselben Funktionen wie `truth_tables_fact.py`. Die Webansicht lädt MathJax lokal aus `data/mathjax`. Ohne QtWebEngine oder MathJax bleiben die Tabellen mit Textformeln lesbar.

Mit `python -m unittest test_stage791 test_stage792` lassen sich beide Seiten prüfen. Die Tests für die Logikgatter kontrollieren alle 28 Tabellenzeilen, die Schaltzeichen, die zugehörigen Signalwerte und die Ausgabe mit und ohne MathJax.
