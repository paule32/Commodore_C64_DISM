# Stage 809 – NPU

Basis: unverändertes Stage-808-Archiv bis auf die NPU-Integration in d64_dism.py.
Fakten → Grundwissen → NPU steht direkt unter GPU. Sechs vereinfachte Funktionsblöcke mit SVG, vollständigen binären Wahrheitstabellen (60 Zeilen insgesamt) und Rechenbeispielen. Auswahlleiste, Dark Mode, MathJax und statische Ausgabe verwenden den bestehenden Renderer. Keine Hardwareemulation.

Tests: python -m unittest test_stage807 test_stage808 test_stage809. GUI nicht ausgeführt. Der vorhandene lazy-import-Syntaxstand benötigt eine passende Python-Version; die lokale Version akzeptiert ihn nicht.
