# Stage 739 - Add Color comment

Base: Stage 738. The foreground-character generator was byte-identical across
Stages 732, 733, 734, 735 and 738; Stage 735 added its explanatory comment only
for keyboard Send (CHROUT), not direct screen/color RAM writes.

When Add Color is checked, prepend a dedicated semicolon-comment block explaining
screen RAM, color RAM, the shared position offset, and the unchanged cursor and
reverse flag. Keep the existing inline character/color/position comments and all
instructions. Character-only insertion and the keyboard Send comment are unchanged.
The existing Setzen callback inserts the complete block as before.

Tests: `python -m pytest -q test_stage732.py test_stage735.py test_stage739.py -k 'not qt'`
(13 passed, 1 deselected). Includes all 4096 glyph/color combinations, existing
16000 position/color combinations and 256 actual assembler variants, comparison
of machine bytes with/without comments, and the actual callback tested without
Qt. Native Qt tests deliberately excluded; no Qt availability check or VICE run.
