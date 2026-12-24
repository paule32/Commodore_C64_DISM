# Stage 836 – Boolesche Algebra

Entpacke das vollständige Projekt und starte es wie gewohnt mit
`python d64_dism.py`. Öffne im Mathematik-Dock
**Fakten → Grundwissen → Informatik → Boolesche Algebra**.

## Aufbau

Die Übersicht lässt sich in der Webansicht nach acht Themen filtern.
„Alle“ zeigt wieder die gesamte Tafel. Der bisherige Eintrag
**Wahrheits-Tabellen** steht weiterhin an erster Stelle. Sein Inhalt und
die internen Schlüssel `boolean_algebra` und `truth_tables` bleiben erhalten.
Der übergeordnete Knoten heißt jetzt „Boolesche Algebra“.

| Gruppe | Detailseiten | Beispiele |
| --- | ---: | --- |
| Logische Verknüpfungen | 8 | UND, ODER, NICHT, XOR, XNOR, NAND, NOR und Implikation |
| Grundgesetze | 6 | Neutralität, Dominanz und Idempotenz |
| Negation | 7 | Komplement, doppelte Negation und De Morgan |
| Umformungen | 6 | Kommutativ-, Assoziativ- und Distributivgesetz |
| Vereinfachungen | 6 | Absorption, Reduktion und Zusammenfassen |
| Logische Folgerungen | 5 | Kontraposition, Modus tollens und Kettenschluss |
| Normalformen | 6 | Minterm, Maxterm, DNF, KNF und kanonische Formen |
| Schaltalgebra | 6 | NAND- und NOR-Schaltungen, Addierer, Multiplexer und Mehrheitsfunktion |

Jede Gruppe hat eine Einführung mit Beispielen und einer eigenen Tabelle.
Die 50 Detailseiten enthalten Definitionen, Formeln, Rechenbeispiele und
vollständige Wahrheitstabellen. Die 25 bisherigen Gesetze nutzen weiterhin
ihre ursprünglichen Beispiele und Eingabewerte.

## Beispiele zum Ausprobieren

- Öffne **Negation → De Morgan für UND**. Ändere A und B und vergleiche
  „Links“ und „Rechts“. Die beiden Ergebnisse stimmen in allen vier Zeilen
  überein. Die Zwischenspalten zeigen, wie sie zustande kommen.
- Vergleiche unter **Normalformen** die disjunktive und die konjunktive
  Normalform. Beide Beispiele beschreiben dieselbe Funktion mit drei Eingängen.
- Stelle beim **Volladdierer** alle drei Eingänge auf 1. Das Summenbit S und
  der Übertrag K sind je 1. Zusammen entspricht das der Binärzahl 11.
- Beim **2-zu-1-Multiplexer** bestimmt C, ob A oder B am Ausgang erscheint.

Die Schaltflächen ändern die markierte Zeile und die Ergebnisanzeige.
Die Beispielrechnung bleibt zum Vergleichen stehen. „Beispiel zurücksetzen“
stellt die Anfangswerte wieder her. Die beiden Gesetze zur Negation
konstanter Wahrheitswerte haben keine veränderlichen Eingänge.

## Darstellung und Tests

Die Webansicht verwendet die lokalen MathJax-Dateien und
`data/boolean_examples.js`. Über „TeX für MathJax anzeigen“ lassen sich
die Formeln kopieren. In der Qt-Textansicht bleiben die Formeln,
Beispielrechnungen und vollständigen Tabellen lesbar.

Die Struktur steht in `knowledge_tree.py`. Die Inhalte und die Auswertung
stehen in `boolean_lessons.py`. Der bestehende Pfadtest in
`test_stage810.py` berücksichtigt die korrigierte Schreibweise des Knotens.

Gezielte Prüfung im entpackten Projektordner

    python -m unittest test_stage790 test_stage791 test_stage810 test_stage836
