# Stage 702 - dBASE native object output

Basis: d64_dism_stage701.zip.

Native object property and method print statements now use the same runtime
output dispatcher as ordinary `?` statements, instead of always calling the
console backend. The default SCREEN output is routed to the Qt debug window;
explicit SET FORMAT TO CONSOLE and SET DEBUG ON/OFF keep their usual meaning.
Both numeric and string values and their CR/LF use the dispatcher. Qt events
are processed after each print. The preview tracks dynamic debug output without
inventing a compile-time transcript. Existing O2/O3 output optimizations remain
applicable; no DLL export changes are needed.

Example (assuming the TString class defines and initializes string and length):

```dbase
oString = NEW TString("Eine Textzeile")
? oString.string
? oString.length
```

Expected default debug output: `Eine Textzeile`, then `14` on a separate line.

Verification: 24 Stage 702 tests passed, including real COFF assembly and PE
linking for PE32/PE64 at O0/O1/O2/O3. All 8 Stage 700 tests and 28 Stage 701
tests passed. The broader regression run was interrupted by the environment's
time limit and had reported at least one failure without a completed report;
its cause has not been determined. No native Windows/Qt GUI runtime test was
performed.
