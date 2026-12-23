# Stage 768 – Räumliche Geometrie und 10-Punkt-Trainingstext

Basis: d64_dism_stage767.zip.

## Editor
Der zweite Editor „Training / Erklärung“ direkt oberhalb des Buttons
„Hinzufügen“ verwendet jetzt 10 pt als Widget- und Dokumentfont sowie
über eine spezifische Qt-Stylesheet-Regel. Andere Editoren sind unverändert.

## Visuelle Assoziation
In den beiden Mathematikkategorien stehen sechs neue Beispiele bereit:
„Was ist ein Würfel?“, „Was ist ein Quader?“, „Was ist eine Kugel?“,
„Was ist ein Zylinder?“, „Was ist ein Kegel?“, „Was ist eine Pyramide?“.
Flexionsformen werden ebenso erkannt. Die Grafik erscheint direkt unter
der Antwort. Alle Körper werden in der vorhandenen QPainter-Zeichenfläche
mit räumlicher Projektion bzw. Schattierung dargestellt, responsiv
in Dark- und Light-Mode. Kein zusätzliches Fenster und keine OpenGL-
Abhängigkeit. Die Darstellung ist schematisch und nicht interaktiv drehbar.

## Prolog-Wissensbasis
- data/agent_0002_geometrie.pl: form/1, koerper/1, dimension/2, Ecken,
  Kanten, Flächen, Typbeziehungen, Volumen- und Oberflächenformeln als
  symbolische Prolog-Fakten (volumenformel/2, oberflaechenformel/2).
- data/0002/semantics/solids.pl: deutschsprachige Definitionen und
  Sachantworten über definition/2 und eigenschaft/3. Lokale Fakten und
  trainierte Antworten werden weiterhin bevorzugt.
- Die zweidimensionale Eckenzahlprüfung wird von räumlichen Formbedingungen
  getrennt. Widersprüche wie „kugelförmiger Würfel“ erzeugen keine Zeichnung.
  Unbekannte Formbedingungen gelten nicht als bewiesen.
- Bei Zylinder und Kegel wird ein gerader Kreiskörper dargestellt.
  Bei der Pyramide ist das Modell eine gerade quadratische Pyramide.
  Allgemeine Pyramidenformeln und die von der Grundflächenzahl abhängigen
  Ecken-, Kanten- und Flächenzahlen sind ebenfalls hinterlegt.
- Volumen/Oberfläche sind abfragbare Formeln; frei formulierte konkrete
  Maße werden nicht numerisch ausgewertet.

Beispielabfragen:
  Wie groß ist das Volumen eines Würfels?
  Wie berechnet man die Oberfläche einer Kugel?
  Wie viele Kanten hat ein Quader?
  Wie lautet die Volumenformel für eine Pyramide?
  Wie wird die Oberfläche einer quadratischen Pyramide berechnet?

Formeln:
  Würfel: V=a³, O=6a²
  Quader: V=abh, O=2(ab+ah+bh)
  Kugel: V=4πr³/3, O=4πr²
  Zylinder: V=πr²h, O=2πr²+2πrh
  Kegel: V=πr²h/3, O=πr²+πrs, s=√(r²+h²)
  Pyramide: V=Gh/3, O=G+M; gerade quadratische Pyramide:
     V=a²h/3, O=a²+2as, s=√(h²+(a/2)²).

## Prüfung
QT_QPA_PLATFORM=offscreen python -m unittest test_stage768 test_stage767 test_stage766 test_stage765 test_stage764
24 Tests bestanden. Geprüft: Definitionen und beide Formeln für sämtliche
Körper in beiden Mathematikkategorien, direkte Prolog-Prädikate, lokale
Fakten, Widersprüche, tatsächlich gezeichnete Pixel, Layout und Editorschrift
sowie die bestehenden Stage-764–767-Funktionen. Qt5 unter Linux offscreen;
Windows-IDE-Build und QtWebEngine nicht lokal geprüft.

Wörterbücher (inkl. IDs), trainierte Antworten, Modelle und Beispieldateien
bleiben unverändert. Der vorhandene animierte Loader bleibt unverändert.
Das Patcharchiv in Stage 767 entpacken; bei eigenen Änderungen an
data/agent_0002_geometrie.pl die Datei sichern und Fakten/Regeln
zusammenführen. Das Startskript bleibt d64_dism.py.
