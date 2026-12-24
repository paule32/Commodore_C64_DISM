# Stage 834 – Binäre Präfixe

Entpacke das vollständige Projekt. Starte im Projektordner wie bisher
`python d64_dism.py`. Öffne im Mathematik-Dock den Pfad
**Fakten → Grundwissen → Informatik → Binäre Präfixe**.

## Im Baum nachschlagen

Der Hauptknoten öffnet weiterhin die bisherige Übersicht mit den zehn
Präfixen und ihren Beispielen. In der Webansicht lässt sich diese Tabelle
nach den beiden Präfixgruppen filtern. Die drei Untergruppen haben
jeweils eine eigene Einführung mit Beispiel und Tabelle.

| Gruppe | Unterknoten |
| --- | --- |
| Kibi bis Tebi | Kibi (Ki), Mebi (Mi), Gibi (Gi), Tebi (Ti) |
| Pebi bis Quebi | Pebi (Pi), Exbi (Ei), Zebi (Zi), Yobi (Yi), Robi (Ri), Quebi (Qi) |
| Umrechnen und Anwenden | Bit und Byte, Wechsel zwischen Stufen, Bruchteile, SI-Vergleich, Adressraum, Blöcke, Übertragungszeit und Bildspeicher |

Jede Präfixseite zeigt die Zweierpotenz, den exakten Bytewert, die
Umrechnung in Bit und den Rechenweg zum Beispiel der Übersicht.
Im Balkendiagramm haben die beiden Einheiten denselben Maßstab.
Der prozentuale Unterschied bezieht sich auf die dezimale Einheit.
Die Seiten ab Zebi verwenden theoretische Adressräume.

Unter **Übung** kannst du zuerst selbst rechnen. Öffne anschließend
**Lösung anzeigen**. Über **TeX für MathJax anzeigen** lassen sich
die Formeln in die Zwischenablage kopieren. Ohne Qt WebEngine oder
ohne lokale MathJax-Datei stehen die Rechnungen und Lösungen direkt
in der Textansicht.

## Drei Aufgaben zum Ausprobieren

- Vergleiche **Kibi** und **Adressraum und Speichergrenzen**.
  Die Adressen 0x0000 bis 0xFFFF umfassen einschließlich beider Grenzen
  65 536 Byte. Das entspricht 64 KiB.
- Vergleiche **Mebi** und **Speicherbedarf eines Bildes**.
  Ein Bildpuffer mit 1 024 × 768 Pixeln und 32 Bit je Pixel benötigt
  ohne Zusatzdaten 3 MiB. Das entspricht 3 072 KiB.
- Unter **Datenrate und Übertragungszeit** lässt sich nachvollziehen,
  wie sich eine Datenrate in Mbit/s von einer Angabe in Mibit/s unterscheidet.

## Projekt und Tests

Die Einbindung erfolgt über `knowledge_tree.py`. Das Modul
`binary_prefix_lessons.py` verwendet die bestehenden Tabellen aus
`binary_prefixes_fact.py` und `si_prefixes_fact.py`. Die vorhandenen
MathJax-Dateien liegen unter `data/mathjax`.

Gezielter Test im entpackten Projektordner

    python -m unittest test_stage785 test_stage810 test_stage834

## Fachliche Grundlagen

- [IEC 80000-13:2025, Abschnitt 4, Tabelle 2 – Binäre Vielfache](https://www.iso.org/standard/87648.html)
- [NIST – Beispiele zu Binärpräfixen, Bit und Byte](https://physics.nist.gov/cuu/Units/binary.html)
