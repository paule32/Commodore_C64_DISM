"""Independent background, border and foreground palettes and actual 6510 output."""
import ast
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


@pytest.mark.parametrize('color', range(16))
def test_background_color_machine_code(assembler, color):
    source = hw.background_color_source(color)
    assert f'Farbe: {hw.C64_COLOR_NAMES[color]}' in source
    result = assembler('.nostub\n* = $c000\n' + source + 'rts\n')
    assert result.prg == bytes((0, 0xc0, 0xa9, color, 0x8d, 0x21, 0xd0, 0x60))


@pytest.mark.parametrize('color', [-1, 16, 1.5, '5', None])
def test_invalid_background_color(color):
    with pytest.raises(ValueError):
        hw.background_color_source(color)


def panel_ast():
    return next(n for n in ast.parse(Path(hw.__file__).read_text()).body
                if isinstance(n, ast.FunctionDef) and n.name == 'create_hardware_panel')


def test_three_color_callbacks(monkeypatch):
    panel_fn = panel_ast()
    callbacks = [n for n in panel_fn.body if isinstance(n, ast.FunctionDef) and n.name in
                 ('apply_color', 'apply_background_color', 'apply_border_color')]
    fg, bg, border, other = (object() for _ in range(4))
    tree = SimpleNamespace(currentItem=lambda: other)
    editor = SimpleNamespace(toPlainText=lambda: '')
    inserted = []
    monkeypatch.setattr(hw, 'insert_inline_source', lambda e, s: inserted.append((e, s)))
    ns = dict(tree=tree, color_item=fg, background_item=bg, border_item=border, editor=editor,
              buttons=SimpleNamespace(checkedId=lambda: 5),
              background_buttons=SimpleNamespace(checkedId=lambda: 6),
              border_buttons=SimpleNamespace(checkedId=lambda: 14),
              insert_foreground_color=hw.insert_foreground_color,
              insert_background_color=hw.insert_background_color,
              insert_border_color=hw.insert_border_color)
    exec(compile(ast.Module(body=callbacks, type_ignores=[]), '<callbacks>', 'exec'), ns)
    for item in (other, fg, bg, border):
        tree.currentItem = lambda: item
        for callback in callbacks:
            ns[callback.name]()
    assert inserted == [(editor, hw.foreground_color_source(5)),
                        (editor, hw.background_color_source(6)),
                        (editor, hw.border_color_source(14))]
    panel = ast.unparse(panel_fn)
    assert "QTreeWidgetItem(screen, ['Hintergrund'])" in panel
    assert "QTreeWidgetItem(screen, ['Rahmen'])" in panel
    assert 'grid.addWidget(radio, index // 4, index % 4)' in panel
    assert 'selected_color=buttons.checkedId' in panel
    assert 'apply_background.clicked.connect(apply_background_color)' in panel
    assert 'apply_border.clicked.connect(apply_border_color)' in panel


def test_selection_visibility():
    fn = next(n for n in panel_ast().body if isinstance(n, ast.FunctionDef) and n.name == 'selection_changed')
    # Execute real visibility logic, leaving geometry and ROM loading to Qt tests.
    fn.body = fn.body[:next(i for i, n in enumerate(fn.body) if isinstance(n, ast.If))]
    ns = {}
    entries = ['color', 'background', 'border', 'clear', 'character', 'keyboard', 'program_start', 'program_end', 'mode']
    for entry in entries:
        ns[entry + '_item'] = object()
    calls = {}
    for page in ['foreground_page', 'background_page', 'border_page', 'clear_page', 'character_page', 'keyboard_page', 'program_start_page', 'program_end_page', 'mode_page', 'placeholder']:
        ns[page] = SimpleNamespace(setVisible=lambda v, p=page: calls.__setitem__(p, v))
    ns['background_items'] = [object() for _ in range(4)]
    ns['character_background_pages'] = [(SimpleNamespace(setVisible=lambda v, i=i: calls.__setitem__(f'background_{i}', v)), None, None) for i in range(4)]
    exec(compile(ast.Module(body=[fn], type_ignores=[]), '<selection>', 'exec'), ns)
    for entry, page in zip(entries, ['foreground_page','background_page','border_page','clear_page','character_page','keyboard_page','program_start_page','program_end_page','mode_page']):
        ns['selection_changed'](ns[entry + '_item'], None)
        assert [p for p, visible in calls.items() if visible] == [page]
    for i, item in enumerate(ns['background_items']):
        ns['selection_changed'](item, None)
        assert [p for p, visible in calls.items() if visible] == [f'background_{i}']
    ns['selection_changed'](object(), None)
    assert [p for p, visible in calls.items() if visible] == ['placeholder']
