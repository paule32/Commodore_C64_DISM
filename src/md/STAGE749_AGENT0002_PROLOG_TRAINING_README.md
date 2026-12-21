# Stage 749 – Agent 0002: Kategorien und Prolog-Training

Verbindliche Basis: `d64_dism_stage748(1).zip`. Der vorhandene Menüeintrag
**Agent → 0002** bleibt unverändert. Agent 0003 erhält ausdrücklich den bisherigen
Dreispaltenmodus, da er von GermanAssociationWidget erbt.

## Bedienung

1. Kategorie auswählen (sechs unabhängige Kategorien).
2. Frage in der oberen Textbox eingeben oder ein Beispiel auswählen.
3. **Prüfen**: Die Token erscheinen in der mittleren Tabelle; die Frage wird
   normalisiert in der Kategorie-JSON gespeichert (falls nicht schon vorhanden).
4. In der Spalte **Gewichte** die SpinBoxen (0.00–1.00, zwei Nachkommastellen)
   nach Bedarf einstellen. Die Summe wird sofort angezeigt. Die automatische
   Vorbelegung ist eine einfache Wortart-Heuristik, kein statistisches Modell.
5. Unterhalb von Prüfen die Erklärung eingeben und **Hinzufügen** drücken.
   Erst bei einer Summe von mindestens 1.00 wird die Prolog-Datei gespeichert.
   Besteht bereits eine Antwort für diese Frage, fragt die GUI vor dem Ersetzen.
6. Eine spätere Abfrage lädt den Kategorie-Hauptcode und die einzelnen trainierten
   Prolog-Dateien erneut. Die Antwort erscheint unter der mittleren und rechten
   Spalte im QWebEngineView mit QWebEnginePage innerhalb einer QScrollArea.
   Schwarz/Weiß, 10 pt, auch im hellen Theme; lange Inhalte sind scrollbar.
   Ohne QtWebEngine gibt es eine ausdrücklich gekennzeichnete QTextBrowser-
   Ersatzanzeige. Agent 0002 verwendet keinen externen Prolog-Prozess.

Die vorher vorhandene QPainter-Assoziationsfläche bleibt darunter erhalten.
Die Geometrie-Zuordnung bleibt in den beiden Mathematik-Kategorien aktiv.
Beim Wechsel der Kategorie werden die Fragebeispiele und die Tabelle neu geladen;
der noch nicht gespeicherte Erklärungstext wird geleert.

## JSON-Speicherung

Die Dateien befinden sich in `data/` neben der Anwendung:

- `agent_0002_mathe_grund.json`
- `agent_0002_mathe.json`
- `agent_0002_informatik_programmieren.json`
- `agent_0002_informatik_allgemein.json`
- `agent_0002_natur.json`
- `agent_0002_technik.json`

Format: `{"version": 1, "examples": [{"text": "Woran arbeiten Sie?"}]}`.
Mehrfache Leerzeichen werden auf ein Leerzeichen reduziert; führende und
abschließende Leerzeichen werden entfernt. Der Duplikatvergleich arbeitet
mit NFC-normalisierten Tokenfolgen (ohne Berücksichtigung der Groß-/
Kleinschreibung). Satzzeichen bleiben eigenständige Tokens. Deshalb sind
`Woran arbeiten Sie?` und `Woran arbeiten Sie ?` identisch, aber
`Woran arbeiten Sie` ist ein anderer JSON-Eintrag. Wortgrenzen bleiben erhalten.

## Prolog-Daten

`data/0002/<kategorie>/main.pl` enthält Regeln und die deklarative Dateiliste
`lade_datei("wissen_*.pl").`. Der interne Python-Loader interpretiert diese
Liste (kein SWI-Prolog-consult), lädt nur die passenden lokalen Wissensdateien
und verwendet `d64prolog.PrologKnowledgeBase.from_files`. Für jede trainierte
Frage entsteht eine Datei `wissen_<SHA256-der-Tokenfolge>.pl` im jeweiligen
Kategorie-Unterordner. Die Dateinamen sind deterministisch.

Beispiel:

```prolog
trainingsfrage("Was ist ein Rechteck?").
training("was ist ein rechteck", "Ein Rechteck hat vier rechte Winkel.", [25, 25, 10, 100, 0]).
tokengewicht("was ist ein rechteck", 1, "Was", 0.25).
```

Die internen Gewichte werden zusätzlich als ganze Hundertstel gespeichert.
Der echte d64prolog-SLD-Resolver berechnet mit `gewichtssumme/2` die Summe
und akzeptiert `antwort/2` nur bei mindestens 100 Hundertsteln. Das vermeidet
Gleitkommafehler bei exakt 1.00. Die gespeicherten Erklärungen sind Daten und
werden beim Erzeugen der Prolog-Datei entsprechend maskiert. Die HTML-Ausgabe
maskiert Benutzertext ebenfalls. JSON und Prolog-Dateien werden atomar ersetzt.

Die Suche verlangt eine vollständige übereinstimmende Tokenfolge (Groß-/
Kleinschreibung und Leerraum werden ignoriert, ein abschließendes Fragezeichen
ist optional). Noch keine unscharfe semantische Suche oder Satzumstellung.
Unbekannte Fragen werden nicht mit erfundenen Erklärungen beantwortet.
Maximal 800 Zeichen/80 Tokens pro Trainingsfrage; Erklärung bis 16000 Zeichen.

Die drei bisherigen Beispielsätze sind in Mathematik - Grundkenntnisse erhalten.
Eine vollständige Beispielantwort zu `Was ist ein Rechteck?` ist bereits
trainiert. Die fünf übrigen Kategorien starten mit leeren Beispieldateien und
je einem Hauptcode. Die JSONs und Wissensdateien sind zum Bearbeiten neben der
EXE vorgesehen. Das Spec kopiert Seed-Dateien nur, wenn der jeweilige Zielpfad
noch nicht existiert; vor einem Clean-Rebuild oder Austausch des gesamten
Verzeichnisses die eigenen `data/0002`- und Agent-0002-JSON-Dateien sichern.

## Änderungen und Tests

- `agent_0002.py`: GUI, Gewichte, Kategorien, WebEngine-Ausgabe
- `agent_0002_training.py`: neuer unabhängiger Speicher/Prolog-Loader
- `agent_0003.py`: bisherige GUI ausdrücklich beibehalten
- `d64_dism.spec`: neue Seed-Dateien im externen data-Verzeichnis
- `test_stage749.py`: Speicher, Duplikate, SLD-Auflösung, Grenzen, GUI-Struktur,
  optionale Qt-Widget-Prüfung mit Ersatz für die WebEngine-Ansicht.

Ausgeführte Tests: 55 erfolgreich, 6 Subtests erfolgreich, 1 optionaler Qt-Test
übersprungen, 1 alter Stage-748-Qt-Test ausgeschlossen (fehlendes PyQt5).
Beim ersten Lauf schlug dieser eine alte Test ausschließlich wegen fehlendem
PyQt5 fehl; die anderen 55 Tests waren erfolgreich. Python-Syntaxprüfung der
geänderten Module und des Specs erfolgreich. Kein nativer QtWebEngine-/Windows-
Laufzeittest, keine neue EXE erstellt. Das hochgeladene Basisarchiv enthält zudem
mehrere im ursprünglichen Spec verlangte externe Dateien nicht (unter anderem
`start.exe`, `d64_workstation_runner.exe`, `libd64_qt5.dll`,
`data/agent_0003_testbild.png`, `data/README.txt` und `data/shapes.png`).
Diese vorbestehenden Lücken wurden nicht durch Platzhalter ersetzt.

Testaufruf:

```bash
python -m pytest -q test_stage749.py test_stage616.py test_stage617.py test_stage618.py test_stage748.py
```
