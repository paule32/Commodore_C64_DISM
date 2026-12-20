# Stage 740 - C64 Rahmenfarbe

Basis: d64_dism_stage739.zip.

Unter Bildschirm -> Hintergrund gibt es jetzt dieselbe 4x4-Farbauswahl
wie unter Bildschirm -> Vordergrund -> Farbe. Beide Panels besitzen je
16 RadioButtons und einen eigenen Setzen-Button. Ihre Auswahl bleibt
unabhängig erhalten; Add Color übernimmt weiterhin die Vordergrundfarbe.
Standardauswahl in beiden Panels: Weiß ($01), wie bisher im Vordergrund.

Beispiel für Blau:

```asm
; C64-Rahmenfarbe setzen.
    lda #$06    ; Farbe: blau
    sta $d020   ; VIC-II: Rahmenfarbe
```

Nur $D020 wird geschrieben, nicht $D021 oder das Color-RAM.
Einfügen und Undo verwenden die bereits vorhandene Editorfunktion.

Tests: `pytest -q test_stage740.py test_stage726.py test_stage732.py test_stage739.py -k 'not test_qt'`:
54 bestanden, 3 Qt-Tests ausgeschlossen. Alle 16 Farbcodes wurden mit dem
vorhandenen MOS-6510-Assembler assembliert und die Bytes verglichen.
Die lokalen Qt-Tests wurden wie vereinbart nicht ausgeführt; keine erneute
Verfügbarkeitsprüfung. Keine praktische VICE-Prüfung.
