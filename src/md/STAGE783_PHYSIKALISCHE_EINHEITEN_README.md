# Stage 783 – Physikalische Einheiten

Unter **Mathematik → Fakten → Grundwissen** steht „physikalische Einheiten“ direkt unter „physikalische Größen“. Ein Klick öffnet rechts die Übersicht mit 117 Einheiten. Die Themenleiste filtert nach 13 Bereichen. „Alle“ zeigt wieder die gesamte Liste.

Jeder Eintrag nennt Name, Zeichen und Bedeutung der Einheit. Neben der Umrechnung steht ein Beispiel aus der Praxis. So zeigt die Zeile für Kilometer pro Stunde die gerundete Umrechnung von 1 km/h in m/s und die genaue Rechnung für einen Zug mit 90 km/h, der 25 m/s zurücklegt. Das Zeichen ≈ kennzeichnet eine Näherung. Die Temperaturformeln gelten für Skalenwerte und berücksichtigen die unterschiedlichen Nullpunkte.

## Umsetzung

- `physical_units_fact.py` verwendet für 90 Einheiten das vorhandene Wörterbuch aus `agent_0002_units.py`. Weitere 27 Einheiten sind für die Tafel ergänzt. Der Datenbestand des Agenten bleibt unverändert.
- `math_constants_fact.py` stellt die Tabelle mit MathJax aus `data/mathjax` dar. Ohne QtWebEngine gibt es eine lesbare Textfassung. Bei schmalem Dock stehen Umrechnung und Beispiel unter der Bedeutung.
- Das Startskript bleibt `d64_dism.py`. Die Tests für die neue Tafel lassen sich mit `python -m unittest test_stage783` ausführen.

## Fachliche Referenzen

- [BIPM – SI-Basiseinheiten](https://www.bipm.org/en/measurement-units/si-base-units)
- [NIST SP 330 – SI-Einheiten und abgeleitete Einheiten](https://www.nist.gov/pml/special-publication-330/sp-330-section-2)
- [NIST SP 811 – Umrechnungsfaktoren](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8)
