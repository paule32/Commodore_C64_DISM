"""Program prolog/epilog helpers and hardware-panel routing (no Qt needed)."""
import ast
import sys
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler


@pytest.mark.parametrize('body, address', [
    ('start:\n    lda #$01\n    sta $0400\n', 0x080d),
    ('* = $0900\nstart:\n    lda #$01\n    sta $0400\n', 0x0900),
    ('!org $c000\nstart:\n    lda #$01\n    sta $0400\n', 0xc000),
    ('BASE = $2000\n.org BASE\nstart:\n    lda #$01\n    sta $0400\n', 0x2000),
    ('; .nostub is just a comment\nstart:\n    lda #$01\n    sta $0400\n', 0x080d),
])
def test_real_basic_stub(assembler, body, address):
    header = hw.program_prolog_source(body)
    source = header + body + hw.program_epilog_source()
    result = assembler(source)
    stub = assembler.__globals__['_basic_sys_stub'](address)
    assert result.load_address == 0x0801
    assert result.entry_address == address
    assert result.has_basic_stub
    assert result.prg[:2] == b'\x01\x08'
    assert result.prg[2:2+len(stub)] == stub
    offset = 2 + address - 0x0801
    assert result.prg[offset:] == bytes.fromhex('a9 01 8d 00 04 60')
    assert hw.program_prolog_source(source) == ''
    assert header.count('.basic') == 1
    assert ('* = $080d' in header) == (address == 0x080d)


def test_existing_entry(assembler):
    body = '* = $0900\n    .byte $ff\n.entry start\nstart: rts\n'
    result = assembler(hw.program_prolog_source(body) + body)
    assert result.entry_address == 0x0901
    assert result.symbols['start'] == 0x0901
    assert result.prg[2:14] == assembler.__globals__['_basic_sys_stub'](0x0901)


@pytest.mark.parametrize('source', ['.basic\n', ' BASIC ; existing\n', 'start: !basic\n'])
def test_existing_stub_not_duplicated(source):
    assert hw.program_prolog_source(source) == ''


@pytest.mark.parametrize('source', ['.nostub\n', '  NOSTUB ; conflict\n', 'foo: !nostub\n', '.basic\n.nostub\n', '* = $0801\n', '.org 2060\n', 'org 0x080a\n'])
def test_conflicting_directives(source):
    with pytest.raises(ValueError):
        hw.program_prolog_source(source)


def test_unchecked_and_exact_epilog():
    assert hw.program_prolog_source('.nostub', False) == ''
    assert hw.program_epilog_source(False) == ''
    assert hw.program_epilog_source() == '    rts\n'


def test_prepend_cursor_and_undo_group(monkeypatch):
    class Cursor:
        Start = 1
        def __init__(self, editor): self.editor=editor; self.pos=len(editor.text); self.ops=[]
        def clearSelection(self): self.ops.append('clear')
        def movePosition(self, where): assert where==self.Start; self.pos=0
        def beginEditBlock(self): self.ops.append('begin')
        def insertText(self, text):
            self.editor.text=self.editor.text[:self.pos]+text+self.editor.text[self.pos:]
            self.pos += len(text); self.ops.append('insert')
        def endEditBlock(self): self.ops.append('end')
    class Editor:
        def __init__(self): self.text='start:\n    rts\n'; self.cursor=Cursor(self); self.ro=False
        def isReadOnly(self): return self.ro
        def toPlainText(self): return self.text
        def textCursor(self): return self.cursor
        def setTextCursor(self, cursor): assert cursor is self.cursor
        def ensureCursorVisible(self): pass
        def setFocus(self): pass
    # Mock only the local QTextCursor import, without probing/installing Qt.
    monkeypatch.setitem(sys.modules, 'PyQt5.QtGui', SimpleNamespace(QTextCursor=Cursor))
    editor=Editor(); original=editor.text
    assert hw.insert_program_prolog(editor)
    assert editor.text == hw.program_prolog_source(original) + original
    assert editor.cursor.ops == ['clear','begin','insert','end']
    assert not hw.insert_program_prolog(editor)
    editor=Editor(); editor.ro=True
    assert not hw.insert_program_prolog(editor)
    assert editor.text == original


def test_epilog_uses_existing_insertion(monkeypatch):
    inserted=[]; editor=object()
    monkeypatch.setattr(hw,'insert_inline_source',lambda e,s: inserted.append((e,s)) or True)
    assert not hw.insert_program_epilog(editor, False)
    assert hw.insert_program_epilog(editor)
    assert inserted==[(editor,'    rts\n')]


def test_panel_wiring_and_dispatch():
    panel=next(n for n in ast.parse(Path(hw.__file__).read_text()).body
               if isinstance(n,ast.FunctionDef) and n.name=='create_hardware_panel')
    source=ast.unparse(panel)
    assert source.index("QTreeWidgetItem(tree, ['Programm'])") < source.index("QTreeWidgetItem(tree, ['Bildschirm'])")
    assert "('Ausdruck', 'Bedingung', 'Schleife')" in source
    assert "QTreeWidgetItem(program, ['Start'])" in source and "QTreeWidgetItem(program, ['Ende'])" in source
    assert "create_program_page('Prolog: ', 'Mit Standard Stub'" in source
    assert "create_program_page('Epilog: ', 'Zur\u00fcck zu BASIC / Prompt'" in source
    assert 'apply_start.clicked.connect(apply_program_start)' in source
    assert 'apply_end.clicked.connect(apply_program_end)' in source
    assert 'check.toggled.connect(button.setEnabled)' in source
    callbacks=[n for n in panel.body if isinstance(n,ast.FunctionDef) and n.name in ('apply_program_start','apply_program_end')]
    selected=[0]; checked=[True,True]; items=[object(),object(),object()]; calls=[]; editor=object()
    ns=dict(tree=SimpleNamespace(currentItem=lambda:items[selected[0]]),program_start_item=items[0],program_end_item=items[1],
            standard_stub=SimpleNamespace(isChecked=lambda:checked[0]),return_to_basic=SimpleNamespace(isChecked=lambda:checked[1]),
            insert_program_prolog=lambda e:calls.append(('start',e)),insert_program_epilog=lambda e:calls.append(('end',e)),editor=editor)
    exec(compile(ast.Module(body=callbacks,type_ignores=[]),'<callbacks>','exec'),ns)
    for index in (0,1,2):
        selected[0]=index
        ns['apply_program_start'](); ns['apply_program_end']()
    assert calls==[('start',editor),('end',editor)]
    checked[:]=[False,False]
    for index in (0,1):
        selected[0]=index
        ns['apply_program_start'](); ns['apply_program_end']()
    assert len(calls)==2
