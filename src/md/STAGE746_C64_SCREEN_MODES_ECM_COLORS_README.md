# Stage 746 - VIC-II modes and ECM background palette

Base: d64_dism_stage745.zip.

## GUI

- Bildschirm / Modus: group `Mode: `, exclusive radio buttons for Standard Character, Extended Background Color, Multicolor Character, Standard Bitmap and Multicolor Bitmap. Default Standard Character. Setzen inserts the selected mode at the current editor line using the existing undo/read-only mechanism.
- Bildschirm / Hintergrund keeps its existing panel and gains four children Farbe 0 through Farbe 3. Each has a separate group `Hintergrund-Farbe n für Zeichen` and the existing 4x4 color radio grid (swatch, number and name), plus Setzen below the group.
- Parent Hintergrund and Farbe 0 share the selection because both write $D021. Farbe 1 through 3 are independent. Changing a radio selection alone does not insert source.
- Existing dark-mode QGroupBox title rule applies to every new group.

## Code generation

Mode bits (ECM, BMM, MCM) are controlled by $D011 bits 6/5 and $D016 bit 4. Read/modify/write masks $9F and $EF preserve the other readable bits. VIC-II $D011 bit 7 reads the current raster high bit, but writes the high bit of the raster IRQ compare register; programs with custom raster IRQs must manage that compare bit separately. The snippets do not configure VIC bank, $D018, bitmap data, display enable, screen codes or palette. They clobber A and N/Z. In bitmap modes graphics memory must be prepared separately.

The new color snippets write exactly one of $D021-$D024. In ECM these are four shared background palette registers; screen-code bits 6/7 select the palette index and bits 0-5 select one of 64 glyphs. The palette snippets do not enable ECM or change screen codes. In other display modes the registers have mode-specific meanings. No new per-character selector is included in this stage.

Each new snippet starts with a semicolon-delimited explanatory comment. Existing background parent, border, keyboard, and other source generators stay unchanged.

## Tests

- `python -m pytest -q test_stage746.py test_stage741.py test_stage742.py test_stage745.py -k 'not test_qt'`: 115 passed, 1 deselected.
- `python -m pytest -q test_stage740.py test_stage743.py test_stage744.py -k 'not test_qt'`: 62 passed, 1 deselected.
- Actual MOS6510 assembler for all 5 modes and all 64 color/register pairs; instruction simulation of all 327680 mode/readback byte combinations. The simulation does not emulate raster IRQ hardware behavior.
- Existing native test node indices updated for the new Modus node. Native Qt tests were deliberately not run; Qt availability was not checked again. No VICE runtime test.
