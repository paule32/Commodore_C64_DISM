# Agent 0002 – Stages 752 bis 762 (konsolidierter Stand)

Verbindliche Basis: `d64_dism_stage751.zip`. Diese Ausgabe vereint die elf
Erweiterungen in einem Archiv. Agent 0001 und 0003 bleiben unverändert;
Agent 0003 verwendet weiterhin den bisherigen Dreispaltenmodus. Die
bestehenden Prolog-Trainingsdateien aus 749–751 werden nicht konvertiert.

## Installation

Bei einer Aktualisierung vorher die eigenen `data/0002`-Dateien und
`data/agent_0002_*.json` sichern und zusammenführen, statt persönliche
Trainingsdaten zu überschreiben. Die PyInstaller-Seed-Kopie ergänzt nur
fehlende Dateien. Für das neuronale Modul wird NumPy benötigt:

```
python -m pip install -r requirements_agent_0002.txt
```

Ohne NumPy bleibt im Hauptfenster die bisherige Stage-751-Abfrage verfügbar;
der neue Trainingsdialog benötigt NumPy. PyQt5 und QtWebEngine wie bisher.

## Stages

| Stage | Implementierung |
|---|---|
| 752 | `agent_0002_dictionary`, `agent_0002_lexer`, Prolog-Wörterbuch mit stabilen Klassen-IDs |
| 753 | `agent_0002_morphology`, bekannte Flexionsformen, Lemma, Genus, Numerus, Kasus, Tempus |
| 754 | `agent_0002_parser`, `agent_0002_ast`, Teilgrammatik, Nominalgruppen, Satzrollen-Kandidaten |
| 755 | `agent_0002_ontology`, Prolog-Synonyme und Oberbegriffe |
| 756 | `agent_0002_inference`, acht Merkmale, gewichteter Score, harte Kompatibilitätsprüfungen |
| 757 | `agent_0002_embeddings`, 48-dimensionale distributionelle Wortvektoren, Kosinus-Rangfolge |
| 758 | `agent_0002_neural`, NumPy-MLP 8-12-6-1, tanh, Sigmoid |
| 759 | Backpropagation mit binärer Kreuzentropie, Paarverwaltung und kategorisierte NPZ-Modelle |
| 760 | `agent_0002_hybrid`, Verbindung mit dem vorhandenen d64prolog-Resolver |
| 761 | `agent_0002_prolog`, strukturierte Fakten und abgeleitete Antworten, `agent_0002_response` |
| 762 | `agent_0002_neural_gui`, positives/negatives Feedback, Sachwissen und Wörterbuchverwaltung |

## Benutzung

1. Agent -> 0002, Kategorie Technik, `Wie tief ist das Auto?`, Prüfen.
   Die ausgelieferte Demonstration findet den Referenzsatz
   `Wie tief liegt das Auto?` über das kleine neuronale Netz. Die gespeicherte
   Erklärung weist darauf hin, dass Fahrzeug und Bezugspunkt fehlen.
2. Für eigenes Sachwissen: Frage prüfen, Gewichtssumme mindestens 1.00000,
   Erklärung eingeben, Hinzufügen. Das erzeugt wie bisher eine `wissen_*.pl`.
3. Neuro-Prolog-Training öffnen. Benutzerfrage und Referenzfrage eingeben,
   Analysieren (Token-ID, Lemma, Morphologie, AST, Merkmale und Score).
   Gleiche Bedeutung positiv, verschiedene Bedeutung negativ markieren und
   Satzpaar speichern. Die Referenz muss einen gültigen Prolog-Datensatz
   besitzen, damit die Zuordnung eine gespeicherte Antwort liefern kann.
4. Positive UND negative Beispiele speichern. Modell trainieren (Standard
   400 Epochen, 1–2000 möglich). Der Worker-Thread führt das Training aus;
   Loss und Genauigkeit auf den Trainingsdaten erscheinen im Dialog.
5. Unter Sachwissen lassen sich `definition` und `eigenschaft` als Fakten
   speichern. Beispiel: Konzept `auto`, Eigenschaft `breite`, Erklärung
   `Die Breite hängt vom Fahrzeugmodell ab.` Danach `Wie breit ist das Auto?`
   prüfen. Hier wird die strukturierte Prolog-Abfrage verwendet, nicht ein
   trainierter vollständiger Fragesatz.
6. Unter Wörterbuch lassen sich neue Wortformen mit Grundform, Wortart,
   Konzept und optionalen morphologischen Angaben hinzufügen. Bestehende
   IDs werden nicht umnummeriert. Nutzerdefinierte Einträge: `dictionary/user.pl`.

Ein gespeichertes Paar kann durch erneutes Speichern mit dem anderen Sollwert
korrigiert werden. Die Paarzuordnung ist symmetrisch. Modelländerungen werden
über Fingerprints von Trainingsdaten, Lexikon und Ontologie erkannt; bei
Änderungen wird das alte Modell deaktiviert, bis neu trainiert wurde.

## Entscheidungen und Grenzen

Die bisherige exakte Suche hat Vorrang. Bestätigte Referenzen können danach
verwendet werden. Die bisherige semantische/unscharfe Suche bleibt erhalten;
anschließend kann strukturierte Prolog-Inferenz oder die zusätzliche
Merkmals-/MLP-Suche antworten. Negative Paarlabels sperren die betreffende
Zuordnung. Negation, geschützte Zahlen/Operatoren, bekannte unterschiedliche
Objekte, Eigenschaften und Richtungswechsel werden in den neuen Pfaden
konservativ geprüft. Nahe Treffer mit unterschiedlichen Antworten führen
zur Rückfrage statt zu willkürlicher Auswahl. Es wird keine freie Antwort
halluziniert: Textantworten kommen aus vorhandenen gültigen Prolog-Fakten
oder Regeln. Der MLP-Score ist nicht als Wahrscheinlichkeit kalibriert.

Die 193 Startwörter sind ein kleines, erweiterbares Lexikon, keine vollständige
deutsche Sprachdatenbank. Unbekannte Wörter erhalten eine deterministische
separate Hash-ID; bei expliziter Registrierung erhalten sie eine reguläre
Wörterbuch-ID. Homonyme und komplizierte Sätze werden noch nicht vollständig
disambiguiert. Die Grammatik ist eine Teilgrammatik; Kasus-/Subjektrollen sind
teilweise nur Kandidaten. Die Embeddings sind lokale Kontextprojektionen
(48 Dimensionen, max. 4096 häufige Wörter), kein vortrainierter Transformer.
Die Ontologie kennt nur eingetragene Beziehungen. Strukturierte automatische
Abfragen unterstützen ausgewählte Definitions-/Eigenschaftsfragen, keine
beliebigen natürlichsprachlichen Programme. Keine automatische Gleichsetzung
von `tief` mit `bodenfreiheit`. Es sind zwei winzige Demonstrationsmodelle
(mathe_grund, technik) mit je vier Satzpaaren enthalten, keine belastbare
allgemeine Sprachtrainingsbasis. Weitere Kategorien starten ohne Modell.
Maximal 5000 Satzpaare pro Kategorie. Stage-751-Limits bleiben unverändert:
2048 Tokens, 4096 Zeichen pro Frage, 64000 Zeichen pro Erklärung, fünf Gewichtsnachkommastellen.

## Ablage

```
data/0002/dictionary/*.pl
data/0002/grammar/syntax.pl
data/0002/semantics/ontology.pl
data/0002/semantics/rules.pl
data/0002/neural/<kategorie>/training.json
data/0002/neural/<kategorie>/model.npz
data/0002/<kategorie>/fakten.pl
data/0002/<kategorie>/wissen_*.pl
```

NPZ-Dateien werden ohne Pickle geladen; Modellform und finite Werte werden
validiert. IDs sind keine Gewichte und werden nicht als skalare neuronale
Eingabe addiert. Die manuellen Gewichte der Stage 751 bleiben für die
Gültigkeitsprüfung von Textantworten erhalten; die acht Merkmalsgewichte
bzw. MLP-Parameter sind davon getrennt.

## Tests

```
python -m pytest -q test_stage749.py test_stage750.py test_stage751.py test_stage762.py
```

84 Tests bestanden, 6 Subtests bestanden, 2 Qt-Tests übersprungen (PyQt5
in der Testumgebung nicht vorhanden). Native Windows-GUI und PyInstaller-
Build nicht ausgeführt. Die Testdaten des MLP sind klein; die angezeigte
Trainingsgenauigkeit ist keine unabhängige Validierungsgenauigkeit.
