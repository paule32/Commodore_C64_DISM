# Stage 830 – Trigonometrie

Das vollständige Archiv basiert auf Stage 829. Entpacke das Projekt und
starte es wie bisher mit `python d64_dism.py`. Öffne im Mathematik-Dock
**Fakten → Grundwissen → Mathematik → Trigonometrie**.

## Navigation

Ein Klick auf „Trigonometrie“ öffnet die Übersicht mit dem 3-4-5-Dreieck.
Der erste Zweig „rechtwinkliges Dreieck“ behält den gezeichneten
Spickzettel. Seine Unterseiten erklären die Seitenverhältnisse und zeigen
die Rechenwege. Die zehn weiteren Zweige haben jeweils eine Einführung.
Zusammen mit der Übersicht und 63 Detailseiten ergeben sich 74 neue
Lernseiten mit Definition, Formel, Aufgabe, Rechnung und Erläuterung.

| Zweig | Detailseiten | Themen |
| --- | ---: | --- |
| rechtwinkliges Dreieck | 9 | Katheten, Hypotenuse, Pythagoras, Sinus, Kosinus, Tangens, Kotangens, fehlende Seiten und Winkel |
| Winkel und Winkelmaße | 5 | Grad, Radiant, Winkelminuten, Umläufe, Bogenlänge und Sektoren |
| Einheitskreis | 5 | Quadranten, exakte Werte, Bezugswinkel, Definitionslücken und Kehrwerte |
| Winkelfunktionen und Graphen | 6 | Sinus, Kosinus, Tangens, Kotangens, Symmetrie, Nullstellen und Extremwerte |
| Umkehrfunktionen (Arkusfunktionen) | 4 | Arkussinus, Arkuskosinus, Arkustangens und Hauptwerte |
| Trigonometrische Identitäten | 9 | Quadratische Identitäten, Additionstheoreme, Doppelwinkel, Halbwinkel, Summen und Produkte |
| Trigonometrische Gleichungen | 5 | Lösungsfamilien, geänderte Argumente und Faktorisieren |
| Allgemeine Dreiecke | 6 | Sinussatz, Kosinussatz, SSS, Fläche, zwei mögliche Dreiecke und Umkreis |
| Schwingungen und Wellen | 5 | Amplitude, Frequenz, Phase, Wellenlänge und Überlagerung |
| Koordinaten und Drehungen | 4 | Polarkoordinaten, atan2, Rotation und Skalarprodukt |
| Praktische Anwendungen | 5 | Höhen- und Tiefenwinkel, Steigung, Schatten und Kurswinkel |

## Beispiel zum Nachvollziehen

Öffne **Umkehrfunktionen → Hauptwert und ursprünglicher Winkel**.
Der Arkussinus liefert für 0,5 den Hauptwert 30°. Wechsle dann zu
**Trigonometrische Gleichungen → Sinusgleichungen**. Die rote Linie
bei 0,5 schneidet die Sinuskurve im ersten Umlauf bei 30° und 150°.
Auf der waagerechten Achse entsprechen diese Winkel π/6 und 5π/6.
Zu beiden Winkeln lassen sich beliebige ganze Vielfache von 2π addieren.

## Dateien und Prüfung

- `knowledge_tree.py` bindet die neuen Knoten ein.
- `trig_facts.py` enthält die Lernseiten, MathJax-Ausdrücke, Textfassungen
  und acht Tabellen.
- `trig_diagrams.py` erstellt 52 unterschiedliche SVG-Zeichnungen.
  Bei Tangens und Kotangens werden die Äste an den Polstellen getrennt.
- `test_stage830.py` enthält zwölf Tests. Im Projektverzeichnis lassen sie
  sich über `python -m unittest test_stage830` starten.

Die Webansicht verwendet die lokalen MathJax-Dateien. Im QTextBrowser
und bei fehlendem MathJax bleiben die Formeln, Rechnungen und Tabellen
als Text lesbar. Die SVG-Zeichnungen erscheinen in der Webansicht.

Der lokale MathJax-Parser verarbeitete alle 148 Ausdrücke. QtSvg renderte
die Skizzen in beiden Farbmodi. Ein isolierter Qt5-Test unter Linux prüfte
die Navigation, die Textansicht und den Wechsel zum Spickzettel.
Die vollständige Windows-IDE mit QWebEngineView wurde hier nicht gestartet.
