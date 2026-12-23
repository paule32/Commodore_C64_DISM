# Stage 781 – Physikalische Größen

Im Mathematik-Dock öffnet **Fakten → Grundwissen → physikalische Größen** die neue Tafel. Das Blatt folgt direkt auf „physikalische Konstanten“.

Für jede der 42 Größen zeigt die Tafel Formelzeichen, SI-Einheitenzeichen, ausgeschriebenen Einheitennamen, Bedeutung und ein Rechenbeispiel. Die sechs Themenfilter sind SI-Basisgrößen, Mechanik, Energie und Wärme, Elektrizität, Magnetismus sowie Wellen und Licht. „Alle“ zeigt wieder die ganze Liste.

Formelzeichen können je nach Zusammenhang unterschiedliche Größen bezeichnen. So steht p in der Mechanik sowohl für den Impuls in Kilogramm mal Meter pro Sekunde als auch für den Druck in Pascal. Die jeweilige Einheit und die Beispielrechnung helfen bei der Zuordnung.

Die Zuordnung der Einheiten orientiert sich an den [SI-Basisgrößen des BIPM](https://www.bipm.org/en/measurement-units/si-base-units) und den [SI-Tabellen von NIST](https://www.nist.gov/pml/special-publication-330/sp-330-section-2).

## Quellcode und Tests

Die Daten stehen in `physical_quantities_fact.py`. Das Modul `math_constants_fact.py` stellt die gemeinsame HTML-Tabelle für Größen und Konstanten bereit. Die Formeln werden offline aus `data/mathjax` gerendert. Ohne QtWebEngine zeigt QTextBrowser die Daten als Text an.

Die Tests laufen mit `python -m unittest test_stage776 test_stage777 test_stage778 test_stage779 test_stage780 test_stage781`. Die neuen Tests prüfen die sieben SI-Basisgrößen, alle 42 Rechenergebnisse, die HTML-Ausgabe und die Textansicht.
