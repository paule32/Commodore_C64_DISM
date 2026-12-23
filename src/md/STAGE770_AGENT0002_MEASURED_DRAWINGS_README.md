# Stage 770 – Agent 0002

Vollständiger Quellstand auf Basis von Stage 769. Start wie bisher über
`python d64_dism.py`. Zum Testen in ein eigenes Verzeichnis entpacken.
Eigene Trainingsdateien vor dem Aktualisieren eines vorhandenen Projektordners sichern.

## Zeichnen und Rechnen

In Agent 0002 die Kategorie „Mathematik“ oder „Mathematik - Grundkenntnisse“
auswählen, eine Frage eingeben und „Prüfen“ anklicken.

- Wie groß ist das Volumen eines Würfels mit einer Kantenlänge von 5 cm?
- Zeichne ein Rechteck mit Länge 8 cm und Breite 20 mm.
- Zeichne einen Quader mit Länge 5 cm, Breite 3 cm und Höhe 2 cm.
- Zeichne ein Dreieck mit a=3 cm, b=4 cm und c=5 cm.
- Zeichne eine Kugel mit Durchmesser 2,5 m.

Die Maßangaben verwenden benannte Größen mit Einheiten pro Wert (mm, cm, dm, m, km).
Rechnung und Zeichnung nutzen gemeinsam umgerechnete Maße. Die Legende zeigt
die eingegebenen Einheiten. Das Rechteck im Beispiel hat ein Seitenverhältnis von 4 zu 1.
Die Grafik skaliert beide Achsen einheitlich auf den verfügbaren Platz.
Bei ausreichendem freien Platz erscheint eine Referenzstrecke. Die Anzeige ist
kein physisch kalibrierter Ausdruck im Maßstab 1 zu 1. Bei Körpern verkürzt die
Parallelprojektion die räumlich geneigten Kanten.

Unterstützt werden Kreis, Dreieck, Rechteck, Quadrat, Ellipse, Trapez, Raute,
Parallelogramm, Würfel, Quader, Kugel, Zylinder, Kegel und Pyramide.
Bei unbestimmter Lage zeigt die Zeichnung eine beschriftete Beispielvariante,
etwa eine mittige Spitze bei Dreiecken mit Grundseite und Höhe. Für Pyramiden
gilt das Modell einer geraden quadratischen Pyramide. Ohne Maße bleiben die bisherigen
schematischen Zeichnungen verfügbar. Ungültige Maßkombinationen leeren die Maßansicht.

## Ladefenster und Wissensspeicher

Agent 0002 verwendet beim Prüfen das vorhandene animierte Ladefenster der IDE.
Die Analyse läuft in einem Qt-Arbeitsthread. Das eigenständig gestartete Widget
hat keinen IDE-Ladefensterdienst. Die Antwortanzeige bleibt im GUI-Thread.

Die erste Anfrage lädt die benötigten Daten. Solange der Agent geöffnet ist,
bleiben Wörterbuch, Grammatik, Ontologie, Trainingswissen, Fakten, Regeln,
Satzpaare und verwendete Modelle im Arbeitsspeicher. Jede Frage wird neu ausgewertet.
Das Speichern einer neuen oder geänderten Antwort aktualisiert die Wissensbasis
der betroffenen Kategorie sofort. Der Fakteneditor aktualisiert den Faktenbestand
direkt nach dem Speichern. Der Wörterbucheditor ergänzt neue Wörter im Speicher.
Dateiauswahl und Dateimetadaten erkennen externe Änderungen bei der nächsten Nutzung.
Fehlerhafte Dateien führen zu einer Fehlermeldung. Nach Änderungen an Satzpaaren
oder am Wörterbuch kann erneutes Modelltraining erforderlich sein.
Die Dateien auf der Festplatte bleiben dauerhaft erhalten.

## Tests

`python -m unittest test_stage749 test_stage764 test_stage765 test_stage766 test_stage767 test_stage768 test_stage769 test_stage770`

Die Qt-Tests verwenden den Offscreen-Modus. Der Test des Ladefensters verwendet
die Ablaufsteuerung aus d64_dism.py mit einem Testdialog. Die tatsächliche
Windows-GIF-Ausgabe und QtWebEngine sind separat auf dem Zielsystem zu prüfen.
