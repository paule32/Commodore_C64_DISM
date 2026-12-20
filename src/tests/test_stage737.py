"""Stage 737: keyboard button geometry, dark controls and project dock sizing."""
import ast
import base64
import os
import zlib
from pathlib import Path
from types import SimpleNamespace

import pytest
import c64_assembler_hardware as hw
from test_stage731 import TREE, methods

OWNER = next(n for n in ast.walk(TREE) if isinstance(n, ast.ClassDef) and n.name == 'ExplorerWindow')
FUNCS = {n.name: n for n in OWNER.body if isinstance(n, ast.FunctionDef)}
DIVISOR = next(ast.literal_eval(n.value) for n in OWNER.body if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == 'PROJECT_INFORMATION_DOCK_WIDTH_DIVISOR' for t in n.targets))
QT = SimpleNamespace(LeftDockWidgetArea=1, RightDockWidgetArea=2, Horizontal=1)
HOST = methods('ExplorerWindow', '_project_information_dock_width_limit',
               '_enforce_project_information_dock_width', '_dark_application_stylesheet',
               Qt=QT, _d64info_zlib=zlib, _d64info_base64=base64)


class Dock:
    def __init__(self, width=900, floating=False):
        self.w, self.floating = width, floating
        self.minimum, self.maximum = 360, 16777215
    def width(self): return self.w
    def isFloating(self): return self.floating
    def minimumWidth(self): return self.minimum
    def maximumWidth(self): return self.maximum
    def setMinimumWidth(self, value): self.minimum = value
    def setMaximumWidth(self, value): self.maximum = value
    def widget(self): return None
    def updateGeometry(self): pass


@pytest.mark.parametrize('width', [1, 601, 800, 1024, 1920, 2561])
@pytest.mark.parametrize('area', [1, 2])
def test_half_width_limit(width, area):
    host = HOST()
    host.PROJECT_INFORMATION_DOCK_WIDTH_DIVISOR = DIVISOR
    host.PROJECT_INFORMATION_DOCK_UNBOUNDED_WIDTH = 16777215
    host.width = lambda: width
    host.right_dock = Dock(width + 10)
    host.dockWidgetArea = lambda dock: area
    host.resizeDocks = lambda docks, widths, orient: setattr(docks[0], 'w', widths[0])
    host._enforce_project_information_dock_width()
    assert DIVISOR == 2
    assert host.right_dock.minimum == 0
    assert host.right_dock.maximum == host.right_dock.w == max(1, width // 2)
    host.right_dock.floating = True
    host._enforce_project_information_dock_width()
    assert host.right_dock.maximum == 16777215


def test_project_margins():
    text = ast.unparse(FUNCS['_create_project_tab'])
    assert 'layout.setContentsMargins(4, 4, 4, 4)' in text
    assert 'project_names_grid.setContentsMargins(4, 3, 4, 3)' in text
    assert 'path_layout.setContentsMargins(0, 0, 0, 0)' in text
    assert 'project_choice_row.setContentsMargins(0, 0, 0, 0)' in text


def dark_css(assets=None):
    host = HOST()
    host.scrollbar_arrow_assets = assets or {}
    return host._dark_application_stylesheet()


def test_dark_styles():
    css = dark_css(dict(left='left.png', right='right.png'))
    for selector in ('QToolButton[c64KeyboardDropdown="true"]',
                     'QTabBar QToolButton#ScrollLeftButton', 'QTabBar QToolButton#ScrollRightButton'):
        for state in ('', ':hover', ':pressed', ':disabled'):
            assert selector + state in css
    assert 'image: url("left.png"); width: 14px; height: 14px;' in css
    assert 'image: url("right.png"); width: 14px; height: 14px;' in css
    # No image is assigned to the keyboard font buttons.
    for rule in css.split('}'):
        if 'c64KeyboardDropdown' in rule:
            assert 'image:' not in rule
    assert 'QToolButton#document_tab_close_button' in css
    assert 'QToolButton[c64KeyboardDropdown="true"]' in dark_css()
    assert 'application.setStyleSheet(self.light_application_stylesheet)' in ast.unparse(FUNCS['_apply_application_theme'])


def test_keyboard_source_layout_and_selection():
    tree = ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    keyboard = ast.unparse(functions['create_keyboard_panel'])
    assert 'rows.addWidget(action, row_index, 2)' in keyboard
    assert 'rows.addWidget(arrow, row_index, 3)' in keyboard
    assert 'arrow.setProperty(\'c64KeyboardDropdown\', True)' in keyboard
    assert 'arrow.setArrowType(Qt.NoArrow)' in keyboard
    assert 'arrow.setToolButtonStyle(Qt.ToolButtonTextOnly)' in keyboard
    assert 'arrow.setIcon(' not in keyboard
    assert 'GLYPH_SIZE = 16' in keyboard and 'GLYPH_GAP = 16' in keyboard
    hardware = ast.unparse(functions['create_hardware_panel'])
    assert 'QTreeWidget#c64_assembler_hardware_tree::item:selected' in hardware
    assert 'background-color: #000080' in hardware and 'color: #ffff00' in hardware


# Execute the actual content-rectangle method without a Qt dependency.
class Rect:
    def __init__(self, x, y, w, h): self._x, self._y, self._w, self._h = x, y, w, h
    def x(self): return self._x
    def y(self): return self._y
    def width(self): return self._w
    def height(self): return self._h
    def right(self): return self._x + self._w - 1


@pytest.mark.parametrize('width,height', [(90,18), (130,24), (240,35)])
def test_exact_glyph_gap(width, height):
    tree = ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    cls = next(n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == 'KeyboardActionButton')
    fn = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == 'glyph_content_rects')
    env = dict(QRect=Rect, QStyle=SimpleNamespace(SE_PushButtonContents=1))
    exec(compile(ast.Module(body=[fn], type_ignores=[]), '<glyph geometry>', 'exec'), env)
    content = Rect(8, 3, width, height)
    fake = SimpleNamespace(GLYPH_SIZE=16, GLYPH_GAP=16,
                           style=lambda: SimpleNamespace(subElementRect=lambda *a: content))
    glyph, text = env['glyph_content_rects'](fake, None)
    assert glyph.x() == 8 and glyph.width() == glyph.height() == 16
    assert glyph.y() == 3 + (height - 16) // 2
    assert text.x() - (glyph.x() + glyph.width()) == 16
    assert text.right() == content.right()


def test_qt_keyboard_layout_and_theme():
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QFontMetrics
    from PyQt5.QtWidgets import (QApplication, QPlainTextEdit, QPushButton,
                                 QToolButton, QTreeWidget, QStyleOptionButton, QTabWidget, QWidget)
    app = QApplication.instance() or QApplication([])
    old_css = app.styleSheet()
    old_palette = app.palette()
    editor = QPlainTextEdit('start:\n    rts\n')
    panel = hw.create_hardware_panel(editor, [(n, '#777777') for n in hw.C64_COLOR_NAMES])
    panel.resize(900, 500)
    tabs = QTabWidget()
    tabs.setUsesScrollButtons(True)
    for i in range(20): tabs.addTab(QWidget(), 'Long document name ' + str(i))
    tabs.resize(250, 150)
    try:
        app.setStyleSheet(dark_css())
        panel.show(); tabs.show(); app.processEvents()
        tree = panel.findChild(QTreeWidget)
        tree.setCurrentItem(tree.topLevelItem(2)); app.processEvents()
        prefix = 'c64_assembler_keyboard_'
        wait = panel.findChild(QPushButton, prefix + 'wait')
        send = panel.findChild(QPushButton, prefix + 'send')
        assert wait.width() == send.width() and wait.x() == send.x()
        for action, suffix, code in ((wait, '', 1), (send, 'send_', 0xff)):
            arrow = panel.findChild(QToolButton, prefix + suffix + 'dropdown')
            assert arrow.property('c64KeyboardDropdown') is True
            assert arrow.icon().isNull() and arrow.text() == '\u25bc'
            assert arrow.arrowType() == Qt.NoArrow
            assert QFontMetrics(arrow.font()).inFont('\u25bc')
            arrow.click(); app.processEvents()
            panel.findChild(QToolButton, prefix + suffix + f'key_{code:02x}').click()
            app.processEvents()
            assert action.text() == f'${code:02X}' and not action.icon().isNull()
            assert wait.width() == send.width() and wait.x() == send.x()
            option = QStyleOptionButton(); action.initStyleOption(option)
            glyph, text = action.glyph_content_rects(option)
            assert text.x() - glyph.right() - 1 == 16
            assert text.width() >= action.fontMetrics().horizontalAdvance(action.text())
            assert not action.grab().isNull()  # run custom paint path
        assert tree.currentItem().text(0) == 'Tastatur'
        assert '#000080' in tree.styleSheet() and '#ffff00' in tree.styleSheet()
        for name in ('ScrollLeftButton', 'ScrollRightButton'):
            control = tabs.tabBar().findChild(QToolButton, name)
            assert control is not None and control.isVisible()
            assert not control.grab().isNull()
        app.setStyleSheet(old_css); app.processEvents()
        assert wait.width() == send.width()
    finally:
        panel.close(); editor.close(); tabs.close()
        app.setStyleSheet(old_css); app.setPalette(old_palette)
