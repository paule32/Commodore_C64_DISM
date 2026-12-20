# Stage 735 – Kommentar zur C64-Zeichenausgabe

Basis: Stage 734. Jeder per Tastatur → Senden erzeugte Assemblerblock erhält den gewünschten deutschen Kommentar direkt vor den Anweisungen. Markdown-Fettdruck und Backticks wurden entfernt; jede Kommentarzeile beginnt mit einem Semikolon. Die CHROUT-Anweisungen bleiben unverändert. Warten und andere Hardwarefunktionen bleiben unverändert.

Tests: `python -m pytest -q test_stage734.py test_stage735.py`.
