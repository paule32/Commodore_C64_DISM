# Stage 734: C64 keyboard send selector

Base: d64_dism_stage733.zip.

- Both dropdown arrows use a text triangle with the current button foreground rather than the native arrow primitive. They follow the application light/dark theme.
- The independent Senden row uses a 32-column by 9-row popup: heading plus 8 rows of 32 original 16x16 ROM glyphs ($00-$FF, 256 including zero). Buttons are 20x20 with 2px black/yellow hover borders and 2px spacing.
- Select a glyph to close the popup and show its icon and hexadecimal screen code on the main button. The button initially prompts for selection and is disabled until a glyph is selected. Clicking it inserts one undoable source block at the cursor. Wait selection and numbering are unchanged.
- Screen codes are mapped to printable PETSCII before CHROUT ($FFD2). Reverse video glyphs use the screen editor's reverse flag ($C7), saved and restored on the CPU stack. This avoids mistaking glyph values for PETSCII control codes. Output is through the standard C64 screen channel, at the current cursor and with the current text color/character bank. It does not inject a character into the keyboard input buffer. Assumes normal initialized C64 KERNAL screen output. Space glyphs naturally occupy a blank cell.
- Test coverage: all 256 generated code snippets assembled by the internal MOS6510 assembler; simulated CHROUT mapping and restoration of reverse flag for both initial states. Native Qt and VICE runtime tests are not verified in this environment.
