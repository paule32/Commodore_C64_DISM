# Stage 769 – Geometrische Berechnungen mit konkreten Maßangaben

Basis: d64_dism_stage768.zip.

## Bedienung
Agent 0002, Kategorie Mathematik bzw. Mathematik – Grundkenntnisse.
Beispielsweise „Wie groß ist das Volumen eines Würfels mit einer Kantenlänge
von 5 cm?“ auswählen/eingeben und Prüfen.

Gegeben: a = 5 cm
Formel: V = a³
Einsetzen (Maße in cm): V = 5³
Ergebnis: V = 125 cm³

Die Antwort entsteht durch die tatsächliche Abfrage:
    geometrie_berechnen(würfel, volumen, "a", [5], Ergebnis).

## Realer Prolog-Rechenpfad
data/0002/semantics/calculation.pl enthält berechnungsparameter/3,
berechnungsformel/4 und geometrie_berechnen/5. Die numerischen Regeln
verwenden is/2, z.B.
    geometrie_berechnen(würfel, volumen, "a", [A], Ergebnis) :-
        A > 0, Ergebnis is A*A*A.
Die Quadratwurzel wird in Prolog per begrenztem Newton-Verfahren
berechnet, π ist eine numerische Konstante. Keine freie Auswertung
von Benutzercode, keine Erweiterung des nativen Prolog-Compilers.
Python erkennt die Maßangaben, vereinheitlicht die Maßeinheiten,
fragt Formeln und Resultat ab und formatiert den Rechenweg.

## Umfang
- Volumen und Oberfläche: Würfel, Quader, Kugel, gerader Kreiszylinder,
  gerader Kreiskegel und Pyramide.
- Fläche/Umfang: Kreis, Quadrat, Rechteck, Dreieck, Ellipse, Trapez,
  Raute, Parallelogramm (Ellipsenumfang nach Ramanujan).
- Für Pyramide mit Seitenlänge a wird das Modell der geraden quadratischen
  Pyramide aus Stage 768 verwendet und in der Antwort ausdrücklich genannt.
  Pyramide allgemein: Grundfläche G und Höhe h bzw. Grundfläche G und
  Mantelfläche M.
- Maße in mm, cm, dm, m, km, auch gemischt; Flächenparameter G/M mit
  Quadrat-Einheit (cm², cm^2, cm2 usw.). Ergebnis in der Einheit des
  ersten genannten Maßes, mit korrektem Quadrat-/Kubikexponenten.
- Dezimalpunkt oder Dezimalkomma; Radius oder alternativ Durchmesser.
- Beschriftete Maße, kommagetrennt oder mit und, z.B. Länge 5 cm,
  Breite 20 mm und Höhe 3 cm. Auch a=5 cm und Kantenlänge von 5 cm.
- Werte nach Umrechnung auf 10^-9 bis 10^9 beschränkt. Keine
  Tausendertrennzeichen, keine frei formulierten Rechenterme.
  Gleitkommaergebnisse und Näherungsformeln werden begrenzt dargestellt.
- Fehlende, doppelte, überschüssige, negative oder dimensionsfalsche
  Maße werden nicht stillschweigend ersetzt. Prüft auch bestimmte
  geometrische Bedingungen (z.B. Dreiecksungleichung).
- Unterstützt eine Form und eine Zielgröße pro Frage; kein allgemeiner
  mathematischer Sprachparser. Die Figur bleibt eine schematische
  Illustration, nicht anhand der Maße maßstabsgetreu rekonstruiert.

Exakte trainierte Antworten haben weiterhin Vorrang; erkannte numerische
Fragen werden danach vor unscharfer/neuronal gewählter Antwort berechnet.
Fragen ohne Maße bleiben Formel-/Definitionsabfragen. Wörterbücher,
Wort-IDs, Trainingsdaten und bestehende 10-pt-Schrift unverändert.

## Tests
QT_QPA_PLATFORM=offscreen python -m unittest test_stage769 test_stage768 test_stage767 test_stage766 test_stage765 test_stage764
29 Tests bestanden. Nach den letzten Korrekturen die fünf neuen Tests
erneut erfolgreich ausgeführt. Echter Qt5-Antwortpfad und sichtbarer Würfel
für die Beispielberechnung separat geprüft. QtWebEngine war nicht lokal
installiert, die QTextBrowser-Ersatzanzeige wurde getestet. Kein
vollständiger Windows-IDE-Build.

Patch in Stage 768 entpacken; es enthält keine Wörterbücher, Modelle
oder Trainingsdateien.
