# Stage 826 – Rechnen mit Zahlen-Systemen

Die vollständige Stage 826 basiert auf Stage 825. Nach dem Entpacken wie
bisher mit `python d64_dism.py` starten. Im Mathematik-Dock **Fakten →
Grundwissen → Mathematik → Algebra → Mengen → Zahlen Systeme → Rechnen
mit Zahlen-Systemen** öffnen.

Der Hauptknoten behält die interaktive Auswahl von Rechenart und Basis.
Die sechs bestehenden Lernseiten lassen sich aufklappen. Darunter sind
80 neue Lernseiten mit Definition, Formel, Beispiel und Rechenweg verfügbar.

| Bestehender Knoten | Neue Seiten | Themen |
| --- | ---: | --- |
| Addition mit Übertrag | 17 | 13 Basen, Übertragskette, mehrere Summanden, Nachkommastellen, gemischte Basen |
| Subtraktion mit Ausleihe | 17 | 13 Basen, Ausleihe über Nullen, negative Differenz, Nachkommastellen, Zweierkomplement |
| Multiplikation mit Teilprodukten | 17 | 13 Basen, Nullstellen im Multiplikator, Nachkommastellen, gemischte Basen, Quadrieren |
| Division mit Rest | 17 | 13 Basen, exakte Division, Modulo, Division mit Komma, periodische Quotienten |
| Stellen verschieben | 6 | Links- und Rechtsverschiebung, Komma, logisches und arithmetisches Schieben, Schieben und Addieren |
| Hexadezimal rechnen | 6 | Byteübertrag, Ausleihe, Teilprodukte, Division, Seitengrenzen, 16-Bit-Addition |

## Rechenwege vergleichen

Die einzelnen Basen sind 2 bis 10, 12, 16, 20 und 60. Die beiden ersten
Grundrechenarten verwenden jeweils dieselben Werte. Die Subtraktion prüft
die vorherige Addition. Für die Division wird das Multiplikationsbeispiel
um einen Rest ergänzt.

- **Addition und Subtraktion im Hexadezimalsystem** zeigen, wie aus AF₁₆
  und 7D₁₆ die Summe 12C₁₆ entsteht und wie die Subtraktion von 7D₁₆ wieder
  AF₁₆ ergibt. Bei diesen Tabellen liest man die Ergebnisziffern von unten
  nach oben.
- **Division im Binärsystem** zerlegt 111001₂ in 1011₂ · 101₂ + 10₂.
  Lies die Quotientenziffern hier von oben nach unten. Die dezimale Probe
  ergibt 57 = 11 · 5 + 2.
- **Logische und arithmetische Rechtsverschiebung** verwenden beide das
  Byte 11110011. Bei zwei Schritten nach rechts liefern sie 00111100
  beziehungsweise 11111100. Die Grafiken markieren die eingesetzten Bits.

## Umsetzung und Tests

`radix_arithmetic.py` enthält die neuen Lerninhalte und erzeugt die
Rechentabellen mit den vorhandenen Funktionen aus `number_arithmetic_fact.py`.
`knowledge_tree.py` fügt die Unterknoten ein. `radix_facts.py` stellt
die Seiten mit lokalem MathJax dar. Die Webansicht enthält 59 Tabellen
und sechs Bitgrafiken. Im QTextBrowser erscheinen die Formeln als Text
und die sechs Bitgrafiken als zusätzliche Tabellen.

Der Strukturtest in `test_stage825.py` berücksichtigt die neue Baumebene.
Die neun Tests in `test_stage826.py` lassen sich mit
`python -m unittest test_stage826` starten. Alle 331 Tests der Stages
776 bis 826 liefen erfolgreich. Der lokale MathJax-Parser verarbeitete
die 160 neuen Ausdrücke sowie die 116 bisherigen aus Stage 825.
Ein isolierter Linux-Qt5-Test prüfte die Navigation und die Textdarstellung
im hellen und dunklen Modus. Die sechs neuen Grafiken wurden mit QtSvg geprüft.
Die vollständige Windows-IDE und die visuelle MathJax-Ausgabe in QWebEngineView
wurden hier nicht getestet.
