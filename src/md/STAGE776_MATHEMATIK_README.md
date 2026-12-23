# Stage 776 – Zahlenmuster im Mathematik-Dock

Grundlage ist die hochgeladene Datei `d64_dism_stage775(3).zip`. Das Startskript bleibt `d64_dism.py`.

Unter **Mathematik → Fakten → Zahlen → Lustiges zu Mathe** öffnet ein Klick auf eines der vier neuen Blätter rechts neun Gleichungen.

- **Wurzel und Eins** zeigt die Quadratwurzeln der symmetrischen Zahlen.
- **Potenzen und Eins** zeigt die zugehörigen Multiplikationen. In der letzten Zeile steht das rechnerisch richtige Ergebnis 111111111 × 111111111 = 12345678987654321.
- **Alles mal Neun** multipliziert aufsteigende Ziffernfolgen mit neun und addiert 2 bis 10.
- **Neuner-Reihe** multipliziert 12345679 mit den Vielfachen von neun bis 81.

Python berechnet alle Werte ganzzahlig. Eine gemeinsame QWebEnginePage lädt beim ersten Aufruf MathJax aus dem mitgelieferten Ordner `data/mathjax`. Die Webansicht erlaubt keine Remotezugriffe. Ohne QtWebEngine erscheint eine Texttabelle mit √ und ×. Die Schriftgröße folgt der Breite der Ansicht. Bei sehr kleinen Fenstern lässt sich die Tabelle scrollen.

Die neuen Berechnungen und die HTML-Ausgabe lassen sich mit `python -m unittest test_stage776` prüfen. Im separaten Qt5-Test des Mathematik-Docks wurden die übrigen Lernseiten durch Platzhalter ersetzt. Geprüft wurden die vier Klickziele, die SVG-Ausgabe, der Seitenwechsel, beide Farbschemata, das Scrollen und die Textansicht. Die vollständige Windows-Anwendung wurde hier nicht gestartet.
