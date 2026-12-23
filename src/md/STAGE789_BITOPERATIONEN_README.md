# Stage 789 – Bitoperationen

Unter **Mathematik → Fakten → Grundwissen** folgt „Bitoperationen“ direkt auf „Rechnen mit Zahlensystemen“. Die rechte Seite zeigt 18 Einträge. Jeder enthält die Operation, ihre Bedeutung und ein Beispiel. Mit „Alle“ erscheinen sämtliche Einträge.

| Themenbereich | Beispiele |
| --- | --- |
| Logische Verknüpfungen | AND, OR, XOR, NOT, NAND, NOR und XNOR |
| Schieben und Rotieren | Logischer Links- und Rechtsschub, arithmetischer Rechtsschub und Rotation in beide Richtungen |
| Bitmasken | Bit setzen, löschen, umschalten und prüfen |
| C64 und Carry | ROL und ROR des MOS 6510 mit Carry vor und nach dem Befehl |

## Die Beispiele lesen

Alle Beispiele arbeiten mit einem Byte. Bit 7 steht links und Bit 0 rechts. Die Eingaben A und B haben die Werte B5₁₆ und 63₁₆. Eine Maske ist mit M bezeichnet. Im Binärbeispiel stehen zusammengehörige Bits direkt untereinander. Die Linie trennt die Eingaben vom Ergebnis.

Beim UND bleiben nur die Stellen gesetzt, die in beiden Bytes eine Eins enthalten. B5₁₆ AND 63₁₆ ergibt daher 21₁₆.

Eine Linksrotation innerhalb des Bytes B5₁₆ ergibt 6B₁₆. Der C64-Befehl ROL mit anfänglichem Carry 0 ergibt 6A₁₆ und setzt das Carry auf 1. C bezeichnet den Anfangswert, C′ den neuen Wert.

## Dateien und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `bit_operations_fact.py` berechnet die Beispiele. Die gemeinsame Tabellenansicht in `math_constants_fact.py` verwendet das lokale MathJax aus `data/mathjax`. Ohne QtWebEngine oder MathJax sind die Formeln als Text lesbar.

Die Tests lassen sich mit `python -m unittest test_stage789` ausführen. Sie prüfen die Ergebnisse, die Carry-Bits, die Bitmasken sowie die Web- und Textansicht.

## Referenzen

- [MOS 6510 im C64](https://www.c64-wiki.de/wiki/MOS_6510)
- [6502-Befehlsreferenz mit ROL und ROR](https://www.nesdev.org/obelisk-6502-guide/reference.html)
