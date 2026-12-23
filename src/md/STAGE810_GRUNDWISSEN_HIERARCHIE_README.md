# Stage 810 – Grundwissen-Hierarchie

Basis: d64_dism_stage809.zip. Startprogramm bleibt d64_dism.py.

Im Mathematik-Dock, Register Fakten, gibt es genau einen Hauptknoten
„Grundwissen“ mit Mathematik, Informatik, Technik, Physik und Allgemein.
Die Reihenfolge der gewünschten Unterknoten ist in knowledge_tree.py
zentral definiert. Alle bisherigen Fachseiten behalten ihre fact_key-Werte,
Anzeigewidgets und Funktionen. Knoten mit eigenem Inhalt und Kindern
(Teilbarkeit, Brüche, Zahlen Systeme, boolsche Algebra) bleiben auswählbar.
Beim programmgesteuerten Öffnen werden alle Vorfahren aufgeklappt.
Lange/verschachtelte Einträge können horizontal gescrollt werden.

Neue Kurzseiten: arabische Zahlen, Wahrscheinlichkeit und Vektoren.
„Harmonische Matrix“ ist als vorbereiteter, klar gekennzeichneter Knoten
eingefügt; keine Definition wird ohne Klärung des Begriffs erfunden.
Die drei vorhandenen zusätzlichen Matrixarten Einheitsmatrix, hermitesche
Matrix und schiefhermitesche Matrix bleiben am Ende der Matrixarten
erhalten. Bestehende fachliche Bezeichnungen der Matrixarten sowie
eindeutige Schreibweisen (z.B. Trigonometrie, Fibonacci, Assoziativgesetz)
werden beibehalten bzw. normalisiert. 3D Verschieben verweist wie zuvor
auf die vorhandene Darstellung der Rotationsmatrizen.

Tests: 188 vorhandene Tests (Stages 776–809) und 5 neue Tests (Stage 810)
erfolgreich. Die Quellsyntax außerhalb der unveränderten Lazy-Imports
wurde statisch geparst. Keine echte Windows-/Qt5-GUI-Ausführung hier,
da weder PyQt5 noch der passende Python-Parser installiert sind.
