"""Offscreen Qt5 regression tests for Stage 763 (no IDE startup required).

Run: QT_QPA_PLATFORM=offscreen python test_stage763.py
"""
import ast
import base64
import os
from pathlib import Path
import re
from types import SimpleNamespace
import unittest
import zlib

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    from PyQt5.QtCore import QTimer
    from PyQt5.QtGui import QColor, QPalette
    from PyQt5.QtWidgets import (QApplication, QDialog, QFileDialog, QInputDialog,
                                 QLabel, QMessageBox, QStyleFactory, QVBoxLayout, QWidget)
except ImportError:
    raise unittest.SkipTest("PyQt5 is not installed")


def extract(filename, owner, names):
    source = Path(__file__).with_name(filename).read_text(encoding="utf-8")
    # Keep compatibility with the project's pre-existing lazy imports.
    tree = ast.parse(re.sub(r'(?m)^(\s*)lazy (from|import)\b', r'\1\2', source))
    cls = next(node for node in ast.walk(tree)
               if isinstance(node, ast.ClassDef) and node.name == owner)
    body = [node for node in cls.body if isinstance(node, ast.FunctionDef)
            and node.name in names]
    assert len(body) == len(names)
    isolated = ast.ClassDef(name="Logic", bases=[], keywords=[], body=body,
                            decorator_list=[])
    scope = dict(QColor=QColor, QPalette=QPalette, _d64info_zlib=zlib,
                 _d64info_base64=base64)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[isolated], type_ignores=[])),
                 filename, "exec"), scope)
    return scope["Logic"]


Theme = extract("d64_dism.py", "ExplorerWindow",
                ("_dark_application_stylesheet", "_dark_application_palette"))
AgentTheme = extract("agent_0002.py", "GermanAssociationWidget", ("set_dark_mode",))


class DialogThemeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.theme = Theme()
        cls.theme.scrollbar_arrow_assets = {}

    def setUp(self):
        self.app.setStyleSheet("")
        self.app.setStyle(QStyleFactory.create("Windows"))
        self.light = self.app.style().standardPalette()
        self.app.setPalette(self.light)
        self.app.setStyleSheet(self.theme._dark_application_stylesheet())
        self.app.setPalette(self.theme._dark_application_palette())

    def tearDown(self):
        self.app.setStyleSheet("")
        self.app.setPalette(self.light)

    def check_dialog(self, dialog, bg, fg, label=None):
        dialog.show()
        self.app.processEvents()
        self.assertEqual(dialog.grab().toImage().pixelColor(2, 2).name(), bg)
        if label is not None:
            self.assertEqual(label.palette().color(QPalette.WindowText).name(), fg)
        dialog.close()

    def test_generic_and_standard_dialogs(self):
        for style in ("Windows", "Fusion"):
            with self.subTest(style=style):
                self.app.setStyle(QStyleFactory.create(style))
                dialog = QDialog()
                layout = QVBoxLayout(dialog)
                label = QLabel("Text", dialog)
                layout.addWidget(label)
                self.check_dialog(dialog, "#202630", "#ebeef2", label)
                inp = QInputDialog()
                inp.setLabelText("Eingabe")
                self.check_dialog(inp, "#202630", "#ebeef2", inp.findChild(QLabel))
                files = QFileDialog()
                files.setOption(QFileDialog.DontUseNativeDialog, True)
                self.check_dialog(files, "#202630", "#ebeef2")

    def test_static_message_box(self):
        results = []
        def inspect():
            box = next(w for w in self.app.topLevelWidgets()
                       if isinstance(w, QMessageBox) and w.isVisible())
            results.append((box.grab().toImage().pixelColor(2, 2).name(),
                            box.findChild(QLabel, "qt_msgbox_label").palette()
                               .color(QPalette.WindowText).name()))
            box.accept()
        QTimer.singleShot(0, inspect)
        QMessageBox.warning(None, "Warnung", "Lesbarer Text", QMessageBox.Ok)
        self.assertEqual(results, [("#202630", "#ffffff")])

    def test_agent_dialog_and_light_mode(self):
        parent = QWidget()
        parent.setObjectName("agent_0002_association_widget")
        header = SimpleNamespace(set_dark_mode=lambda enabled: None)
        parent.token_table = SimpleNamespace(horizontalHeader=lambda: header,
            verticalHeader=lambda: header, viewport=lambda: parent)
        for enabled, surface, foreground in ((True, "#191919", "#f1f1f1"),
                                             (False, "#f4f4f4", "#1d1d1d")):
            if not enabled:
                self.app.setStyleSheet("")
                self.app.setPalette(self.light)
            AgentTheme.set_dark_mode(parent, enabled)
            box = QMessageBox(parent)
            box.setText("Training")
            box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
            self.check_dialog(box, surface, foreground,
                              box.findChild(QLabel, "qt_msgbox_label"))

    def test_custom_dialog_style_preserved(self):
        dialog = QDialog()
        dialog.setStyleSheet("QDialog {background-color:#102030;}")
        self.check_dialog(dialog, "#102030", "#ebeef2")


if __name__ == "__main__":
    unittest.main(verbosity=2)
