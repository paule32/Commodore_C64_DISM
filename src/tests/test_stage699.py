# -*- coding: utf-8 -*-
"""Project tree -> real click handler -> shared deferred splash, without Qt."""
import ast
import copy
from pathlib import Path
from types import SimpleNamespace

import pytest
from test_stage614 import FUNCS, FakeTreeItem, FakeDocument, Qt

NAMES = ('_on_project_c64_leaf_clicked', '_on_project_item_double_clicked',
         'open_project_item', '_open_dbase_module_leaf_with_prelude',
         'run_with_operation_prelude')


def make_host():
    calls, queue = [], []

    class Prelude:
        def __init__(self, parent, title, message, *, dark):
            calls.append(('create', title, message))
        def show(self): calls.append(('show',))
        def hide(self): calls.append(('hide',))
        def deleteLater(self): calls.append(('delete',))

    env = dict(Path=Path, QTreeWidgetItem=FakeTreeItem, DocumentEditor=FakeDocument,
               Qt=SimpleNamespace(UserRole=Qt.UserRole, ShiftModifier=1, ControlModifier=2),
               QApplication=SimpleNamespace(keyboardModifiers=lambda: 0),
               QTimer=SimpleNamespace(singleShot=lambda delay, fn: queue.append((delay, fn))),
               D64OperationPreludeDialog=Prelude)
    methods = [copy.deepcopy(FUNCS[name]) for name in NAMES]
    for node in ast.walk(ast.Module(body=methods, type_ignores=[])):
        if isinstance(node, ast.Name) and node.id.startswith('PROJECT_NODE_'):
            env[node.id] = node.id
    env['PROJECT_NODE_DBASE_FILE'] = 'dbase_file'
    cls = ast.ClassDef(name='Logic', bases=[], keywords=[], body=methods, decorator_list=[])
    exec(compile(ast.fix_missing_locations(ast.Module(body=[cls], type_ignores=[])),
                 '<stage699>', 'exec'), env)
    host = env['Logic']()
    host._project_item_kind = lambda item: item.data(0, Qt.UserRole + 303)
    host._hide_turbo_help_for_project_leaf = lambda item: True
    host._is_unsaved_c64_project_leaf = lambda item: False
    host._is_unsaved_dbase_module_leaf = lambda item: False
    host._confirm_pending_dbase_module_before_other_action = lambda item: True
    host.statusBar = lambda: SimpleNamespace(showMessage=lambda *args: calls.append(('status', *args)))
    host.show_error = lambda *args: calls.append(('error', *args))
    doc = FakeDocument('correct dBASE tab')
    doc.language_override = 'dbase'
    host.current_document = lambda: doc
    host._project_activate_document_tab = lambda value: calls.append(('focus', value))
    def open_document(path, **kwargs):
        calls.append(('open', path, kwargs))
        return True
    host.open_document = open_document
    # Path-only lookup may find a C64 tab; shared helper must not use it.
    host._find_open_document = lambda path: pytest.fail('Ambiguous path-only lookup')
    return host, calls, queue, doc


def leaf_for(path, role):
    item = FakeTreeItem(labels=[path.name])
    for offset, value in ((301, 'dbase'), (302, str(path)), (303, 'dbase_file'), (306, role)):
        item.setData(0, Qt.UserRole + offset, value)
    return item


@pytest.mark.parametrize('role', ['programs', 'modules'])
def test_single_click_shows_before_loading_and_hides_after_focus(tmp_path, role):
    path = tmp_path / 'Funktionen.prg'; path.write_text('WRITE "Hallo"\n')
    host, calls, queue, doc = make_host()
    item = leaf_for(path, role)
    host._on_project_c64_leaf_clicked(item)
    assert calls == [('create', 'dBASE-Editor', f'{path.name} wird geladen …'), ('show',)]
    assert len(queue) == 1 and queue[0][0] == 40
    # A second click and the double-click signal must not queue a second load.
    host._on_project_c64_leaf_clicked(item)
    host._on_project_item_double_clicked(item)
    assert len(queue) == 1
    queue.pop(0)[1]()
    assert calls[2:4] == [('open', path, {'language_override': 'dbase'}), ('focus', doc)]
    assert calls[-1][0] == 'status' and host._operation_prelude is not None
    assert len(queue) == 1 and queue[0][0] == 40
    queue.pop(0)[1]()
    assert calls[-2:] == [('hide',), ('delete',)]
    assert host._operation_prelude is None and not host._operation_prelude_executing
    # A subsequent click, including an already opened editor, still gets a splash.
    host._on_project_c64_leaf_clicked(item)
    assert calls[-1] == ('show',) and len(queue) == 1


@pytest.mark.parametrize('failure', ['false', 'exception', 'wrong_tab'])
def test_program_load_failure_releases_splash(tmp_path, failure):
    path = tmp_path / 'Fehler.prg'; path.write_text('test')
    host, calls, queue, doc = make_host()
    def fail(*args, **kwargs):
        if failure == 'exception': raise OSError('test')
        if failure == 'wrong_tab': doc.is_dbase_document = False; return True
        return False
    host.open_document = fail
    host._on_project_c64_leaf_clicked(leaf_for(path, 'programs'))
    queue.pop(0)[1]()
    assert ('hide',) in calls and ('delete',) in calls
    assert not queue and host._operation_prelude is None
    assert not any(c[0] == 'focus' for c in calls)
    if failure == 'exception': assert calls[-1] == ('error', 'Vorgang fehlgeschlagen', 'test')


def test_missing_program_does_not_open_splash(tmp_path):
    host, calls, queue, doc = make_host()
    host._on_project_c64_leaf_clicked(leaf_for(tmp_path / 'missing.prg', 'programs'))
    assert len(calls) == 1 and calls[0][0] == 'error' and not queue


def test_cancelled_pending_module_does_not_open_program(tmp_path):
    path = tmp_path / 'App.prg'; path.write_text('test')
    host, calls, queue, doc = make_host()
    host._confirm_pending_dbase_module_before_other_action = lambda item: False
    host._on_project_c64_leaf_clicked(leaf_for(path, 'programs'))
    assert not calls and not queue
