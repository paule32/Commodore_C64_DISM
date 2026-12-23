# Stage 817 – Zinsrechnung

Das vollständige Projekt baut auf Stage 816 auf. Nach dem Entpacken wie bisher
mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten → Grundwissen →
Mathematik → Algebra → Zinsrechnung** bleibt die Qt-Seite zur Prozentrechnung
erhalten. Den Zweig aufklappen und einen der sechs Themenbereiche oder eine
der 34 Detailseiten auswählen. Alle 40 neuen Seiten enthalten eine Definition,
eine Formel, eine durchgerechnete Aufgabe und eine Erläuterung.

| Themenbereich | Detailseiten | Auswahl |
| --- | ---: | --- |
| Grundbegriffe | 5 | Kapital, Zinssatz, Zinsfaktor, Prozentpunkte |
| Einfache Zinsrechnung | 6 | Jahres-, Monats- und Tageszinsen, Umkehraufgaben |
| Zinseszins | 6 | Endkapital, Barwert, Laufzeit, Verdopplung, wechselnde Zinssätze |
| Zinssätze und Zinsperioden | 6 | Nominalzins, Effektivzins, gemischte und stetige Verzinsung, Realzins |
| Sparpläne und Rentenrechnung | 5 | Zahlungszeitpunkt, Sparrate, Rentenbarwert |
| Darlehen und Tilgung | 6 | Annuität, Restschuld, Tilgungsplan, Gesamtzinsen |

## Beispiele zum Vergleichen

- **Zinseszins** zeigt die jährliche Entwicklung von 2 000 € bei 5 %.
  Nach drei Jahren ergeben sich mit einfacher Verzinsung 2 300 € und
  bei jährlicher Wiederanlage 2 315,25 €.
- **Vorschüssiges Sparen** vergleicht drei jährliche Einzahlungen von je 100 €
  bei 4 %. Am Ende des dritten Jahres sind es bei Einzahlung zu Jahresbeginn
  324,65 € und bei Einzahlung am Jahresende 312,16 €.
- **Tilgungsplan** zeigt die Zins- und Tilgungsanteile eines Darlehens über
  2 050 € mit 5 % Jahreszins. Zwei Jahresraten von je 1 102,50 € führen
  zu einer Restschuld von 0 € und Gesamtzinsen von 155 €.

Die Beispiele sind mathematische Modelle ohne Gebühren und Steuern. Die Angaben
zu Laufzeit, Zinsgutschriften und Zahlungszeitpunkten gelten jeweils für die
konkrete Aufgabe. Geldbeträge werden für die Anzeige auf Cent gerundet.

## Dateien und Prüfung

`knowledge_tree.py` erweitert den vorhandenen Knoten mit dem Schlüssel
`interest_calculation`. Das Modul `interest_facts.py` liefert die Lernseiten
für die lokale MathJax-Webansicht und Textformeln für den QTextBrowser.
Die neuen Tests lassen sich mit `python -m unittest test_stage817` ausführen.

Alle 240 Tests der Stages 776–817 waren erfolgreich. Der lokale MathJax-Parser
verarbeitete 80 TeX-Ausdrücke. Ein isolierter Linux-Qt5-Test prüfte die
Navigation im hellen und dunklen Modus mit QTextBrowser einschließlich des
Wechsels zur bisherigen Prozentrechnung. Die vollständige Windows-IDE und
die visuelle Formelausgabe in QWebEngineView wurden hier nicht getestet.
