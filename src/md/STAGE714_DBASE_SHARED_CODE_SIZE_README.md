# Stage 714 - O3: gemeinsame native Codepfade

Basis: d64_dism_stage713.zip. Keine Aenderung an O0/O1/O2, Runtime-DLL,
COFF-Format oder PE-Linker. Der neue Pass `dbase_compact_codegen.py` wird
nach den bestehenden O3-Optimierern und vor dem Auslagern der Importe aufgerufen.

## Optimierungen

- Mindestens drei exakt passende dynamische DEBUG-/CONSOLE-Ausgabebloecke
  werden ueber `__dbase_o3_write_indirect` zusammengefasst. Die Argumente
  sind Adressen der Pointer- und Laengenslots, nicht deren Werte. Die Werte
  werden erst nach dem optionalen Aufruf von DBaseQtSetDebugVisible gelesen,
  wie vor der Optimierung. PE32 verwendet cdecl, PE64 die Microsoft-x64-ABI
  mit Shadow Space und lokalen Pointer-Slots. Keine neuen DLL-Exporte.
- Identische Exception-Objektaufbauten werden zusammengefasst. Nur die
  privaten lokalen Sprungmarken duerfen sich unterscheiden; Factory,
  Argumente, Speicherallokation, Message, Objektregistrierung und Freigabe
  bleiben identisch. Unterschiedliche Konstruktoren werden nicht vermischt.
- Lokale Peepholes: PE32 push eax/pop eax und der bekannte Self-Ladeblock;
  PE32/PE64 mov esp,ebp/pop ebp bzw. mov rsp,rbp/pop rbp -> leave.
- Verwaiste interne Ausgabelabels und exakte O1/O2-Platzhalterkommentare
  werden entfernt. %line-Direktiven erhalten die logischen Positionen
  der verbleibenden Zeilen (auch Dateiname und Inkrement); keine neuen
  Leerzeilen als Platzhalter. Aufeinanderfolgende redundante Direktiven
  werden zusammengefasst.
- Unbekannte Praeprozessoranweisungen, fremde Einsprungreferenzen und
  abweichende Templates werden nicht optimiert. Oeffentliche Symbole und
  VMTs bleiben erhalten. Es gibt keine allgemeine Whole-Program-DCE.

## Messung am gelieferten App001.generated.pe32.asm

Die beiden Originaldateien sind bytegetreu in examples/dbase/stage714/before,
optimierte Fassungen in after. Der neue Pass wurde auf die Originaldateien
mit eingefuegter EXTERN-Liste angewandt und die Importe anschliessend wieder
in das .inc ausgelagert. Beide Fassungen wurden mit dem internen PE32-
Assembler, COFF-Writer (ohne Metadatenkompression) und PE-Linker als GUI-EXE
mit Entry _start verarbeitet. Kein zusaetzliches Startmodul erforderlich.

| Metrik | vorher | nachher |
| --- | ---: | ---: |
| ASM Bytes | 64257 | 48193 |
| EXTERN Bytes | 2837 | 2837 |
| COFF Bytes | 35875 | 30467 |
| EXE Bytes | 8192 | 7680 |
| .text Bytes | 5654 | 4778 |
| .data Bytes | 668 | 668 |
| .bss Bytes | 361 | 361 |
| Relokationen | 639 | 545 |
| Definierte Symbole | 369 | 290 |
| Importdeklarationen | 41 | 41 |

Die Anhaenge enthalten ASM, nicht das originale dBASE-Programm mit seinen
Includes. Daher ist dies ein direkter ASM/COFF/PE-Groessenvergleich, kein
Neuaufbau des Originalprojekts und kein nativer Windows-Laufzeittest.
Die Groesse anderer PE-Dateien haengt u.a. vom Section-/File-Alignment ab.
