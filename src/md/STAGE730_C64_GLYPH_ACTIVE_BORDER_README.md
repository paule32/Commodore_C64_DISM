# Stage 730 - C64 glyph button active border

Basis: d64_dism_stage729.zip.

- All glyph buttons retain the 20 x 20 px size, 16 x 16 px ROM icons and 2 px border.
- Default border is dark (#202020); only the currently active glyph has a yellow (#ffff00) border.
- A held left mouse button takes precedence, then the current mouse hover, then keyboard focus.
- Tab/Shift+Tab focus takes precedence over a stationary mouse; moving the mouse again restores hover priority.
- The checked glyph and the 24 x 24 preview are independent of transient hover/focus. The checked background is retained, but its border is dark when another glyph is active.
- No changes to screen offsets, assembler code generation, ROM or other IDE files.

Tests: 59 passed, 4 skipped (PyQt5 unavailable) across test_stage726.py, test_stage727.py, test_stage729.py, test_stage730.py. Native Qt rendering and keyboard/mouse interaction still require a test on a machine with PyQt5.
