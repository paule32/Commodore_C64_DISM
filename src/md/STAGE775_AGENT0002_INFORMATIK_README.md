# Stage 775 – Informatikkürzel in Agent 0002

Die vollständige Stage 775 baut auf Stage 774 auf. Start wie bisher über `d64_dism.py`.
Wähle in Agent 0002 die Kategorie **Informatik Allgemein**. Die Auswahl bietet
fünf zusätzliche Beispielfragen. Eigene Fragen bleiben in der Liste erhalten.

## Ausprobieren

- Was ist RAM?
- Wofür steht CPU?
- Was ist eine GPU?
- Was bedeutet HDD?
- Was ist eine SSD?
- Was ist ein Grafikprozessor?
- Was bedeutet Random Access Memory?
- Wofür steht IPv6?

Du kannst auch nur das Kürzel eingeben. Die Abfragen unterscheiden bei den
Kürzeln keine Groß- und Kleinschreibung. Für die mitgelieferten Definitionen
ist kein erneutes Training des neuronalen Netzes erforderlich.

## Daten und Prolog

`data/0002/dictionary/informatik_kuerzel.pl` erweitert das gemeinsame Wörterbuch
um 100 neue Einträge im Format `wort/9` mit IDs von 10775001 bis 10775100.
RAM (10000030), ROM (10000031) und CPU (10000033) bleiben in `nomen.pl`.
Hat ein Benutzer eines der neuen Kürzel bereits über `user.pl` angelegt,
behält sein Eintrag Vorrang und seine ID.

`data/0002/informatik_allgemein/abkuerzungen.pl` enthält für alle 103 Kürzel
die Zuordnung von Kurzform, Konzept und Langform sowie eine deutsche Definition.
Die Prolog-Regel `kuerzel_definition/2` verknüpft die Angaben. Direkte Abfragen
verwenden die kleingeschriebenen Schlüssel.

```prolog
?- kuerzel_definition("gpu", Antwort).
?- definition("grafikprozessor", Antwort).
?- abkuerzung("ram", "arbeitsspeicher", Langform).
```

Die mitgelieferten Definitionen gelten in „Informatik Allgemein“. Eine exakt
trainierte Antwort hat Vorrang. Eigene Definitionen zu derselben Konzept-ID
ersetzen die mitgelieferte Erklärung beim Laden im Speicher. Die mitgelieferten
Dateien werden dabei nicht verändert. So kann man etwa im Reiter „Sachwissen“
die Faktenart `definition` wählen, als Konzept-ID `arbeitsspeicher` angeben,
die Eigenschaft-ID frei lassen und einen eigenen Text für RAM speichern.

## Wo liegen die eigenen Daten?

Alle folgenden Pfade beginnen im Programmverzeichnis neben `d64_dism.py`
bzw. in der gebündelten Anwendung neben der EXE.

| Eingabe | Datei |
| --- | --- |
| Geprüfte Fragen und eigene Beispiele | `data/agent_0002_informatik_allgemein.json` |
| Antworten über „Hinzufügen“ mit Trainingsfrage und Gewichten | `data/0002/informatik_allgemein/wissen_<Hash>.pl` |
| „Sachwissen“ im Neuro-Prolog-Dialog | `data/0002/informatik_allgemein/fakten.pl` |
| Eigene Wörter aus „Wörterbuch“, für alle Kategorien | `data/0002/dictionary/user.pl` |
| Gespeicherte Satzpaare | `data/0002/neural/informatik_allgemein/training.json` |
| Trainiertes Modell | `data/0002/neural/informatik_allgemein/model.npz` |

Die persönlichen Dateien entstehen erst beim jeweiligen Speichervorgang.
Die Frage bestimmt über ihren normalisierten Text den 64-stelligen Hash im
Dateinamen. In der Datei steht die lesbare Frage im Fakt `trainingsfrage/1`.
Die JSON-Liste allein enthält keine zugehörigen Antworttexte.

## Vorhandene Installation aktualisieren

Schließe die Anwendung und sichere den bisherigen Ordner `data`. Entpacke das
Vollarchiv am besten in ein neues Verzeichnis. Übernimm aus deiner Sicherung die
oben genannten Benutzerdaten für alle genutzten Kategorien und gegebenenfalls
weitere selbst bearbeitete Dateien. Behalte die beiden neuen Prolog-Dateien der
Stage 775 bei. Wenn du direkt über eine alte Installation entpackst, kann eine
mitgelieferte Beispieldatei deine lokale Liste überschreiben.

## Tests

`python -m unittest test_stage775` prüft die Wörterbucheinträge, alle Kurz- und
Langformen, die Abfragen über den Prolog-Resolver, die Trennung der Kategorien
und den Vorrang eigener Daten. Die Schreibtests verwenden temporäre Ordner.

## Fachliche Referenzen

- [UEFI Forum – UEFI FAQ](https://uefi.org/faq)
- [RFC 9110 – HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
