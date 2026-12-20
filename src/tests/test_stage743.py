"""Text-screen fill: actual 6510 assembler, memory boundaries and GUI wiring."""
import ast
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


def execute(assembler, source):
    payload = assembler('.nostub\n* = $c000\n' + source + 'rts\n').prg[2:]
    ram = bytearray([0x55]) * 65536
    ram[0xc000:0xc000+len(payload)] = payload
    pc = 0xc000
    a = x = 0
    written = set()
    for _ in range(4000):
        op = ram[pc]; pc += 1
        if op == 0xa9: a = ram[pc]; pc += 1
        elif op == 0xa2: x = ram[pc]; pc += 1
        elif op == 0x9d:
            address = ((ram[pc] | (ram[pc+1] << 8)) + x) & 0xffff
            pc += 2; ram[address] = a; written.add(address)
        elif op == 0xe8: x = (x + 1) & 255
        elif op == 0xd0:
            offset = int.from_bytes(ram[pc:pc+1], 'little', signed=True); pc += 1
            if x: pc += offset
        elif op == 0x60: break
        else: pytest.fail(f'unexpected opcode {op:02x}')
    else: pytest.fail('loop failed to terminate')
    return ram, written


@pytest.mark.parametrize('code,color', [(1,None),(0,None),(32,None),(255,None),
    (None,0),(None,5),(None,15),(1,5),(0,0),(255,15)])
def test_fill_actual_machine_code(assembler, code, color):
    source = hw.fill_screen_source(code, color)
    assert source.startswith('; --------\n')
    ram, written = execute(assembler, source)
    expected = set()
    if code is not None:
        expected.update(range(0x0400, 0x07e8))
        assert 'fill_screen_1:' in source
        assert ram[0x0400:0x07e8] == bytes([code])*1000
    if color is not None:
        expected.update(range(0xd800, 0xdbe8))
        assert 'fill_color_1:' in source
        assert ram[0xd800:0xdbe8] == bytes([color])*1000
    assert written == expected
    assert ram[0x07e8:0x0800] == bytes([0x55])*24
    assert ram[0xdbe8:0xdc00] == bytes([0x55])*24
    assert ram[0xd020] == ram[0xd021] == 0x55


@pytest.mark.parametrize('code,color', [(-1,None),(256,None),(1.5,None),(None,-1),(None,16),(None,'5')])
def test_invalid(code,color):
    with pytest.raises(ValueError): hw.fill_screen_source(code,color)


def test_labels_and_empty(assembler):
    first = hw.fill_screen_source(1,5)
    second = hw.fill_screen_source(None,6,first.upper())
    third = hw.fill_screen_source(2,None,first+second)
    assert 'fill_color_2:' in second and 'fill_screen_3:' in third
    assert hw.next_fill_screen_number('FILL_SCREEN_17:') == 18
    assert hw.next_fill_screen_number('', 9) == 9
    assert hw.fill_screen_source() == ''
    result = assembler('.nostub\n* = $c000\n' + first + second + third + 'rts\n')
    assert {'fill_screen_1','fill_color_1','fill_color_2','fill_screen_3'} <= result.symbols.keys()


def test_all_immediate_values():
    for code in range(256):
        assert f'lda #${code:02x}' in hw.fill_screen_source(code)
    for color in range(16):
        assert f'lda #${color:02x}' in hw.fill_screen_source(None,color)


def test_apply_callback(monkeypatch):
    panel = next(n for n in ast.parse(Path(hw.__file__).read_text()).body
                 if isinstance(n,ast.FunctionDef) and n.name=='create_hardware_panel')
    fn = next(n for n in panel.body if isinstance(n,ast.FunctionDef) and n.name=='apply_fill_screen')
    wrapper = ast.parse('def build():\n    fill_minimum = 1\n    return apply_fill_screen\n')
    wrapper.body[0].body.insert(1, fn)
    ast.fix_missing_locations(wrapper)
    item = object()
    state = [True, True]
    sources = []
    editor = SimpleNamespace(toPlainText=lambda: '')
    monkeypatch.setattr(hw,'insert_inline_source',lambda e,s: sources.append(s) or True)
    ns = dict(tree=SimpleNamespace(currentItem=lambda:item), clear_item=item,
              clear_character=SimpleNamespace(isChecked=lambda:state[0]),
              clear_color=SimpleNamespace(isChecked=lambda:state[1]),
              character_page=SimpleNamespace(selected_screen_code=lambda:1),
              buttons=SimpleNamespace(checkedId=lambda:5),editor=editor,
              next_fill_screen_number=hw.next_fill_screen_number,insert_fill_screen=hw.insert_fill_screen)
    exec(compile(wrapper,'<callback>','exec'),ns)
    apply = ns['build']()
    apply(); state[:]=[False,True]; apply(); state[:]=[False,False]; apply()
    state[:]=[True,False]; apply()
    assert len(sources)==3
    assert 'fill_screen_1:' in sources[0] and 'fill_color_1:' in sources[0]
    assert 'fill_color_2:' in sources[1] and 'fill_screen_' not in sources[1]
    assert 'fill_screen_3:' in sources[2] and 'fill_color_' not in sources[2]
    source=ast.unparse(panel)
    assert 'QTreeWidgetItem(screen, [\'Löschen\'])' in source
    assert 'QGroupBox(\'Textbildschirm: \', clear_page)' in source
    assert 'apply_clear.clicked.connect(apply_fill_screen)' in source


def test_dark_theme_rule():
    source=Path('d64_dism.py').read_text(encoding='utf-8')
    dark=source.split('def _dark_application_stylesheet(self)',1)[1].split('def _message_box_palette',1)[0]
    assert 'QWidget#c64_assembler_hardware_properties QGroupBox::title,' in dark
    assert 'QGroupBox#dbase_program_file_info_group::title {\n    color: #ffffff;' in dark
    assert 'application.setStyleSheet(self.light_application_stylesheet)' in source
