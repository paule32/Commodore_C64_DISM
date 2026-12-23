# Stage 782 – Mathematische und physikalische Formeln

Unter **Mathematik → Fakten → Grundwissen** stehen zwei neue Blätter. „mathematische Formeln“ folgt direkt auf „mathematische Konstanten“. „physikalische Formeln“ steht zwischen „physikalische Konstanten“ und „physikalische Größen“.

Ein Klick öffnet rechts die gewählte Formelsammlung. Jede der beiden Tafeln enthält 30 Formeln mit Bedeutung und einem gerechneten Beispiel. Die Themenleiste blendet gezielt fünf Formeln eines Themenbereichs ein. „Alle“ zeigt wieder die ganze Sammlung.

| Mathematische Formeln | Physikalische Formeln |
| --- | --- |
| Algebra | Bewegung |
| Prozente und Folgen | Kräfte |
| Geometrie | Energie |
| Trigonometrie | Wärmelehre |
| Analysis | Elektrizität |
| Statistik und Zufall | Wellen und Optik |

## Dateien und Prüfung

Die Daten stehen in `formula_facts.py`. Jede Formel und jedes Beispiel liegen als TeX und als lesbarer Text vor. Die gemeinsame Tabellenansicht in `math_constants_fact.py` lädt MathJax lokal aus `data/mathjax`. Auf schmalen Flächen erscheint die Beispielrechnung unter der Erklärung. Ohne QtWebEngine zeigt QTextBrowser die Klartextfassung.

Das Startskript bleibt `d64_dism.py`. Die neuen Tests laufen mit `python -m unittest test_stage782`. Sie prüfen die Inhalte, die Ergebnisse der 60 Beispiele, die lokale MathJax-Einbindung, die Themenfilter im HTML und die Textfassung.
