# Stage 736 - C64 assembler save consistency

Base: d64_dism_stage735.zip.

Stage 731 could still write stale bytes when `_data_source` was `hex`,
the hex modified flag was true and the source modified flag was false,
even if the live source differed from the saved source. A stale hex
notification could also replace the live source before saving.

- The live source is authoritative for C64 assembler source documents.
  A genuine hex edit can retain its exact bytes only when the recorded
  decoded text and exact bytes still match both views. Dirty flags alone
  are not proof of an edit. Build-preview bytes never win.
- Format-only textChanged notifications do not replace genuine hex edits.
  Stale hex notifications outside the active hex view repair the mirror
  instead of replacing source. An encoding failure disables stale hex
  edits and is reported instead of falling back to old bytes.
- Normal source saves do not reinitialize highlighting/theme. The saved
  baseline is the snapshot captured before writing, not a second read of
  the editor after callbacks. Any later change stays dirty and prevents a
  successful close/save-all result. The existing verified atomic write
  is retained. Ctrl+S and the toolbar still share the save-all handler;
  the current editable C64 source is explicitly saved regardless of view.
- Legacy hex test now records the provenance of the intentional byte edit.

Tests: `pytest -q test_stage731.py test_stage736.py` -> 33 passed, 1 skipped
(PyQt5 unavailable). The tests exercise the extracted actual save/sync
methods, actual temporary files, stale buffer/flag combinations, a late
hex notification, true hex edits, unencodable source, interleaved writes,
and 100 consecutive save/read cycles. The complete Windows IDE and the
reported intermittent real-world GUI scenario have not been reproduced.
