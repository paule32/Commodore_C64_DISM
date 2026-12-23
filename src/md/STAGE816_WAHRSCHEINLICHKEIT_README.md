# Stage 816 – Wahrscheinlichkeit

Das Projekt baut auf der vollständigen Stage 815 auf. Nach dem Entpacken wie bisher
mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten → Grundwissen →
Mathematik → Algebra → Wahrscheinlichkeit** öffnet sich die Einführung mit dem
Würfelbeispiel. Die fünf Themenzweige haben jeweils eine eigene Einführungsseite.
Darunter liegen 40 einzelne Lernblätter.

| Themenzweig | Lernblätter | Beispiele |
| --- | ---: | --- |
| Grundlagen | 8 | Ergebnisraum, Laplace-Experiment, relative Häufigkeit |
| Rechenregeln | 8 | Pfadregeln, Vierfeldertafel, Satz von Bayes |
| Kombinatorik | 7 | Permutationen, Variationen und Kombinationen |
| Zufallsgrößen und Kennzahlen | 7 | Verteilungsfunktion, Erwartungswert und Streuung |
| Wahrscheinlichkeitsverteilungen | 10 | Binomial-, Poisson- und Normalverteilung |

## Zwei Wege zur selben Lösung

Aus drei roten und zwei blauen Kugeln zieht man zwei ohne Zurücklegen.
Wie wahrscheinlich ist genau eine rote Kugel?

- Unter **Rechenregeln → Baumdiagramm und Pfadregeln** sind die beiden
  günstigen Wege Rot–Blau und Blau–Rot markiert. Jeder trägt 3/10 bei.
- Unter **Wahrscheinlichkeitsverteilungen → Hypergeometrische Verteilung**
  zählen die ungeordneten Paare. Sechs von zehn Paaren enthalten genau eine
  rote Kugel. Beide Wege ergeben 60 %.

## Implementierung und Prüfung

`knowledge_tree.py` behält den Schlüssel `probability` und bindet die neuen
Seiten aus `probability_facts.py` ein. Jede Seite enthält eine Definition, eine
Formel, ein durchgerechnetes Beispiel und eine Erläuterung. Die Webansicht lädt
MathJax lokal aus `data/mathjax`. Ohne WebEngine zeigt der QTextBrowser
Textformeln und die Pfade als eingerückten Baum.

Die acht neuen Tests lassen sich mit `python -m unittest test_stage816` aufrufen.
Alle 232 Tests der Stages 776–816 liefen erfolgreich. Der lokale MathJax-Parser
verarbeitete die 92 TeX-Ausdrücke. Ein isolierter Qt5-Test unter Linux prüfte
die Navigation zu allen 46 Seiten im hellen und dunklen Modus mit QTextBrowser.
Die vollständige Windows-IDE und die visuelle Formelausgabe in QWebEngineView
wurden hier nicht getestet.
