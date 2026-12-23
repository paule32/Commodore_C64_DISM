# Stage 796 – Multiplexer

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → Multiplexer** direkt unter **Zähler**. Die Auswahlleiste zeigt einen einzelnen Typ oder mit „Alle“ die ganze Übersicht.

## Schaltzeichen und Wahrheitstabelle

Ein Multiplexer verbindet einen von mehreren Eingängen mit dem Ausgang Y. Die Auswahlbits bilden die binäre Adresse S. Das Bit S₀ steht rechts und hat das Gewicht 1. Der farbige Signalweg, die markierte Zeile der Wahrheitstabelle und die markierte Zeile des Beispiels zeigen dieselbe Auswahl.

| Typ | Beispiel | Auswahl | Ausgang Y |
| --- | --- | --- | --- |
| 2:1 | Zwei Schalter für eine Lampe | 1 | D1 = 1 |
| 4:1 | Vier Türkontakte | 10 | D2 = 1 |
| 8:1 | Acht Taster | 101 | D5 = 0 |
| 16:1 | Sechzehn Statusleitungen | 1101 | D13 = 1 |
| 4:1 mit Freigabe | Meldeleuchte | EN = 1 und S = 11 | D3 = 1 |
| 2:1 für einen 4-Bit-Bus | Zwei Register | 0 | D0 = 1010 |

Die erste Wahrheitstabelle zeigt alle acht Kombinationen von S₀, D₀ und D₁. Die übrigen Tabellen fassen die Datenbelegungen nach Auswahladresse zusammen. Steht in der Spalte Y ein Eingangsname, übernimmt der Ausgang den jeweils dort anliegenden Wert. Beim Modell mit Freigabe legt EN = 0 den Ausgang unabhängig von der Adresse auf 0.

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `multiplexers_fact.py` erzeugt die Schaltzeichen als eingebettete SVG-Grafiken. Die gemeinsame Darstellung in `digital_facts.py` unterstützt unterschiedliche Symbolhöhen und markierte Beispielzeilen. MathJax wird aus `data/mathjax` geladen.

Mit `python -m unittest test_stage794 test_stage795 test_stage796` lassen sich Schieberegister, Zähler und Multiplexer prüfen.
