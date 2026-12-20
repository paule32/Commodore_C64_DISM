# Stage 731 - C64 assembler source save

Basis: d64_dism_stage730.zip.

- Ctrl+S within the active C64 source page (including the hardware panel) and the existing File/toolbar Save action call the same contextual save routine.
- An explicit save includes the active editable C64 assembler source even if Qt reports it as clean. Other dirty documents and project data still use Save All.
- The last saved source text is recorded independently of Qt's modified flag. Unexpected flag resets no longer hide source changes from Save All or the close confirmation.
- The actual assembler text wins over a stale mirrored hex buffer; intentional hex edits and binary disassembly are preserved. A successful save updates the text snapshot and mirrored buffer without replacing the read-only build preview.
- Existing atomic file writing, byte read-back, original encoding/line endings, Save As, error handling and source paths remain in use. No generated PRG is written by source Save.
- Explicit Save rewrites the active assembler file even when it is marked clean; do not use it to reload external edits.

Tests: test_stage731.py: 20 passed, 1 skipped. Earlier regression runs: stages 726/727/729/730: 59 passed, 4 skipped; stages 614/698/710: 37 passed. The new tests execute extracted original IDE save/decode methods on real temporary files, using model doubles for Qt widgets. PyQt5 is not installed here, so the real Qt shortcut/toolbar test is included but not executed; the full Windows IDE and the exact reported runtime failure have not been reproduced locally.
