# Stage 727: C64-Assembler-Zeichenpalette

Verbindliche Basis: `d64_dism_stage726.zip`.

Unter `Bildschirm -> Vordergrund -> Zeichen` zeigt das bestehende untere
Hardware-Panel 256 exklusive, auswählbare QToolButtons in einem 16 x 16 Raster.
Die Buttons sind 18 x 18 Qt-Logikpixel groß, die Icons 16 x 16. Ein 1-Pixel-Rand
umgibt jedes Icon; zwischen den Buttons liegt 1 Pixel Abstand. Die Auswahl
zeigt den Screen-Code hexadezimal und dezimal, auch als Tooltip. Sie ändert
weder den Quelltext noch die bisherige Farbauswahl. Der vorhandene äußere
Scrollbereich wird an die Mindestgröße der aktiven Seite angepasst.

## ROM

Die Datei `data/chargen-01.bin` muss vom Benutzer bereitgestellt werden.
Sie fehlt im Basisarchiv und wird hier nicht verteilt. Unterstützt sind 2048
Bytes (256 Zeichen zu je 8 Bytes) bzw. 4096 Bytes (erste 2048 Bytes, erster
Zeichensatz). Die ROM-Daten werden in Screen-Code-Reihenfolge gelesen, ohne
PETSCII-Umrechnung oder künstlich erzeugte inverse Zeichen. Bit 7 ist links.
Jeder gesetzte/nicht gesetzte Pixel wird zu genau 2 x 2 weißen/schwarzen Pixeln
expandiert. Keine Font-Ersetzung, keine Interpolation.

Beim Öffnen der Zeichenansicht wird das ROM geladen. Bei fehlender oder
ungültiger Datei bleiben die Buttons deaktiviert und eine Meldung erscheint.
Nach Bereitstellung der Datei kann man einen anderen Baumknoten und erneut
`Zeichen` wählen. Der Pfad ist vom aktuellen Arbeitsverzeichnis unabhängig.
Im Frozen-Build wird zuerst neben der EXE, danach im Bundle gesucht; die
PyInstaller-Spec kopiert das ROM optional, falls lokal vorhanden.

## Tests

`python -m pytest -q test_stage726.py test_stage727.py`

34 bestanden, 2 übersprungen (PyQt5 fehlt). ROM-Tests nutzen ausschließlich
synthetische Testbytes; echte ROM-Glyphen und die native Qt-Darstellung wurden
nicht visuell geprüft. Unter HiDPI sind die Größen Qt-Logikpixel.
