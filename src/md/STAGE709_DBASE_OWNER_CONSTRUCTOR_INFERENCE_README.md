# Stage 709 - Owner-Konstruktoren in TPersistent und TComponent

Basis: unveraenderte d64_dism_stage708.zip. Die hochgeladene System.Classes.prg
ist bytegenau als examples/dbase/stage709/System.Classes.prg enthalten und
ersetzt keine Runtime-Datei.

Fehler: constructor_arg_kind() erkannte abgeleitete Owner-Konstruktoren nur
bei direkter Weitergabe des Parameters an einen bekannten Owner-Konstruktor.
TPersistent.__ini__(AOwner) mit super().__ini__(Self) wurde somit als
ANSI-String-Konstruktor behandelt. Der Aufruf aus TComponent wurde abgelehnt.

Korrektur: Ein einzelner Konstruktorparameter AOwner oder Owner (ohne
Beachtung der Gross-/Kleinschreibung) wird als Objektzeiger behandelt. Die
bisherige Erkennung durch direkte Weitergabe bleibt erhalten. Andere
Parameternamen (AString usw.) behalten die bisherige ABI. Keine neue DLL-ABI.

Semantik: Self wird nicht automatisch durch AOwner ersetzt. Bei einem
TObject-Konstruktor mit Parent = AOwner erzeugt super().__ini__(Self) eine
Selbstreferenz; bei Weitergabe des externen Owners ist in beiden abgeleiteten
Klassen super().__ini__(AOwner) zu verwenden. Bei einem parameterlosen
TObject bleibt die bisherige Kompatibilitaetsregel fuer Self erhalten.

Tests: 14 neue Tests, 18 Stage-706-Tests bestanden. PE32/PE64 O0/O3 fuer das
originale Include, mit dem mitgelieferten und einem Owner-TObject. Die lokal
fehlenden Includes RuntimeDB und String wurden durch leere Testdateien ersetzt;
die vollstaendige lokale Bibliothek ist nicht geprueft. Keine native
Windows-/Qt5-Ausfuehrung. Python 3.13.5 in der Testumgebung.
