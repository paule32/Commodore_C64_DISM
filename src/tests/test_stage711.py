# -*- coding: utf-8 -*-
"""Stage 711: scoped theme, dock sizing and document activation."""
import ast
import base64
import copy
import zlib
from pathlib import Path
from types import SimpleNamespace

import pytest
from test_stage614 import FUNCS, FakeDocument, SOURCE_TREE
from test_stage710 import extract_methods

NAMES = ['_schedule_dbase_program_file_information_resize',
         '_resize_dbase_program_file_information_dock',
         '_hide_dbase_program_file_information_for_document',
         '_dbase_program_file_information_tab_clicked']

class Dock:
    def __init__(self, width=300, visible=True, floating=False):
        self.w=width; self.visible=visible; self.floating=floating
    def width(self): return self.w
    def isVisible(self): return self.visible
    def isFloating(self): return self.floating
    def hide(self): self.visible=False


def host():
    pending=[]; events=[]
    qt=SimpleNamespace(LeftDockWidgetArea=1, RightDockWidgetArea=2, Horizontal=1)
    h=extract_methods(NAMES,dict(Qt=qt,DocumentEditor=FakeDocument,
        QTimer=SimpleNamespace(singleShot=lambda delay,fn: pending.append(fn))))()
    h.dbase_program_file_information_dock=Dock()
    h.right_dock=Dock(320)
    center=Dock(900)
    h.centralWidget=lambda: center
    h.contentsRect=lambda: SimpleNamespace(width=lambda: 1600)
    h.dockWidgetArea=lambda dock: 1
    def resize(docks, widths, orientation):
        assert docks == [h.right_dock, h.dbase_program_file_information_dock]
        assert widths[0] == h.right_dock.w
        events.append(widths[1]); center.w+=docks[1].w-widths[1]; docks[1].w=widths[1]
    h.resizeDocks=resize
    return h,center,pending,events


def test_half_remaining_space_and_resize():
    h,c,p,e=host()
    h._schedule_dbase_program_file_information_resize(True)
    assert not e and len(p)==1
    p.pop()()
    assert e==[600] and c.w==600 and h.right_dock.w==320
    # Window grows by 400 pixels, after the next layout pass.
    c.w+=400
    h._schedule_dbase_program_file_information_resize()
    p.pop()()
    assert e==[600,800] and c.w==800
    h._resize_dbase_program_file_information_dock()
    assert e==[600,800]

@pytest.mark.parametrize('state',['hidden','floating','invalid-area'])
def test_no_resize_when_not_docked(state):
    h,c,p,e=host(); d=h.dbase_program_file_information_dock
    if state=='hidden': d.visible=False
    elif state=='floating': d.floating=True
    else: h.dockWidgetArea=lambda _: 99
    h._schedule_dbase_program_file_information_resize()
    for fn in p: fn()
    assert not e


def test_queued_resize_after_hide_is_noop():
    h,c,p,e=host(); h._schedule_dbase_program_file_information_resize()
    h.dbase_program_file_information_dock.hide(); p.pop()(); assert not e


def test_hidden_central_fallback():
    h,c,p,e=host(); c.visible=False
    h._resize_dbase_program_file_information_dock()
    assert e==[640]


def test_dbase_activation_only_and_same_tab():
    h,c,p,e=host(); d=h.dbase_program_file_information_dock
    doc=FakeDocument('App.prg'); other=FakeDocument('foo.asm'); other.is_dbase_document=False
    h._hide_dbase_program_file_information_for_document(None)
    h._hide_dbase_program_file_information_for_document(other)
    assert d.visible
    h.document_tabs=SimpleNamespace(widget=lambda index: [doc,other][index])
    h._dbase_program_file_information_tab_clicked(-1)
    h._dbase_program_file_information_tab_clicked(1)
    assert d.visible
    h._dbase_program_file_information_tab_clicked(0)
    assert not d.visible
    d.visible=True
    h._hide_dbase_program_file_information_for_document(doc)
    assert not d.visible and h.right_dock.visible
    del h.dbase_program_file_information_dock
    h._hide_dbase_program_file_information_for_document(doc)


def test_dark_stylesheet_scoped_to_file_groups():
    cls=extract_methods(['_dark_application_stylesheet'],dict(_d64info_zlib=zlib,_d64info_base64=base64))
    h=cls(); h.scrollbar_arrow_assets=[]
    css=h._dark_application_stylesheet()
    assert 'QGroupBox#dbase_program_file_info_group::title {\n    color: #ffffff;' in css
    # The light theme restores the original app stylesheet.
    apply=ast.unparse(FUNCS['_apply_application_theme'])
    assert 'application.setStyleSheet(self.light_application_stylesheet)' in apply


def test_real_editor_paths_include_hide():
    # The main-window method is not the earlier tool-widget open_document.
    opens=[n for n in ast.walk(SOURCE_TREE) if isinstance(n,ast.FunctionDef)
           and n.name=='open_document' and any(a.arg=='language_override' for a in n.args.kwonlyargs)]
    assert len(opens)==1
    for n in [opens[0],FUNCS['_current_document_changed'],FUNCS['_project_activate_document_tab']]:
        assert any(isinstance(c,ast.Attribute) and c.attr=='_hide_dbase_program_file_information_for_document' for c in ast.walk(n))
    central=ast.unparse(FUNCS['_create_central_widget'])
    assert 'tabBarClicked.connect(self._dbase_program_file_information_tab_clicked)' in central
