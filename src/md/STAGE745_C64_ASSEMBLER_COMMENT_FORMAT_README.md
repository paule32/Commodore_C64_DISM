# Stage 745 - C64 assembler comment formatting

Base: d64_dism_stage744.zip.

- Border color and BASIC SYS prolog now use three-line comments with
  `; --------` above and below the existing description.
- Keyboard waiting uses the same format, with `<any key>` for any key and
  `<Screen-Code $xx>` for a selected glyph (hexadecimal screen code).
- Instructions, label allocation, insertion positions and other comments are unchanged.
- Updated exact-output tests in test_stage733.py and test_stage735.py.
- Added test_stage745.py to check all 16 border colors, all 128 keyboard
  glyphs plus any-key, prolog variants, and assembled PRG equivalence.

Validation: 57 passed, 2 deselected (native Qt tests intentionally excluded,
without probing Qt). VICE and native GUI were not run.
