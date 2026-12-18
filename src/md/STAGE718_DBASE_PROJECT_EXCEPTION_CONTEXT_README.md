# Stage 718 - Zentraler dBASE-Exception-Kontext fuer EXE-Projekte

Basis: d64_dism_stage717.zip. Runtime-DLL und GUI-Auswahlfarben bleiben erhalten.

## Bedienung

1. Benanntes dBASE-EXE-Projekt (Programm) waehlen.
2. Unter dBASE Programme -> Module die Startdatei markieren.
3. Unter Programme die zu diesem EXE-Projekt gehoerenden PRG-Dateien zuweisen.
4. Alle beteiligten PRG-Dateien speichern und **neu kompilieren und assemblieren**.
5. Das Startmodul linken. O3 aktiviert die Entfernung nachweislich unbenoetigter
   Exception-Speicherbereiche.

Die neue Projektfunktion wirkt fuer PE32/PE64 und alle Optimierungsstufen.
Andere Compilerziele, eigenstaendige PRGs und die DLL-Klassenbibliothek
benutzen wie bisher ihren eigenen Zustand. Der Runtime-Neubau aus Stage 715
ist weiterhin erforderlich, falls er noch nicht erfolgt ist; Stage 718
benoetigt keine neuen DLL-Exporte und keinen weiteren DLL-Neubau.

## Speicherlayout / ABI

Nur das EXE-Einstiegsmodul definiert die 19 bekannten `__dbase_exception_*`
Symbole (ID, Code, vier gepackte type/num/ptr/len-Wertslots und Listenkopf).
Das Layout der Wertslots bleibt exakt 20 Bytes (PE32) bzw. 24 Bytes (PE64).
Der vollstaendige Block belegt 92 bzw. 112 Bytes, ohne Abschnittsausrichtung.
Programme-Objekte deklarieren die tatsaechlich referenzierten Symbole EXTERN.
Der bestehende COFF-Namensraum benennt ausschliesslich lokal definierte
Symbole um und laesst diese externen Referenzen unveraendert. Insbesondere
bleiben eigene Objektvariablen, CATCH-Snapshots und andere Slots privat.
Stage-715-Deskriptoren benutzen dieselben Relokationen zur gemeinsamen BSS.
Die zentrale Objektliste wird einmal im Shutdown des Startmoduls geleert;
auch dann, wenn nur ein beigelinktes Modul THROW benutzt.

## Projektregister

Der echte dBASE-Praeprozessor expandiert Includes fuer die zugewiesenen
Projektquellen. Die Exception-Hierarchie wird ueber alle beteiligten Dateien
ermittelt und die Klassen-IDs in alphabetischer Reihenfolge vergeben.
Gleichnamige Klassendeklarationen mit widerspruechlicher Vererbung und Zyklen
werden abgelehnt. Der Compile-Scope ist per ContextVar gekapselt und wird
auch bei Fehlern zurueckgesetzt. Ein COFF-Marker enthaelt einen Fingerabdruck
von Hierarchie, Zielarchitektur und Bedarf des Kontextes sowie die Rolle des
Objekts. Der Projekt-Linker prueft alle Marker und das aktuelle Register.
Alte und neue Projektobjekte duerfen nicht vermischt werden. Rein alte
Objektsaetze bleiben fuer Abwaertskompatibilitaet linkbar, haben aber keine
Stage-718-Zentralisierung. Vor dem Link alle geaenderten Includes/PRGs neu bauen.

## O3 und Grenzen

Die Quelltextanalyse ist konservativ: TRY/THROW/Win32-Exception-Builtins
halten den Kontext bereit. Die reine Deklaration von Exception-Klassen
allein haelt ihn nicht mehr bereit. O3 entfernt den kompletten Block, wenn
keine Projektquelle solche Konstrukte benutzt und keine Assemblerreferenz
verbleibt. Ein nicht erreichbarer TRY/THROW kann konservativ den Kontext
beibehalten. Uneinheitliche O-Stufen mit fehlendem Owner-Kontext werden
beim Link abgelehnt. Normale Objektvariablen bleiben privat.

Dies fuehrt keine allgemeine neue PRG-zu-PRG-Aufruf- oder Klassenimport-ABI
ein: Klassen fuer NEW/THROW muessen weiterhin lokal definiert/eingebunden
sein. Cross-COFF-Tests nutzen eine explizite Assembler-C-ABI-Relokation in
bestehendem TRY-Code; es wird nicht behauptet, dass neue PRG-Importsyntax
unterstuetzt wird. CATCH kann die projektweit registrierte Exception-ID
auch eines fremden Moduls erkennen. Typisierte native THROW-Meldungen
setzen auch die Message/Class-Tags, um alte Tags nicht mitzuschleppen.
VMT-Identitaet gleichnamiger separat erzeugter Klassen wird nicht vereinigt.

Der Pending-State bleibt absichtlich ein Prozesskontext des gegenwaertigen
single-threaded dBASE-Programms. Der Compile-Kontext ist isoliert, aber die
Runtime besitzt **kein TLS**, keine parallele Exception-Unterstuetzung und
keine allgemeine Reentrancy-Garantie fuer gleichzeitig aktive Qt-Callbacks.
Lexikalisch verschachtelte CATCH/THROW-e-Pfade wurden getestet. Die bekannte
Stage-708-Konstruktor-Exception-Altlast wird nicht als behoben ausgegeben.
Ein threadlokaler Runtime-Kontext waere eine eigene ABI-Erweiterung.

## Gemessene Vergleichswerte

Gleicher Compiler, drei O3-COFF-Einheiten, einmal ohne und einmal mit
Stage-718-Projektkontext; Summe der BSS-Reservierungen vor PE-Alignment:

| Ziel | BSS vorher/nachher | ASM vorher/nachher | COFF vorher/nachher | EXE vorher/nachher |
| --- | --- | --- | --- | --- |
| PE32 | 516 / 332 B | 46911 / 46869 B | 34370 / 32932 B | 6656 / 6656 B |
| PE64 | 616 / 392 B | 50518 / 50477 B | 36656 / 35218 B | 9216 / 9216 B |

COFF-Namenslaengen haengen von den Quellpfaden/Linkernamensraeumen ab.
EXE-Rohdateigroesse bleibt im Beispiel durch BSS-Zero-Fill und Alignment gleich.

## Pruefungen

`python -m pytest -q test_stage718.py`: 17 Tests bestanden; 2 weitere
Sidecar/AT&T-Tests und erweiterter Stale-Registry-Test bestanden.
Echter interner PE32/PE64-Assembler, COFF-Writer und Linker, O0/O3,
Exception-freie Quellen, unbenoetigte Exception-Klassendeklarationen,
Namensraumausgrenzung, Projektzuweisungen, getrennte DLL-Projektpfade,
PE64-Ausfuehrung unter Linux mit Windows-/Qt-Runtime-Attrappen,
moduluebergreifendes THROW/CATCH und verschachteltes Rethrow mit genau einer
Objektfreigabe. Kein nativer Windows-/Qt5-GUI- oder PE32-Ausfuehrungstest.
