# Stage 708 - Ausgabe in nativen CLASS-Methoden

Basis: d64_dism_stage707.zip. Der gemeldete Fehler `Ausdruck erwartet` wird
von `? "String erwartet"` ausgeloest, nicht von ISSTRING, SUPER oder RETURN
Message. Der normale DerivedMethodEmitter versuchte, die gesamte
Ausgabeanweisung als Ausdruck zu parsen. Nur NativeExceptionMethodEmitter
besaess bisher eine eigene Ausgabeimplementierung.

- Beide Backends verwenden nun dieselbe String-Ausgaberoutine im
  DerivedMethodEmitter. `?` schreibt Text und CRLF; `??` schreibt Text ohne
  CRLF. Ein alleinstehendes `?` schreibt CRLF.
- Der bestehende Klassen-Ausgabeweg DBaseQtAppendDebug bleibt erhalten.
  Bekannte numerische und Zeigerausdruecke werden als solche abgelehnt;
  dies ist noch kein vollstaendiger dynamischer PRINT-Dispatcher fuer Klassen.
- Die C-String-Laenge wird ueber den bereits vorhandenen Import
  __dbase_ffi_lstrlenA ermittelt. Unter PE32 entfernt lstrlenA (stdcall)
  sein eigenes Argument, DBaseQtAppendDebug ist cdecl. Der Stringzeiger
  bleibt bis nach der Qt-Ausgabe erhalten. Eigene temporaere Substrings und
  Konkatenationspuffer werden anschliessend freigegeben.
- Die Nutzerklasse bleibt unveraendert. Kein neuer Runtime-DLL-Export.

Tests: `python -m pytest -q test_stage708.py`: 20 passed, 1 xfailed.
16 PE32/PE64-Linktests O0/O3 und vier Ausfuehrungen gelinkter PE64-Dateien
unter Linux mit Microsoft-ABI und nachgebildeten Win32/Qt5-Importen.
Die kombinierte Testreihe test_stage708.py test_stage707.py test_stage705.py
 test_stage641.py wurde nach 70 erfolgreichen Tests und einem XFAIL durch
 das Zeitlimit unterbrochen. Kein vollstaendiger Windows-/Qt5-Laufzeittest.

Bekannter Altfehler (in unveraenderter Stage 707 reproduziert): Wird bei
aktiviertem NativeExceptionMethodEmitter eine Exception mittels THROW NEW
konstruiert, kann die bereits gesetzte pending Exception-ID nach SUPER()
zum vorzeitigen Methodenende fuehren. Der neue strikte XFAIL dokumentiert
 diesen separaten Fehler; keine Aenderung am Exception-Status in Stage 708.

Hinweis: Wenn TObject einen Owner akzeptiert, ist super().__ini__(self)
eine Selbstreferenz in Parent. Fuer eine Exception ohne Owner ist
super().__ini__() vorzuziehen. Ein fruehes RETURN aus einem Konstruktor
bricht die Instanzerzeugung nicht ab.
