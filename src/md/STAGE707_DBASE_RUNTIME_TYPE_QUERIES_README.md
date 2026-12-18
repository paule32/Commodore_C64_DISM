# Stage 707 - dBASE Typabfragen und native Parameter-Tags

Basis: unveraendertes d64_dism_stage706.zip. CLASSNAME und System.Objects.prg
wurden absichtlich nicht geaendert. Keine Aenderung der Qt5-DLL-Exporttabelle.

## Sprache

- TYPE("name") fragt den Typ eines benannten Werts ab, VARTYPE(expr) den Typ
  eines Werts. Typabfragen sind case-insensitive.
- ISSTRING, ISNUMERIC, ISLOGICAL, ISOBJECT, ISNULL, ISARRAY, ISDATE liefern
  logische Werte (.T. / .F.).
- ISINSTANCE(expr,"ClassName") prueft bei nativen Objekten die reale VMT und
  ihre Parent-Kette. Klassenname muss ein bekanntes konstantes Literal sein.
  NULL und skalare Werte sind keine Instanzen. Es wird kein String als VMT
  dereferenziert. CLASSNAME bleibt die vorhandene Methode.
- Die Schreibweise NOT ist nun neben .NOT. zulaessig.

Typkennungen: C (String/Char), N (Zahl), L (Boolean), D (Datum), O (Objekt),
X (NULL), U (nicht definiert). A (Array) und M (Memo) sind reserviert und
werden von den Abfragen erkannt, sobald ein passender Wert-Slot vorhanden ist.
Die bisherige native PRG-Laufzeit besitzt noch keinen Array- oder Memo-
Konstruktor. Ein ISARRAY-Aufruf mit einem Nicht-Array ergibt .F.; eine positive
native Array-Probe ist daher noch nicht moeglich.

## ABI

Die PRG-Wertslots enthalten weiterhin den numerischen Typ-Tag; NULL ist jetzt
Tag 6, Objekt Tag 7, Array Tag 8, Memo Tag 9. Der NULL-Nutzwert bleibt 0 fuer
bestehende Zeiger-/FFI-Aufrufe. Normale Zahl 0 ist davon in Typabfragen getrennt.
Objektreferenzen werden als Zeiger und nicht als Double gespeichert.

Native benutzerdefinierte Methoden mit einem Parameter und Typabfragen sowie
entsprechende Konstruktoren erhalten einen zusaetzlichen Typ-Tag. PE32: dritter
cdecl-Parameter nach Self und Wert; PE64: R8D. Die Factory reicht den Tag weiter.
Nicht betroffene Methoden, VMT-Methoden und die Qt5-DLL behalten ihre bisherige
ABI. Der Tag wird bei abgeleiteten Konstruktoren, CATCH-Variablen und
Aufrufen innerhalb des nativen Exception-Backends beruecksichtigt. Die
bestehende Beschraenkung auf maximal einen Parameter fuer native Methoden
bleibt bestehen. Allgemeine FUNCTION/PROCEDURE-Parameter nutzen die PRG-Slots.

Native lokale Variablen erhalten bei Methoden mit Typabfragen eigene
Typ-Slots (anfangs U). Die vorhandene statische Speicherart der lokalen
Variablen und Properties bleibt erhalten; beliebige Wechsel der nativen
Speicherart werden nicht eingefuehrt. Native Date-Literale koennen fuer
Typabfragen und lokale String-Speicherung genutzt werden; vollstaendige
native Datum-/Array-/Memo-Properties sind nicht Teil dieser Stufe.

Ein Konstruktor mit Typabfragen kann falsche Argumente annehmen, deren Typ
pruefen und mit THROW ablehnen. Bei inkompatiblen Argumenten wird beim
typisierten Zugriff ein harmloser leerer String bzw. NULL geliefert, nicht
ein numerischer Wert als Zeiger dereferenziert. Der Programmierer sollte
ungueltige Typen explizit mit THROW ablehnen. Die alte strikte ABI ohne
Typabfragen bleibt erhalten. Native Objektwerte sind nicht besitzende
Referenzen; sie duerfen nicht nach Free() weiterverwendet werden. Es erfolgt
keine neue Garbage Collection oder automatische Bereinigung teilweise
konstruierter Objekte bei Exceptions.

Die gesonderten WFM- und Low-Level-TObject-Standardmethoden-Codegeneratoren
wurden nicht vollstaendig auf dynamische Wert-Tags umgestellt. PRG- und native
abgeleitete Klassenmethoden sind die hier geprueften Backends. Einige native
Typabfragen von komplexen Ausdruecken verwenden den statisch ermittelten Typ;
eine vollstaendig dynamische Auswertung aller beliebigen nativen Ausdruecke
und FFI-Rueckgaben ist weiterhin nicht garantiert.

## Regressionstests

`python -m pytest -q test_stage707.py` : 28 erfolgreich.
PE32 und PE64, O0/O3, VMT-Vererbung, Null/0/U, normale Parameter, native
Methoden, Konstruktor-Validierung mit THROW, lokale Tags und CATCH-Objekte.
Sechs PE64-Ausfuehrungstests vergleichen die Ausgabe des gelinkten Images mit
nachgebildeten Win32-/Qt5-Importfunktionen unter Linux (Microsoft x64 ABI).
Keine native Windows-/Qt5-Ausfuehrung oder PE32-Ausfuehrung durchgefuehrt.
Ein vorheriger Lauf mit Stage 706/701/703/704 wurde nach 106 Tests ohne
berichteten Fehler durch das Zeitlimit beendet. Die volle Suite ist nicht
abgeschlossen. Syntax- und ZIP-Integritaetspruefung wurden durchgefuehrt.
