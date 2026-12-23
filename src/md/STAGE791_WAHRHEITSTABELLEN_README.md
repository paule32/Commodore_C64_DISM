# Stage 791 – Wahrheitstabellen

Im Mathematik-Docking-Fenster öffnet **Fakten → Grundwissen → Wahrheitstabellen** die neue Seite direkt unter **Boolesche Algebra**.

Jede Tabelle zeigt sämtliche Kombinationen der Eingänge und den zugehörigen Ausgang Y. Dabei bedeutet 0 „falsch“ und 1 „wahr“. Die farbig markierte Zeile gehört zum Beispiel neben oder über der Tabelle.

## Beispiel für die Implikation

Die Regel „Wenn es regnet, dann ist der Schirm offen“ verknüpft die Aussagen A („Es regnet“) und B („Der Schirm ist offen“). Nur wenn es regnet und der Schirm geschlossen ist, wird die Regel verletzt. In der Zeile A = 1 und B = 0 steht daher Y = 0.

## Themenauswahl

| Gruppe | Verknüpfungen |
| --- | --- |
| Grundverknüpfungen | UND, ODER, NICHT und Identität |
| Weitere Gatter | XOR, XNOR, NAND und NOR |
| Implikation und Ausschluss | A → B, B → A, A ∧ ¬B und B ∧ ¬A |
| Einzeleingänge und Konstanten | A, B, ¬A, ¬B, 0 und 1 als Funktionen von zwei Eingängen |

„Alle“ zeigt wieder sämtliche 18 Tabellen. Die Webansicht lädt MathJax lokal aus `data/mathjax`. Sind QtWebEngine oder MathJax nicht verfügbar, bleiben die Tabellen und Beispiele in Textform lesbar.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `truth_tables_fact.py` berechnet die Tabellen und erzeugt die rechte Seite. Mit `python -m unittest test_stage791` lassen sich alle 68 Zeilen, die Beispielmarkierungen und die Ausgabe mit und ohne MathJax prüfen.
