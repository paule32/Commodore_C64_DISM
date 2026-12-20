# Stage 748 - C64 character ECM background selection

Base: d64_dism_stage747.zip.

The character panel now has an independent `Background (0 - 3)` checkbox below
`Add Color`, and a disabled-by-default combo box with the four VIC-II background
registers. Enabling the checkbox enables the combo box and restricts selectable
ROM glyphs to $00-$3F (ECM). A previously selected higher code is not silently
converted: Setzen remains disabled until a valid glyph is selected. Disabling
the checkbox restores the full character palette.

The background color is read at insertion time from the corresponding existing
`Bildschirm / Hintergrund / Farbe n` radio group. Index 0 continues to share its
selection with the parent background panel. Code generation first emits the
existing explanatory background-register snippet, then a blank line and the
character snippet. The stored screen code is glyph | (index << 6). Add Color
continues independently to control the foreground color RAM store. The existing
Add Color comment and output are unchanged when no ECM background is selected.
The entire combined snippet is a single editor undo operation.

ECM must be enabled separately under Bildschirm / Modus. The new option does
not change the VIC-II mode or memory pointers. The background register is shared
by all screen cells using that index. Example: O ($0F), index 1, black background,
yellow foreground -> $D022=$00, $0400=$4F, $D800=$07.

Validation: 24 tests passed in the targeted character/comment/layout run,
including 512 assembled character combinations (64 glyphs x 4 indices x 2
foreground states). 73 additional targeted ECM register and callback tests
passed. A broader run timed out and is not counted. Native Qt tests were
excluded without a new availability probe. VICE was not run.
