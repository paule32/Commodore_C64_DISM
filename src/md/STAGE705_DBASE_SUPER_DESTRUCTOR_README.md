# Stage 705: SUPER().__del__()

Basis: d64_dism_stage704.zip. Native abgeleitete Klassen akzeptieren jetzt
`super().__del__()` als eigenstaendige Anweisung. Der Aufruf uebergibt das
aktuelle Self direkt an den naechsten geerbten, implementierten Destruktor
(oder TObject als Wurzel). Kein erneuter virtueller Dispatch, keine
Freigabe der Instanz im SUPER-Aufruf. Free() bzw. die Runtime beendet die
Destruktorkette, finalisiert Felder und gibt die Instanz einmalig frei.
Parameter sind nicht erlaubt; Self wird implizit uebergeben.

Die Aenderung gilt auch fuer den nativen Klassen-Exception-Emitter, der
nach dem Aufruf den bestehenden Exception-Status prueft. PE32 verwendet
cdecl mit Stackbereinigung durch den Aufrufer, PE64 Microsoft x64 ABI.
Der vorhandene SUPER().__ini__-Pfad bleibt unveraendert. Andere
SUPER-Methodenaufrufe sind nicht Teil der Aenderung.

Tests: test_stage705.py: 16 bestanden; PE32 und PE64 O0/O3, direkte und
mehrstufige Vererbung, TRY/FINALLY, Standard-TObject, Parameterdiagnose,
sechs Ausfuehrungen gelinkter PE64-Programme unter Linux mit nachgebildeten
Windows-/Qt-/Objekt-Runtime-Funktionen. Keine native Windows-Ausfuehrung.
