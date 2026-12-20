# Stage 738 - C64 keyboard buffer

Base: Stage 737. The keyboard page now has three independently selected rows:
Warten, Senden and Puffer. All use the shared grid, themed font-based arrow,
16x16 ROM glyphs and 16 pixel glyph/text gap. Puffer uses 16 columns and 8
rows of glyphs ($00-$7F) plus a heading. Unlike Warten there is no any-key
choice, because a concrete PETSCII byte must be queued. The action is disabled
until a glyph is selected. Popup selection alone does not insert source.

Each click of the main Puffer button adds one inline MOS6510 block, undoable as
one edit. A unique buffer_key_N_done label is allocated per insertion; existing
labels and references are considered. The same canonical printable PETSCII
mapping as Warten/Senden is used. E.g. screen code $01 -> PETSCII $41.

The queue starts at $0277, its length is at $C6, and the configured capacity
is at $0289. The physical limit is ten bytes ($0277-$0280). Both limits are
checked before writing. If full, the code skips the insertion at runtime,
without overwriting pending characters or waiting indefinitely. PHP/SEI/PLP
protect the update against maskable IRQ and preserve the original interrupt
state; A and X are saved/restored, Y is unchanged. The generated code is inline,
not a subroutine, and does not add RTS. It assumes the standard C64 KERNAL RAM
layout. Buffered characters appear only when consumed by input software; no
CHROUT call is made. The palette contains printable ROM glyphs, not arbitrary
PETSCII control codes or physical modifier key events.

Tests: `python -m pytest -q test_stage738.py -k 'not test_qt'` (10 passed,
1 deselected); `python -m pytest -q test_stage733.py test_stage734.py
 test_stage735.py -k 'not qt'` (19 passed, 2 deselected). All 128 glyphs
assembled with the actual project assembler and checked with a limited CPU
simulation for 11 count/limit combinations and 2 status values (2816 cases),
plus repeated FIFO insertion, label numbering, validation, and static UI
integration. Native Qt tests were deliberately deselected per user request,
without a new availability probe. No VICE or native GUI execution performed.
