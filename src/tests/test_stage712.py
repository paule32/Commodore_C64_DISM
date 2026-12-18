# -*- coding: utf-8 -*-
"""Stage 712: left-aligned project/file dock pair and minimum width."""
import ast
from types import SimpleNamespace
import pytest
from test_stage710 import extract_methods
from test_stage711 import host
from test_stage614 import FUNCS

QT = SimpleNamespace(LeftDockWidgetArea=1, RightDockWidgetArea=2,
                     NoDockWidgetArea=0, Horizontal=1)

class Dock:
    def __init__(self, area=0, floating=False, hidden=False):
        self.area=area; self.floating=floating; self.hidden=hidden
    def isFloating(self): return self.floating
    def setFloating(self,value): self.floating=value
    def isHidden(self): return self.hidden
    def setVisible(self,value): self.hidden=not value
    def show(self): self.hidden=False

@pytest.mark.parametrize('project_area, floating, hidden, tabbed', [
    (2,False,False,False), (1,False,True,False),
    (2,True,False,False), (1,False,False,True)])
def test_restore_left_to_right_pair(project_area,floating,hidden,tabbed):
    h=extract_methods(['_dock_project_information_on_left',
        '_dock_dbase_program_file_information_next_to_project'],dict(Qt=QT))()
    h.right_dock=Dock(project_area,floating)
    h.left_dock=Dock(1,hidden=hidden)
    file=Dock(2,True,True); other=Dock(1)
    events=[]
    h.dockWidgetArea=lambda dock:dock.area
    def add(area,dock):
        dock.area=area; events.append(('add',area,dock))
    def remove(dock):
        dock.area=0; dock.hidden=True; events.append(('remove',dock))
    h.addDockWidget=add; h.removeDockWidget=remove
    h._enforce_project_information_dock_width=lambda:None
    h.tabifiedDockWidgets=lambda dock:[other] if tabbed else []
    h.splitDockWidget=lambda *args:events.append(('split',*args))
    h._dock_dbase_program_file_information_next_to_project(file)
    assert h.right_dock.area == file.area == 1
    assert not h.right_dock.floating and not file.floating
    assert not h.right_dock.hidden
    assert h.left_dock.area==2 and h.left_dock.hidden==hidden
    assert events[-1]==('split',h.right_dock,file,QT.Horizontal)
    assert ('remove',file) in events
    assert (('remove',h.right_dock) in events)==tabbed

@pytest.mark.parametrize('free,expected',[(500,300),(599,300),(600,300),(601,300), (1200,600),(1601,800)])
def test_minimum_and_half_width(free,expected):
    h,c,p,e=host(); d=h.dbase_program_file_information_dock
    d.w=200; c.w=free-d.w
    h._resize_dbase_program_file_information_dock()
    assert e==[expected] and d.w==expected and h.right_dock.w==320


def test_hidden_center_excludes_browser():
    h,c,p,e=host(); c.visible=False
    from test_stage711 import Dock as SizeDock
    h.left_dock=SizeDock(480)
    h.dockWidgetArea=lambda dock: 2 if dock is h.left_dock else 1
    h._resize_dbase_program_file_information_dock()
    assert e==[400]


def test_default_and_startup_restore():
    assert 'self.addDockWidget(Qt.LeftDockWidgetArea, self.right_dock)' in ast.unparse(FUNCS['_create_right_dock'])
    assert 'self.addDockWidget(Qt.RightDockWidgetArea, self.left_dock)' in ast.unparse(FUNCS['_create_left_dock'])
    assert 'self._dock_project_information_on_left()' in ast.unparse(FUNCS['_focus_project_panel_on_startup'])
