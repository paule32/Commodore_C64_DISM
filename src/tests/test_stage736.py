"""Stage 736: exercise real save and view-sync methods with actual disk files."""
from types import SimpleNamespace
import random
import pytest
from test_stage731 import methods, Document, Window

SyncLogic = methods('DocumentEditor', '_raw_text_changed', '_hex_data_changed')


class SyncDocument(SyncLogic, Document):
    is_pascal_document = is_c_document = is_lisp_document = is_logo_document = False

    def __init__(self, path, text, encoding='utf-8', newline='\n'):
        super().__init__(path, text, encoding, newline)
        self._assembler_synced_text = text
        self._assembler_hex_edit = None
        self._assembler_hex_mirror_valid = True
        self.page = self.source_page
        self.views = SimpleNamespace(currentWidget=lambda: self.page)
        self.raw_editor.setPlainText = self.set_plain_text
        self.hex_editor.set_read_only = self.set_read_only
        self.hex_read_only = False
        self.invalidations = 0

    def set_plain_text(self, text):
        self.raw_editor.text = text.replace('\r\n', '\n').replace('\r', '\n')
        self.raw_editor.dirty = False
        self._raw_text_changed()

    def set_read_only(self, value):
        self.hex_read_only = bool(value)

    def invalidate_assembly_result(self, reason):
        self.invalidations += 1

    def _invalidate_c64_overlay_cache(self):
        pass

    def edit_text(self, text, dirty=True, notify=True):
        self.raw_editor.text = text
        self.raw_editor.dirty = dirty
        if notify:
            self._raw_text_changed()

    def edit_hex(self, data):
        self.page = self.hex_editor
        self.hex_editor.set_data(data, modified=True)
        self._hex_data_changed()


@pytest.mark.parametrize('modified', [True, False])
@pytest.mark.parametrize('source', ['hex', 'text'])
@pytest.mark.parametrize('preview', [True, False])
def test_old_dirty_hex_never_wins(tmp_path, modified, source, preview):
    path = tmp_path / 'old.asm'; path.write_text('old')
    doc = SyncDocument(path, 'old')
    doc.edit_text('new', dirty=modified, notify=False)
    doc._data_source = source
    doc.hex_editor.set_data(b'old', modified=True)
    if preview:
        doc._hex_build_preview_path = path.with_suffix('.prg')
    w = Window([doc]); w._save_file_contextual()
    assert path.read_text() == 'new'
    assert not doc.is_modified and not w.errors
    w._save_file_contextual()
    assert path.read_text() == 'new'


def test_delayed_hex_notification_cannot_restore_previous_source(tmp_path):
    path = tmp_path / 'test.asm'; path.write_text('old')
    doc = SyncDocument(path, 'old'); doc.edit_text('new')
    doc.hex_editor.set_data(b'old', modified=True)
    doc._hex_data_changed()
    assert doc.raw_editor.toPlainText() == 'new'
    assert doc.hex_editor.data() == b'new'
    Window([doc])._save_file_contextual()
    assert path.read_text() == 'new'


def test_actual_hex_edit_and_rehighlight_keep_exact_bytes(tmp_path):
    path = tmp_path / 'test.asm'; path.write_text('old')
    doc = SyncDocument(path, 'old')
    doc.edit_hex(b'lda #$01\n; \xff')
    assert doc.raw_editor.toPlainText() == 'lda #$01\n; \xff'
    proof = doc._assembler_hex_edit
    doc._raw_text_changed()  # format-only notification, no source change
    assert doc._assembler_hex_edit == proof
    doc.page = doc.source_page
    w = Window([doc]); w._save_file_contextual(); w._save_file_contextual()
    assert path.read_bytes() == b'lda #$01\n; \xff'
    assert not doc.is_modified
    doc.edit_text('lda #$02\n; \xff', dirty=False)
    w._save_file_contextual()
    assert path.read_bytes() == 'lda #$02\n; \xff'.encode('utf-8')
    assert not doc.is_modified and not w.errors


def test_unencodable_text_does_not_fall_back_to_old_bytes(tmp_path):
    path = tmp_path / 'test.asm'; path.write_text('old')
    doc = SyncDocument(path, 'old', encoding='cp1252')
    doc.edit_text('; \u2603', dirty=False)
    assert doc.hex_read_only
    doc.page = doc.hex_editor
    doc.hex_editor.set_data(b'old', modified=True)
    doc._hex_data_changed()
    assert doc.raw_editor.toPlainText() == '; \u2603'
    w = Window([doc]); w._save_file_contextual()
    assert path.read_text() == 'old' and doc.is_modified and w.errors
    doc.page = doc.source_page
    doc.edit_text('; gr\u00fcn', dirty=False)
    assert not doc.hex_read_only
    w._save_file_contextual()
    assert path.read_bytes() == b'; gr\xfcn'


def test_changes_during_write_are_not_marked_saved(tmp_path):
    path = tmp_path / 'test.asm'; path.write_text('old')
    doc = SyncDocument(path, 'old'); doc.edit_text('first')
    w = Window([doc]); write = w._write_editor_bytes_verified
    def interleaved(target, data):
        write(target, data)
        doc.edit_text('second', dirty=False)
    w._write_editor_bytes_verified = interleaved
    assert not w.save_current_document()
    assert path.read_text() == 'first'
    assert doc._saved_assembler_source == 'first'
    assert doc.raw_editor.toPlainText() == 'second' and doc.is_modified
    w._write_editor_bytes_verified = write
    assert w.save_current_document()
    assert path.read_text() == 'second' and not doc.is_modified


def test_100_save_reopen_cycles_with_random_stale_flags(tmp_path):
    rng = random.Random(736)
    path = tmp_path / 'test.asm'; path.write_text('start:\n    rts\n')
    doc = SyncDocument(path, path.read_text())
    w = Window([doc])
    for i in range(100):
        previous = path.read_bytes()
        text = f'start:\n    lda #${i:02x}\n    sta $0400\n    rts\n'
        doc.edit_text(text, dirty=rng.choice([True,False]), notify=rng.choice([True,False]))
        doc.hex_editor.set_data(previous, modified=rng.choice([True,False]))
        doc._data_source = rng.choice(['text','hex'])
        if rng.choice([True,False]):
            doc._hex_data_changed()
        doc.page = rng.choice([doc.source_page, doc.hex_editor])
        if i % 2:
            w._save_file_contextual()
        else:
            assert w.save_current_document()
        assert path.read_bytes() == text.encode('utf-8')
        reopened, _, _, _ = w._decode_text_file(path)
        assert reopened == text and not doc.is_modified
        doc.page = doc.source_page
    assert not w.errors
