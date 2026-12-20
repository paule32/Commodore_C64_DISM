# Stage 733 - C64 assembler keyboard wait panel

Base: d64_dism_stage732.zip. Existing character, color, save and ROM features remain unchanged.

- Tastatur: Warten: plus main button and independent down-arrow button.
- Main button initially reads `Alle Tasten <any key>`. The arrow opens a popup with one full-width button and 128 glyph buttons in eight rows of sixteen. Each icon is 16x16, each button 20x20 (two-pixel border), grid spacing 2 px. Black borders become yellow on hover.
- Glyphs load from the existing `data/chargen-01.bin`, with `data/chargen-1.bin` supported as fallback. No replacement glyphs are synthesized. The main button displays the selected glyph and hexadecimal screen code; selecting a popup item does not modify the source.
- Main button inserts one undoable wait loop; numbers increase across successive inserts, including after Undo while the panel exists, and avoid existing case-insensitive wait_key_N / wait_key_N_done tokens in the document.
- Any-key loop is exactly the requested JSR $FFE4 / BEQ sequence. Specific-key loops compare printable PETSCII values rather than screen codes, including equivalent graphics encodings. GETIN assumes normal KERNAL keyboard input and interrupt-driven scanning. It waits for buffered characters, not bare modifier presses. The exact any-key loop assumes GETIN updates Z as on the standard C64 ROM; a portable replacement ROM may need an explicit CMP #$00.

Tests: test_stage726.py, test_stage727.py, test_stage729.py, test_stage730.py, test_stage732.py, test_stage733.py: 75 passed, 6 skipped (PyQt5 unavailable). All 129 options assembled with the actual MOS6510 assembler; simulated GETIN and branch instructions checked. Not a real VICE or native Qt run.

Changed/new files receive the current Europe/Berlin local ZIP timestamp; all other entries keep the original content and metadata.
