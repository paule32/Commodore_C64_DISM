# Stage 704 - Native dBASE-Strings, LEN und verschachtelte TRY-Bloecke

Verbindliche Basis: d64_dism_stage703.zip.

## Ursache und Korrektur

- Das PRG-Backend legt Textkonstanten laengengefuehrt und ohne abschliessendes
  NUL ab. NEW TString(...) reichte bislang den Zeiger direkt an die native
  Klassen-ABI weiter. Der C-String konnte dadurch nachfolgende Textkonstanten
  einschliesslich der Exception-Fallbackmeldung enthalten. Die native ABI
  erhaelt jetzt einen eigenen Puffer mit exakt len Bytes und einem NUL. Das
  gilt fuer Konstruktoren, String-Setter und native Methoden mit Stringargument.
  Leere Strings erhalten ein NUL-Byte; die temporaeren Puffer werden nach dem
  Aufruf freigegeben, auch vor der Weiterleitung einer verwalteten Exception.
- Der interne PE32-/PE64-Assembler kodierte CMP BYTE PTR [Adresse], imm als
  DWORD-Vergleich (81 /7). Korrekt ist 80 /7 mit imm8, bei AMD64-Symbolen mit
  REL32_1. PE32-Pass 1 und Pass 2 stimmen jetzt in der Instruktionslaenge ueberein.
  Dies behebt auch die native LEN-Schleife, die zuvor ueber ein einzelnes NUL
  hinauslesen konnte.
- Das Formatieren dynamischer Zahlen entfernt einen abschliessenden Punkt,
  den MSVCRT _gcvt bei ganzzahligen Werten liefern kann.
- PE32: lstrlenA ist stdcall; kein zusaetzliches ADD ESP,4 beim Exception-Aufruf.
- PE64: ExitProcess des PRG-Codegenerators verwendet einen direkten Importalias,
  damit der Legacy-Stack-Adapter des Linkers die schon korrekt in RCX
  uebergebene Exit-Code-Argumentation nicht veraendert.

Die Exception-Dispatchlogik selbst wurde nicht umgeschrieben. Das gemeldete
scheinbar unbehandelte Exception-Fragment lag hinter dem Stringliteral im
Datensegment. Fuer die nachgebildete Klasse wurde nach erfolgreichem CATCH
keine weitere Exception ausgegeben. System.Classes ist im Basisarchiv nicht
enthalten; der Test nutzt eine aequivalente lokale TString-Klasse und die
synthetische Standard-Exception. Benutzerdefinierte Konstruktoren koennen die
Meldung anders formatieren.

## Tests

- 18 neue Tests erfolgreich (COFF/PE32/PE64, O0 bis O3, String-Grenzen,
  acht echte PE64-Maschinencode-Ausfuehrungen unter Linux mit Microsoft-ABI
  und nachgebildeten Windows-/Qt5-Importen).
- 4 weitere Opcode-/Relokationstests erfolgreich.
- Die erweiterte Regressionstestreihe wurde nach 74 erfolgreichen Tests ohne
  gemeldeten Fehler durch das Zeitlimit unterbrochen; keine vollstaendige
  Regressionstestaussage.
- Keine native Windows-/Qt5-GUI-Ausfuehrung. Die PE32-Dateien wurden assembliert
  und gelinkt, nicht nativ ausgefuehrt. Keine neue Runtime-DLL erforderlich.

Die erwartete rohe Debug-Ausgabe des Beispiels ist
`Eine Textzeile\n\r\n14\n\r\nhihi\n\r\nhalöo\n\r\nEin Fehler\r\nDas Ende\r\n`.
`?` haengt weiterhin CRLF an; fuer einen manuellen Zeilenumbruch `??` nutzen.
