# Stage 741 - C64 background and border colors

Base: Stage 740.

- Bildschirm > Hintergrund now generates LDA immediate / STA $D021 for the standard text-area background.
- Bildschirm > Rahmen is a new sibling node and generates LDA immediate / STA $D020, retaining Stage 740's border generator.
- Both palettes reuse the existing 4-column / 4-row color-page factory, with independent exclusive QButtonGroups and Setzen buttons. The foreground palette and Add Color selection are unchanged. Each insertion uses the existing undo-aware source insertion helper.
- Regression: 67 tests passed, 2 Qt tests deselected by name, without probing Qt availability. All 16 colors for each register assembled using the actual MOS6510 assembler; callback dispatch and page visibility tested without Qt. No native Qt or VICE run.
- Changed: c64_assembler_hardware.py, test_stage740.py (relocated border panel assertions). Added: test_stage741.py and this README.
- Unchanged ZIP entries retain their original contents and timestamps.
