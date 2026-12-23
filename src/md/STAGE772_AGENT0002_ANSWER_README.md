# Stage 772 – Antwortseite von Agent 0002

Die Überschrift „Antwort aus der Prolog-Wissensbasis:“ ist kursiv und unterstrichen.
Eine horizontale Linie trennt die weiße Antwort vom grauen Text ab „Suchmodus:“
bis zum Ende der Details. Die WebPage verwendet dafür ein HTML-hr-Element.
Die Qt5-Ersatzanzeige zeichnet die Linie mit einer schmalen Tabellenzeile, damit
sie auf schwarzem Hintergrund sichtbar bleibt. Fehler- und Hinweisseiten behalten
ihre bisherige Formatierung.

Der Patch aktualisiert agent_0002.py auf Basis von Stage 771. Wissensdaten und
Einstellungen sind im Patch nicht enthalten. Start wie bisher über d64_dism.py.

Tests mit PyQt5 und NumPy im Projektverzeichnis

    python -m unittest test_stage765 test_stage770 test_stage771 test_stage772
