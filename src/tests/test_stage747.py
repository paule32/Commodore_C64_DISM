"""The hardware navigation tree is bounded by the editor, not by property content."""
import ast
from pathlib import Path
import c64_assembler_hardware as hw


def test_independent_scroll_layout():
    root = ast.parse(Path(hw.__file__).read_text(encoding='utf-8'))
    function = next(n for n in root.body if isinstance(n, ast.FunctionDef)
                    and n.name == 'create_hardware_panel')
    source = ast.unparse(function)
    for statement in (
        'panel = QWidget(parent)',
        'panel_layout.setContentsMargins(0, 0, 0, 0)',
        'split = QSplitter(Qt.Horizontal, panel)',
        'split.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Ignored)',
        'panel_layout.addWidget(split, 1)',
        'tree = QTreeWidget(split)',
        'tree.setMinimumHeight(0)',
        'tree.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Ignored)',
        'tree.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)',
        'scroll = QScrollArea(split)',
        'scroll.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)',
        'scroll.setWidget(right)',
        'split.addWidget(tree)',
        'split.addWidget(scroll)',
        'right.setMinimumSize(layout.minimumSize())',
        'return panel',
    ):
        assert statement in source, statement
    assert 'scroll.setWidget(split)' not in source
    assert 'split.minimumSizeHint()' not in source
    assert 'split.setMinimumSize(0, 0)' in source


def test_qt_tree_stops_above_status_bar():
    import os
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    from PyQt5.QtCore import QPoint, Qt
    from PyQt5.QtWidgets import QApplication, QMainWindow, QPlainTextEdit, QSplitter, QTreeWidget, QScrollArea
    app = QApplication.instance() or QApplication([])
    window = QMainWindow()
    outer = QSplitter(Qt.Vertical)
    editor = QPlainTextEdit('rts\n')
    outer.addWidget(editor)
    panel = hw.create_hardware_panel(editor, [(n, '#777777') for n in hw.C64_COLOR_NAMES], outer)
    outer.addWidget(panel)
    window.setCentralWidget(outer)
    status = window.statusBar()
    status.showMessage('Ready')
    window.resize(900, 600)
    window.show()
    app.processEvents()
    tree = panel.findChild(QTreeWidget)
    scroll = panel.findChild(QScrollArea, 'c64_assembler_hardware_scroll')
    screen = tree.topLevelItem(1)
    for item in (screen.child(1).child(0), screen.child(1).child(1), screen.child(0), tree.topLevelItem(2)):
        tree.setCurrentItem(item)
        for height in (100, 160, 300):
            outer.setSizes([outer.height() - height, height])
            app.processEvents()
            assert tree.height() == panel.height()
            assert tree.mapToGlobal(QPoint(0, tree.height())).y() <= status.mapToGlobal(QPoint(0, 0)).y()
            assert scroll.height() == tree.height()
            assert not scroll.isAncestorOf(tree)
    tree.expandAll()
    outer.setSizes([outer.height() - 100, 100])
    app.processEvents()
    assert tree.verticalScrollBar().maximum() > 0
    window.close()
