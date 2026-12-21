; --------
; BASIC-SYS-Stub (automatisch durch den C64-Assembler).
; --------
.basic
* = $080d

start:
; --------
; C64-Bildschirmmodus: Extended Background Color.
; 64 Glyphen; Screen-Code-Bits 6/7 waehlen Hintergrund 0 bis 3.
; Speicheradressen, Grafikdaten und Farben werden nicht eingerichtet.
; Hinweis: Bei Raster-IRQ $D011 Bit 7 (Rastervergleich) separat verwalten.
; --------
    lda $d011
    and #$9f    ; ECM/BMM loeschen
    ora #$40    ; ECM/BMM setzen
    sta $d011
    lda $d016
    and #$ef    ; MCM loeschen
    sta $d016

; --------
; C64-Rahmenfarbe setzen.
; --------
    lda #$06    ; Farbe: blau
    sta $d020   ; VIC-II: Rahmenfarbe


; C64-Bildschirmhintergrundfarbe setzen.
    lda #$0b    ; Farbe: dunkelgrau
    sta $d021   ; VIC-II: Bildschirmhintergrundfarbe

; --------
; C64-Hintergrundfarbe 1 fuer Zeichen setzen.
; Im ECM waehlen Screen-Code-Bits 6/7 den Index 1 (01).
; Alle Zeichen mit diesem Index verwenden diese gemeinsame Farbe.
; Der Bildschirmmodus und die Screen-Codes bleiben unveraendert.
; --------
    lda #$00    ; Farbe: schwarz
    sta $d022   ; VIC-II: Hintergrundfarbe 1

; --------
; Add Color: Zeichen und Vordergrundfarbe setzen.
;
; Der Screen-Code wird in den Bildschirmspeicher ab $0400 geschrieben.
; Die Vordergrundfarbe wird in den Farbspeicher ab $D800 geschrieben.
; Beide Adressen verwenden denselben Offset: Y * 40 + X (0 bis 999).
;
; Es wird nur die ausgewählte Bildschirmposition verändert.
; Die Cursorposition und das Reverse-Flag $C7 bleiben unverändert.
; --------
    lda #$4f    ; Buchstabe: O
    sta $0400   ; Position:  0

    lda #$01    ; Farbe:     weiß
    sta $d800   ; Position:  0

; --------
; warten auf Taste <any key>
; --------
wait_key_1:
    jsr $ffe4
    beq wait_key_1


    rts
