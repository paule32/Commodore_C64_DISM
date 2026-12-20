# Stage 744 - C64 program prolog and epilog

Base: d64_dism_stage743.zip.

- Add Programm as the first hardware tree node, with Ausdruck, Bedingung,
  Schleife, Start and Ende in that order. The first three are placeholders.
- Start: Prolog group, checked Mit Standard Stub checkbox and Setzen button.
  Insert an explicit `.basic` directive at the start of the source; also insert
  `* = $080d` if there is no existing origin. The native MOS6510 assembler
  creates the BASIC line 10 SYS using the actual entry address. This avoids
  a second stub, and preserves existing origins and `.entry` directives.
- If `.basic` already exists, no duplicate is inserted. An existing `.nostub`
  or an obvious literal origin in the standard stub area triggers a warning;
  the original source is not changed. The assembler validates other overlaps.
- Ende: Epilog group, checked return-to-BASIC checkbox and Setzen button.
  Insert exactly four spaces and `rts` using the existing line-boundary
  insertion helper at the cursor. RTS assumes a valid subroutine return
  address (for example execution through BASIC SYS).
- Unchecking either checkbox disables its respective button. Existing dark
  theme GroupBox rules and undo grouping apply. Read-only editors stay intact.

Tests: `python -m pytest -q test_stage744.py test_stage741.py test_stage742.py test_stage743.py -k 'not qt'`:
68 passed. Includes the real MOS6510 assembler and mocked cursor/callback tests.
Existing GUI tests with hard-coded tree indices were updated. No Qt availability
probe, native GUI test, or VICE execution was performed.
