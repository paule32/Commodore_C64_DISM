"""VIC-II border color: source, actual assembler, and hardware panel wiring."""
import ast
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


@pytest.mark.parametrize('color', range(16))
def test_border_color_machine_code(assembler, color):
    source = hw.border_color_source(color)
    assert f'Farbe: {hw.C64_COLOR_NAMES[color]}' in source
    program = assembler('.nostub\n* = $c000\n' + source + 'rts\n')
    # LDA immediate, STA absolute $D020, RTS; no other writes.
    assert program.prg == bytes((0x00, 0xc0, 0xa9, color, 0x8d, 0x20, 0xd0, 0x60))


@pytest.mark.parametrize('color', [-1, 16, 1.5, '5', None])
def test_invalid_border_color(color):
    with pytest.raises(ValueError):
        hw.border_color_source(color)


def test_callback_dispatch_and_independent_selection(monkeypatch):
    tree_ast = ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    panel_fn = next(n for n in tree_ast.body if isinstance(n, ast.FunctionDef) and n.name == 'create_hardware_panel')
    callbacks = [n for n in panel_fn.body if isinstance(n, ast.FunctionDef) and n.name in ('apply_color', 'apply_border_color')]
    fg_item, bg_item = object(), object()
    tree = SimpleNamespace(currentItem=lambda: bg_item)
    editor = SimpleNamespace(toPlainText=lambda: '')
    inserted = []
    monkeypatch.setattr(hw, 'insert_inline_source', lambda e, s: inserted.append((e, s)))
    namespace = dict(tree=tree, color_item=fg_item, border_item=bg_item, editor=editor,
                     buttons=SimpleNamespace(checkedId=lambda: 5), border_buttons=SimpleNamespace(checkedId=lambda: 6),
                     insert_foreground_color=hw.insert_foreground_color, insert_border_color=hw.insert_border_color)
    exec(compile(ast.Module(body=callbacks, type_ignores=[]), '<callbacks>', 'exec'), namespace)
    namespace['apply_color']()
    namespace['apply_border_color']()
    assert inserted == [(editor, hw.border_color_source(6))]
    tree.currentItem = lambda: fg_item
    namespace['apply_border_color']()
    namespace['apply_color']()
    assert inserted[-1] == (editor, hw.foreground_color_source(5))
    assert len(inserted) == 2
    panel = ast.unparse(panel_fn)
    assert 'selected_color=buttons.checkedId' in panel
    assert 'border_page.setVisible(border)' in panel
    assert 'apply_border.clicked.connect(apply_border_color)' in panel


def test_qt_border_palette_and_undo():
    import os
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication, QPlainTextEdit, QTreeWidget, QRadioButton, QPushButton, QGroupBox
    app = QApplication.instance() or QApplication([])
    editor = QPlainTextEdit('rts\n')
    panel = hw.create_hardware_panel(editor, [(n, '#777777') for n in hw.C64_COLOR_NAMES])
    panel.show(); app.processEvents()
    tree = panel.findChild(QTreeWidget)
    screen = tree.topLevelItem(1)
    foreground = screen.child(1).child(0)
    background = screen.child(3)
    fg = panel.findChild(QGroupBox, 'c64_assembler_foreground_colors')
    bg = panel.findChild(QGroupBox, 'c64_assembler_border_colors')
    assert len(fg.findChildren(QRadioButton)) == len(bg.findChildren(QRadioButton)) == 16
    panel.findChild(QRadioButton, 'c64_assembler_color_5').click()
    tree.setCurrentItem(background)
    assert bg.isVisible() and not fg.isVisible()
    panel.findChild(QRadioButton, 'c64_assembler_border_color_6').click()
    apply = panel.findChild(QPushButton, 'c64_assembler_border_set')
    apply.click()
    assert editor.toPlainText() == hw.border_color_source(6) + 'rts\n'
    editor.undo()
    assert editor.toPlainText() == 'rts\n'
    tree.setCurrentItem(foreground)
    assert fg.isVisible() and not bg.isVisible()
    assert panel.findChild(QRadioButton, 'c64_assembler_color_5').isChecked()
    tree.setCurrentItem(background)
    assert panel.findChild(QRadioButton, 'c64_assembler_border_color_6').isChecked()
    editor.setReadOnly(True)
    apply.click()
    assert editor.toPlainText() == 'rts\n'
    panel.close(); editor.close()
