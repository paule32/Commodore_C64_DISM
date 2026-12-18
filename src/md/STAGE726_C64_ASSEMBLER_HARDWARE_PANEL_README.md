# Stage 726 - C64 assembler hardware panel

Verbindliche Basis: `d64_dism_stage725(1).zip`. The existing DocumentEditor
and its source editor, minimap, signals, build actions and file handling remain
in use. The original two-child BASIC keyboard splitter is retained; an inner
vertical splitter holds the existing source editor and a lazy C64 hardware pane.

## Bedienung
- Open an editable C64 assembler source (.asm/.s/.a65 etc.) and select C= 64.
- The upper pane contains the existing source; the lower pane is a QScrollArea.
  Both pane sizes are adjustable. The lower horizontal splitter separates the
  hardware tree from its property pane. Scrollbars appear as needed.
- Bildschirm > Vordergrund > Farbe displays 16 mutually exclusive radio
  buttons with the existing C64 palette, numeric code and color swatch.
- Setzen inserts inline MOS6510 assembly at a line boundary at the cursor
  (before a nonempty line except at its end or on an origin/setup directive).
  A selection is not replaced; the whole insertion is one undo operation.
  Labels are unique case-insensitively within the current source document.
- The routine writes $D800-$DBE7, leaves $0400-$07FF, border and background
  registers untouched, and changes A, X and status flags. It assumes ordinary
  C64 text mode and visible I/O. It emits no RTS, origin or entry directive.
  Run the assembled program normally (e.g. VICE) to see the effect.
- Other tree nodes are placeholders. The new pane is hidden for other targets,
  BASIC, dBASE, binary disassembly, and is not added to compiler-generated ASM tabs.

## Tests
`pytest -q test_stage726.py`: 22 passed, 1 skipped (PyQt5 unavailable).
The 16 palette values were assembled with the actual built-in assembler and
executed in a bounded instruction-subset test harness; checked exact address
coverage, untouched screen memory, branch bytes, label collisions and invalid
inputs. The optional offscreen GUI test covers tree selection, radio buttons,
Setzen and Undo; it is intended to run with PyQt5 installed. No live VICE test
or full IDE GUI test was possible in the current environment.
