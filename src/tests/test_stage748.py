"""ECM background selection per character, with independent foreground colors."""
import ast
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw
from test_stage726 import assembler
from test_stage746 import execute, PREFIX


def test_exact_o_example():
    expected = hw.character_background_color_source(1, 0) + '\n' + hw.FOREGROUND_ADD_COLOR_COMMENT + (
        '    lda #$4f    ; Buchstabe: O\n'
        '    sta $0400   ; Position:  0\n\n'
        '    lda #$07    ; Farbe:     gelb\n'
        '    sta $d800   ; Position:  0\n')
    assert hw.foreground_character_source(15, 0x400, 7, 1, 0) == expected
    assert 'lda #$0f    ; Buchstabe: O' in hw.foreground_character_source(15, 0x400, 7)


@pytest.mark.parametrize('index', range(4))
def test_all_ecm_glyphs_assembled(assembler, index):
    for glyph in range(64):
        offset = 0x400 + glyph*999//63
        fg = glyph % 16
        bg = (glyph + index) % 16
        code = glyph | (index << 6)
        addr = 0xd800 + offset - 0x400
        for color in (None, fg):
            source = hw.foreground_character_source(glyph, offset, color, index, bg)
            payload = assembler(PREFIX + source + 'rts\n').prg[2:]
            expected = bytes([0xa9,bg,0x8d,0x21+index,0xd0,0xa9,code,0x8d,offset&255,offset>>8])
            if color is not None:
                expected += bytes([0xa9,fg,0x8d,addr&255,addr>>8])
            assert payload == expected + b'\x60'
            initial = {r: 12 for r in range(0xd020,0xd025)}
            initial.update({0xd011:0x5b,0xd016:8,offset:32,addr:14})
            values,writes = execute(payload, initial)
            initial.update({0xd021+index:bg,offset:code})
            if color is not None: initial[addr]=fg
            assert values == initial
            assert writes == [0xd021+index,offset] + ([addr] if color is not None else [])


@pytest.mark.parametrize('glyph,index,bg',[(64,0,0),(255,3,15),(15,-1,0),(15,4,0),(15,1,16),(15,1,-1),(15,None,0),(15,1,None)])
def test_invalid_ecm(glyph,index,bg):
    with pytest.raises(ValueError):
        hw.foreground_character_source(glyph,0x400,7,index,bg)


def test_callback_and_layout(monkeypatch):
    tree = ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    panel = next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='create_character_panel')
    fn = next(n for n in panel.body if isinstance(n,ast.FunctionDef) and n.name=='apply_character')
    editor = object(); inserted=[]; fg=[True]; bg=[False]; index=[1]; glyph=[15]; colors=[6,0,5,7]
    monkeypatch.setattr(hw,'insert_inline_source',lambda e,s: inserted.append((e,s)) or True)
    ns=dict(loaded=True,group=SimpleNamespace(checkedId=lambda:glyph[0]),editor=editor,
            selected_color=lambda:7,add_color=SimpleNamespace(isChecked=lambda:fg[0]),
            add_background=SimpleNamespace(isChecked=lambda:bg[0]),
            background_index=SimpleNamespace(currentIndex=lambda:index[0]),
            selected_background_color=lambda i:colors[i],offset=SimpleNamespace(value=lambda:0x400),
            insert_foreground_character=hw.insert_foreground_character)
    exec(compile(ast.Module(body=[fn],type_ignores=[]),'<callback>','exec'),ns)
    for fg[0] in (False,True):
        for bg[0] in (False,True):
            for index[0] in range(4):
                ns['apply_character']()
                expected=hw.foreground_character_source(15,0x400,7 if fg[0] else None,
                    index[0] if bg[0] else None,colors[index[0]] if bg[0] else None)
                assert inserted[-1] == (editor,expected)
    colors[3]=2; ns['apply_character']()
    assert inserted[-1][1] == hw.foreground_character_source(15,0x400,7,3,2)
    glyph[0]=65; count=len(inserted); ns['apply_character'](); assert len(inserted)==count
    text=ast.unparse(panel)
    assert text.index('control_layout.addWidget(add_color)') < text.index('control_layout.addWidget(add_background)') < text.index('control_layout.addWidget(background_index)')
    assert 'background_index.setEnabled(False)' in text
    assert 'background_index.setEnabled(active)' in text
    assert 'add_background.toggled.connect(refresh_background)' in text
    assert 'group.button(code).setEnabled(loaded and (not active or code < 64))' in text
    assert 'selected_background_color=lambda index: character_background_pages[index][1].checkedId()' in ast.unparse(tree)


def test_qt_background_controls_and_undo():
    import os
    os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
    from PyQt5.QtWidgets import QApplication,QPlainTextEdit,QTreeWidget,QRadioButton,QToolButton,QPushButton,QCheckBox,QComboBox
    app=QApplication.instance() or QApplication([])
    editor=QPlainTextEdit('rts\n')
    panel=hw.create_hardware_panel(editor,[(n,'#777777') for n in hw.C64_COLOR_NAMES]); panel.show(); app.processEvents()
    tree=panel.findChild(QTreeWidget); screen=tree.topLevelItem(1)
    tree.setCurrentItem(screen.child(2).child(1))
    panel.findChild(QRadioButton,'c64_assembler_background_1_color_0').click()
    tree.setCurrentItem(screen.child(1).child(0))
    panel.findChild(QRadioButton,'c64_assembler_color_7').click()
    tree.setCurrentItem(screen.child(1).child(1))
    p='c64_assembler_character_'
    fg=panel.findChild(QCheckBox,p+'add_color'); bg=panel.findChild(QCheckBox,p+'add_background')
    combo=panel.findChild(QComboBox,p+'background_index'); apply=panel.findChild(QPushButton,p+'set')
    assert not bg.isChecked() and not combo.isEnabled()
    assert [combo.itemText(i) for i in range(4)] == ['Farbe 0: ($D021)','Farbe 1 ($D022)','Farbe 2 ($D023)','Farbe 3 ($D024)']
    invalid=panel.findChild(QToolButton,p+'40'); invalid.click(); bg.setChecked(True)
    assert combo.isEnabled() and not invalid.isEnabled() and not apply.isEnabled()
    fg.setChecked(True); combo.setCurrentIndex(1)
    panel.findChild(QToolButton,p+'0f').click(); assert apply.isEnabled()
    apply.click(); assert editor.toPlainText()==hw.foreground_character_source(15,0x400,7,1,0)+'rts\n'
    editor.undo(); assert editor.toPlainText()=='rts\n'
    bg.setChecked(False); assert not combo.isEnabled() and invalid.isEnabled()
    panel.close(); editor.close()
