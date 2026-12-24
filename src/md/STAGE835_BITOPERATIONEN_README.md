# Stage 835 – Bitoperationen

Entpacke das Projekt und starte es wie gewohnt mit `python d64_dism.py`.
Öffne im Mathematik-Dock **Fakten → Grundwissen → Informatik → Bitoperationen**.

Der Hauptknoten zeigt eine filterbare Übersicht. Jede Gruppe hat eine Einführung
und eine Formeltabelle. Die 36 Detailseiten enthalten Definitionen, Formeln,
eine Beispielrechnung mit nummerierten Bitpositionen und eine Erläuterung.
Die 18 bisherigen Beispiele bleiben in der Übersicht erhalten.

| Gruppe | Anzahl | Themen |
| --- | ---: | --- |
| Logische Verknüpfungen | 7 | AND, OR, XOR, NOT, NAND, NOR und XNOR mit Wahrheitstabellen |
| Schieben und Rotieren | 5 | SHL, SHR, SAR und zwei Rotationen innerhalb des Bytes |
| Bitmasken | 6 | Setzen, Löschen, Umschalten, Prüfen, mindestens ein Treffer, alle Treffer |
| C64 und Carry | 6 | ROL, ROR, ASL, LSR und 16-Bit-Schübe in beiden Richtungen |
| Bitfelder und Halbbytes | 6 | Halbbytes lesen, tauschen und kombinieren, Bitfelder auslesen und ersetzen |
| Bits zählen und finden | 6 | Hamming-Gewicht, Parität, führende und nachgestellte Nullen, niedrigstes gesetztes Bit isolieren und löschen |

## Selbst ausprobieren

Klicke in der Webansicht unter **Selbst ausprobieren** auf die Bits der
Eingabezeilen. Die Ausgabewerte ändern sich sofort. Die Beispielrechnung
darüber bleibt zum Vergleichen stehen. **Beispiel zurücksetzen** stellt
die Ausgangswerte auf der Seite wieder her. Die Änderungen sind temporär.

- Vergleiche **Linksrotation** mit **ROL am C64**. Bei A = 0xB5
  ergibt die Drehung innerhalb des Bytes 0x6B. Beim 6510 entsteht mit
  gelöschtem Carry 0x6A. Schalte C auf 1 und beobachte Bit 0.
- Unter **Bit prüfen** liefert die Maske 0x10 den Zwischenwert 0x10.
  Der Vergleich mit null ergibt den Wahrheitswert 1. Schalte Bit 4
  von A aus, um den Fall ohne Treffer zu sehen.
- Unter **16 Bit nach rechts schieben** bilden B und A das Wort
  0x63B5. Nach LSR am hohen und ROR am niedrigen Byte erhältst du
  0x31DA und Carry 1. Die Namen lo und hi in den Assemblerbeispielen
  stehen für zwei beschreibbare Speicherzellen.

Die Formeln werden lokal mit MathJax dargestellt. **TeX für MathJax anzeigen**
blendet den kopierbaren Quelltext ein. Ohne Qt WebEngine oder lokale
MathJax-Datei bleiben die Formeln, Rechentabellen und Beispiele als
Text verfügbar. Das Umschalten der Bits setzt die Webansicht voraus.

## Dateien und Tests

Die Navigation steht in `knowledge_tree.py`, die Inhalte und Rechnungen
in `bit_lessons.py`. Die vorhandenen Daten aus `bit_operations_fact.py`
liefern die bisherigen Beispiele. Die interaktive Eingabe verwendet
`data/bit_examples.js`. Die Anwendung benötigt dafür keinen Node.js-Server.

Gezielte Prüfung im Projektordner

    python -m unittest test_stage789 test_stage810 test_stage835

Wenn Node.js installiert ist, vergleicht der letzte Test zusätzlich die
JavaScript- und Python-Ergebnisse. Der 16-Bit-Test prüft beide
Schieberichtungen für alle 65 536 Eingangswörter.

## Nachschlagen

[Commodore 64 Programmer’s Reference Guide, Anhang zum 6510 und seinem Befehlssatz](https://www.commodore.ca/wp-content/uploads/2018/11/c64-programmers_reference_guide-07-appendices.pdf#page=30)
