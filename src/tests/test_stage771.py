"""Qt5 timing tests with the actual operation dialog and its QMovie fallback."""
import os
import re
import sys
import textwrap
import time
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from PyQt5.QtCore import QTimer, Qt, QPoint, QByteArray, QSize, QEventLoop
from PyQt5.QtGui import QMovie, QFont
from PyQt5.QtWidgets import (QApplication,QWidget,QDialog,QLabel,QProgressBar,
                             QHBoxLayout,QVBoxLayout)
from PyQt5.QtTest import QTest


class DelayedThinking(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])
        root=Path(__file__).resolve().parent
        src=(root/'d64_dism.py').read_text(encoding="utf8")
        env=dict(globals(),d64_resolve_runtime_resource=lambda name:root/name)
        for pattern in (r'^    class D64OperationPreludeDialog\(.*?(?=^    class )',
                        r'^        def run_with_operation_prelude\(.*?(?=^        def )'):
            exec(textwrap.dedent(re.search(pattern,src,re.M|re.S).group()),env)
        cls.dialog=env['D64OperationPreludeDialog']
        class Host(QWidget):
            run_with_operation_prelude=env['run_with_operation_prelude']
            def show_error(self,title,message):
                self.error=message
        cls.host_class=Host

    def setUp(self):
        from test_stage765 import LayoutTests
        fixture=LayoutTests()
        fixture.app=self.app
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.w=fixture.widget
        self.host=self.host_class()
        self.addCleanup(self.host.close)
        self.w.setParent(self.host)
        self.host.show()
        self.w.show()
        self.w.input_edit.setPlainText("Was ist ein Quadrat?")
        self.events=[]
        self.started=[]
        events=self.events
        original=self.dialog.showEvent
        def observe(dialog,event):
            original(dialog,event)
            events.append((time.monotonic(),dialog.isVisible(),
                           dialog._loader_movie is not None and
                           dialog._loader_movie.state()==QMovie.Running))
        for ctx in (patch.object(self.dialog,'showEvent',observe),
                    patch.dict(sys.modules,{'splash_animation_bridge':
                       SimpleNamespace(show_preloader_overlay=lambda *a:False)})):
            ctx.start()
            self.addCleanup(ctx.stop)

    def exercise(self,seconds,fail=False):
        from agent_0002_response import Decision
        def analyze(text):
            self.started.append(time.monotonic())
            time.sleep(seconds)
            if fail:
                raise RuntimeError("Testabbruch")
            return SimpleNamespace(intent="definition",entities=(),properties=(),
                diagnostics=(),tokens=(),tree=SimpleNamespace(children=()))
        engine=SimpleNamespace(analyze=analyze,decide=lambda *a:Decision(("Antwort",),mode="exakt"))
        with patch.object(self.w.training_store,'engine',return_value=engine):
            self.t0=time.monotonic()
            self.assertTrue(self.w.analyze())
            self.assertFalse(self.w.analyze())
            QTest.qWait(80)
            self.assertFalse(self.w._thinking)
            self.assertFalse(self.host._operation_prelude_pending)
            self.assertIsNone(self.host._operation_prelude)
            self.assertFalse(hasattr(self.host,"error"))
            if fail:
                self.assertIn("Testabbruch",self.w.diagnostics.toPlainText())
            else:
                self.assertIn("Exakter Treffer",self.w.result_label.text())

    def test_fast_never_flashes(self):
        self.exercise(.015)
        self.assertLess(self.started[0]-self.t0,.5)
        self.exercise(.42)
        QTest.qWait(550)
        self.assertEqual(self.events,[])

    def test_slow_only_after_threshold(self):
        self.exercise(.78)
        self.assertEqual(len(self.events),1)
        shown,visible,animated=self.events[0]
        self.assertGreaterEqual(shown-self.t0,.5)
        self.assertTrue(visible and animated)
        self.exercise(.01)
        QTest.qWait(550)
        self.assertEqual(len(self.events),1)

    def test_failure_cleanup(self):
        self.exercise(.02,True)
        self.assertFalse(self.events)
        self.exercise(.75,True)
        self.assertEqual(len(self.events),1)
        self.exercise(.01)
        self.assertEqual(len(self.events),1)

    def test_finished_before_timeout_delivery(self):
        # If GUI event processing was delayed, a finished job wins over its timer.
        def operation():
            time.sleep(.53)
            self.app.processEvents()
            return True
        self.host.run_with_operation_prelude("Agent 0002","Ich denke nach …",
            operation,delay_ms=500,still_running=lambda:False)
        QTest.qWait(100)
        self.assertFalse(self.events)
        self.assertFalse(self.host._operation_prelude_pending)


if __name__=="__main__":
    unittest.main()
