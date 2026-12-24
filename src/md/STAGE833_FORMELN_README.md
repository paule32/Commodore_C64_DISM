# Stage 833 – Mathematische Formeln

Entpacke das vollständige Projekt und starte es wie bisher mit
python d64_dism.py im Projektordner. Öffne im Mathematik-Dock
**Fakten → Grundwissen → Mathematik → Formeln**.

## Aufbau

Die Übersicht enthält alle 80 Formeln. Über die Gruppenfilter in der
Webansicht lässt sich die Tabelle auf ein Thema beschränken.
„Alle“ hebt den Filter auf. Der bisherige Schlüssel math_formulas bleibt
erhalten. Der Zweig **Physik → Formeln** ist unverändert.

Öffne eine Gruppe für eine Einführung, eine Beispielrechnung und eine
Tabelle der acht zugehörigen Formeln. Jeder einzelne Formelknoten enthält
eine Definition, die allgemeine Formel, eine Aufgabe mit Zwischenschritt,
das Ergebnis und eine Erläuterung. Die 30 bisherigen Einträge bleiben
mit ihren Beispielen erhalten. 50 weitere Formeln kommen hinzu.

| Gruppe | Beispiele |
| --- | --- |
| Algebra | Binomische Formeln, p-q-Formel, Satz von Vieta |
| Prozente und Folgen | Prozentwert, geometrische Summe, Zinseszins |
| Geometrie | Satz des Pythagoras, Trapez, Zylinder und Kegel |
| Trigonometrie | Sinussatz, Kosinussatz, Additionstheorem |
| Analysis | Ableitungsregeln, Integral, Tangente |
| Statistik und Zufall | Empirische Varianz, bedingte Wahrscheinlichkeit, Binomialverteilung |
| Potenzen, Wurzeln und Logarithmen | Gebrochene Exponenten, Wurzelprodukte, Basiswechsel |
| Funktionen und Koordinaten | Geraden, Abstände, Scheitelpunkt, Umkehrfunktion |
| Vektoren und Matrizen | Skalarprodukt, Kreuzprodukt, Matrixprodukt, Determinante und Inverse |
| Zahlentheorie und Kombinatorik | ggT, kgV, Fakultät, Auswahlen und Permutationen |

## Zusammenhängende Beispiele

- Vergleiche bei **Trigonometrie** die Seiten für Sinus, Kosinus und
  Tangens. Die Skizzen markieren jeweils die beiden verwendeten Seiten
  desselben Dreiecks mit Seitenlängen von 3, 4 und 5 cm.
- Unter **Analysis** vergleicht der Differenzenquotient die Punkte
  (1 | 1) und (3 | 9) auf der Normalparabel. Die Tangente im Punkt
  (2 | 4) hat ebenfalls die Steigung 4.
- Unter **Vektoren und Matrizen** wird dieselbe Matrix zuerst als
  zweiter Faktor, dann zur Berechnung der Determinante und zum
  Bestimmen der Inversen verwendet.

## Darstellung und Prüfung

Die Webansicht verwendet die lokalen Dateien unter data/mathjax.
34 Seiten enthalten SVG-Zeichnungen. Über „TeX für MathJax anzeigen“
kannst du die Ausdrücke für Formel, Rechenweg und Ergebnis kopieren.
Ohne Qt WebEngine oder ohne lokale MathJax-Datei stehen die Rechnungen
in lesbarer Textform zur Verfügung.

Die neuen Inhalte stehen in formula_lessons.py, die Skizzen in
formula_diagrams.py. Die vorhandenen Formeln stammen aus formula_facts.py.
Für gezielte Tests im Projektordner genügt folgender Aufruf.

    python -m unittest test_stage782 test_stage810 test_stage833
