# Stage 767 – Ellipse, Trapez, Raute und Parallelogramm

Verbindliche Basis: d64_dism_stage766.zip.

## Bedienung
Agent 0002, Kategorie Mathematik oder Mathematik – Grundkenntnisse.
Beispiel auswählen oder frei eintippen, danach „Prüfen“.
- Was ist eine Ellipse?
- Was ist ein Trapez?
- Was ist eine Raute?
- Was ist ein Parallelogramm?
- Wie viele Brennpunkte hat eine Ellipse?
- Wie groß ist die Winkelsumme eines Trapezes?
- Wie berechnet man den Flächeninhalt einer Raute?
- Welche Diagonalen hat ein Parallelogramm?

Die Figur wird unter der Antwort gezeichnet. Die Darstellung skaliert
mit dem Qt-Canvas und unterstützt Light-/Dark-Mode. Die vier bisherigen
Figuren bleiben verfügbar. Keine Zeichnung bei verneinten, mehrdeutigen
oder bezüglich ihrer Eckenzahl widersprüchlichen Formbeschreibungen.
Die Eckenzahl-Prüfung bleibt bewusst eine begrenzte Logik, kein
allgemeiner geometrischer Beweiser. Die Figuren sind beispielhaft,
nicht aus Maßangaben konstruiert.

## Prolog
data/agent_0002_geometrie.pl: erweiterte Form-, Ecken- und
Eigenschaftsprädikate, z.B. ecken(ellipse, null),
diagonalen_senkrecht(raute), winkelsumme(trapez, 360).
Inklusive Trapezdefinition: mindestens ein Paar paralleler Gegenseiten.

data/0002/semantics/geometry.pl: gemeinsame Definitionen und
Sachantworten über definition/2 und eigenschaft/3. Dazu gehören
Ecken, Seiten, Parallelität, Diagonalen, Winkel, Symmetrie, Brennpunkte
sowie Umfangs- und Flächenformeln. Der Ellipsenumfang ist als
Näherungsformel gekennzeichnet. Die beiden Mathematikkategorien nutzen
die Fakten als Fallback. Trainierte Antworten sowie lokale Fakten haben
Vorrang. Keine numerischen Berechnungen aus frei formulierten Maßen.

Die Worterkennung ergänzt Flexionsformen über explizite Geometriebegriffe.
Keine Wörterbuchdatei, persistente Wort-ID oder Trainingsdatei geändert,
kein neuer ID-Bereich vergeben. Neu erkannte nicht im Wörterbuch
vorhandene Wörter verwenden den bestehenden deterministischen Fallback.
Der vorhandene Ladefenster-Code aus Stage 766 bleibt unverändert.

## Tests
QT_QPA_PLATFORM=offscreen python -m unittest test_stage767 test_stage766 test_stage765 test_stage764
18 Tests bestanden, inkl. Prolog-Antworten, Abgrenzung der Kategorien,
Widersprüche, unterschiedlicher Canvas-Pixel, Hell/Dunkel, Layout,
bestehender Ladefenster-Ablauf und Wörterbuchprüfung.
Direkte Prolog-Prädikate zusätzlich abgefragt.

Qt5-Offscreen-Prüfung unter Linux; QtWebEngine und vollständiger
Windows-IDE-Build wurden nicht getestet.

## Installation
Patch in Stage 766 entpacken. Bei eigenen Bearbeitungen
data/agent_0002_geometrie.pl vorher sichern und neue Fakten zusammenführen.
Die Patchdatei enthält weder Wörterbücher noch Trainingsdaten, Modelle
oder lokale Beispieldateien. Startskript bleibt d64_dism.py.
