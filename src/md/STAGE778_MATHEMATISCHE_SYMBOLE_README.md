# Stage 778 – Mathematische Symbole

Ein Klick auf **Mathematik → Fakten → Grundwissen → mathematische Symbole** öffnet die Tafel rechts im Dock. Das Blatt folgt direkt auf „griechisches Alphabet“.

Die Tafel enthält 64 Einträge in acht Gruppen. Über die Themenleiste lässt sich eine einzelne Gruppe auswählen. „Alle“ zeigt wieder die gesamte Liste an. Bei schmalem Dock steht das Beispiel unter der Bedeutung.

Die Daten stehen in `SYMBOL_GROUPS` in `math_symbols_fact.py`. Jeder Eintrag enthält ein Symbol, seine Bedeutung und ein Beispiel. Symbol und Beispiel können als Paar aus Klartext und TeX angegeben werden. Die QWebEnginePage nutzt das lokale MathJax aus `data/mathjax`. Ohne QtWebEngine zeigt QTextBrowser alle Gruppen als Text an.

Die Tests für Zahlenmuster, griechisches Alphabet und Symbole laufen mit `python -m unittest test_stage776 test_stage777 test_stage778`.
