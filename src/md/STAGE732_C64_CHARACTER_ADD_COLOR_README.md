# Stage 732 - C64 character Add Color

Base: d64_dism_stage731_timestamps.zip.

The existing character controls now have an unchecked Add Color checkbox below
Y-Pos. When checked, Setzen reads the current radio selection from the same
editor's foreground color page and inserts both the screen and color RAM
instructions in one undo operation. The selected color is read at insertion
time; no full-screen color initialization is triggered. When unchecked, the
previous character-only source output is unchanged.

Position = Y * 40 + X; screen address = $0400 + position; color address =
$D800 + position. This assumes the standard VIC-II screen memory layout.
For screen codes 1..26 the comment names the letter in the first ROM bank;
other codes are identified by their hexadecimal screen code. Comments use the
standard German C64 color names. The checkbox defaults to off per editor.

Tests: 86 passed, 6 skipped (PyQt5 unavailable) across stages 726, 727, 729,
730, 731, 732. All 1000 positions with all 16 colors checked; all 256 glyphs
assembled using the project's actual MOS6510 assembler and the two writes
checked with a minimal LDA/STA/RTS test interpreter. Windows GUI not tested.

Only c64_assembler_hardware.py is changed; this documentation and test_stage732.py
are new. Other files retain their contents and ZIP timestamps. Changed/new
entries receive the current Europe/Berlin time at packaging.
