# Stage 812 – Vektoren

Ausgangspunkt ist die vollständige Stage 811. Das Startskript bleibt d64_dism.py.

Im Mathematik-Dock öffnet Fakten → Grundwissen → Mathematik → Vektoren
die Übersicht. Der bestehende Schlüssel vectors bleibt erhalten. Direkt
darunter liegen 30 einzeln wählbare Lernseiten mit Definition, Formel,
Aufgabe, Rechenbeispiel und Erläuterung. Die Übersicht gruppiert sie nach
Komponenten und Länge, Geometrie, linearen Beziehungen und Anwendungen.

Die Formeln verwenden die lokale MathJax-Konfiguration in data/mathjax.
Der QTextBrowser zeigt eine Unicode-Fassung. Diese Fassung wird auch
verwendet, wenn mathjax_head() keine Skripte liefert. Beide Darstellungen
unterstützen das helle und das dunkle Farbschema.

## Wartung

Die Inhalte in vector_facts.py stehen als Topic-Datensätze in GROUPS.
Jede Formula enthält TeX und die zugehörige Textfassung. knowledge_tree.py
leitet die Schlüssel, Baumknoten und Seitentitel aus dieser Sammlung ab.
Für einen neuen Eintrag genügt ein eindeutiger Schlüssel in GROUPS.
Die erwartete Anzahl der Einträge in test_stage812.py ist dann anzupassen.

## Prüfung

Die neuen Tests lassen sich mit `python -m unittest test_stage812` ausführen.
Zusätzlich wurden die 63 TeX-Ausdrücke mit dem TeX-Parser des mitgelieferten
MathJax-Pakets geprüft. Ein isolierter Qt5-Test unter Linux hat mit den
Methoden des Mathematik-Docks den Baum aufgebaut und in beiden Farbmodi
die Übersicht, alle 30 Unterknoten sowie die harmonische Matrix per
itemClicked im QTextBrowser geöffnet. Die vollständige Windows-IDE und
die visuelle SVG-Ausgabe in QWebEngineView wurden hier nicht ausgeführt.
