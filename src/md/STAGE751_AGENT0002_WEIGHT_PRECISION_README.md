# Stage 751 - Agent 0002: five decimal places

Basis: d64_dism_stage750.zip. No changes to Agent 0001/0003, C64 code or the existing knowledge data.

- QDoubleSpinBox: 5 decimal places, 0.00000..1.00000, step 0.00001.
- GUI reads values using fixed decimal formatting, independent of locale and binary float artifacts. Invalid weights are caught in the sum update instead of escaping into sys.excepthook.
- Python weight_units and TrainingResult.total now use integer units of 1/100000. format_weight formats these units exactly. Real excess decimal digits remain invalid; binary floating-point noise within two ULPs is tolerated.
- Training threshold is 100000 integer units, corresponding to 1.00000; 99999 is rejected. The same scale is used in the GUI, saved facts and semantic ranking.
- New training/3 records use gewichte5(...) for every length and a key-specific answer rule with a balanced integer sum and threshold 100000. tokengewicht/4 is emitted with five places. Existing lists and gewichte(...) records remain hundredths, with their original answer rules and main.pl. Semantic ranking converts legacy weights to the new common scale and then to 0..1. No migration or file rewrite is needed. Old versions are not expected to understand the new format.
- Limits remain 2048 tokens, 4096 question characters and 64000 answer characters.

Tests: python -m pytest -q test_stage749.py test_stage750.py test_stage751.py
Result: 71 passed, 1 skipped (PyQt5 unavailable), 6 subtests passed. The two existing regression test files have updated expectations for the new fixed-point representation; test_stage751.py also exercises original short and long Prolog formats and checks no modification of existing data. The actual Qt GUI was not executed in this environment.
