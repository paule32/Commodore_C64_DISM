# Stage 701 - dBASE String-Funktionen und Schleifen

Verbindliche Basis: d64_dism_stage700.zip. Stage 700 (O3-Kommentare und
%line), die bisherige GUI und die DLL-ABI bleiben erhalten.

## Neue Sprachmerkmale

- `DO WHILE <Bedingung> ... ENDDO`, auch verschachtelt.
- `FOR i = Start TO Ende [STEP Schritt] ... NEXT [i]` (alternativ ENDFOR).
  Ende und Schritt werden einmal beim Eintritt ausgewertet; positive und
  negative Schritte sind moeglich. STEP 0 fuehrt zu null Iterationen.
- `LOOP` springt zur naechsten Iteration (bei FOR inklusive Inkrement),
  `EXIT` verlaesst die innerste Schleife.
- In nativen, von TObject abgeleiteten Klassen: `LEN(String)`,
  `$(String, Start [, Anzahl])`, Stringvergleich, numerische Ganzzahlarithmetik
  und logische Bedingungen. String-Positionen sind 1-basiert; Start <= 0
  wird wie 1 behandelt; ausserhalb des Strings bzw. Anzahl <= 0 ergibt leer.
- Native abgeleitete Klassen: `LOCAL Name [= Ausdruck]` mit statischer
  Typableitung aus der ersten Zuweisung (String oder Ganzzahl). String-Lokale
  besitzen ihren Speicher; Zuweisung ersetzt/freigibt den alten Puffer;
  Methodenende gibt lokale Puffer frei. Native Klassen verwenden weiterhin
  nullterminierte CP1252/ANSI-Strings, nicht Unicode-Codepoints.
- Im Hauptprogramm und freien PROCEDURE/FUNCTION stehen beide Schleifenarten
  ebenfalls zur Verfuegung, einschliesslich Python-Auswerter. Vor der Schleife
  benoetigte Variablen muessen initialisiert sein; loop-carried Variablen
  duerfen den Typ nicht wechseln. Vorschautranskripte des Compilers koennen
  bei dynamischen Schleifen unvollstaendig sein.

Beispiel: `examples/dbase/stage701_tstring.prg` ermittelt die Laenge ohne
LEN durch Einzelschritte und leeren Teilstring. Erwartet: Hallo Welt / 10.
Alternativ `FOR i = 1 TO LEN(AString)`.

## Implementierung

- compiler.py: AST, Parser, Analyse, Interpreter, Codegenerator, FOR-Slots,
  verschachtelte Schleifen und Typpruefung.
- derived_class_abi.py: native Ausdruecke, lokale Frame-Slots und Schleifen;
  native_method_exceptions.py: gemeinsame Schleifensteuerung und sichere
  Frame-Integration; object_abi.py: nur benoetigte String-Helfer emittieren.
- native_string_loops.py: private PE32-/PE64-Helper fuer Laenge, Vergleich,
  Teilstring; bestehende LocalAlloc/LocalFree-API, keine neuen DLL-Exporte.
- Referenzgrammatiken aktualisiert; produktiver Parser bleibt compiler.py.

## Grenzen

Die speziell definierte `CLASS TObject OF CUSTOM` verwendet weiterhin den
bisherigen separaten Low-Level-Emitter. `LOCAL` in freien PRG-Routinen wird
nicht als neues Sprachmerkmal eingefuehrt; normale Zuweisung verwenden.
Direkte LOOP/EXIT-Spruenge ueber TRY/CATCH/FINALLY-Grenzen werden mit einem
Compilerfehler abgelehnt, damit Aufraeumcode nicht uebersprungen wird.
Die Rueckgabe eines lokalen Heap-Strings oder direkten Teilstrings ueber die
native Methoden-ABI wird abgelehnt; String-PROPERTY verwenden. Native
Klassenparameter bleiben dem vorhandenen ABI unterworfen (Konstruktor: ANSI).
Statische MENU-Auswertung unterstuetzt keine neuen Schleifen.

## Tests

`pytest -q test_stage701.py` umfasst Interpreter, Syntaxfehler, PE32/PE64
COFF-Assemblierung und PE-Linken mit O0/O3, Ausnahmebackend sowie zwei
Linux-x86-64-Ausfuehrungstests der generierten Methoden mit Microsoft-ABI
und nachgebildeten Win32-Speicherfunktionen (inkl. Speicherbilanz, leerer
Strings und CP1252-Umlaut). Keine native Windows-/Qt5-Ausfuehrung.
Eine aeltere Stage-612-Metadaten-Erwartung (Exception.Code) scheitert auch
unveraendert auf Stage 700; die gesamte Regressionstestreihe ist nicht
abgeschlossen.
