"""Character ROM decoding and hardware palette regression tests."""
from pathlib import Path
import os
import pytest
import c64_assembler_hardware as hw


def test_rom_exact_screen_code_order(tmp_path):
    path = tmp_path / 'chargen-01.bin'
    data = b''.join(bytes([code]) * 8 for code in range(256))
    path.write_bytes(data)
    glyphs = hw.load_character_rom(path)
    assert len(glyphs) == 256
    assert all(glyph == bytes([code]) * 8 for code, glyph in enumerate(glyphs))


def test_full_rom_first_bank(tmp_path):
    path = tmp_path / 'chargen-01.bin'
    path.write_bytes(bytes(range(256)) * 8 + b'\xff' * 2048)
    glyphs = hw.load_character_rom(path)
    assert b''.join(glyphs) == bytes(range(256)) * 8
    assert glyphs[255] == bytes(range(248, 256))


@pytest.mark.parametrize('size', [0, 1024, 2047, 2049, 4095, 4097])
def test_bad_rom_length(tmp_path, size):
    path = tmp_path / 'chargen-01.bin'
    path.write_bytes(b'\x00' * size)
    with pytest.raises(ValueError):
        hw.load_character_rom(path)


def test_missing_rom(tmp_path):
    with pytest.raises(FileNotFoundError):
        hw.load_character_rom(tmp_path / 'chargen-01.bin')


def test_rom_path_independent_of_cwd(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert hw.character_rom_path() == Path(hw.__file__).resolve().parent / 'data/chargen-01.bin'


def test_pixel_expansion_msb_first_and_no_smoothing():
    glyph = bytes([0x80, 0x01, 0x55, 0xaa, 0xff, 0, 0x42, 0x18])
    pixels = hw.character_pixels_16(glyph)
    assert len(pixels) == 16 and all(len(row) == 16 for row in pixels)
    assert pixels[0] == pixels[1] == (1, 1) + (0,) * 14
    assert pixels[2] == pixels[3] == (0,) * 14 + (1, 1)
    for y in range(16):
        for x in range(16):
            assert pixels[y][x] == ((glyph[y//2] >> (7-x//2)) & 1)


def test_inverted_glyph_is_read_not_invented(tmp_path):
    path = tmp_path / 'chargen-01.bin'
    data = bytearray(2048)
    data[128 * 8:129 * 8] = b'\x81' * 8
    path.write_bytes(data)
    glyphs = hw.load_character_rom(path)
    assert glyphs[0] == bytes(8)
    assert glyphs[128] == b'\x81' * 8


def test_qt_character_palette(tmp_path, monkeypatch):
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication, QPlainTextEdit, QTreeWidget, QToolButton, QLabel, QWidget, QGridLayout
    from PyQt5.QtCore import QSize
    app = QApplication.instance() or QApplication([])
    path = tmp_path / 'chargen-01.bin'
    monkeypatch.setattr(hw, 'character_rom_path', lambda: path)
    editor = QPlainTextEdit('start:\n    rts\n')
    panel = hw.create_hardware_panel(editor, [(str(i),'#777777') for i in range(16)])
    panel.resize(550, 170)
    panel.show()
    tree = panel.findChild(QTreeWidget)
    item = tree.topLevelItem(1).child(1).child(1)
    tree.setCurrentItem(item)
    app.processEvents()
    page = panel.findChild(QWidget, 'c64_assembler_character_panel')
    status = page.findChild(QLabel, 'c64_assembler_character_status')
    buttons = page.findChildren(QToolButton)
    assert len(buttons) == 256
    assert all(not b.isEnabled() for b in buttons)
    assert 'nicht verf' in status.text()
    # Retry after installing the ROM, without reopening the document.
    data = bytearray(2048)
    data[8] = 0x80
    data[2047] = 0x01
    path.write_bytes(data)
    tree.setCurrentItem(tree.topLevelItem(2))
    assert page.isHidden()
    tree.setCurrentItem(item)
    app.processEvents()
    grid = page.findChild(QWidget, 'c64_assembler_character_grid').layout()
    assert isinstance(grid, QGridLayout)
    for code in range(256):
        button = grid.itemAtPosition(code//16, code%16).widget()
        assert button.property('screenCode') == code
        assert button.size() == QSize(20,20)
        assert button.iconSize() == QSize(16,16)
        assert button.isEnabled() and not button.icon().isNull()
    button = grid.itemAtPosition(0,1).widget()
    img = button.icon().pixmap(16,16).toImage()
    assert img.pixelColor(0,0).name() == '#ffffff'
    assert img.pixelColor(1,1).name() == '#ffffff'
    assert img.pixelColor(2,0).name() == '#000000'
    button.click()
    assert '$01 / 1' in status.text() and button.isChecked()
    last = grid.itemAtPosition(15,15).widget()
    last.click()
    assert '$FF / 255' in status.text() and last.isChecked() and not button.isChecked()
    assert editor.toPlainText() == 'start:\n    rts\n'
    assert panel.verticalScrollBar().maximum() > 0
    panel.close()
    editor.close()
