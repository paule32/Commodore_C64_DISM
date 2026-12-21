# Stage 750 - Agent 0002: semantische und unscharfe Wissenssuche

Verbindliche Basis: d64_dism_stage749.zip. Keine Aenderungen an Agent 0001,
Agent 0003, den C64-Modulen oder den vorhandenen Prolog-/JSON-Daten.

## Bedienung

Agent -> 0002, Kategorie waehlen, Frage eingeben und Pruefen. Der schwarze
Antwortbereich zeigt Suchmodus, heuristischen Score, urspruengliche trainierte
Frage und aktuelle Frage. Training weiterhin ueber Gewichte und Hinzufuegen.

## Suche

1. Exakte normalisierte Tokenfolge (optionales abschliessendes Fragezeichen)
   hat Vorrang. Die Antwort wird mit d64prolog bewiesen.
2. Ansonsten wird die aktuelle Kategorie nach passenden Trainingsfakten
   durchsucht. Absicht (Definition, Berechnung, Vergleich, Grund, Eigenschaften,
   Funktion etc.), explizite Synonyme und Flexionsvarianten werden verglichen.
3. Bei umformulierter Frage muessen die Inhaltsterme vollstaendig uebereinstimmen.
   Definitionen/Eigenschaften koennen begrenzt umgeordnet werden. Bei unbekannten
   Absichten bleiben grammatische Rollen erhalten. Ein einzelner Schreibfehler
   (Einfuegen, Loeschen, Ersetzen oder benachbarte Vertauschung) in einem Wort
   mit mindestens sechs Zeichen wird konservativ zugelassen. Kurze Abkuerzungen,
   unterschiedliche bekannte Begriffe, Negationen und mathematische Ausdruecke
   werden nicht auf diese Weise ersetzt. Zahlen/Operatoren und Negationen
   muessen mit ihrer relativen Position uebereinstimmen.
4. Der Score ist eine Heuristik, keine statistische Wahrscheinlichkeit:
   exakt 1.00, semantisch 0.99 bzw. umgeordnet 0.96, ein Schreibfehler
   0.91 - 0.05 * trainiertes Tokengewicht (Gewicht 0..1).
   Unter 0.85 kein Treffer. Bei Abstand <= 0.05 und verschiedenen durch Prolog
   bewiesenen Antworten wird Mehrdeutigkeit angezeigt. Identische Antworten
   auf mehrere Paraphrasen duerfen ausgegeben werden.
5. Auch semantisch gefundene Antworten werden ueber antwort/2 und die originale
   gespeicherte Frage durch d64prolog bewiesen. Keine generierten Antworten,
   keine Webanfragen, kein externes Sprachmodell und keine neuen Abhaengigkeiten.

Das Lexikon in agent_0002_semantic.py ist bewusst begrenzt und erweiterbar.
Beliebige semantische Umformulierungen oder komplexe grammatische Beziehungen
werden nicht garantiert erkannt; unbekannte Fragen muessen trainiert werden.
Die Kategorien bleiben getrennt. Es wird kein Vektorindex angelegt; jede Abfrage
laedt den aktuellen Kategorie-Datenbestand. Sehr grosse Wissensbasen koennen
langsamer sein. Wie bisher erfolgt die GUI-Abfrage synchron.

## Neue Grenzen

- Frage: maximal 4096 Unicode-Zeichen und maximal 2048 Tokens (beide Grenzen).
- Erklaerung: maximal 64000 Unicode-Zeichen, vor der bisherigen Randbereinigung.
- Gewichte weiterhin 0.00..1.00, Summe mindestens 1.00.
- Keine Aenderung der 800-Zeichen-Grenze von Agent 0001.
- Kategorie-JSON, Dateinamen und SHA-256-Schluessel unveraendert.

Alte Trainingsdateien bleiben lesbar. Bis 80 Tokens wird das bisherige
Listenformat gespeichert. Darueber verwendet training/3 einen flachen
gewichte/Arity-Term und eine schluesselspezifische antwort/2-Regel mit einem
balancierten arithmetischen Ausdruck. Dadurch muss der Prolog-Resolver keine
2048 Elemente tiefe Liste rekursiv abarbeiten; die tatsaechlichen gespeicherten
Gewichte werden weiterhin geprueft. In langen Dateien verweist tokengewicht/4
mit dem Wissen-Dateistamm auf denselben Trainingssatz, damit der lange
Frageschluessel nicht fuer jedes Token wiederholt wird. main.pl und alte Dateien
muessen nicht migriert werden.

## Tests

python -m pytest -q test_stage750.py test_stage749.py
58 bestanden, 1 uebersprungen (PyQt5 fehlt), 6 Subtests bestanden.
Der Grenztest prueft 4096 Zeichen und 2048 Tokens gleichzeitig sowie 64000
Unicode-Zeichen mit Anfuehrungszeichen, Backslash und Zeilenumbruechen, erneutes
Laden, JSON-Persistenz und nachtraeglich verringerte Prolog-Gewichtssumme.
Stage 748: ein nativer GUI-Test scheitert am fehlenden PyQt5, nicht an einer
nachgewiesenen Regression; weitere Regressionstests wurden begonnen, der
kombinierte Lauf endete ohne abschliessenden Bericht wegen Zeitlimit.
Native QtWebEngine-Anzeige und Windows-EXE wurden nicht ausgefuehrt/gebaut.
