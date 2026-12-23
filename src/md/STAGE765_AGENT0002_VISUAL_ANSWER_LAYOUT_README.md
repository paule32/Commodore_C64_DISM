# Stage 765 – Agent 0002: Visuelle Assoziation unter der Antwort

Basis: d64_dism_stage764.zip.

## Änderung

- Die GroupBox „Visuelle Assoziation“ ist im Agent 0002 aus dem
  vollbreiten unteren Bereich in den rechten vertikalen Splitter
  verschoben, unmittelbar unter die vorhandene Antwort-Webpage.
- Bei einer grafisch unterstützten, eindeutig erkannten Form (Kreis
  oder Dreieck) wird sie eingeblendet. Das gilt auch bei einer noch
  nicht trainierten Antwort. Sie bleibt mit dem Splitter höhenverstellbar.
- Ohne eine solche Zuordnung, bei Verneinung/Mehrdeutigkeit oder bei
  leerer/ungültiger Eingabe wird die Box ausgeblendet. Die Webpage
  übernimmt den freigewordenen Platz. Keine veraltete Grafik bleibt stehen.
- Die linken Eingabe- und Trainingsfelder bleiben verfügbar. Agent 0003
  behält den bisherigen vollbreiten Bild-Erkennungsbereich.
- Vorhandene Geometrie-Regeln, Dark Mode, Wort-IDs und Prolog-/Trainingsdaten
  bleiben unverändert. Dieses Layout ergänzt keine neuen Zeichnungsformen.

## Test

`python test_stage765.py` (Qt5, offscreen):

- Position der GroupBox direkt unter der Antwort;
- dynamische Höhenverteilung bei Kreis, Dreieck und fehlender Form;
- ungültige/leere Eingaben und Kategorienwechsel;
- Dark-/Light-Mode sowie bisheriges Basislayout für Agent 0003.

Alle drei Tests bestanden. QtWebEngine war in der Testumgebung nicht
installiert; die vorhandene QTextBrowser-Ersatzanzeige wurde verwendet.
Ein vollständiger GUI-Test der IDE unter Windows steht noch aus.

Für bestehende Installationen mit eigenen Trainingsdaten ist das
Patch-Archiv ausreichend; es enthält nur agent_0002.py, Test und README.
