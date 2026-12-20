"""Stage 734: themed keyboard selector and CHROUT code generation."""
import os
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


@pytest.mark.parametrize('bad', [-1, 256, 'A', 1.5, None])
def test_invalid_send(bad):
    with pytest.raises(ValueError):
        hw.keyboard_send_source(bad)


def test_assemble_all_glyphs(assembler):
    glyphs = hw.load_character_rom()
    assert len(glyphs) == 256
    # Independent PETSCII decoding for printable bytes only. CHROUT is
    # simulated, not the actual KERNAL. Check generated machine bytes,
    # reverse state during output, balanced stack and restored state.
    for code in range(256):
        src = hw.keyboard_send_source(code)
        payload = assembler('.nostub\n* = $c000\n'+src+'rts\n').prg[2:]
        assert len(payload) == 16
        assert payload[:6] == bytes([0xa5,0xc7,0x48,0xa9,0x12 if code & 128 else 0,0x85])
        assert payload[6:8] == b'\xc7\xa9'
        petscii = payload[8]
        assert payload[9:] == bytes.fromhex('20 d2 ff 68 85 c7 60')
        assert 32 <= petscii <= 127 or 160 <= petscii <= 255
        decoded = 0x5e if petscii == 255 else petscii ^ (0x80,0,0x40,0x20,0x40,0xc0,0x80,0x80)[petscii >> 5]
        for original in (0, 0x12):
            a = original
            reverse = original
            stack = []
            shown = []
            pc = 0
            while pc < len(payload):
                op = payload[pc]; pc += 1
                if op == 0xa5:
                    assert payload[pc] == 0xc7; pc += 1; a = reverse
                elif op == 0xa9:
                    a = payload[pc]; pc += 1
                elif op == 0x85:
                    assert payload[pc] == 0xc7; pc += 1; reverse = a
                elif op == 0x48: stack.append(a)
                elif op == 0x68: a = stack.pop()
                elif op == 0x20:
                    assert payload[pc:pc+2] == b'\xd2\xff'; pc += 2
                    assert a == petscii
                    shown.append(decoded | (128 if reverse else 0))
                elif op == 0x60: break
                else: pytest.fail(f'unexpected opcode {op:02x}')
            assert shown == [code] and not stack and reverse == original
        assert len(hw.character_pixels_16(glyphs[code])) == 16


def test_examples_and_composition(assembler):
    assert 'lda #$41' in hw.keyboard_send_source(1)
    assert 'lda #$12' in hw.keyboard_send_source(0x81)
    assert 'lda #$40' in hw.keyboard_send_source(0)
    assert 'lda #$bf' in hw.keyboard_send_source(255)
    src = hw.keyboard_wait_source() + hw.keyboard_send_source(1) + hw.keyboard_wait_source(2, hw.keyboard_wait_source()) + hw.keyboard_send_source(0x81)
    result = assembler('.nostub\n* = $c000\n'+src+'rts\n')
    assert {'wait_key_1','wait_key_2'} <= result.symbols.keys()


def test_qt_send_popup():
    os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication,QPlainTextEdit,QToolButton,QPushButton,QMenu,QGridLayout
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QTextCursor
    app = QApplication.instance() or QApplication([])
    editor = QPlainTextEdit('start:\n    rts\n')
    cursor = editor.textCursor(); cursor.movePosition(QTextCursor.Down); cursor.movePosition(QTextCursor.StartOfBlock); editor.setTextCursor(cursor)
    page = hw.create_keyboard_panel(editor=editor)
    page.show(); app.processEvents()
    prefix = 'c64_assembler_keyboard_'
    wait_arrow = page.findChild(QToolButton,prefix+'dropdown')
    send_arrow = page.findChild(QToolButton,prefix+'send_dropdown')
    for arrow in (wait_arrow, send_arrow):
        assert arrow.arrowType() == Qt.NoArrow and arrow.text() == '\u25bc'
        assert arrow.toolButtonStyle() == Qt.ToolButtonTextOnly
    action = page.findChild(QPushButton,prefix+'send')
    wait = page.findChild(QPushButton,prefix+'wait')
    popup = page.findChild(QMenu,prefix+'send_popup')
    assert action.isVisible() and not action.isEnabled()
    send_arrow.click(); app.processEvents()
    assert popup.isVisible()
    grid = popup.findChild(QGridLayout)
    assert grid.columnCount() == 32 and grid.horizontalSpacing() == grid.verticalSpacing() == 2
    assert len(popup.findChildren(QToolButton)) == 256
    for code in (0,1,128,255):
        b = popup.findChild(QToolButton,prefix+f'send_key_{code:02x}')
        assert grid.itemAtPosition(1+code//32,code%32).widget() is b
        assert b.width() == b.height() == 20 and b.iconSize().width() == 16 and not b.icon().isNull()
    popup.findChild(QToolButton,prefix+'send_key_81').click(); app.processEvents()
    assert not popup.isVisible() and action.text() == '$81' and not action.icon().isNull()
    assert wait.text() == hw.KEYBOARD_ANY_TEXT and editor.toPlainText() == 'start:\n    rts\n'
    action.click()
    assert editor.toPlainText() == 'start:\n'+hw.keyboard_send_source(0x81)+'    rts\n'
    editor.undo()
    assert editor.toPlainText() == 'start:\n    rts\n'
    page.close(); editor.close()
