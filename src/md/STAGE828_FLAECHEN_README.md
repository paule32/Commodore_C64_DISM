# Stage 828 – Flächen

Das vollständige Projekt basiert auf Stage 827. Das ZIP entpacken und wie
bisher mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten →
Grundwissen → Mathematik → Geometrie → Flächen** öffnet sich die Übersicht
mit einem Beispiel auf einem Einheitsraster und einer Formeltabelle.

## Navigation

Bei den bisherigen acht Figuren öffnet ein Klick auf den Namen weiterhin
die Zeichnung mit dem Rechner. Die darunterliegenden Einträge erklären
die Rechenwege. Die sechs weiteren Zweige haben jeweils eine eigene
Einführungsseite. Mit der Übersicht und 59 Detailseiten ergeben sich
66 neue Lernseiten. Jede Seite enthält eine Definition, eine Formel,
eine Aufgabe mit Rechnung und eine Erläuterung.

| Zweig | Detailseiten | Themen |
| --- | ---: | --- |
| Rechteck | 4 | Flächeninhalt, Umfang, Diagonale, fehlende Seite |
| Quadrat | 4 | Seitenlänge, Umfang, Diagonale und Fläche |
| Dreieck | 8 | Grundseite, Höhe, Umfang, Dreiecksarten, Satz des Heron, Sinus |
| Kreis | 7 | Fläche, Umfang, Radius, Sektor, Segment, Ring und Viertelkreis |
| Halbkreis | 3 | Fläche, Bogenlänge, Umfang mit Durchmesser, Radius |
| Ellipse | 4 | Halbachsen, Fläche, Umfangsnäherung nach Ramanujan, Brennpunkte |
| Rhombus | 4 | Diagonalen, Fläche, Seite, Umfang und Höhe |
| Trapez | 4 | Parallele Seiten, Höhe, Mittellinie und Schenkel |
| Parallelogramm | 3 | Zerlegung, Höhen und eingeschlossener Winkel |
| Drachenviereck | 2 | Teildreiecke, Seiten und Umfang |
| Regelmäßige Vielecke | 4 | Fünf-, Sechs- und Achteck, Inkreis und Umkreis |
| Zusammengesetzte Flächen | 5 | L-Form, Kreisloch, zwei Halbkreise, Rahmen und Überlappung |
| Flächen im Koordinatensystem | 3 | Dreieck, Parallelogramm und Gaußsche Trapezformel |
| Flächeneinheiten und Maßstab | 4 | Gemischte Einheiten, Landmaße, Zeichnungen und Ähnlichkeit |

## Beispiel für zwei Lösungswege

Unter **Zusammengesetzte Flächen** zeigt die Skizze ein 8 cm breites und
6 cm hohes Rechteck mit einer ausgeschnittenen Ecke von 3 cm × 2 cm.
Vom vollständigen Rechteck bleiben 48 cm² − 6 cm² = 42 cm² übrig.
Unter **L-Form zerlegen** teilt die gestrichelte Linie dieselbe Figur in
zwei Rechtecke. Ihre Flächen ergeben 32 cm² + 10 cm² = 42 cm².

## Umsetzung und Tests

`knowledge_tree.py` verbindet die vorhandenen Rechner und die neuen
Lernseiten. `plane_facts.py` liefert die Texte und Tabellen.
`plane_diagrams.py` zeichnet 36 verschiedene SVG-Skizzen für die
Webansicht. Die Formeln verwenden das mitgelieferte MathJax. Im
QTextBrowser und bei fehlendem MathJax erscheinen die Formeln und
Ergebnisse als Text mit den zugehörigen Tabellen, ohne SVG.

Die zehn Tests in `python -m unittest test_stage828` prüfen unter anderem
den Wissensbaum, beide Farbmodi, die Textansicht, Rechenergebnisse und
die Flächen der gezeichneten Polygone. Der lokale MathJax-Parser hat
alle 132 Ausdrücke verarbeitet. Unter Linux wurden die Skizzen mit QtSvg
und die Navigation sowie die acht Rechner in einem isolierten Qt5-Test
ohne Bildschirm geprüft. Ein Lauf der vollständigen Windows-IDE mit
QWebEngineView steht aus.
