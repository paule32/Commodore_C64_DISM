# Stage 743: C64 text-screen fill and dark-mode group titles

Basis: d64_dism_stage742.zip.

- Bildschirm > Löschen: GroupBox `Textbildschirm: `, independent `Mit Zeichen` and `Mit Farbe` checkboxes, `Setzen` button. Character fill enabled by default, color fill disabled. With neither checked the button is disabled.
- Uses the selected Screen-Code from Vordergrund > Zeichen (space $20 until the first selection), and the independent foreground color selection from Vordergrund > Farbe. The selected values are displayed on the clear page. No character ROM is required to generate a space fill.
- Generates a commented, single undoable inline block. Character and color loops use a shared monotonically increasing number per panel, also checking existing source case-insensitively. A color-only insertion uses fill_color_N. No duplicate labels after reopening sources with existing labels.
- Standard C64 text mode: screen RAM $0400-$07e7 and color RAM $d800-$dbe7. The fourth indexed store uses $06e8/$dae8 instead of $0700/$db00, avoiding the 24 bytes outside the visible range (24 cells are written twice). Cursor, sprite pointers, background and border registers remain unchanged. A, X and status flags are modified.
- Dark application stylesheet explicitly sets the hardware panel GroupBox titles white; light mode retains its original stylesheet.

Tests: 48 passed (stage 743/741/742), 44 passed and 2 deselected (stage 740/726); actual assembler and a minimal machine-code interpreter verify memory boundaries. Qt tests excluded by prior agreement, without rechecking Qt availability. No Windows GUI or VICE runtime test performed.
