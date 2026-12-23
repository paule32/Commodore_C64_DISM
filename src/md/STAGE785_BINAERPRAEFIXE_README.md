# Stage 785 – Binärpräfixe

Unter **Mathematik → Fakten → Grundwissen** steht „Binärpräfixe“ unmittelbar nach „SI-Präfixe“. Die Übersicht zeigt alle zehn Binärpräfixe von Kibi bis Quebi mit Zeichen, Zweierpotenz, vollständiger Bytezahl und einem Beispiel. „Kibi bis Tebi“ und „Pebi bis Quebi“ filtern die Tabelle. „Alle“ zeigt beide Abschnitte.

## Beispiele

Ein Kibibyte umfasst 1 024 Byte. Ein Kilobyte umfasst 1 000 Byte. Der C64 hat 64 KiB Arbeitsspeicher, also 65 536 Byte.

Jeder Schritt zum nächsten Binärpräfix entspricht dem Faktor 1 024. Ein Gibibyte umfasst daher 1 024 Mebibyte. In den Beispielen zu den größten Präfixen steht jede Adresse für ein Byte. Mit 100 Adressbits lassen sich theoretisch 2¹⁰⁰ Byte adressieren. Das entspricht einem Quebibyte.

## Umsetzung und Tests

Das Startskript bleibt `d64_dism.py`. Die Daten und Umrechnungen stehen in `binary_prefixes_fact.py`. Die Bytezahlen werden ganzzahlig ohne Rundung berechnet. Die gemeinsame Tabellenansicht in `math_constants_fact.py` lädt MathJax lokal aus `data/mathjax`. Ohne QtWebEngine erscheint eine Textansicht.

`python -m unittest test_stage785` prüft die zehn Präfixe, alle Bytezahlen und Umrechnungen sowie die HTML- und Textausgabe.

## Fachliche Grundlage

[IEC 80000-13:2025, Abschnitt 4, Tabelle 2](https://webstore.iec.ch/en/publication/87379) enthält die Binärpräfixe einschließlich Robi und Quebi.
