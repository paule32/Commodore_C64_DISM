# Stage 729 - C64 assembler character position

Basis: d64_dism_stage728.zip; original character ROM remains unchanged.

- Bildschirm / Vordergrund / Zeichen: all 256 ROM glyph buttons have a 2 px yellow border. Their outer size increases from 18 to 20 px, retaining the 16 x 16 px bitmap and 1 px grid spacing.
- A 24 x 24 px preview is aligned with the top of the grid, with 16 px horizontal spacing; Setzen follows the preview with 24 px spacing. Preview pixels are expanded directly from the 8 x 8 ROM, without interpolation.
- Offset is an editable hexadecimal spin box ($0400..$07e7, four digits), X-Pos and Y-Pos are decimal spin boxes (0..39 and 0..24). Offset = 0x0400 + 40*Y + X. QSignalBlocker prevents recursive updates.
- Setzen inserts the selected screen code and absolute screen address as LDA immediate / STA absolute with a position comment. No color memory, RTS or jump is generated. Existing line-boundary insertion/undo behavior is retained; read-only editors are protected. A character must first be selected.
- Test command: python -m pytest -q test_stage726.py test_stage727.py test_stage729.py
- Result: 51 passed, 3 skipped (PyQt5 unavailable). All 1000 positions, 256 assembled character snippets, and all 256 real ROM glyphs at both scales are verified. Native Qt layout, editing, signals and undo are covered by tests but have not run here.
