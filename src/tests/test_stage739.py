"""Regression: explanatory Add Color comment without changing instructions."""
import ast
from pathlib import Path
import c64_assembler_hardware as hw
from test_stage726 import assembler


def test_add_color_header():
    header = hw.FOREGROUND_ADD_COLOR_COMMENT
    assert header.startswith('; --------\n') and header.endswith('; --------\n')
    assert all(line.startswith(';') for line in header.splitlines())
    assert '$0400' in header and '$D800' in header and 'Y * 40 + X' in header
    for code in range(256):
        for color in range(16):
            source = hw.foreground_character_source(code, 0x400+code, color)
            assert source.startswith(header) and source.count(header) == 1
            assert f'lda #${color:02x}    ; Farbe:' in source
        assert not hw.foreground_character_source(code, 0x400+code).startswith(header)


def test_add_color_machine_code_unchanged(assembler):
    for code, address, color in [(1,0x400,5),(0,0x428,0),(255,0x7e7,15),(129,0x4d2,7)]:
        source = hw.foreground_character_source(code,address,color)
        prefix = '.nostub\n* = $c000\n'
        stripped = source.removeprefix(hw.FOREGROUND_ADD_COLOR_COMMENT)
        assert assembler(prefix+source+'rts\n').prg == assembler(prefix+stripped+'rts\n').prg


def test_panel_passes_selected_color_and_inserts_full_source(monkeypatch):
    # Verify the actual callback's wiring without constructing Qt widgets.
    tree = ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    fn = next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name == 'apply_character')
    from types import SimpleNamespace
    editor = object()
    inserted = []
    monkeypatch.setattr(hw,'insert_inline_source',lambda e,s: inserted.append((e,s)))
    ns = dict(loaded=True,group=SimpleNamespace(checkedId=lambda:1),editor=editor,
              selected_color=lambda:5,add_color=SimpleNamespace(isChecked=lambda:True),
              add_background=SimpleNamespace(isChecked=lambda:False),
              offset=SimpleNamespace(value=lambda:0x400),insert_foreground_character=hw.insert_foreground_character)
    exec(compile(ast.Module(body=[fn],type_ignores=[]),'<callback>','exec'),ns)
    ns['apply_character']()
    assert inserted == [(editor, hw.foreground_character_source(1,0x400,5))]
    assert inserted[0][1].startswith(hw.FOREGROUND_ADD_COLOR_COMMENT)
    ns['add_color'].isChecked=lambda:False
    ns['apply_character']()
    assert inserted[-1] == (editor,hw.foreground_character_source(1,0x400))
