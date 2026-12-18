# -*- coding: utf-8 -*-
"""Stage 710: program metadata, click routing and read-only dock layout."""
import ast
import copy
import os
from pathlib import Path
from types import SimpleNamespace

import pytest
from dbase_program_file_information import (
    read_program_file_information, source_statistics, decode_program_source,
)
from test_stage614 import FUNCS, FakeTreeItem, Qt
from test_stage699 import make_host
from test_stage698 import new_host, program


@pytest.mark.parametrize('text,expected', [
    ('', (0, 0, 0, 0)), ('\n', (1, 0, 0, 0)),
    ('CLASS T\r\n  PROCEDURE P()\r\n  RETURN\r\nENDCLASS\r\n', (4,1,0,1)),
    ('function f()\rreturn 1', (2,0,1,0)),
    ('// CLASS Nope\n** PROCEDURE Nope\n&& FUNCTION Nope\n* CLASS Nope\n'
     '/*\n CLASS Nope\n*/\nCLASS T\n  PUBLIC PROCEDURE P()\n'
     '  ? "// FUNCTION Nope"\n  ? \'/*\'\n  RETURN\nENDCLASS\n'
     'FUNCTION f()\nRETURN 1\n', (15,1,1,1)),
    ('/* comment */ PROCEDURE test()\n/* incomplete\nFUNCTION no()', (3,1,0,0)),
    ('? "CLASS T"\n? "quote "" //"\nCLASS Good', (3,0,0,1)),
    ('PROCEDURE test(**args)\nFUNCTION f()\n', (2,1,1,0)),
])
def test_source_statistics(text, expected):
    assert source_statistics(text) == expected


@pytest.mark.parametrize('encoding', ['utf-8-sig','cp1252','utf-16'])
def test_encoding(encoding):
    text = 'FUNCTION Gruss()\r\nRETURN "Grüße"\r\n'
    assert decode_program_source(text.encode(encoding)) == text


def test_metadata_actual_saved_file(tmp_path):
    path = tmp_path / 'App.prg'
    raw = 'CLASS Test\nPROCEDURE Hi()\nRETURN\nENDCLASS\n'.encode()
    path.write_bytes(raw)
    if os.name != 'nt':
        path.chmod(0o640)
    before = path.stat()
    info = read_program_file_information('alias', str(path))
    assert info.title == 'App.prg' and info.path == str(path.absolute())
    assert info.size == f'{len(raw)} Bytes'
    assert (info.lines, info.procedures, info.functions, info.classes) == ('4','1','0','1')
    assert info.modified != '—' and info.created != '—' and not info.error
    if os.name != 'nt':
        assert 'Lesen: Ja' in info.rights and 'Schreiben: Ja' in info.rights
        assert 'Ausführen: Nein' in info.rights
        if not hasattr(before, 'st_birthtime'):
            assert info.created == 'Nicht verfügbar'
    assert path.read_bytes() == raw and path.stat().st_mtime_ns == before.st_mtime_ns


def test_missing_unsaved_and_directory(tmp_path):
    missing = tmp_path / 'missing.prg'
    for title, path in [('missing', str(missing)), ('unsaved', ''), ('dir', str(tmp_path))]:
        info = read_program_file_information(title, path)
        assert info.error and info.size == '—' and info.lines == '—'
    assert not missing.exists()


def test_unreadable_source_preserves_metadata(tmp_path, monkeypatch):
    path = tmp_path / 'App.prg'; path.write_bytes(b'123')
    def fail(self): raise PermissionError('test')
    monkeypatch.setattr(Path, 'read_bytes', fail)
    info = read_program_file_information('App.prg', str(path))
    assert info.size == '3 Bytes' and info.error and info.lines == '—'


def group_item(role):
    item = FakeTreeItem(labels=[role])
    item.setData(0, Qt.UserRole+303, 'PROJECT_NODE_DBASE_GROUP')
    item.setData(0, Qt.UserRole+306, role)
    return item


@pytest.mark.parametrize('role', ['programs','modules','forms'])
def test_single_click_only_programme_group(role):
    host, calls, queue, doc = make_host()
    item = group_item(role)
    host.show_dbase_program_file_information = lambda: calls.append('fileinfo')
    host._on_project_c64_leaf_clicked(item)
    assert calls == (['fileinfo'] if role == 'programs' else [])
    if role == 'programs':
        host._on_project_item_double_clicked(item)
        assert calls == ['fileinfo'] and item._expanded
    assert not queue


def extract_methods(names, env):
    node = ast.ClassDef(name='Logic', bases=[], keywords=[],
                        body=[copy.deepcopy(FUNCS[name]) for name in names], decorator_list=[])
    exec(compile(ast.fix_missing_locations(ast.Module(body=[node],type_ignores=[])), '<stage710>', 'exec'), env)
    return env['Logic']


def test_only_current_programme_children(tmp_path):
    logic = extract_methods(['_dbase_program_file_information_entries'], dict(Qt=Qt, PROJECT_NODE_DBASE_FILE='dbase_file'))()
    logic._project_item_kind = lambda x: x.data(0, Qt.UserRole+303)
    root = group_item('programs'); modules = group_item('modules')
    logic.project_dbase_group_nodes = {'programs': root, 'modules': modules}
    for parent, name, kind in [(root,'A.prg','dbase_file'),(root,'B.prg','dbase_file'),(root,'not_file','other'),(modules,'M.prg','dbase_file')]:
        item = FakeTreeItem(parent,[name]); item.setData(0, Qt.UserRole+303, kind)
        item.setData(0, Qt.UserRole+302, str(tmp_path/name))
    assert logic._dbase_program_file_information_entries() == [(n,str(tmp_path/n)) for n in ('A.prg','B.prg')]
    logic.project_dbase_group_nodes = {}
    assert logic._dbase_program_file_information_entries() == []


def test_successful_save_schedules_refresh(tmp_path):
    host = new_host(tmp_path)
    doc, item = program(host, tmp_path/'App.prg')
    calls=[]
    host._dbase_program_file_info_timer = SimpleNamespace(start=lambda: calls.append('refresh'))
    assert host._save_document(doc, save_as=False)
    assert calls == ['refresh']
    host.chosen_path = None
    assert not host._save_document(doc, save_as=True)
    assert calls == ['refresh']


# Execute the actual widget construction methods against Qt-independent doubles.
class Signal:
    def __init__(self): self.callbacks=[]
    def connect(self, fn): self.callbacks.append(fn)
    def emit(self,*args):
        for fn in self.callbacks: fn(*args)


class Widget:
    def __init__(self,*args):
        self.args=args; self.settings={}; self.visible=False; self.visibilityChanged=Signal()
        self.content=None; self.deleted=False
        self.dockLocationChanged=Signal(); self.topLevelChanged=Signal()
    def __getattr__(self,key):
        if key.startswith('set'):
            return lambda *v: self.settings.update({key:v})
        raise AttributeError(key)
    def show(self): self.visible=True; self.visibilityChanged.emit(True)
    def raise_(self): pass
    def isVisible(self): return self.visible
    def isHidden(self): return not self.visible
    def isFloating(self): return False
    def width(self): return 300
    def toggleViewAction(self): return 'toggle'
    def setWidget(self,w): self.content=w
    def takeWidget(self): old=self.content; self.content=None; return old
    def verticalScrollBar(self): return self
    def value(self): return 12
    def deleteLater(self): self.deleted=True
    def addItems(self,items): self.items=items
    def fontMetrics(self): return SimpleNamespace(lineSpacing=lambda:15)
    def sizeHintForRow(self,row): return 20
    def frameWidth(self): return 1


class Layout(Widget):
    def __init__(self,parent): super().__init__(parent); parent.layout=self; self.widgets=[]
    def addWidget(self,w,*pos): self.widgets.append((w,pos))
    def addStretch(self,*args): pass


class Timer(Widget):
    @staticmethod
    def singleShot(delay, fn): fn()
    def __init__(self,*args): super().__init__(*args); self.timeout=Signal(); self.started=False
    def start(self): self.started=True
    def stop(self): self.started=False


def test_dock_layout_and_refresh(tmp_path):
    names = [name for name in FUNCS if name in (
        '_ensure_dbase_program_file_information_dock', '_schedule_dbase_program_file_information_refresh',
        '_refresh_dbase_program_file_information_if_visible', '_refresh_dbase_program_file_information',
        'show_dbase_program_file_information', '_schedule_dbase_program_file_information_resize',
        '_resize_dbase_program_file_information_dock', '_dock_project_information_on_left',
        '_dock_dbase_program_file_information_next_to_project')]
    qt=SimpleNamespace(LeftDockWidgetArea=1, RightDockWidgetArea=2, NoDockWidgetArea=0, Horizontal=1,
                       ScrollBarAsNeeded=0, AlignTop=1, AlignVCenter=2, PlainText=0)
    class LineEdit(Widget): pass
    class ListWidget(Widget): pass
    class GroupBox(Widget): pass
    env=dict(Qt=qt,QDockWidget=Widget,QScrollArea=Widget,DockTitleBar=Widget,
             QTimer=Timer,QWidget=Widget,QVBoxLayout=Layout,QGridLayout=Layout,
             QLabel=Widget,QGroupBox=GroupBox,QLineEdit=LineEdit,QListWidget=ListWidget,
             QAbstractItemView=SimpleNamespace(NoEditTriggers=0))
    host=extract_methods(names,env)()
    events=[]
    host.right_dock=Widget(); host._dock_features=lambda: 7
    host.centralWidget=lambda: SimpleNamespace(isVisible=lambda: True, width=lambda: 900)
    areas={host.right_dock: qt.RightDockWidgetArea}
    host.dockWidgetArea=lambda dock: areas.get(dock, qt.NoDockWidgetArea)
    def add(area, dock, *args):
        areas[dock]=area; events.append(('add',area,dock,*args))
    host.addDockWidget=add
    host.removeDockWidget=lambda dock: areas.pop(dock,None)
    host._enforce_project_information_dock_width=lambda: None
    host.splitDockWidget=lambda *args: events.append(('split',*args))
    host.tabifiedDockWidgets=lambda dock: []
    host.resizeDocks=lambda *args: events.append(('resize',*args))
    host.view_menu=SimpleNamespace(addAction=lambda action: events.append(('action',action)))
    host._assign_widget_property_ids=lambda root: None
    model=SimpleNamespace(**{key:Signal() for key in ('rowsInserted','rowsRemoved','dataChanged','modelReset')})
    host.project_tree=SimpleNamespace(model=lambda:model)
    path=tmp_path/'A.prg'; path.write_text('CLASS A\n')
    host._dbase_program_file_information_entries=lambda: [('A.prg',str(path)),('B.prg',str(tmp_path/'B.prg'))]
    host.show_dbase_program_file_information()
    dock=host.dbase_program_file_information_dock
    assert dock.args[0]=='Datei-Informationen'
    assert ('split',host.right_dock,dock,qt.Horizontal) in events
    assert ('resize',[host.right_dock,dock],[300,600],qt.Horizontal) in events
    assert areas[host.right_dock]==areas[dock]==qt.LeftDockWidgetArea
    assert dock.settings['setMinimumWidth']==(300,)
    assert dock.content.settings['setWidgetResizable']==(True,)
    groups=[w for w,_ in dock.content.content.layout.widgets]
    assert len(groups)==2 and all(isinstance(w,GroupBox) for w in groups)
    assert groups[0].args[0]=='A.prg'
    assert groups[0].settings['setObjectName']==('dbase_program_file_info_group',)
    fields={pos[0]:w for w,pos in groups[0].layout.widgets if pos[1]==1}
    assert isinstance(fields[2],ListWidget) and fields[2].items
    assert len(fields)==9
    assert all(w.settings['setReadOnly']==(True,) for w in fields.values() if isinstance(w,LineEdit))
    assert fields[8].args[0]=='1'
    model.dataChanged.emit(None,None,[])
    assert host._dbase_program_file_info_timer.started
    old=dock.content.content
    host._dbase_program_file_information_entries=lambda: []
    host._dbase_program_file_info_timer.timeout.emit()
    assert old.deleted and dock.content.content.layout.widgets[0][0].args[0].startswith('Keine Dateien')
    host.show_dbase_program_file_information()
    assert sum(e[0]=='split' for e in events)==2
