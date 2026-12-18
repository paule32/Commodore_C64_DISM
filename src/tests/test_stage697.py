# -*- coding: utf-8 -*-
"""Stage 697: test the real extracted IDE methods without Windows/Qt."""
import ast
import copy
import configparser
import json
import os
from pathlib import Path
from types import SimpleNamespace
from test_stage614 import FakeHost, FakeDocument, FakeTreeItem, Qt, FUNCS, SOURCE, extract_class


def select(host, leaf, state=Qt.Checked):
    leaf.setCheckState(0, state)
    host._dbase_module_checkbox_changed(leaf)


def test_pending_modules_are_exclusive_and_never_create_files(tmp_path):
    host = FakeHost(tmp_path)
    first = host._new_unsaved_dbase_module()
    second = host._new_unsaved_dbase_module()
    a, b = host.group.child(0), host.group.child(1)
    assert all(x.flags() & Qt.ItemIsUserCheckable for x in (a,b))
    assert a.font(0).bold and b.font(0).bold
    assert host._dbase_module_start_item() is None
    select(host, a)
    assert host._dbase_module_start_item() is a
    assert not host._dbase_module_start_allows_document(second)
    select(host, b)
    assert a.checkState(0) == Qt.Unchecked
    assert host._dbase_module_start_item() is b
    assert not host._dbase_module_start_allows_document(first)
    assert host._dbase_module_start_allows_document(second)
    select(host, b, Qt.Unchecked)
    assert host._dbase_module_start_item() is None
    assert host._dbase_module_start_allows_document(first)
    assert not list(tmp_path.glob('*.prg'))


def test_cancel_then_success_preserves_checkbox_and_assignment(tmp_path):
    host = FakeHost(tmp_path)
    doc = host._new_unsaved_dbase_module(); leaf = host.group.child(0)
    select(host, leaf)
    assert not host._save_document(doc, save_as=True)
    assert leaf.font(0).bold and doc._dbase_module_needs_save_as
    assert leaf.checkState(0) == Qt.Checked and not list(tmp_path.iterdir())
    host.chosen_path = tmp_path / 'app.prg'
    assert host._save_document(doc, save_as=False)
    assert leaf.text(0) == 'app.prg' and leaf.data(0, Qt.UserRole+302) == str(host.chosen_path)
    assert not leaf.font(0).bold and not doc._dbase_module_needs_save_as
    assert leaf.checkState(0) == Qt.Checked
    assert host.chosen_path.read_text() == doc.content
    host.chosen_path = tmp_path / 'renamed.prg'
    assert host._save_document(doc, save_as=True)
    assert leaf.text(0) == 'renamed.prg' and leaf.checkState(0) == Qt.Checked
    assert leaf.data(0, Qt.UserRole+302) == str(host.chosen_path)


def test_write_failure_does_not_clear_pending_flag(tmp_path):
    host = FakeHost(tmp_path); doc = host._new_unsaved_dbase_module()
    leaf = host.group.child(0); select(host,leaf)
    host.chosen_path = tmp_path / 'failed.prg'
    def fail(*args): raise OSError('test write failure')
    host._write_editor_bytes_verified = fail
    assert not host._save_document(doc, save_as=True)
    assert doc.path is None and doc._dbase_module_needs_save_as
    assert leaf.text(0) == 'unbenannt.prg' and leaf.checkState(0) == Qt.Checked
    assert leaf.font(0).bold and not host.chosen_path.exists()


def test_init_restore_does_not_override_first_selection(tmp_path):
    host = FakeHost(tmp_path)
    a,b = FakeTreeItem(host.group,['a.prg']), FakeTreeItem(host.group,['b.prg'])
    host._init_dbase_module_checkbox(a,start=True)
    host._init_dbase_module_checkbox(b,start=True)
    assert a.checkState(0) == Qt.Checked and b.checkState(0) == Qt.Unchecked
    assert not getattr(host,'project_modified',False)


def loop_code(name):
    node = FUNCS[name]
    loop = next(n for n in ast.walk(node) if isinstance(n,ast.For)
                and isinstance(n.iter,ast.Name) and n.iter.id == 'PROJECT_DBASE_GROUPS')
    # Run the actual relevant serialization loop, not a reimplementation.
    return compile(ast.fix_missing_locations(ast.Module(body=[copy.deepcopy(loop)], type_ignores=[])), '<module-loop>', 'exec')


def test_project_roundtrip_and_no_phantom_path(tmp_path):
    key = '__dbase_modules__'; section = 'Category.dbase.modules'
    host = FakeHost(tmp_path)
    a = host._new_unsaved_dbase_module(); host.chosen_path=tmp_path/'A.prg'
    assert host._save_document(a,save_as=True)
    b = host._new_unsaved_dbase_module(); host.chosen_path=tmp_path/'B.prg'
    assert host._save_document(b,save_as=True)
    c = host._new_unsaved_dbase_module()
    select(host,host.group.child(1))
    env = dict(PROJECT_DBASE_GROUPS=[('modules','Module',('.prg',),key)], PROJECT_DBASE_SECTIONS={key:section},
               PROJECT_NODE_DBASE_FILE='dbase_file', Qt=Qt, Path=Path, os=os, self=host, entries={key:[]}, json=json,
               project_path=tmp_path/'demo.pro', _dbase_start_written=False, _dbase_start_loaded=False)
    for name in ('_parse_project_bool','_project_storage_path','_project_loaded_path'):
        exec(compile(ast.fix_missing_locations(ast.Module(body=[copy.deepcopy(FUNCS[name])],type_ignores=[])), '<helper>', 'exec'), env)
    exec(loop_code('collect_project_entries'),env)
    assert [r['title'] for r in env['entries'][key]] == ['A.prg','B.prg']
    assert [r['start'] for r in env['entries'][key]] == ['false','true']
    parser = configparser.ConfigParser(interpolation=None); parser.optionxform=str; env['parser']=parser
    exec(loop_code('format_project_ini'),env)
    assert json.loads(parser[section]['Item0002']) == {'title':'B.prg','path':'B.prg','start':True}
    env['entries']={key:[]}; exec(loop_code('parse_project_ini'),env)
    assert [r['start'] for r in env['entries'][key]] == ['false','true']
    assert env['entries'][key][1]['path'] == str(tmp_path/'B.prg')
    # Legacy project entries without a start attribute are valid.
    parser[section]['Item0001']=json.dumps({'title':'A.prg','path':'A.prg'})
    env.update(entries={key:[]},_dbase_start_loaded=False)
    exec(loop_code('parse_project_ini'),env)
    assert env['entries'][key][0]['start']=='false'
    # An unsaved checked leaf is not serialized as a phantom path.
    select(host,host.group.child(2)); env['entries']={key:[]}
    exec(loop_code('collect_project_entries'),env)
    assert all(r['start']=='false' for r in env['entries'][key]) and len(env['entries'][key])==2
    assert c.path is None


def test_open_module_uses_existing_prelude_and_dbase_text_mode(tmp_path):
    host = FakeHost(tmp_path); doc = FakeDocument('A.prg'); doc.language_override='dbase'
    path=tmp_path/'A.prg'; calls=[]
    host.open_document=lambda path, **kw: calls.append(('open',path,kw)) or True
    host.current_document=lambda:doc
    host._project_activate_document_tab=lambda doc:calls.append(('focus',doc))
    def prelude(title,message,operation):
        calls.append(('show',title,message)); result=operation(); calls.append(('hide',)); return result
    host.run_with_operation_prelude=prelude
    method=extract_class('_open_dbase_module_leaf_with_prelude')._open_dbase_module_leaf_with_prelude
    assert method(host,None,path)
    assert [c[0] for c in calls]==['show','open','focus','hide']
    assert calls[1][2]=={'language_override':'dbase'}
    host.open_document=lambda *args,**kw:False; calls.clear()
    assert not method(host,None,path)
    assert [c[0] for c in calls]==['show','hide']


def test_duplicate_create_action_no_longer_writes_module():
    func=FUNCS['_new_dbase_project_file']
    first=func.body[1]
    assert isinstance(first,ast.If) and isinstance(first.test, ast.Compare) and first.test.comparators[0].value == "modules"
    assert '_new_unsaved_dbase_module()' in ast.unparse(first)
