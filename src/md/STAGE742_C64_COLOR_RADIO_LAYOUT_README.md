# Stage 742: C64 color radio layout

Basis: Stage 741.

Alle drei Farbauswahlen verwenden ColorRadioButton mit nativem Radio-Indikator,
22 x 16 Pixel Farbfeld links, 4 Pixel Abstand und Beschriftung "Nummer: Farbname"
in einer Zeile. Die Darstellung erfolgt explizit mit QStylePainter; Textfarbe,
Indikator und Fokus verwenden den nativen Qt-Stil. Die 4 x 4-Anordnung,
RadioButton-IDs, Auswahlgruppen und Codegenerierung bleiben unveraendert.

Tests: 28 bestanden (test_stage742.py, test_stage741.py). Die Geometrie wurde
mit Test-Doubles geprueft; Qt-Laufzeittests wurden vereinbarungsgemaess nicht
aufgerufen. Die visuelle Pruefung unter Windows steht aus.

Zeitstempel (Europe/Berlin): 2026-12-20 09:42:42
