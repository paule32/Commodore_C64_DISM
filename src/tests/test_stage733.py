"""Keyboard popup, label allocation and actual MOS6510 assembly regressions."""
import os
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


def test_any_key_exact():
    assert hw.keyboard_wait_source() == '; --------\n; warten auf Taste <any key>\n; --------\nwait_key_1:\n    jsr $ffe4\n    beq wait_key_1\n'
    assert hw.keyboard_wait_source(None, 'WAIT_KEY_7:\n') == '; --------\n; warten auf Taste <any key>\n; --------\nwait_key_8:\n    jsr $ffe4\n    beq wait_key_8\n'
    assert hw.next_wait_key_number('jmp wait_key_12_done', 4) == 13
    assert hw.next_wait_key_number('', 5) == 5


def test_a_key_exact():
    assert hw.keyboard_wait_source(1) == '; --------\n; warten auf Taste <Screen-Code $01>\n; --------\nwait_key_1:\n    jsr $ffe4\n    cmp #$41\n    bne wait_key_1\n'


def test_mapping():
    assert hw.screen_code_key_values(0) == (0x40,)
    assert hw.screen_code_key_values(0x20) == (0x20,)
    assert hw.screen_code_key_values(0x40) == (0xc0, 0x60)
    assert hw.screen_code_key_values(0x5e) == (0xde, 0x7e, 0xff)
    assert hw.screen_code_key_values(0x60) == (0xa0, 0xe0)
    assert hw.screen_code_key_values(0x7f) == (0xbf,)
    table = (0x80,0,0x40,0x20,0x40,0xc0,0x80,0x80)
    for code in range(128):
        expected = {p for p in range(256) if (0x5e if p == 255 else p ^ table[p >> 5]) == code}
        assert set(hw.screen_code_key_values(code)) == expected


@pytest.mark.parametrize('bad', [-1, 128, 'A', 1.5])
def test_invalid_screen_codes(bad):
    with pytest.raises(ValueError):
        hw.keyboard_wait_source(bad)


def run_wait(payload, inputs):
    """Simulate the generated instructions; GETIN is a test stub, not a ROM."""
    pc = 0
    a = 0
    z = False
    stream = iter(inputs)
    calls = 0
    for _ in range(100):
        op = payload[pc]; pc += 1
        if op == 0x20:
            assert payload[pc:pc+2] == b'\xe4\xff'
            pc += 2
            a = next(stream)
            z = a == 0
            calls += 1
        elif op == 0xc9:
            z = a == payload[pc]; pc += 1
        elif op in (0xd0, 0xf0):
            rel = int.from_bytes(payload[pc:pc+1], 'little', signed=True); pc += 1
            if z == (op == 0xf0):
                pc += rel
        elif op == 0x60:
            return a, calls
        else:
            pytest.fail(f'unexpected opcode {op:02x}')
    pytest.fail('loop failed to terminate')


def test_real_assembler_and_simulation(assembler):
    def compile_wait(code):
        return assembler('.nostub\n* = $c000\n'+hw.keyboard_wait_source(code)+'rts\n').prg[2:]
    any_payload = compile_wait(None)
    assert any_payload == bytes.fromhex('20 e4 ff f0 fb 60')
    assert run_wait(any_payload, [0,0,0x41]) == (0x41,3)
    for code in range(128):
        payload = compile_wait(code)
        accepted = hw.screen_code_key_values(code)
        wrong = next(v for v in range(1,256) if v not in accepted)
        for value in accepted:
            assert run_wait(payload, [0, wrong, value]) == (value,3)
    source = ''
    for code in (None,1,94,127,None):
        source += hw.keyboard_wait_source(code, source)
    result = assembler('.nostub\n* = $c000\n'+source+'rts\n')
    assert all(f'wait_key_{i}' in result.symbols for i in range(1,6))


def test_actual_rom():
    glyphs = hw.load_character_rom()
    assert len(glyphs) == 256
    for glyph in glyphs[:128]:
        pixels = hw.character_pixels_16(glyph)
        assert len(pixels) == 16 and all(len(row) == 16 for row in pixels)


def test_qt_keyboard_popup():
    os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication,QPlainTextEdit,QTreeWidget,QToolButton,QPushButton,QMenu
    from PyQt5.QtGui import QTextCursor
    app = QApplication.instance() or QApplication([])
    editor = QPlainTextEdit('start:\n    rts\n')
    cursor = editor.textCursor(); cursor.movePosition(QTextCursor.Down); cursor.movePosition(QTextCursor.StartOfBlock)
    editor.setTextCursor(cursor)
    panel = hw.create_hardware_panel(editor, [(n,'#777777') for n in hw.C64_COLOR_NAMES])
    panel.show(); app.processEvents()
    tree = panel.findChild(QTreeWidget)
    tree.setCurrentItem(tree.topLevelItem(2))
    prefix = 'c64_assembler_keyboard_'
    wait = panel.findChild(QPushButton,prefix+'wait')
    arrow = panel.findChild(QToolButton,prefix+'dropdown')
    menu = panel.findChild(QMenu,prefix+'popup')
    assert wait.isVisible() and wait.text() == hw.KEYBOARD_ANY_TEXT
    wait.click()
    assert editor.toPlainText() == 'start:\n'+hw.keyboard_wait_source()+'    rts\n'
    editor.undo()
    assert editor.toPlainText() == 'start:\n    rts\n'
    cursor = editor.textCursor(); cursor.movePosition(QTextCursor.Start); cursor.movePosition(QTextCursor.Down); cursor.movePosition(QTextCursor.StartOfBlock); editor.setTextCursor(cursor)
    arrow.click(); app.processEvents()
    assert menu.isVisible()
    glyph = menu.findChild(QToolButton,prefix+'key_01')
    assert len(menu.findChildren(QToolButton)) == 128
    assert glyph.width() == glyph.height() == 20 and glyph.iconSize().width() == 16 and not glyph.icon().isNull()
    glyph.click(); app.processEvents()
    assert not menu.isVisible() and wait.text() == '$01' and not wait.icon().isNull()
    assert editor.toPlainText() == 'start:\n    rts\n'
    wait.click()
    assert editor.toPlainText() == 'start:\n'+hw.keyboard_wait_source(1, minimum=2)+'    rts\n'
    arrow.click(); app.processEvents(); menu.findChild(QPushButton,prefix+'any').click()
    assert not menu.isVisible() and wait.text() == hw.KEYBOARD_ANY_TEXT and wait.icon().isNull()
    panel.close(); editor.close()
