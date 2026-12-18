# Stage 703: native Objektfelder in dBASE-Ausdruecken

Basis: d64_dism_stage702.zip. Fehler reproduziert mit:

```foxpro
oString = NEW TString("Eine Textzeile")
? oString.string + "\n"
? oString.length + "\n"
```

Stage 702 behandelte nur den alleinstehenden ?-Feldzugriff als native
Property. Bei zusammengesetzten Ausdruecken ging der gepunktete Name in die
normale Variablensuche und fuehrte zur Fehlermeldung "vor seiner Verwendung
nicht zugewiesen".

Stage 703 erkennt im semantischen Ausdruckspfad native, bereits erzeugte
Objekte sowie deren oeffentliche String- und Zahlenfelder (auch geerbte
Felder, unabhaengig von der Gross-/Kleinschreibung). Die Analyse speichert die
Getter-Bindung und den Typ. Der Codegenerator ruft zur Laufzeit den
entsprechenden ABI-Getter mit Null-Pruefung auf. Strings werden mit der
vorhandenen ANSI-Value-Slot-Kopie materialisiert; numerische Werte werden
wie zuvor als 32-Bit-Ganzzahl in den x87-Ausdruckspfad uebernommen. Die
allgemeine Ausgabe verarbeitet Zahl+String als Textverkettung. Die regulare
SCREEN/DEBUG/CONSOLE-Umschaltung aus Stage 702 bleibt erhalten. Private,
unbekannte und nicht als Wert darstellbare Zeigerfelder werden abgelehnt.

`?` haengt CRLF an; `??` nicht. Ein explizites `"\n"` ist LF und wird nicht
unterdrueckt. Fuer genau einen automatisch angehaengten Zeilenumbruch:

```foxpro
? oString.string
? oString.length
```

Oder fuer einen expliziten LF ohne automatisches CRLF:

```foxpro
?? oString.string + "\n"
?? oString.length + "\n"
```

Keine Aenderung der nativen Runtime-DLL oder des Klassen-ABI. Der
Sonderpfad fuer alleinstehende Feld-Ausgaben bleibt unveraendert.
Der Python-Test-Auswerter bildet native Objektinstanzen weiterhin nicht ab;
die neue Implementierung betrifft die native Codegenerierung. TYPE/VARTYPE
und die Sonderbehandlung von nativen Methodenaufrufen wurden nicht erweitert.

Tests: 22 Stage-703-Tests (einschliesslich acht COFF/PE-Links fuer PE32/PE64,
O0 bis O3) und 60 Stage-700/701/702-Tests bestanden unter Python 3.13.5.
Native Windows-/Qt5-Ausgabe und vollstaendige Regressionstestreihe nicht
geprueft.
