# Stage 779 – Mathematische Konstanten

Im Mathematik-Dock steht das Blatt **Fakten → Grundwissen → mathematische Konstanten** direkt unter **mathematische Symbole**. Die Startbreite des Baums berücksichtigt die Schriftbreite des neuen Titels. Der Splitter bleibt frei verschiebbar.

Die Tafel zeigt 16 Konstanten mit Wert, Bedeutung und je einem Anwendungsbeispiel. Die Themenleiste filtert nach Geometrie, Algebra, Logarithmen und Wachstum sowie Reihen und Grenzwerten. „Alle“ zeigt wieder sämtliche Einträge.

Die reellen Konstanten sind auf acht Nachkommastellen gerundet und durch ≈ gekennzeichnet. Die imaginäre Einheit ist als Hauptwert der komplexen Quadratwurzel aus −1 angegeben. Die Beispiele verwenden je nach Anwendung zwei oder vier Nachkommastellen oder exakte Gleichungen.

Die Daten stehen in `math_constants_fact.py`. Die gemeinsame Webansicht verwendet die lokalen MathJax-Dateien aus `data/mathjax`. Ohne QtWebEngine stehen die Werte und Beispiele als Text zur Verfügung. Beim Verkleinern der Ansicht wandert das Beispiel unter die Bedeutung. Sehr lange Formeln lassen sich bei Bedarf horizontal scrollen.

Die Tests laufen mit `python -m unittest test_stage776 test_stage777 test_stage778 test_stage779`. Sie prüfen unter anderem die Rundung der Konstanten und die Ergebnisse der Beispiele.
