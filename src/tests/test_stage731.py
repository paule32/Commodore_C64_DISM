"""Exercise the actual Stage 731 save routines with real files, without Qt."""
import ast
import os
import re
import tempfile
from pathlib import Path
from typing import Optional, Tuple
from types import SimpleNamespace

import pytest

SOURCE = Path(__file__).with_name('d64_dism.py').read_text(encoding='utf-8')
TREE = ast.parse(re.sub(r'(?m)^(\s*)lazy (from|import)\b', r'\1\2', SOURCE))


def methods(class_name, *names, **env):
    owner = next(n for n in ast.walk(TREE) if isinstance(n, ast.ClassDef) and n.name == class_name)
    body = [n for n in owner.body if isinstance(n, ast.FunctionDef) and n.name in names]
    assert len(body) == len(names)
    cls = ast.ClassDef(name='Logic', bases=[], keywords=[], body=body, decorator_list=[])
    namespace = dict(Path=Path, Optional=Optional, Tuple=Tuple, os=os, tempfile=tempfile, **env)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[cls], type_ignores=[])), '<actual save methods>', 'exec'), namespace)
    return namespace['Logic']


class Editor:
    def __init__(self, text='', dirty=False): self.text, self.dirty = text, dirty
    def toPlainText(self): return self.text
    def document(self): return self
    def isModified(self): return self.dirty
    def setModified(self, value): self.dirty = value
    def isReadOnly(self): return False


class Hex:
    def __init__(self, data): self.buf, self.is_modified = data, False
    def data(self): return self.buf
    def set_data(self, data, *, modified=False): self.buf, self.is_modified = data, modified
    def mark_saved(self): self.is_modified = False


DocLogic = methods('DocumentEditor', 'is_c64_assembler_source', '_assembler_source_differs', 'is_modified', 'source_is_modified', 'text_for_saving', '_assembler_text_is_authoritative', 'data_for_saving', 'mark_saved')


class Document(DocLogic):
    BASIC_EXTENSIONS = {'.bas', '.basic'}
    build_target = 'c64'
    is_assembler_document = True
    binary_disassembly_mode = is_basic_document = is_dbase_document = is_prolog_document = False
    _syncing_views = False
    _hex_build_preview_path = _hex_build_input_bytes = None
    _data_source = 'text'
    def __init__(self, path, text, encoding='utf-8', newline='\n'):
        self.path = path
        self.encoding, self.newline = encoding, newline
        self.raw_editor = Editor(text)
        self.generated_assembly_editor = Editor()
        self.hex_editor = Hex(text.replace('\n', newline).encode(encoding))
        self._saved_assembler_source = text
        self.source_page = object()
        self.views = SimpleNamespace(currentWidget=lambda: self.source_page)
        self.custom_display_name = 'new.asm'
    @property
    def display_name(self): return self.path.name if self.path else self.custom_display_name
    @property
    def effective_suffix(self): return Path(self.display_name).suffix.casefold()
    def source_language(self): return 'assembler'
    def _view_modification_changed(self, value): pass
    def update_syntax_highlighting(self): pass
    def invalidate_assembly_result(self, reason): pass


WindowLogic = methods('ExplorerWindow', '_save_file_contextual', '_explicit_c64_source_save', '_save_editor_document_parts', 'save_all_open_documents', '_save_document', '_write_editor_bytes_verified', '_save_generated_assembly_editor', 'save_current_document', '_decode_text_file', DocumentEditor=Document)


class Window(WindowLogic):
    def __init__(self, docs, selected=None):
        self.docs, self.selected = docs, selected or docs[0]
        self.errors, self.messages, self.logs = [], [], []
        self.current_directory = None
        self.chosen = None
        self.document_tabs = SimpleNamespace(currentWidget=lambda:self.selected, count=lambda:len(docs), widget=lambda i:docs[i], indexOf=lambda d:docs.index(d), setCurrentWidget=self.select)
    def select(self, d): self.selected = d
    def current_document(self): return self.selected
    def _focused_dbase_table_page(self): return None
    def _dbase_module_item_for_document(self, doc): return None
    def _dbase_program_item_for_document(self, doc): return None
    def _find_open_document(self, path): return next((d for d in self.docs if d.path == path), None)
    def _choose_document_filename(self, doc): return self.chosen
    def _apply_document_theme(self, doc): pass
    def _update_document_tab(self, doc): pass
    def _update_editor_status_panels(self): pass
    def _refresh_favorites_menu(self): pass
    def _remember_recent_file(self, path): pass
    def _sync_document_marker_to_project(self, *a, **k): return False
    def _replace_project_marker_file(self, *a, **k): return False
    def _apache_config_editor_is_active(self): return False
    def _windows_resource_editor_is_active(self): return False
    def _e_baukasten_is_active(self): return False
    def _dbase_form_is_active(self): return False
    def statusBar(self): return SimpleNamespace(showMessage=lambda *a:self.messages.append(a[0]))
    def log(self, msg): self.logs.append(msg)
    def show_error(self, *args): self.errors.append(args)


@pytest.mark.parametrize('dirty', [True, False])
@pytest.mark.parametrize('stale_hex', [True, False])
@pytest.mark.parametrize('encoding,newline', [('utf-8','\n'), ('cp1252','\r\n'), ('utf-8-sig','\r\n')])
def test_shared_save_writes_editor_then_reopens(tmp_path, dirty, stale_hex, encoding, newline):
    path = tmp_path / 'demo.asm'
    old = 'start:\n    rts\n'
    new = 'start:\n    lda #$02 ; Größe\n    sta $0400\n    rts\n'
    path.write_bytes(old.replace('\n', newline).encode(encoding))
    d = Document(path, old, encoding, newline)
    d.raw_editor.text, d.raw_editor.dirty = new, dirty
    if stale_hex: d._data_source = 'hex'
    w = Window([d])
    assert d.is_modified
    w._save_file_contextual()  # actual toolbar action's slot
    expected = new.replace('\n', newline).encode(encoding)
    assert path.read_bytes() == expected
    reopened, reopened_encoding, reopened_newline, reopened_raw = w._decode_text_file(path)
    assert reopened.replace(newline, '\n') == new
    assert reopened_encoding == encoding and reopened_newline == newline and reopened_raw == expected
    assert not d.is_modified
    assert d.hex_editor.data() == expected
    assert d._data_source == 'text'
    w._save_file_contextual()  # second save must not resurrect stale HEX
    assert path.read_bytes() == expected
    assert not w.errors
    assert any(str(path) in log for log in w.logs)


def test_explicit_save_clean_active_and_all_dirty_tabs(tmp_path):
    a, b = [Document(tmp_path / name, 'old') for name in ('a.asm','b.asm')]
    a.path.write_text('old'); b.path.write_text('old')
    a.raw_editor.text = a._saved_assembler_source = 'explicit current'
    b.raw_editor.text = 'changed in background'
    w = Window([a,b]); w._save_file_contextual()
    assert a.path.read_text() == 'explicit current'
    assert b.path.read_text() == 'changed in background'
    assert w.selected is a


def test_new_source_and_cancel(tmp_path):
    d = Document(None, 'start:\n    rts\n')
    w = Window([d]); w._save_file_contextual()
    assert d.path is None
    w.chosen = tmp_path / 'new.asm'; w._save_file_contextual()
    assert d.path == w.chosen and d.path.read_text() == d.raw_editor.text


def test_write_failure_keeps_dirty_and_original(tmp_path, monkeypatch):
    path = tmp_path / 'test.asm'; path.write_text('old')
    d = Document(path, 'old'); d.raw_editor.text = 'new'
    w = Window([d])
    def fail(*args): raise OSError('write failed')
    monkeypatch.setattr(os, 'replace', fail)
    w._save_file_contextual()
    assert path.read_text() == 'old' and d.is_modified and w.errors
    assert not list(tmp_path.glob('*.tmp'))


def test_hex_edits_remain_exact(tmp_path):
    path = tmp_path / 'test.asm'; path.write_text('old')
    d = Document(path, 'old'); d.raw_editor.text = 'hex mirror'; d._data_source = 'hex'
    d.hex_editor.set_data(b'hex mirror\xff', modified=True)
    d._assembler_hex_edit = (d.raw_editor.toPlainText(), d.hex_editor.data())
    w = Window([d]); w._save_file_contextual(); w._save_file_contextual()
    assert path.read_bytes() == b'hex mirror\xff' and not d.is_modified


def test_build_preview_never_saved_as_source(tmp_path):
    path = tmp_path / 'test.asm'; path.write_text('old')
    d = Document(path, 'old'); d.raw_editor.text = 'new'; d._hex_build_preview_path = tmp_path / 'test.prg'
    d.hex_editor.set_data(b'\x01\x08\x60')
    w = Window([d]); w._save_file_contextual()
    assert path.read_text() == 'new' and d.hex_editor.data() == b'\x01\x08\x60'


def test_disassembly_not_forced(tmp_path):
    path = tmp_path / 'test.prg'; path.write_bytes(b'\x01\x08\x60')
    d = Document(path, 'disassembly'); d.binary_disassembly_mode = True; d._data_source = 'hex'
    d.hex_editor.set_data(path.read_bytes()); d.raw_editor.text = 'synthetic listing'
    w = Window([d]); w._save_file_contextual()
    assert path.read_bytes() == b'\x01\x08\x60' and not w.errors


def test_shortcut_and_toolbar_share_slot():
    assert 'self.save_file_action.setShortcut(QKeySequence.Save)' in SOURCE
    assert 'self.save_file_action.triggered.connect(self._save_file_contextual)' in SOURCE
    assert 'self.toolbar.addAction(self.save_file_action)' in SOURCE
    assert 'self._explicit_c64_source_save(active)' in SOURCE
    assert 'if event.type() == QEvent.KeyPress and not event.isAutoRepeat():\n                        self._save_file_contextual()' in SOURCE


def test_direct_save_current_document(tmp_path):
    path = tmp_path / 'current.a65'; path.write_text('old')
    d = Document(path, 'old'); d.raw_editor.text = 'lda #$01'
    w = Window([d]); assert w.save_current_document()
    assert path.read_text() == 'lda #$01'


def test_qt_shortcut_and_toolbar_real_events(tmp_path):
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtCore import QEvent, Qt
    from PyQt5.QtGui import QKeySequence
    from PyQt5.QtTest import QTest
    from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QPlainTextEdit, QVBoxLayout, QPushButton, QAction
    app = QApplication.instance() or QApplication([])
    EventLogic = methods('ExplorerWindow', 'eventFilter', QEvent=QEvent, Qt=Qt, QWidget=QWidget)
    # Invoke the extracted real filter for the scoped Ctrl+S events only;
    # unrelated events are handled by Qt (the rest of the IDE is not loaded).
    class NativeWindow(QMainWindow):
        _explicit_c64_source_save = staticmethod(Window._explicit_c64_source_save)
        def __init__(self, doc):
            super().__init__()
            self.logic = Window([doc])
            self.document_tabs = self.logic.document_tabs
            self.selected = doc
        def _save_file_contextual(self):
            self.logic._save_file_contextual()
        def eventFilter(self, watched, event):
            if (event.type() in (QEvent.ShortcutOverride, QEvent.KeyPress)
                    and event.key() == Qt.Key_S and event.modifiers() == Qt.ControlModifier
                    and isinstance(watched, QWidget) and watched.window() is self
                    and (watched is self.selected.source_page or self.selected.source_page.isAncestorOf(watched))):
                return EventLogic.eventFilter(self, watched, event)
            return QMainWindow.eventFilter(self, watched, event)
    path = tmp_path / 'native.asm'; path.write_text('old')
    d = Document(path, 'old')
    w = NativeWindow(d)
    page = QWidget(w); d.source_page = page
    layout = QVBoxLayout(page); d.raw_editor = QPlainTextEdit('old', page); layout.addWidget(d.raw_editor)
    panel_button = QPushButton('Glyph', page); layout.addWidget(panel_button)
    w.setCentralWidget(page)
    toolbar = w.addToolBar('File')
    action = QAction('Save', w); action.setShortcut(QKeySequence.Save)
    action.triggered.connect(w._save_file_contextual); toolbar.addAction(action)
    app.installEventFilter(w)
    try:
        w.show(); w.activateWindow(); app.processEvents()
        d.raw_editor.setPlainText('keyboard'); d.raw_editor.setFocus(); app.processEvents()
        QTest.keyClick(d.raw_editor, Qt.Key_S, Qt.ControlModifier); app.processEvents()
        assert path.read_text() == 'keyboard'
        d.raw_editor.setPlainText('panel keyboard'); panel_button.setFocus()
        QTest.keyClick(panel_button, Qt.Key_S, Qt.ControlModifier); app.processEvents()
        assert path.read_text() == 'panel keyboard'
        d.raw_editor.setPlainText('toolbar')
        QTest.mouseClick(toolbar.widgetForAction(action), Qt.LeftButton); app.processEvents()
        assert path.read_text() == 'toolbar'
    finally:
        app.removeEventFilter(w); w.close()
