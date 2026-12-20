"""C64 keyboard FIFO insertion: actual assembler and bounded CPU simulation."""
import ast
from pathlib import Path
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


def run_buffer(payload, count, limit, status):
    ram = bytearray([0x55]) * 65536
    ram[0xc6], ram[0x289] = count, limit
    ram[0x277:0x281] = bytes(range(10))
    before = ram[:]
    a, x, y, p = 0x87, 0x2a, 0x19, status
    stack = []
    pc = 0
    def nz(value):
        nonlocal p
        p = (p & ~0x82) | (value & 0x80) | (2 if value == 0 else 0)
    def compare(value):
        nonlocal p
        p = (p & ~1) | int(x >= value)
        nz((x-value)&255)
    def fetch():
        nonlocal pc
        v = payload[pc]; pc += 1
        return v
    def addr():
        lo = fetch(); return lo | (fetch() << 8)
    for _ in range(1000):
        op = fetch()
        if op == 0x08: stack.append(p)
        elif op == 0x78: p |= 4
        elif op == 0x48: stack.append(a)
        elif op == 0x8a: a = x; nz(a)
        elif op == 0xa6: x = ram[fetch()]; nz(x)
        elif op == 0xe0: compare(fetch())
        elif op == 0xec: compare(ram[addr()])
        elif op == 0xb0:
            rel = fetch(); rel = rel if rel < 128 else rel-256
            if p & 1: pc += rel
        elif op == 0xa9: a = fetch(); nz(a)
        elif op == 0x9d:
            assert p & 4
            ram[(addr()+x)&65535] = a
        elif op == 0xe6:
            assert p & 4
            pos = fetch(); ram[pos] = (ram[pos]+1)&255; nz(ram[pos])
        elif op == 0x68: a = stack.pop(); nz(a)
        elif op == 0xaa: x = a; nz(x)
        elif op == 0x28: p = stack.pop()
        elif op == 0x60: break
        else: pytest.fail(f'unexpected opcode {op:02x}')
    else: pytest.fail('not terminated')
    assert (a,x,y,p,stack) == (0x87,0x2a,0x19,status,[])
    return before,ram


def test_assemble_all_glyphs_and_bounds(assembler):
    for code in range(128):
        src = hw.keyboard_buffer_source(code)
        payload = assembler('.nostub\n* = $c000\n'+src+'rts\n').prg[2:]
        for count,limit in [(0,10),(1,10),(9,10),(10,10),(11,10),(255,255),(9,255),(10,255),(0,0),(2,2),(1,2)]:
            for status in (0x21,0x24):
                before, after = run_buffer(payload,count,limit,status)
                if count < min(10,limit):
                    before[0x277+count] = hw.screen_code_key_values(code)[0]
                    before[0xc6] += 1
                assert before == after


def test_repeated_fifo_append(assembler):
    source = ''
    for code in (8,1,12,12,15):
        source += hw.keyboard_buffer_source(code,source)
    result=assembler('.nostub\n* = $c000\n'+source+'rts\n')
    assert all(f'buffer_key_{i}_done' in result.symbols for i in range(1,6))
    before, after = run_buffer(result.prg[2:],0,10,0x20)
    before[0xc6]=5; before[0x277:0x27c]=b'HALLO'
    assert before==after
    before,after=run_buffer(result.prg[2:],8,10,0x24)
    before[0xc6]=10; before[0x27f:0x281]=b'HA'
    assert before==after


def test_names_and_mapping():
    assert hw.next_buffer_key_number('jmp BUFFER_KEY_9_DONE',3)==10
    assert hw.next_buffer_key_number('',5)==5
    assert 'lda #$41' in hw.keyboard_buffer_source(1)
    assert 'lda #$40' in hw.keyboard_buffer_source(0)
    assert 'lda #$20' in hw.keyboard_buffer_source(32)
    assert 'lda #$30' in hw.keyboard_buffer_source(48)


@pytest.mark.parametrize('bad',[None,-1,128,255,'A',1.5])
def test_invalid(bad):
    with pytest.raises(ValueError): hw.keyboard_buffer_source(bad)


def test_panel_integration():
    tree=ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    panel=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='create_keyboard_panel')
    s=ast.unparse(panel)
    assert 'create_row(buffer=True)' in s and 'create_row(send=True)' in s
    assert 'keyboard_buffer_source(selected, source, number)' in s
    assert "'Puffer:' if buffer" in s
    assert 'row_index = 2 if buffer else int(send)' in s
    assert 'rows.addWidget(action, row_index, 2)' in s
    assert 'rows.addWidget(arrow, row_index, 3)' in s
    assert 'GLYPH_GAP = 16' in s and 'GLYPH_SIZE = 16' in s
    assert 'next_buffer_number = number + 1' in s


def test_qt_buffer_row():
    # Optional native test for the developer's Qt5 environment.
    import os
    os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication,QPlainTextEdit,QToolButton,QPushButton,QMenu
    app=QApplication.instance() or QApplication([])
    editor=QPlainTextEdit('')
    panel=hw.create_keyboard_panel(editor=editor)
    panel.show(); app.processEvents()
    prefix='c64_assembler_keyboard_'
    action=panel.findChild(QPushButton,prefix+'buffer')
    arrow=panel.findChild(QToolButton,prefix+'buffer_dropdown')
    wait=panel.findChild(QPushButton,prefix+'wait')
    send=panel.findChild(QPushButton,prefix+'send')
    assert not action.isEnabled()
    assert action.width()==wait.width()==send.width()
    arrow.click(); app.processEvents()
    menu=panel.findChild(QMenu,prefix+'buffer_popup')
    assert menu.isVisible()
    assert len(menu.findChildren(QToolButton))==128
    panel.findChild(QToolButton,prefix+'buffer_key_01').click(); app.processEvents()
    assert not menu.isVisible()
    assert action.text()=='$01' and not action.icon().isNull()
    action.click(); action.click()
    assert 'buffer_key_1_done:' in editor.toPlainText()
    assert 'buffer_key_2_done:' in editor.toPlainText()
    assert editor.toPlainText().count('sta $0277,x')==2
    editor.undo()
    assert 'buffer_key_2_done:' not in editor.toPlainText()
    panel.close(); editor.close()
