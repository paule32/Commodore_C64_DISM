# Stage 784 – SI-Präfixe

Im Mathematik-Docking-Fenster steht unter **Fakten → Grundwissen** direkt nach „physikalische Einheiten“ das Blatt **SI-Präfixe**.

Die rechte Seite zeigt für jedes der 24 Präfixe den Namen, das Zeichen, die Zehnerpotenz, die Bedeutung und eine Beispielrechnung. Mit „Vielfache“ oder „Teile“ lassen sich jeweils zwölf Einträge anzeigen. „Alle“ zeigt beide Gruppen.

## Beispiele

| Präfix | Zeichen | Zehnerpotenz | Bedeutung | Beispiel |
| --- | --- | --- | --- | --- |
| Kilo | k | 10³ | Das Tausendfache | 3,5 km = 3500 m |
| Milli | m | 10⁻³ | Ein Tausendstel der Einheit | 4 mm = 0,004 m |
| Mikro | µ | 10⁻⁶ | Ein Millionstel der Einheit | 80 µm = 0,00008 m |

Bei Massen steht das Präfix vor dem Grammzeichen g. Für die Beispiele mit Himmelskörpern und Teilchen sind die Ausgangsmassen gerundet. Die Umrechnung der angegebenen Werte ist exakt.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Die Präfixe und Beispiele stehen in `si_prefixes_fact.py`. Die Tabellenansicht in `math_constants_fact.py` verwendet MathJax aus `data/mathjax`. Ohne QtWebEngine erscheint eine Textansicht mit hochgestellten Exponenten.

Mit `python -m unittest test_stage784` lassen sich Namen, Zeichen, Exponenten, Beispielrechnungen, MathJax-Einbindung und Textansicht prüfen.

## Referenzen

- [BIPM – SI-Präfixe und Faktoren](https://www.bipm.org/en/measurement-units/si-prefixes)
- [PTB – Das Internationale Einheitensystem, deutsche Fassung, Seite 29](https://www.ptb.de/cms/fileadmin/internet/presse_aktuelles/broschueren/intern_einheitensystem/PTB-Mitteilungen_2025_Heft_2.pdf#page=29)
- [NASA – Planetary Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/)
- [NIST – Protonenmasse](https://physics.nist.gov/cgi-bin/cuu/Value?mp) und [Elektronenmasse](https://physics.nist.gov/cgi-bin/cuu/Value?me)
