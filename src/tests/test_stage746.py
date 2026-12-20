"""VIC-II modes and ECM palette: real assembler, byte-level simulation, panel wiring."""
import ast
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler

EXPECTED = (
    ('Standard Character', 0x00, 0x00),
    ('Extended Background Color', 0x40, 0x00),
    ('Multicolor Character', 0x00, 0x10),
    ('Standard Bitmap', 0x20, 0x00),
    ('Multicolor Bitmap', 0x20, 0x10),
)
PREFIX = '.nostub\n* = $c000\n'


def execute(payload, registers):
    """Interpret the real assembled instructions, using register readback values."""
    pc = a = 0
    values = dict(registers)
    writes = []
    while pc < len(payload):
        op = payload[pc]; pc += 1
        if op in (0xad, 0x8d):
            addr = int.from_bytes(payload[pc:pc+2], 'little'); pc += 2
            if op == 0xad: a = values[addr]
            else: values[addr] = a; writes.append(addr)
        elif op in (0xa9, 0x29, 0x09):
            val = payload[pc]; pc += 1
            if op == 0xa9: a = val
            elif op == 0x29: a &= val
            else: a |= val
        elif op == 0x60:
            assert pc == len(payload)
            return values, writes
        else: pytest.fail(f'unexpected opcode {op:02x}')
    pytest.fail('missing RTS')


@pytest.mark.parametrize('mode', range(5))
def test_modes(assembler, mode):
    name, bits11, bits16 = EXPECTED[mode]
    assert hw.SCREEN_MODES[mode][:3] == EXPECTED[mode]
    source = hw.screen_mode_source(mode)
    assert source.startswith(f'; --------\n; C64-Bildschirmmodus: {name}.\n')
    assert source.count('; --------\n') == 2
    payload = assembler(PREFIX + source + 'rts\n').prg[2:]
    # All readable register byte combinations, including every initial mode.
    for old11 in range(256):
        for old16 in range(256):
            values, writes = execute(payload, {0xd011: old11, 0xd016: old16})
            assert writes == [0xd011, 0xd016]
            assert values == {0xd011: (old11 & 0x9f) | bits11,
                              0xd016: (old16 & 0xef) | bits16}


@pytest.mark.parametrize('index', range(4))
@pytest.mark.parametrize('color', range(16))
def test_ecm_colors(assembler, index, color):
    source = hw.character_background_color_source(index, color)
    assert source.startswith(f'; --------\n; C64-Hintergrundfarbe {index} fuer Zeichen setzen.\n')
    assert f'Index {index} ({index:02b})' in source
    assert source.count('; --------\n') == 2
    payload = assembler(PREFIX + source + 'rts\n').prg[2:]
    assert payload == bytes([0xa9, color, 0x8d, 0x21 + index, 0xd0, 0x60])
    initial = {addr: 8 for addr in range(0xd020, 0xd025)}
    values, writes = execute(payload, initial)
    assert writes == [0xd021 + index]
    initial[0xd021 + index] = color
    assert values == initial


@pytest.mark.parametrize('mode', [-1, 5, '0', None, True, 1.5])
def test_invalid_mode(mode):
    with pytest.raises(ValueError): hw.screen_mode_source(mode)


@pytest.mark.parametrize('index,color', [(-1, 1), (4, 1), (0, -1), (0, 16), ('1', 1), (1, None), (True, 1), (1, False)])
def test_invalid_color(index, color):
    with pytest.raises(ValueError): hw.character_background_color_source(index, color)


def test_callbacks(monkeypatch):
    panel = next(n for n in ast.parse(Path(hw.__file__).read_text()).body
                 if isinstance(n, ast.FunctionDef) and n.name == 'create_hardware_panel')
    names = ('apply_screen_mode', 'apply_character_background')
    callbacks = [n for n in panel.body if isinstance(n, ast.FunctionDef) and n.name in names]
    items = [object() for _ in range(4)]; mode_item = object(); selected = [None]
    colors = [2, 5, 6, 14]; editor = object(); inserted = []
    monkeypatch.setattr(hw, 'insert_inline_source', lambda e, s: inserted.append((e, s)) or True)
    ns = dict(tree=SimpleNamespace(currentItem=lambda: selected[0]), mode_item=mode_item,
              mode_buttons=SimpleNamespace(checkedId=lambda: 3), background_items=items,
              character_background_pages=[(None, SimpleNamespace(checkedId=lambda i=i: colors[i]), None) for i in range(4)],
              editor=editor, insert_screen_mode=hw.insert_screen_mode,
              insert_character_background_color=hw.insert_character_background_color)
    exec(compile(ast.Module(body=callbacks, type_ignores=[]), '<callbacks>', 'exec'), ns)
    for item in [None, mode_item, *items]:
        selected[0] = item
        ns['apply_screen_mode']()
        for i in range(4): ns['apply_character_background'](i)
    assert inserted == [(editor, hw.screen_mode_source(3))] + [(editor, hw.character_background_color_source(i,c)) for i,c in enumerate(colors)]
    text = ast.unparse(panel)
    assert "QTreeWidgetItem(screen, ['Modus'])" in text
    assert "QTreeWidgetItem(background_item, [f'Farbe {index}']) for index in range(4)" in text
    assert "QGroupBox('Mode: ', mode_page)" in text
    assert 'enumerate(SCREEN_MODES)' in text
    assert 'mode_buttons.setExclusive(True)' in text
    assert 'mode_buttons.button(0).setChecked(True)' in text
    assert 'apply_mode.clicked.connect(apply_screen_mode)' in text
    assert 'index=index: apply_character_background(index)' in text
    assert 'Hintergrund-Farbe {index} für Zeichen' in text
    assert 'background_zero_buttons = character_background_pages[0][1]' in text
    assert 'main_radio.toggled.connect' in text and 'zero_radio.toggled.connect' in text


def test_qt_mode_and_background_panels():
    import os
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    from PyQt5.QtWidgets import QApplication, QPlainTextEdit, QTreeWidget, QRadioButton, QPushButton, QGroupBox
    app = QApplication.instance() or QApplication([])
    editor = QPlainTextEdit('rts\n')
    panel = hw.create_hardware_panel(editor, [(n, '#777777') for n in hw.C64_COLOR_NAMES])
    panel.resize(900, 600); panel.show(); app.processEvents()
    screen = panel.findChild(QTreeWidget).topLevelItem(1)
    tree = panel.findChild(QTreeWidget)
    mode, background = screen.child(0), screen.child(2)
    assert [mode.text(0), background.text(0)] == ['Modus', 'Hintergrund']
    tree.setCurrentItem(mode)
    group = panel.findChild(QGroupBox, 'c64_assembler_mode_group')
    assert group.isVisible() and group.title() == 'Mode: '
    assert [r.text() for r in group.findChildren(QRadioButton)] == [x[0] for x in EXPECTED]
    panel.findChild(QRadioButton, 'c64_assembler_mode_1').click()
    panel.findChild(QPushButton, 'c64_assembler_mode_set').click()
    assert editor.toPlainText() == hw.screen_mode_source(1) + 'rts\n'
    editor.undo()
    for i in range(4):
        item = background.child(i); assert item.text(0) == f'Farbe {i}'
        tree.setCurrentItem(item)
        prefix = f'c64_assembler_background_{i}'
        group = panel.findChild(QGroupBox, prefix + '_colors')
        assert group.isVisible() and group.title() == f'Hintergrund-Farbe {i} für Zeichen'
        assert group.layout().rowCount() == group.layout().columnCount() == 4
        assert len(group.findChildren(QRadioButton)) == 16
        panel.findChild(QRadioButton, prefix + f'_color_{i+5}').click()
        panel.findChild(QPushButton, prefix + '_set').click()
        assert editor.toPlainText() == hw.character_background_color_source(i, i+5) + 'rts\n'
        editor.undo()
    tree.setCurrentItem(background)
    assert panel.findChild(QRadioButton, 'c64_assembler_background_color_5').isChecked()
    panel.findChild(QRadioButton, 'c64_assembler_background_color_14').click()
    tree.setCurrentItem(background.child(0))
    assert panel.findChild(QRadioButton, 'c64_assembler_background_0_color_14').isChecked()
    for i in range(1,4): assert panel.findChild(QRadioButton, f'c64_assembler_background_{i}_color_{i+5}').isChecked()
    panel.close(); editor.close()
