# Stage 764 – Agent 0002: Wort-ID-Kollision behoben

Basis: d64_dism_stage763.zip (Dark-Mode-Dialoge unverändert).

## Ursache

Die Datei data/0002/dictionary/artikel.pl enthielt 106 Artikel mit IDs
100000001–100000106. Dieser Bereich ist im Loader für Fragewörter
reserviert. 40 IDs kollidierten tatsächlich mit fragewort.pl, alle 106
Artikel lagen außerhalb ihres gültigen Bereichs.

## Korrektur

- Die 106 Artikel erhalten ihre ursprünglich vorgesehenen IDs
  40000001–40000106. Beispiel: das = 40000001.
- Fragewörter und sämtliche anderen Wortarten behalten ihre IDs.
  Beispiele: wo = 100000001, wie = 100000002, was = 100000005.
- Die Wort-/Lemma-/Merkmals- und Konzeptfelder bleiben unverändert.
- Der Dictionary-Loader meldet künftig getrennt: falscher ID-Bereich,
  doppelte ID (inklusive ursprünglichem Eintrag und Datei/Zeile),
  doppelte normalisierte Wortform oder unbekannte Wortart.
  Tatsächliche Fehler werden nicht stillschweigend übergangen.
- Trainingsdaten, Prolog-Fakten, Modelle und die GUI werden nicht verändert.
  Ein Modell mit abweichender Wörterbuch-Prüfsumme wird wie bisher
  automatisch nicht geladen; bei Bedarf erneut trainieren.

## Installation

Vollarchiv wie bisher. Alternativ nur das Patch-Archiv in den vorhandenen
Stage-763-Programmordner entpacken und die beiden korrigierten Dateien
überschreiben. So bleiben lokal ergänzte Trainingsdateien erhalten.
Falls artikel.pl lokal von Hand erweitert wurde, vorher sichern und
eigene Artikel mit IDs im Artikelbereich konfliktfrei übernehmen.

## Prüfung

python test_stage764.py

5 Tests bestanden (53.000+ Fakten mit dem echten Projekt-Prolog-Parser,
eindeutige Wort-/ID-Zuordnung, korrekte Wortartenbereiche, konkrete
Fehlerdiagnosen und die Frage „Was ist ein Rechteck?“).

Exakt 55.364 Wörter geladen. Für die genannte Frage wurde die vorhandene
gespeicherte Rechteck-Definition mit Modus 'exakt' geliefert. Kein
vollständiger Windows-GUI-Test durchgeführt.
