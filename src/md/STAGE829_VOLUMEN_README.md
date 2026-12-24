# Stage 829 – Volumen

Das vollständige Archiv basiert auf Stage 828. Entpacke das Projekt und
starte es wie bisher mit `python d64_dism.py`. Öffne im Mathematik-Dock
**Fakten → Grundwissen → Mathematik → Geometrie → Volumen**.

## Navigation und Inhalte

„Volumen“ öffnet eine Übersicht mit Einheitswürfeln und einer Formeltabelle.
Bei den ersten elf Zweigen öffnet der Name wie bisher den interaktiven
Rechner. Die neuen Unterknoten erklären die Rechenwege. Die fünf weiteren
Zweige enthalten jeweils eine Einführung und Detailseiten. Insgesamt gibt
es 62 Detailseiten und sechs Übersichten, jede mit Definition, Formel,
Aufgabe, Beispielrechnung und Erläuterung.

| Zweig | Detailseiten | Themen |
| --- | ---: | --- |
| Würfel | 4 | Volumen, Oberfläche, Diagonalen und Kantenlänge |
| Rechteck | 4 | Quader, Mantel, Raumdiagonale und fehlende Abmessung |
| Zylinder | 4 | Grundfläche, Mantel, Höhe, Radius und Hohlzylinder |
| Kugel | 4 | Volumen, Oberfläche, Radius und Kugelschale |
| Kugelschnitt | 5 | Halbkugel, Kugelabschnitt, Kugelkappe und Kugelschicht |
| Ellipse | 4 | Ellipsoid, Halbachsen, Oberflächennäherung und Rotationsellipsoid |
| Kegel | 4 | Volumen, Mantellinie, Oberfläche und Rückrechnung |
| Kegelstumpf | 4 | Radien, Mantellinie, Oberfläche und Höhe |
| quadratische Pyramide | 4 | Volumen, Seitenhöhe, Seitenkante, Oberfläche und Grundkante |
| rechteckige Pyramide | 4 | Volumen, zwei Seitenhöhen, Mantel, Oberfläche und Breite |
| dreieckiges Prisma | 4 | Grunddreieck, Länge, Mantel und Oberfläche |
| Weitere Prismen | 3 | Schiefes Prisma, Sechseck und Trapez |
| Weitere Pyramiden und Pyramidenstümpfe | 3 | Dreieckspyramide, regelmäßiges Tetraeder und Pyramidenstumpf |
| Rotationskörper | 3 | Paraboloid, Ringtorus und Kreisringmethode |
| Zusammengesetzte Körper | 4 | Stufenkörper, Durchgangsbohrung, Kapsel und Satteldach |
| Volumeneinheiten und Maßstab | 4 | Liter, Füllhöhe, Verdrängung und Maßstab |

Die bisherigen Namen „Rechteck“ und „Ellipse“ führen zu den Körpern
Quader und Ellipsoid. Der Rechner „Kugelschnitt“ berechnet eine Halbkugel.
Die Seiten für andere Schnitthöhen zeigen die allgemeineren Formeln.

## Beispiel zum Nachrechnen

Unter **Volumen → Kegelstumpf** die Werte R = 5, r = 2 und h = 4
in einer gemeinsamen Längeneinheit eingeben und „Berechnen“ wählen.
Für Zentimeter erhältst du ein Volumen von rund 163,36 cm³.
Unter **Mantellinie im Achsenschnitt** zeigt das rechtwinklige Dreieck,
wie aus der Radiendifferenz 3 cm und der Höhe 4 cm die Mantellinie
5 cm folgt. **Mantel und beide Kreisflächen** erklärt die Oberfläche
von rund 201,06 cm².

## Dateien und Prüfung

- `knowledge_tree.py` verbindet die Lernseiten mit dem vorhandenen Baum.
- `solid_facts.py` enthält die Lerntexte, Formeln und fünf Tabellen.
- `solid_diagrams.py` liefert 43 beschriftete SVG-Skizzen für die
  Webansicht. Die Schrägbilder veranschaulichen die Maße schematisch.
- `test_stage829.py` enthält zehn Tests für die neuen Inhalte.
  Starte sie im Projektverzeichnis mit `python -m unittest test_stage829`.

Die Webansicht nutzt die lokalen MathJax-Dateien. Im QTextBrowser und
bei fehlendem MathJax erscheinen Formeln und Rechnungen als lesbarer
Text mit den zugehörigen Tabellen, ohne SVG.

Der lokale MathJax-Parser verarbeitete alle 136 Ausdrücke. Ein isolierter
Qt5-Test unter Linux prüfte Navigation, Eingabewerte und Rechner in beiden
Farbmodi. QtSvg renderte die Zeichnungen. Die vollständige Windows-IDE
mit QWebEngineView wurde hier nicht ausgeführt.
