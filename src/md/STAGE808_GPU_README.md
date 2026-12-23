# Stage 808 – GPU

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → GPU** direkt unter **CPU**. Über die Auswahlleiste lassen sich sechs Lernmodelle einzeln oder gemeinsam anzeigen.

## Bild und Wahrheitstabelle

Jedes Schaltzeichen zeigt die Steueranschlüsse eines vereinfachten Funktionsblocks. Die Wahrheitstabelle enthält alle Kombinationen der zugehörigen Eingangsbits. W = 1 erlaubt das Schreiben. F ist die resultierende 24-Bit-Farbe des ausgewählten Bildpunkts. Jeder RGB-Kanal hat einen Wert von 0 bis 255.

Klicke im 8×8-Bild auf einen Punkt, um die zugehörige Tabellenzeile, die Koordinaten und den Hex-Farbwert zu sehen. Die RGB-Tabelle zeigt die ursprüngliche Zielfarbe, die Quelle und das Ergebnis. Der Ursprung (0, 0) liegt oben links. Die Pfeiltasten bewegen die Auswahl. Ein Klick auf eine Zeile der Wahrheitstabelle oder die Eingabe- bzw. Leertaste wählt den ersten dazu passenden Punkt. **Beispiel laden** stellt die Anfangsauswahl wieder her.

| Funktionsblock | Beispiel | Tabellenzeilen |
| --- | --- | ---: |
| 2D-Blitter | Eine Kopiermaske und eine transparente Schlüsselfarbe bestimmen, wo eine Raute sichtbar ist. | 8 |
| Sprite-Einheit | Ein Raumschiff überdeckt zwei Balken. Die Punkte (3, 2) und (4, 2) zeigen die Kollision bei unterschiedlicher Priorität. | 8 |
| 3D-Rasterung | Bei aktivem Tiefentest verdeckt die gespeicherte Tiefe 4 einen weiter entfernten Punkt mit Tiefe 6. | 8 |
| Alpha-Blending | Vom blauen Ziel bis zur orangefarbenen Quelle gibt es vier Mischstufen. N ist die Anzahl der Quellanteile von insgesamt drei. | 4 |
| Fragment-Shader | Ein Farbmuster wird unverändert, als Negativ, in Graustufen oder nur mit dem Rotkanal ausgegeben. | 8 |
| SIMD | Die 16 möglichen Masken steuern vier parallele Spuren. N gibt die Zahl aktiver Spuren an. | 16 |

Die Modelle zeigen jeweils eine konkrete Entscheidung innerhalb der Grafikverarbeitung. Der Farbwert F ergibt sich zusätzlich aus den Bilddaten des ausgewählten Punkts. Die RGB-Mischung erfolgt kanalweise mit Rundung auf ganze Zahlen. Bei Graustufen verwendet das Lernmodell den gerundeten Mittelwert der drei Kanäle.

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `gpu_fact.py` berechnet die Farben und Steuersignale und erzeugt die SVG-Schaltzeichen. Die lokale Datei `data/gpu.js` verbindet Bild und Tabelle. Die Formeln verwenden MathJax aus `data/mathjax`. Ohne WebEngine bleiben die Schaltzeichen, Tabellen und Beispielwerte statisch lesbar.

`python -m unittest test_stage808` prüft die 52 Eingabekombinationen, alle 384 Bildpunkte, Masken, Priorität, Tiefentest, Farbergebnisse, Schaltzeichen und die Ausgabe mit und ohne MathJax.
