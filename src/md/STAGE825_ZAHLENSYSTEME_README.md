# Stage 825 – Zahlensysteme

Das vollständige Projekt basiert auf Stage 824. Das ZIP entpacken und im
Projektverzeichnis wie bisher mit `python d64_dism.py` starten. Im
Mathematik-Dock **Fakten → Grundwissen → Mathematik → Algebra → Mengen →
Zahlen Systeme** öffnen.

Der Hauptknoten zeigt weiterhin die Vergleichstabelle für die Zahl 90.
Die beiden vorhandenen Ansichten zum Rechnen und Umrechnen bleiben unter
ihren bisherigen Namen erreichbar. Die Pfeile links im Baum öffnen die
einzelnen Lernseiten.

## Lernseiten

Sechs neue Themeneinführungen und 52 Detailseiten ergeben 58 neue Seiten.
Jede Seite enthält eine Definition, eine mathematische Formel, ein Beispiel
mit Rechenweg und eine Erläuterung.

| Zweig | Detailseiten | Auswahl |
| --- | ---: | --- |
| Grundlagen der Stellenschreibweise | 6 | Ziffernvorrat, Stellengewicht, Null, Wertebereich und Stellenzahl |
| Stellenwertsysteme im Vergleich | 13 | Je eine Seite zu den Basen 2 bis 10, 12, 16, 20 und 60 |
| Rechnen mit Zahlen-Systemen | 6 | Grundrechenarten, Verschieben von Stellen, Hexadezimalrechnung |
| Umrechnung von Zahlen-Systemen | 7 | Stellenwertsumme, Restdivision, Horner-Schema, Bitgruppen, allgemeiner Basiswechsel |
| Brüche und Nachkommastellen | 5 | Negative Exponenten, Multiplikationsverfahren, endliche und periodische Brüche, Runden |
| Vorzeichen und Wertebereiche | 6 | Vorzeichenlose Zahlen, Vorzeichen und Betrag, Einer- und Zweierkomplement, Erweiterung, Überlauf |
| Zahlendarstellungen in der Informatik | 5 | Halbbytes, Byte-Reihenfolge, BCD, Festkomma, C64-Speicheradressen |
| Weitere Zahlendarstellungen | 4 | Strichlisten, römische Zahlen, balanciertes Ternärsystem und Fakultätensystem |

## Beispiele zum Nachvollziehen

- **Umrechnung von Zahlen-Systemen** zeigt mit der Stellenwertsumme und dem
  Horner-Schema, wie aus 2A7₁₆ die Dezimalzahl 679 entsteht. Wiederholte
  Division durch 16 liefert die Reste 7, 10 und 2. Von unten nach oben
  gelesen ergeben sie wieder 2A7₁₆.
- **Vorzeichen und Wertebereiche** vergleicht vier Interpretationen von
  11111011. Vorzeichenlos ergibt das Byte 251, mit Vorzeichen und Betrag
  −123, im Einerkomplement −4 und im Zweierkomplement −5.
- **Speicheradressen am C64** berechnet für x = 5 und y = 3 den Abstand
  3 · 40 + 5 = 125. Bei den angegebenen Basisadressen liegen das Zeichen
  bei $047D und sein Farbwert bei $D87D.

## Umsetzung und Tests

`radix_facts.py` nutzt die vorhandenen Definitionen der 13 Basen und die
Rechenfunktionen des Projekts. Die Webansicht verwendet die lokalen
MathJax-Dateien. Acht Grafiken zeigen die Bedeutung einzelner Bitgruppen.
Im QTextBrowser stehen die Formeln als Text und die Bitgruppen als Tabellen
zur Verfügung.

`knowledge_tree.py` bindet die Lernseiten ein. Die Schlüssel
`number_systems`, `number_arithmetic` und `number_conversions` bleiben erhalten.
Der Test in `test_stage824.py` prüft die beiden bisherigen Unterknoten in
ihrer relativen Reihenfolge. `test_stage825.py` prüft die gesamte neue Struktur.

Die elf neuen Tests lassen sich mit `python -m unittest test_stage825` starten.
Alle 322 Tests der Stages 776 bis 825 liefen erfolgreich. Der lokale MathJax-Parser
verarbeitete 116 neue Ausdrücke. Ein isolierter Qt5-Test unter Linux prüfte
die Navigation und Textdarstellung in beiden Farbmodi. Die acht Grafiken
wurden mit QtSvg geprüft. Die vollständige Windows-IDE und die visuelle
MathJax-Ausgabe in QWebEngineView wurden hier nicht getestet.
