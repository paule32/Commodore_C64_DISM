# Stage 787 – Umrechnung von Zahlensystemen

Im Mathematik-Docking-Fenster steht „Umrechnung von Zahlensystemen“ unter **Fakten → Grundwissen** direkt nach „Zahlensysteme“.

## Bedienung

Wähle unter „Von“ und „Nach“ zwei der 13 Zahlensysteme aus. Der Pfeilknopf tauscht die Richtung. Wenn du auf einer Seite die bereits auf der anderen Seite eingestellte Basis wählst, wechseln die beiden Systeme ebenfalls die Plätze.

Wie auf der vorherigen Tafel bleibt der Beispielwert 90 konstant. So kannst du die 156 Umrechnungsrichtungen unmittelbar vergleichen. Die tiefgestellte Zahl bezeichnet die Basis.

## Beispiel von Hexadezimal nach Binär

1. **Stellenwerte bestimmen.** In 5A₁₆ steht A für 10. Die beiden Stellen tragen 5 · 16¹ = 80 und 10 · 16⁰ = 10 bei. Zusammen ergibt das 90.
2. **Mit Rest teilen.** Teile 90 durch 2 und rechne mit dem ganzzahligen Quotienten weiter, bis er 0 ist. Die Reste sind der Reihe nach 0, 1, 0, 1, 1, 0 und 1.
3. **Reste von unten nach oben lesen.** Das Ergebnis ist 5A₁₆ = 1011010₂.

Bei einer Umrechnung von oder nach Dezimal zeigt die Tafel nur den jeweils nötigen Rechenweg. Im Sexagesimalsystem trennt der Doppelpunkt die einzelnen Stellen. 1:30₆₀ entspricht 1 · 60 + 30 = 90.

## Dateien und Tests

Das Startskript bleibt `d64_dism.py`. Das Modul `number_conversions_fact.py` berechnet die Schritte aus den Beispielen in `number_systems_fact.py`. Die Webansicht verwendet die lokalen Dateien in `data/mathjax` und `data/number_conversions.js`. Die Auswahl blendet die passenden Rechenschritte ein, ohne die Seite neu zu laden.

Ohne MathJax erscheint eine Textfassung. Ohne QtWebEngine stehen die zwölf Umrechnungen ins Dezimalsystem und die zwölf Rückrichtungen untereinander.

`python -m unittest test_stage787` prüft die Stellenwerte, Quotienten und Reste, alle Basenpaare sowie die Web- und Textausgabe.
