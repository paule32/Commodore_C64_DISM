# Stage 780 – Physikalische Konstanten

Im Mathematik-Dock öffnet **Fakten → Grundwissen → physikalische Konstanten** die neue Tafel unmittelbar unter „mathematische Konstanten“. Die Ansicht zeigt 20 Einträge in fünf Gruppen. Jede Zeile enthält den Namen, das Formelzeichen, den Zahlenwert, die SI-Einheit, die Bedeutung und ein Rechenbeispiel. „Alle“ hebt den Themenfilter auf.

## Werte und Einheiten

Die Referenz ist die [CODATA-Tabelle 2022 des NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt). Der Stand ist fest im Projekt hinterlegt. Die Anwendung benötigt zum Anzeigen der Tafel keine Internetverbindung.

- **Exakt definiert** kennzeichnet festgelegte Werte wie die Lichtgeschwindigkeit im Vakuum.
- **Exakter Bezugswert** bezeichnet die Normfallbeschleunigung und die Normatmosphäre. Die tatsächlichen örtlichen Werte können abweichen.
- **Exakt abgeleitet, gerundet angezeigt** kennzeichnet aus exakten Konstanten berechnete Größen. Die Tafel gibt eine begrenzte Anzahl von Dezimalstellen wieder.
- **Messwert** steht für einen mit Unsicherheit behafteten empfohlenen Wert. Die Messunsicherheiten sind in der verlinkten Tabelle angegeben.

Das Zeichen = kennzeichnet exakte Angaben, ≈ steht für Näherungswerte. Beispiele können auch bei exakt definierten Konstanten gerundet sein. Für das Plancksche Wirkungsquantum bezeichnet J·s dieselbe Einheit wie J/Hz.

## Quellcode und Prüfung

Die Daten und Formeln stehen in `physical_constants_fact.py`. Die gemeinsame Tabellendarstellung in `math_constants_fact.py` verwendet dieselbe lokale MathJax-Installation unter `data/mathjax` wie die mathematischen Konstanten. Ohne QtWebEngine stehen die Einträge als Text zur Verfügung.

Die Tests laufen mit `python -m unittest test_stage776 test_stage777 test_stage778 test_stage779 test_stage780`. Sie prüfen unter anderem Einheiten, abgeleitete Werte, die 20 Beispiele und die Ausgabe ohne WebEngine.
