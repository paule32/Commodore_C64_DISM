"""Stage 766: geometry, real paint output and deferred training dialog splash."""
from pathlib import Path
import ast
import re
import os
import unittest
from unittest.mock import patch
from types import SimpleNamespace
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from agent_0002_core import recognize_association
from agent_0002_logic import check_geometric_consistency

class GeometryTests(unittest.TestCase):
    def test_definitions_and_inflections(self):
        for question, form in (
            ("Was ist ein Rechteck?", "rechteck"), ("Was ist ein Quadrat?", "quadrat"),
            ("Zeige mir Rechtecke", "rechteck"), ("Wie groß ist die Fläche des Quadrats?", "quadrat"),
            ("Was ist ein Kreis?", "kreis"), ("Zeichne ein Dreieck", "dreieck"),
        ):
            with self.subTest(question=question):
                self.assertEqual(recognize_association(question).shape, form)

    def test_guard_and_prolog_facts(self):
        for question in ("Zeige mir kein Rechteck", "Rechteck und Quadrat",
                         "Der Kreis ist dreieckig", "Das Quadrat ist rund",
                         "Das Rechteck ist rund", "Das Rechteck ist dreieckig"):
            self.assertIsNone(recognize_association(question).shape)
        self.assertEqual(check_geometric_consistency("rechteckig", "rechteck").status, "vereinbar")
        self.assertEqual(check_geometric_consistency("rund", "rechteck").status, "widerspruch")
        self.assertEqual(recognize_association("quadratisches Rechteck").shape, "quadrat")


try:
    from PyQt5.QtCore import QTimer
    from PyQt5.QtTest import QTest
    from PyQt5.QtWidgets import QApplication, QDialog, QWidget
    from agent_0002 import AssociationCanvas, GermanAssociationWidget
    QT = True
except ImportError:
    QT = False


@unittest.skipUnless(QT, "PyQt5 not installed")
class QtTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_actual_canvas_aspect_ratio(self):
        canvas = AssociationCanvas()
        canvas.resize(500, 300)
        canvas.show()
        try:
            for shape, ratio in (("rechteck", 1.6), ("quadrat", 1.0)):
                canvas.set_association(recognize_association("Was ist ein " + shape + "?"))
                self.app.processEvents()
                image = canvas.grab().toImage()
                # Fill colour is specific to the drawn shape.
                xs, ys = [], []
                for y in range(image.height()):
                    for x in range(image.width()):
                        if image.pixelColor(x, y).name() == "#dcebfa":
                            xs.append(x)
                            ys.append(y)
                self.assertTrue(xs and ys)
                self.assertAlmostEqual((max(xs) - min(xs)) / (max(ys) - min(ys)), ratio, delta=.06)
        finally:
            canvas.close()

    def test_shapes_visible_below_answer(self):
        from test_stage765 import LayoutTests
        wtest = LayoutTests()
        wtest.app = self.app
        wtest.setUp()
        try:
            w = wtest.widget
            for question, shape in (("Was ist ein Rechteck?", "rechteck"),
                                    ("Was ist ein Quadrat?", "quadrat")):
                wtest.run_question(question)
                self.assertEqual(w.canvas.shape, shape)
                self.assertTrue(w.visual_group.isVisible())
                self.assertIs(w.knowledge_splitter.widget(2), w.visual_group)
            wtest.run_question("Was ist ein Apfel?")
            self.assertTrue(w.visual_group.isHidden())
        finally:
            wtest.doCleanups()

    def exercise_host(self, fail=False):
        source = Path(__file__).with_name("d64_dism.py").read_text(encoding="utf-8")
        # Extract the real shared runner without starting the entire IDE.
        match = re.search(r'(?ms)^        def run_with_operation_prelude\(.*?(?=^        def )', source)
        self.assertIsNotNone(match)
        import textwrap
        calls = []
        class Prelude(QDialog):
            def __init__(self, parent, title, message, *, dark):
                super().__init__(parent)
                calls.append("create")
            def show(self):
                calls.append("show")
                super().show()
            def hide(self):
                calls.append("hide")
                super().hide()
        env = dict(D64OperationPreludeDialog=Prelude, QTimer=QTimer)
        exec(compile(textwrap.dedent(match.group()), "<shared prelude>", "exec"), env)
        class Host(QWidget):
            run_with_operation_prelude = env["run_with_operation_prelude"]
            def show_error(self, title, error):
                self.error = error
                calls.append("error")
        host = Host()
        host.show()
        intermediate = QWidget(host)
        agent = QWidget(intermediate)
        agent.training_store = object()
        agent.category_combo = SimpleNamespace(currentData=lambda: "mathe_grund")
        agent._input_text = lambda: "Was ist ein Rechteck?"
        agent._run_analysis = lambda text: calls.append("refresh")
        class TrainingDialog(QDialog):
            def __init__(self, *args):
                super().__init__(agent)
                calls.append("construct")
                self.assert_splash_visible()
                if fail:
                    raise RuntimeError("Testfehler")
            def assert_splash_visible(self):
                if not host._operation_prelude.isVisible():
                    raise AssertionError("Splash not visible during construction")
            def exec_(self):
                if host._operation_prelude.isVisible():
                    raise AssertionError("Splash obstructs training dialog")
                calls.append("exec")
                QTimer.singleShot(0, self.accept)
                return super().exec_()
        try:
            with patch.dict(sys.modules, {"agent_0002_neural_gui": SimpleNamespace(NeuralDialog=TrainingDialog)}):
                self.assertTrue(GermanAssociationWidget._open_neural_training(agent))
                self.assertEqual(calls, ["create", "show"])
                self.assertFalse(GermanAssociationWidget._open_neural_training(agent))
                QTest.qWait(170)
                self.assertIsNone(host._operation_prelude)
                self.assertFalse(host._operation_prelude_executing)
                if fail:
                    self.assertEqual(calls, ["create", "show", "construct", "hide", "error"])
                    self.assertEqual(host.error, "Testfehler")
                else:
                    self.assertEqual(calls, ["create", "show", "construct", "hide", "exec", "refresh", "hide"])
        finally:
            host.close()

    def test_prelude_lifecycle(self):
        self.exercise_host()

    def test_prelude_failure_cleanup(self):
        self.exercise_host(fail=True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
