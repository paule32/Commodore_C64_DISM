# Stage 777 – Griechisches Alphabet

Im Mathematik-Dock unter **Fakten → Grundwissen** steht **griechisches Alphabet** direkt unter **Zahlen-Mengen**. Ein Klick öffnet rechts die Übersicht mit den 24 Groß- und Kleinbuchstaben. Die Namen folgen der Schreibweise der Bildvorlage. Die Fußnote erklärt das Schluss-Sigma ς.

Die Tafel nutzt dieselbe QWebEnginePage wie die Zahlenmuster aus Stage 776. Die SVG-Zeichen erzeugt MathJax lokal aus den griechischen Unicode-Zeichen. Die Skripte und die Lizenz liegen in `data/mathjax`. Bei einer Ansichtsbreite von höchstens 540 Pixeln folgen die beiden Spalten untereinander. Ohne QtWebEngine zeigt QTextBrowser die griechischen Zeichen als Text.

Das Startskript bleibt `d64_dism.py`. Inhalt und HTML-Ausgabe lassen sich mit `python -m unittest test_stage776 test_stage777` prüfen.
