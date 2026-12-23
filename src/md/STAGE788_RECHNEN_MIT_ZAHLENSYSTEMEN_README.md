# Stage 788 – Rechnen mit Zahlensystemen

Im Mathematik-Docking-Fenster steht „Rechnen mit Zahlensystemen“ unter **Fakten → Grundwissen** direkt nach „Umrechnung von Zahlensystemen“.

## Bedienung

Wähle eines der 13 Zahlensysteme und eine Rechenart. Mit „Alle vier“ siehst du die vier Beispiele untereinander. Beim Öffnen erscheint das Binärsystem. Die Aufgaben verwenden in jeder Basis dieselben Zahlenwerte. Die tiefgestellte Zahl kennzeichnet die jeweilige Basis.

| Rechenart | Aufgabe im Dezimalsystem | Rechenweg |
| --- | --- | --- |
| Addition | 90 + 29 = 119 | Ziffern von rechts addieren und Überträge mitnehmen |
| Subtraktion | 90 − 29 = 61 | Bei Bedarf eine Einheit von der nächsthöheren Stelle ausleihen |
| Multiplikation | 15 · 6 = 90 | Ziffern multiplizieren, Teilprodukte verschieben und addieren |
| Division | 90 ÷ 7 = 12 Rest 6 | Von links teilen, den Rest mit der Basis multiplizieren und die nächste Ziffer hinzufügen |

In den Tabellen sind die Zwischenrechnungen dezimal geschrieben. Die farblich hervorgehobene Spalte zeigt die Ergebnisziffern in der gewählten Basis. Bei der Division liest du diese Spalte von oben nach unten, bei den anderen Rechenarten von unten nach oben.

## Beispiel im Hexadezimalsystem

F₁₆ · 6₁₆ = 5A₁₆. Die Ziffer F steht für 15. Das Produkt 15 · 6 ergibt 90. Bei der Division durch 16 erhältst du den Quotienten 5 und den Rest 10. Der Rest entspricht der Ziffer A. Mit der 5 als Übertrag ergibt sich 5A₁₆.

## Dateien und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `number_arithmetic_fact.py` berechnet die Schritte und erzeugt die Seite. `data/number_arithmetic.js` steuert die beiden Auswahllisten. Die Formeln verwenden das lokale MathJax aus `data/mathjax`.

Ohne MathJax erscheint eine lesbare Textfassung. Ohne QtWebEngine stehen die Beispiele aller Zahlensysteme untereinander.

`python -m unittest test_stage788` prüft die Zahlenformate, die schriftlichen Rechenwege, die MathJax-Einbindung und die Textfassung.
