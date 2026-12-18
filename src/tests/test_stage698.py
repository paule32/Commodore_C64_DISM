# -*- coding: utf-8 -*-
"""Stage 698: Programme Save As, real IDE methods with Qt-independent doubles."""
import ast
import copy
import configparser
import json
import os
import __future__
from pathlib import Path
from types import SimpleNamespace

import pytest
from test_stage614 import FakeHost, FakeDocument, FakeTreeItem, Qt, FUNCS
from test_stage697 import loop_code


def new_host(tmp_path):
    host = FakeHost(tmp_path)
    host.programs = FakeTreeItem(labels=['Programme'])
    host.project_dbase_group_nodes['programs'] = host.programs
    host.current_project_path = tmp_path / 'demo.pro'
    return host


def program(host, path, title=None):
    path.write_text('original', encoding='utf-8')
    leaf = FakeTreeItem(host.programs, [title or path.name])
    for offset, value in [(301, 'dbase'), (302, str(path)), (303, 'dbase_file'), (306, 'programs')]:
        leaf.setData(0, Qt.UserRole + offset, value)
    doc = FakeDocument(path.name)
    doc.path = path
    doc.language_override = 'dbase'
    doc.custom_display_name = None
    host._documents.append(doc)
    return doc, leaf


def test_save_as_updates_correct_leaf_even_with_other_selected(tmp_path):
    host = new_host(tmp_path)
    doc, leaf = program(host, tmp_path / 'unbenannt.prg')
    other, other_leaf = program(host, tmp_path / 'unbenannt_1.prg')
    module = host._new_unsaved_dbase_module()
    module_leaf = host.group.child(0)
    module_leaf.setCheckState(0, Qt.Checked)
    host._dbase_module_checkbox_changed(module_leaf)
    host.project_tree.setCurrentItem(other_leaf)
    old_key = host._project_named_leaf_key(leaf)
    host._named_project_assignments[old_key] = 'dbase|library'
    host.chosen_path = tmp_path / 'Functions.prg'
    assert host._save_document(doc, save_as=True)
    assert host.chosen_path.read_text() == doc.content
    assert leaf.text(0) == 'Functions.prg'
    assert leaf.data(0, Qt.UserRole + 302) == str(host.chosen_path)
    assert leaf._tooltip == str(host.chosen_path)
    assert doc.display_name == 'Functions.prg' and doc.saved
    assert not leaf.flags() & Qt.ItemIsUserCheckable
    assert host.programs.childCount() == 2
    assert other_leaf.text(0) == 'unbenannt_1.prg' and other.path.name == other_leaf.text(0)
    assert module.path is None and module_leaf.checkState(0) == Qt.Checked
    assert host.project_tree.current is other_leaf
    assert host._named_project_assignments[host._project_named_leaf_key(leaf)] == 'dbase|library'
    assert old_key not in host._named_project_assignments
    assert host.project_saves == 1 and host.refreshed
    assert (tmp_path / 'unbenannt.prg').read_text() == 'original'


@pytest.mark.parametrize('failure', ['cancel', 'write', 'duplicate', 'extension'])
def test_unsuccessful_save_does_not_rename_or_change_assignment(tmp_path, failure):
    host = new_host(tmp_path)
    doc, leaf = program(host, tmp_path / 'unbenannt.prg')
    old = doc.path; key = host._project_named_leaf_key(leaf)
    host._named_project_assignments[key] = 'dbase|program'
    host.chosen_path = tmp_path / 'new.prg'
    if failure == 'cancel': host.chosen_path = None
    elif failure == 'write':
        def fail(*args): raise OSError('disk error')
        host._write_editor_bytes_verified = fail
    elif failure == 'duplicate':
        host.chosen_path = tmp_path / 'existing.prg'
        program(host, host.chosen_path)
    elif failure == 'extension': host.chosen_path = tmp_path / 'new.txt'
    assert not host._save_document(doc, save_as=True)
    assert doc.path == old and leaf.text(0) == old.name
    assert leaf.data(0, Qt.UserRole + 302) == str(old)
    assert host._named_project_assignments == {key: 'dbase|program'}
    assert host.project_saves == 0 and old.read_text() == 'original'
    if failure == 'duplicate': assert host.chosen_path.read_text() == 'original'


def test_save_as_persists_programme_title_and_relative_path(tmp_path):
    host = new_host(tmp_path)
    doc, leaf = program(host, tmp_path / 'unbenannt.prg')
    dest = tmp_path / 'src'; dest.mkdir()
    host.chosen_path = dest / 'Main.prg'
    assert host._save_document(doc, save_as=True)
    env = dict(PROJECT_DBASE_GROUPS=[('programs','Programme',('.prg',),'dbase')],
               PROJECT_CATEGORIES=[('dbase','dBASE Programme',('.prg',))],
               PROJECT_NODE_DBASE_FILE='dbase_file', Qt=Qt, Path=Path, os=os,
               self=host, entries={'dbase':[]}, json=json, project_path=host.current_project_path)
    for name in ('_project_storage_path','_project_loaded_path'):
        exec(compile(ast.fix_missing_locations(ast.Module(body=[copy.deepcopy(FUNCS[name])],type_ignores=[])), '<helper>', 'exec'), env)
    exec(loop_code('collect_project_entries'), env)
    assert env['entries']['dbase'] == [{'title':'Main.prg','path':str(host.chosen_path)}]
    parser = configparser.ConfigParser(interpolation=None); parser.optionxform = str
    env['parser'] = parser
    for name in ('format_project_ini','parse_project_ini'):
        node = next(n for n in ast.walk(FUNCS[name]) if isinstance(n,ast.For)
                    and isinstance(n.iter,ast.Name) and n.iter.id == 'PROJECT_CATEGORIES')
        exec(compile(ast.fix_missing_locations(ast.Module(body=[copy.deepcopy(node)],type_ignores=[])), '<categories>', 'exec'), env)
        if name == 'format_project_ini':
            payload = json.loads(parser['Category.dbase']['Item0001'])
            assert payload['title'] == 'Main.prg' and Path(payload['path']) == Path('src/Main.prg')
            env['entries'] = {'dbase':[]}
    assert env['entries']['dbase'] == [{'title':'Main.prg','path':str(host.chosen_path)}]


def test_save_as_same_path_updates_alias_but_normal_save_does_not(tmp_path):
    host = new_host(tmp_path)
    doc, leaf = program(host, tmp_path / 'actual.prg', 'Alias')
    assert host._save_document(doc, save_as=False)
    assert leaf.text(0) == 'Alias' and host.project_saves == 0
    host.chosen_path = doc.path
    assert host._save_document(doc, save_as=True)
    assert leaf.text(0) == 'actual.prg' and host.project_saves == 1


def test_programme_dialog_appends_prg_and_keeps_cancel(tmp_path):
    host = new_host(tmp_path)
    doc, leaf = program(host, tmp_path / 'unbenannt.prg')
    dialog = SimpleNamespace()
    calls = []
    dialog.getSaveFileName = lambda *args: (calls.append(args) or (str(tmp_path/'NeueDatei'), ''))
    env = dict(Path=Path, QFileDialog=dialog)
    node = ast.Module(body=[copy.deepcopy(FUNCS['_choose_document_filename'])], type_ignores=[])
    exec(compile(ast.fix_missing_locations(node), '<dialog>', 'exec', flags=__future__.annotations.compiler_flag), env)
    choose = env['_choose_document_filename']
    assert choose(host, doc) == tmp_path/'NeueDatei.prg'
    assert calls[0][3] == 'dBASE-Programm (*.prg)'
    dialog.getSaveFileName = lambda *args: ('','')
    assert choose(host, doc) is None
    dialog.getSaveFileName = lambda *args: (str(tmp_path/'bad.txt'),'')
    assert choose(host, doc) is None and host.errors


def test_same_source_in_both_groups_keeps_start_checkbox(tmp_path):
    host = new_host(tmp_path)
    doc, leaf = program(host, tmp_path/'shared.prg')
    module = FakeTreeItem(host.group, ['shared.prg'])
    for offset, val in [(301,'dbase'),(302,str(doc.path)),(303,'dbase_file'),(306,'modules')]:
        module.setData(0,Qt.UserRole+offset,val)
    host._init_dbase_module_checkbox(module, start=True)
    host.chosen_path = tmp_path/'renamed.prg'
    assert host._save_document(doc, save_as=True)
    assert module.text(0) == leaf.text(0) == 'renamed.prg'
    assert module.checkState(0) == Qt.Checked
    assert host.project_saves == 1
