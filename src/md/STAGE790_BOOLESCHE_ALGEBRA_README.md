# Stage 790 – Boolesche Algebra

Im Mathematik-Docking-Fenster steht „Boolesche Algebra“ unter **Fakten → Grundwissen** direkt nach „Bitoperationen“. Die rechte Seite enthält 25 Gleichungen. Zu jeder Formel gibt es eine Erklärung und ein durchgerechnetes Beispiel mit 0 für falsch und 1 für wahr.

| Themenbereich | Gesetze |
| --- | --- |
| Grundgesetze | Neutralität, Dominanz und Idempotenz |
| Negation | Negation von 0 und 1, doppelte Negation, Komplement und die beiden De-Morgan-Regeln |
| Umformungen | Kommutativ-, Assoziativ- und Distributivgesetze |
| Vereinfachungen | Absorption, Reduktion und Zusammenfassen von Termen |

Über die Themenleiste lässt sich eine Gruppe auswählen. „Alle“ zeigt wieder die gesamte Tafel.

## Beispiel für eine De-Morgan-Regel

Die Gleichung ¬(A ∧ B) = ¬A ∨ ¬B besagt, dass mindestens eine Bedingung falsch ist, wenn nicht beide wahr sind.

Für A = 1 und B = 0 ergibt die linke Seite ¬(1 ∧ 0) = ¬0 = 1. Rechts ergibt sich ¬1 ∨ ¬0 = 0 ∨ 1 = 1.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Die Gesetze und Beispiele stehen in `boolean_algebra_fact.py`. Die gemeinsame Tabellenansicht in `math_constants_fact.py` lädt MathJax lokal aus `data/mathjax`. Ohne QtWebEngine oder MathJax erscheint die Textfassung.

Mit `python -m unittest test_stage790` lassen sich alle 25 Gesetze über ihre vollständigen Wahrheitstabellen prüfen. Die Tests vergleichen insgesamt 92 Belegungen, kontrollieren die Beispielrechnungen und prüfen die Web- und Textausgabe.
