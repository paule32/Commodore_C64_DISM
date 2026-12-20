"""C64 editor hardware panel and actual internal assembler regression."""
import ast
import re
import os
import sys
import types
from dataclasses import dataclass
from pathlib import Path
from typing import *
import pytest
from c64_assembler_hardware import foreground_color_source, create_hardware_panel

SOURCE = Path(__file__).with_name('d64_dism.py').read_text(encoding='utf-8')

@pytest.fixture(scope='module')
def assembler():
    # The IDE needs Qt; load the actual assembler declarations unchanged.
    tree = ast.parse(re.sub(r'(?m)^(\s*)lazy (from|import)\b', r'\1\2', SOURCE))
    start = next(n.lineno for n in tree.body if isinstance(n, ast.ClassDef) and n.name == 'AssemblerError')
    end = next(n.end_lineno for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'assemble_mos6510_source')
    names = {'MOS6510_OPCODES', 'MOS6510_MODE_SIZE', '_ASSEMBLER_SYMBOL', '_ASSEMBLER_BRANCHES', '_ASSEMBLER_BRANCH_INVERSE', '_ASSEMBLER_DIRECTIVE_ALIASES'}
    nodes = []
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        if start <= node.lineno <= end or any(isinstance(t, ast.Name) and t.id in names for t in targets):
            nodes.append(node)
    mod = types.ModuleType('_stage726_assembler')
    sys.modules[mod.__name__] = mod
    mod.__dict__.update({k:v for k,v in globals().items() if not k.startswith('__')})
    exec(compile(ast.Module(body=nodes,type_ignores=[]), '<real MOS6510 assembler>', 'exec'), mod.__dict__)
    return mod.assemble_mos6510_source

@pytest.mark.parametrize('color', range(16))
def test_assemble_and_execute_color_loop(assembler, color):
    code = foreground_color_source(color)
    program = assembler('.nostub\n* = $c000\n' + code + '    rts\n')
    payload = program.prg[2:]
    assert program.load_address == 0xc000
    assert payload == bytes.fromhex(f'a9 {color:02x} a2 00 9d 00 d8 9d 00 d9 9d 00 da 9d e8 da e8 d0 f1 60')
    # Execute just the six opcodes of this real assembled machine-code snippet.
    ram = bytearray([0x55]) * 65536
    ram[0xc000:0xc000+len(payload)] = payload
    pc = 0xc000
    a = x = 0
    written = set()
    for _ in range(1600):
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
    assert written == set(range(0xd800,0xdbe8))
    assert ram[0xd800:0xdbe8] == bytes([color])*1000
    assert ram[0x0400:0x0800] == bytes([0x55])*1024
    assert ram[0xd7ff] == ram[0xdbe8] == 0x55


def test_repeated_insertion(assembler):
    first = foreground_color_source(0)
    second = foreground_color_source(1, first.upper())
    third = foreground_color_source(2, first + second)
    program = assembler('.nostub\n* = $c000\n'+first+second+third+'rts\n')
    assert {'init_foreground_color', 'init_foreground_color_2', 'init_foreground_color_3'} <= program.symbols.keys()
    assert len(program.prg) == 60


@pytest.mark.parametrize('value', [-1, 16, 1.5, '7'])
def test_invalid_color(value):
    with pytest.raises(ValueError): foreground_color_source(value)


def test_integration():
    assert 'self.c64_assembler_splitter = QSplitter(Qt.Vertical, self.basic_editor_splitter)' in SOURCE
    assert 'self.c64_assembler_splitter.addWidget(self.raw_editor_container)' in SOURCE
    assert 'self.basic_editor_splitter.addWidget(self.c64_assembler_splitter)' in SOURCE
    assert 'self.basic_editor_splitter.addWidget(self.basic_screen_keyboard_scroll)' in SOURCE
    assert 'self._update_c64_assembler_hardware()' in SOURCE
    assert 'self.is_assembler_document and self.build_target == "c64"' in SOURCE
    assert 'and not self.binary_disassembly_mode' in SOURCE
    assert 'self.raw_editor, C64_CHARACTER_PALETTE,' in SOURCE


def test_qt_panel():
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication, QPlainTextEdit, QTreeWidget, QRadioButton, QPushButton, QGroupBox, QSplitter
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QTextCursor
    app = QApplication.instance() or QApplication([])
    editor = QPlainTextEdit('.nostub\n* = $c000\nrts')
    cursor = editor.textCursor(); cursor.movePosition(QTextCursor.End); cursor.movePosition(QTextCursor.StartOfBlock); editor.setTextCursor(cursor)
    panel = create_hardware_panel(editor, [(str(i),'#777777') for i in range(16)])
    panel.resize(800, 280); panel.show(); app.processEvents()
    tree = panel.findChild(QTreeWidget)
    assert [tree.topLevelItem(i).text(0) for i in range(tree.topLevelItemCount())] == ['Programm','Bildschirm','Tastatur','Maus','Diskette','Kasette','Speicher']
    assert panel.findChild(QSplitter).orientation() == Qt.Horizontal
    foreground_group = panel.findChild(QGroupBox, "c64_assembler_foreground_colors")
    radios = foreground_group.findChildren(QRadioButton); assert len(radios) == 16
    panel.findChild(QRadioButton,'c64_assembler_color_7').click()
    button = panel.findChild(QPushButton,'c64_assembler_foreground_set'); button.click()
    assert 'lda #$07' in editor.toPlainText() and editor.toPlainText().endswith('rts')
    editor.undo(); assert editor.toPlainText() == '.nostub\n* = $c000\nrts'
    tree.setCurrentItem(tree.topLevelItem(2)); assert not foreground_group.isVisible() and not button.isVisible()
    tree.setCurrentItem(tree.topLevelItem(1).child(1).child(0)); assert button.isVisible()
    editor.setReadOnly(True); button.click(); assert editor.toPlainText() == '.nostub\n* = $c000\nrts'
    panel.close(); editor.close()
