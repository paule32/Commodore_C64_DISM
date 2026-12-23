# Stage 805 – ALU

Im Mathematik-Docking-Fenster steht **Fakten → Grundwissen → ALU** direkt unter **Komparatoren**. Die Auswahlleiste zeigt alle sechs Modelle zusammen oder eine einzelne Wortbreite.

## Eigene Eingaben

Über der Wahrheitstabelle lassen sich A und B ändern. Bei 1, 2 und 4 Bit sind die Eingaben binär, bei 8, 16 und 32 Bit hexadezimal ohne Präfix. Die Tabelle zeigt für dieses Eingabepaar alle acht möglichen Belegungen der drei Steuerleitungen S. F ist das Ergebnis in der gewählten Wortbreite.

Das Schaltzeichen und der Beispieltext behalten ihre ursprünglichen Werte. **Beispiel laden** stellt diese Werte in der Tabelle wieder her. Ohne WebEngine bleiben die Schaltzeichen, Beispieltabellen und Formeln als statische Ansicht verfügbar.

## Funktionen und Statusbits

Die folgenden Steuercodes und Flagregeln gelten für die Lernmodelle dieser Seite. Konkrete Prozessoren können andere Konventionen verwenden.

| S | Operation | Funktion | C |
| --- | --- | --- | --- |
| 000 | AND | Bitweises UND | 0 |
| 001 | OR | Bitweises ODER | 0 |
| 010 | XOR | Bitweises exklusives ODER | 0 |
| 011 | NOT | Alle Bits von A invertieren | 0 |
| 100 | ADD | A plus B | Übertrag |
| 101 | SUB | A minus B | 1, wenn kein Leihbit nötig ist |
| 110 | SHL | A um ein Bit logisch nach links schieben | Bisheriges höchstes Bit |
| 111 | SHR | A um ein Bit logisch nach rechts schieben | Bisheriges niedrigstes Bit |

Die Spalte **CZNV** gibt die Statusbits von links nach rechts an. C ist in der Tabelle erklärt. Z ist 1, wenn F null ist. N entspricht dem höchstwertigen Bit von F. V meldet einen Überlauf im Zweierkomplement bei ADD und SUB und ist sonst 0. Bei NOT, SHL und SHR hat B keinen Einfluss.

## Beispiele

| Wortbreite | S | Rechnung | F | CZNV |
| --- | --- | --- | --- | --- |
| 1 Bit | 000 | 1 AND 0 | 0 | 0100 |
| 2 Bit | 101 | 01 SUB 11 | 10 | 0011 |
| 4 Bit | 100 | 0111 ADD 0001 | 1000 | 0011 |
| 8 Bit | 010 | A5 XOR 0F | AA | 0010 |
| 16 Bit | 110 | SHL 8001 | 0002 | 1000 |
| 32 Bit | 100 | FFFFFFFF ADD 00000001 | 00000000 | 1100 |

Der Vergleich der beiden Additionen verdeutlicht den Unterschied zwischen C und V. Bei 4 Bit ergibt 7 plus 1 den vorzeichenlosen Wert 8. Im Zweierkomplement liegt 8 außerhalb des darstellbaren Bereichs. Bei 32 Bit ergibt −1 plus 1 dagegen genau 0. Hier entsteht ein Übertrag, aber kein vorzeichenbehafteter Überlauf.

## Technik und Prüfung

Das Startskript bleibt `d64_dism.py`. Das Modul `alu_fact.py` erzeugt die Schaltzeichen und berechnet die Ausgangswerte. `data/alu.js` aktualisiert die Tabellen lokal. Die Formeln verwenden MathJax aus `data/mathjax`.

`python -m unittest test_stage805` prüft alle Kombinationen von A, B und S für 1, 2, 4 und 8 Bit. Für 16 und 32 Bit decken die Tests Grenzwerte und wechselnde Bitmuster ab. Weitere Prüfungen betreffen Schaltzeichen, Statusbits, Beispiele und die Ausgabe mit und ohne MathJax.
