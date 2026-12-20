"""Screen position, ROM preview, and real assembler regression tests."""
import os
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


def test_all_screen_coordinates():
    for y in range(25):
        for x in range(40):
            address = hw.screen_offset(x, y)
            assert address == 0x400 + 40*y + x
            assert hw.screen_position(address) == (x, y)
    assert hw.screen_position(0x7e7) == (39, 24)
    assert hw.screen_position(0x428) == (0, 1)


@pytest.mark.parametrize('x,y', [(-1,0),(40,0),(0,-1),(0,25),(0.5,0),(0,'1')])
def test_invalid_coordinates(x,y):
    with pytest.raises(ValueError): hw.screen_offset(x,y)


@pytest.mark.parametrize('address', [0x3ff,0x7e8,1024.0,'0400'])
def test_invalid_offset(address):
    with pytest.raises(ValueError): hw.screen_position(address)


@pytest.mark.parametrize('code', [-1,256,1.5,'1'])
def test_invalid_code(code):
    with pytest.raises(ValueError): hw.foreground_character_source(code,0x400)


def test_all_codes_real_assembler(assembler):
    for code in range(256):
        offset = 0x400 + (code*17)%1000
        source = hw.foreground_character_source(code,offset)
        compiled = assembler('.nostub\n* = $c000\n'+source+'rts\n')
        assert compiled.prg[2:] == bytes([0xa9,code,0x8d,offset&255,offset>>8,0x60])
    assert 'sta $07e7   ; Position: X:Y = 39:24' in hw.foreground_character_source(1,0x7e7)


def test_actual_rom():
    glyphs = hw.load_character_rom()
    assert len(glyphs) == 256
    assert len(hw.character_rom_path().read_bytes()) == 4096
    assert any(glyphs[1])
    for glyph in glyphs:
        for scale, decoder in ((2,hw.character_pixels_16),(3,hw.character_pixels_24)):
            pixels = decoder(glyph)
            assert len(pixels) == 8*scale and all(len(row) == 8*scale for row in pixels)
            for y in range(8*scale):
                for x in range(8*scale):
                    assert pixels[y][x] == ((glyph[y//scale] >> (7-x//scale)) & 1)


def test_qt_position_preview_and_insert():
    os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication, QPlainTextEdit, QToolButton, QLabel, QPushButton, QSpinBox
    from PyQt5.QtCore import QSize
    from PyQt5.QtGui import QTextCursor
    app = QApplication.instance() or QApplication([])
    initial = 'start:\n    rts\n'
    editor = QPlainTextEdit(initial)
    cursor = editor.textCursor()
    cursor.movePosition(QTextCursor.Down)
    cursor.movePosition(QTextCursor.StartOfBlock)
    editor.setTextCursor(cursor)
    page, load = hw.create_character_panel(editor=editor)
    load()
    page.show(); app.processEvents()
    prefix = 'c64_assembler_character_'
    preview = page.findChild(QLabel,prefix+'preview')
    apply = page.findChild(QPushButton,prefix+'set')
    offset = page.findChild(QSpinBox,prefix+'offset')
    x = page.findChild(QSpinBox,prefix+'x')
    y = page.findChild(QSpinBox,prefix+'y')
    assert not apply.isEnabled()
    assert offset.text() == '$0400'
    assert offset.displayIntegerBase() == 16
    assert (offset.minimum(),offset.maximum()) == (0x400,0x7e7)
    assert (x.minimum(),x.maximum(),y.minimum(),y.maximum()) == (0,39,0,24)
    assert preview.size() == QSize(24,24)
    for code in (1,255,0,1):
        button = page.findChild(QToolButton,prefix+f'{code:02x}')
        assert button.size() == QSize(20,20)
        assert button.iconSize() == QSize(16,16)
        assert '2px solid #ffff00' in button.styleSheet()
        button.click()
        assert apply.isEnabled() and editor.toPlainText() == initial
        img = preview.pixmap().toImage()
        assert img.size() == QSize(24,24)
        glyph = hw.load_character_rom()[code]
        for iy in range(24):
            for ix in range(24):
                assert img.pixelColor(ix,iy).name() == ('#ffffff' if glyph[iy//3] & (128>>(ix//3)) else '#000000')
    for address in range(0x400,0x7e8):
        offset.setValue(address)
        assert (x.value(),y.value()) == hw.screen_position(address)
    x.setValue(0); y.setValue(0)
    assert offset.text() == '$0400'
    x.setValue(10); y.setValue(5)
    assert offset.text() == '$04d2'
    offset.lineEdit().setText('$07e7'); offset.interpretText()
    assert (x.value(),y.value()) == (39,24)
    apply.click()
    assert editor.toPlainText() == 'start:\n'+hw.foreground_character_source(1,0x7e7)+'    rts\n'
    editor.undo(); assert editor.toPlainText() == initial
    editor.setReadOnly(True); apply.click(); assert editor.toPlainText() == initial
    page.close(); editor.close()
