# Stage 827 – Umrechnung von Zahlen-Systemen

Die vollständige Stage 827 basiert auf Stage 826. Das Archiv entpacken und
wie bisher mit `python d64_dism.py` starten. Im Mathematik-Dock **Fakten →
Grundwissen → Mathematik → Algebra → Mengen → Zahlen Systeme → Umrechnung
von Zahlen-Systemen** öffnen.

Der Hauptknoten behält die interaktive Auswahl der Ausgangs- und Zielbasis.
Die sieben bisherigen Verfahrensseiten lassen sich aufklappen. Die 76 neuen
Unterseiten enthalten je eine Definition, eine Formel, eine Aufgabe mit
Rechenweg und eine Erläuterung.

| Verfahren | Neue Seiten | Inhalte |
| --- | ---: | --- |
| Stellenwertsumme bilden | 14 | Zwölf Ausgangsbasen, Nachkommastellen und Prüfung der Ziffern |
| Wiederholte Division mit Rest | 14 | Zwölf Zielbasen, führende Nullen und Nullreste |
| Horner-Schema | 14 | Zwölf Ausgangsbasen, Zahlen mit Komma und blockweises Einlesen |
| Binär und hexadezimal | 6 | Beide Richtungen, Vierergruppen, Komma, Adressbreite und Zweierkomplement |
| Binär und oktal | 6 | Beide Richtungen, Dreiergruppen, Komma, Bytebreite und Bitmasken |
| Oktal und hexadezimal über Binär | 6 | Beide Richtungen, Blocklänge, Nullblöcke, Brüche und Rückprobe |
| Wechsel zwischen beliebigen Basen | 16 | Sechs Basenpaare in beiden Richtungen, Direktumrechnung, gemischte Zahlen, Perioden und Rundung |

## Drei Rechenwege vergleichen

Die zwölf nichtdezimalen Basen sind 2 bis 9, 12, 16, 20 und 60. Die
ersten drei Zweige verwenden pro Basis denselben Beispielwert.

- Die **Stellenwertsumme** zerlegt die C64-Adresse D020₁₆ in 13 · 4096
  und 2 · 16. Die beiden Nullstellen liefern keinen Beitrag. Die Summe
  beträgt 53280.
- Die **Restdivision** von 53280 durch 16 liefert nacheinander die Reste
  0, 2, 0 und 13. Von unten nach oben gelesen ergeben sie D020₁₆.
- Das **Horner-Schema** liest die Zeichen von links nach rechts. Die
  Zwischenwerte sind 13, 208, 3330 und 53280.

## Umsetzung und Tests

`radix_conversions.py` enthält die Lernseiten und Rechentabellen.
`radix_facts.py` bindet sie in den vorhandenen Baum ein. Die
interaktive Auswahl und die Rechenseiten der vorigen Stage bleiben
erhalten. Die Webansicht verwendet die lokalen MathJax-Dateien und
zeigt 58 Tabellen und 14 Bitgrafiken. Im QTextBrowser erscheinen
die Formeln als Text und die Bitgruppen als zusätzliche Tabellen.

Die acht neuen Tests lassen sich mit `python -m unittest test_stage827`
starten. Alle 339 Tests der Stages 776 bis 827 liefen erfolgreich.
Der lokale MathJax-Parser verarbeitete alle 152 neuen und 276 bisherigen
Ausdrücke der Zahlensystem-Lernseiten. Ein isolierter Qt5-Test unter Linux
prüfte die Navigation und die Textdarstellung in beiden Farbmodi.
Die 14 neuen Grafiken wurden mit QtSvg geprüft. Die vollständige Windows-IDE
und die visuelle MathJax-Ausgabe in QWebEngineView wurden hier nicht getestet.
