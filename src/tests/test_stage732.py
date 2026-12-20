"""Optional per-cell color insertion in the existing C64 editor."""
import os
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


def test_exact_example():
    assert hw.foreground_character_source(1, 0x400, 5) == hw.FOREGROUND_ADD_COLOR_COMMENT + (
        '    lda #$01    ; Buchstabe: A\n'
        '    sta $0400   ; Position:  0\n\n'
        '    lda #$05    ; Farbe:     grün\n'
        '    sta $d800   ; Position:  0\n'
    )


def test_all_positions_and_colors():
    for y in range(25):
        for x in range(40):
            pos = y*40+x
            address = hw.screen_offset(x,y)
            for color in range(16):
                source = hw.foreground_character_source(1,address,color)
                assert f'lda #${color:02x}    ; Farbe:' in source
                assert f'sta ${0xd800+pos:04x}   ; Position:  {pos}\n' in source
            assert f'sta ${address:04x}   ; Position:  {pos}\n' in source
            assert hw.foreground_character_source(1,address) == hw.foreground_character_source(1,address,None)
            assert 'Farbe:' not in hw.foreground_character_source(1,address)


@pytest.mark.parametrize('bad', [-1,16,1.5,'5'])
def test_invalid_color(bad):
    with pytest.raises(ValueError):
        hw.foreground_character_source(1,0x400,bad)


def test_all_glyphs_real_assembler(assembler):
    for code in range(256):
        offset = 0x400 + code*999//255
        color = code % 16
        color_address = 0xd800 + offset-0x400
        snippet = hw.foreground_character_source(code,offset,color)
        compiled = assembler('.nostub\n* = $c000\n'+snippet+'rts\n')
        payload = compiled.prg[2:]
        assert payload == bytes([0xa9,code,0x8d,offset&255,offset>>8,
                                 0xa9,color,0x8d,color_address&255,color_address>>8,0x60])
        # Execute exactly the assembled LDA/STA/RTS instructions on a test RAM.
        ram = bytearray([0x55])*65536
        pc, a, writes = 0, 0, []
        while pc < len(payload):
            op = payload[pc]; pc += 1
            if op == 0xa9:
                a = payload[pc]; pc += 1
            elif op == 0x8d:
                dest = payload[pc] | payload[pc+1]<<8; pc += 2
                ram[dest] = a; writes.append(dest)
            elif op == 0x60:
                break
            else:
                pytest.fail(f'unexpected opcode {op:02x}')
        assert writes == [offset,color_address]
        assert ram[offset] == code and ram[color_address] == color
        assert ram[0xd7ff] == ram[0xdbe8] == 0x55


def test_qt_checkbox_shared_color_and_undo():
    os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import (QApplication,QPlainTextEdit,QTreeWidget,QRadioButton,
        QToolButton,QPushButton,QCheckBox,QSpinBox)
    from PyQt5.QtGui import QTextCursor
    app = QApplication.instance() or QApplication([])
    initial = 'start:\n    rts\n'
    editor = QPlainTextEdit(initial)
    cursor = editor.textCursor(); cursor.movePosition(QTextCursor.Down)
    cursor.movePosition(QTextCursor.StartOfBlock); editor.setTextCursor(cursor)
    panel = hw.create_hardware_panel(editor, [(n,'#777777') for n in hw.C64_COLOR_NAMES])
    panel.show(); app.processEvents()
    tree = panel.findChild(QTreeWidget)
    fg = tree.topLevelItem(1).child(1)
    prefix = 'c64_assembler_character_'
    tree.setCurrentItem(fg.child(1))
    add = panel.findChild(QCheckBox,prefix+'add_color')
    assert add.text() == 'Add Color' and add.isEnabled() and not add.isChecked()
    panel.findChild(QToolButton,prefix+'01').click()
    apply = panel.findChild(QPushButton,prefix+'set')
    offset = panel.findChild(QSpinBox,prefix+'offset')
    apply.click()
    assert editor.toPlainText() == 'start:\n'+hw.foreground_character_source(1,0x400)+'    rts\n'
    editor.undo(); assert editor.toPlainText() == initial
    editor.setTextCursor(cursor)
    add.setChecked(True)
    for color,address in [(5,0x400),(0,0x4d2),(15,0x7e7)]:
        tree.setCurrentItem(fg.child(0))
        panel.findChild(QRadioButton,f'c64_assembler_color_{color}').click()
        tree.setCurrentItem(fg.child(1))
        assert add.isChecked()
        offset.setValue(address)
        apply.click()
        assert editor.toPlainText() == 'start:\n'+hw.foreground_character_source(1,address,color)+'    rts\n'
        editor.undo(); assert editor.toPlainText() == initial
        cursor = editor.textCursor(); cursor.movePosition(QTextCursor.Start)
        cursor.movePosition(QTextCursor.Down); cursor.movePosition(QTextCursor.StartOfBlock)
        editor.setTextCursor(cursor)
    panel.close(); editor.close()
