"""Stage 770 tests. Only write training data to disposable directories."""
import os
import re
import textwrap
import time
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from agent_0002_calculation import read_measures, calculate_geometry
from agent_0002_projection import project, GeometryError
from agent_0002_training import TrainingStore, tokens
from agent_0002_prolog import Facts
from d64prolog import PrologCompilerError

Q="Wie groß ist das Volumen eines Würfels mit einer Kantenlänge von 5 cm?"
CAT="mathe_grund"


class Stage770(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store=TrainingStore(Path(tmp.name))

    def test_refresh(self):
        s=self.store
        old=s.load_knowledge(CAT)
        other=s.load_knowledge("technik")
        for answer in ["Neu","Aktualisiert"]:
            path=s.train(CAT,Q,answer,[1]*len(tokens(Q))).path
            with patch.object(Path,'read_text',side_effect=AssertionError("reloaded")):
                new=s.load_knowledge(CAT)
                self.assertIsNot(old,new)
                self.assertIs(s.load_knowledge("technik"),other)
                self.assertEqual(s.answer(CAT,Q),(answer,))
                old=new
        path.write_text('broken(',encoding='utf8')
        with self.assertRaises(PrologCompilerError):
            s.answer(CAT,Q)
        path.unlink()
        self.assertEqual(s.answer(CAT,Q),())

    def test_facts(self):
        f=Facts(self.store,"technik")
        f.load()
        f.add('definition','auto','','Fahrzeug.')
        with patch.object(Path,'read_text',side_effect=AssertionError("reloaded")):
            self.assertEqual(Facts(self.store,"technik")._query_fact('definition',['auto'])[0],('Fahrzeug.',))

    def test_projection(self):
        cases=['Würfel mit Kantenlänge 5 cm','Quader mit Länge 5 cm, Breite 20 mm und Höhe 3 cm',
               'Zylinder mit Radius 2 cm und Höhe 7 cm','Kegel mit Radius 3 cm und Höhe 4 cm',
               'Kugel mit Durchmesser 4 cm','Pyramide mit Seitenlänge 4 cm und Höhe 6 cm',
               'Rechteck mit Länge 8 cm und Breite 2 cm','Trapez mit a=6 cm und c=3 cm und h=2 cm',
               'Dreieck mit a=3 cm, b=4 cm und c=5 cm','Raute mit e=3 cm und f=6 cm',
               'Parallelogramm mit a=4 cm und h=3 cm','Ellipse mit a=5 cm und b=2 cm',
               'Kreis mit r=4 cm','Quadrat mit a=2 cm','Trapez mit a=6 cm,b=3 cm,c=2 cm,d=3 cm',
               'Pyramide mit Grundfläche 9 cm² und Mantelfläche 18 cm²']
        for case in cases:
            with self.subTest(case=case):
                m=calculate_geometry("Zeichne "+case,self.store.data_dir).measures
                d=project(m)
                self.assertEqual({key for key,_,_ in d.dimensions},set(dict(m.labels())))
        m=read_measures("Zeichne ein Rechteck mit Länge 8 cm und Breite 20 mm.")
        self.assertEqual(project(m).bounds(),(0,0,8,2))
        self.assertEqual(m.labels(),(('a','8 cm'),('b','20 mm')))
        with self.assertRaises(GeometryError):
            project(read_measures("Dreieck mit a=3 cm, b=2 cm und c=8 cm"))

    def test_preloader_and_resident_engine(self):
        from PyQt5.QtCore import QTimer, Qt
        from PyQt5.QtTest import QTest
        from PyQt5.QtWidgets import QApplication,QDialog,QWidget
        from test_stage765 import LayoutTests
        app=QApplication.instance() or QApplication([])
        fixture=LayoutTests()
        fixture.app=app
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        w=fixture.widget
        source=Path(__file__).with_name('d64_dism.py').read_text(encoding="utf8")
        runner=re.search(r'(?ms)^        def run_with_operation_prelude\(.*?(?=^        def )',source)
        calls=[]
        class Prelude(QDialog):
            def __init__(self,parent,title,message,*,dark):
                super().__init__(parent)
                calls.append((message,time.monotonic()-started))
        env=dict(D64OperationPreludeDialog=Prelude,QTimer=QTimer,Qt=Qt)
        exec(textwrap.dedent(runner.group()),env)
        class Host(QWidget):
            run_with_operation_prelude=env['run_with_operation_prelude']
            def show_error(self,title,error):
                calls.append(error)
        host=Host()
        self.addCleanup(host.close)
        w.setParent(host)
        host.show()
        w.show()
        w.input_edit.setPlainText(Q)
        started=time.monotonic()
        w.analyze_button.click()
        self.assertIsNone(getattr(host,'_operation_prelude',None))
        self.assertFalse(w.analyze())
        ticks=[]
        QTimer.singleShot(100,lambda: ticks.append(w._thinking and
                         getattr(host,'_operation_prelude',None) is None))
        QTest.qWait(250)
        QTest.qWait(150)
        self.assertEqual(len(calls),1)
        self.assertEqual(calls[0][0],"Ich denke nach …")
        self.assertGreaterEqual(calls[0][1],.5)
        self.assertIsNone(host._operation_prelude)
        self.assertEqual(ticks,[True])
        self.assertEqual(w.canvas.measures.labels(),(('a','5 cm'),))
        self.assertIn('berechnung',w.result_label.text().casefold())
        engine=w.training_store.engine()
        with patch.object(Path,'read_text',side_effect=AssertionError('reloaded')):
            self.assertIs(engine,w.training_store.engine())
            self.assertIn('216 cm³',engine.decide(CAT,Q.replace('5 cm','6 cm')).answers[0])
        fixture.run_question('Zeichne ein Rechteck mit Länge 8 cm und Breite 20 mm.')
        self.assertEqual(w.canvas.drawing.bounds(),(0,0,8,2))
        for dark in (True,False):
            w.canvas.set_dark_mode(dark)
            self.assertFalse(w.canvas.grab().isNull())
        fixture.run_question('Zeichne ein Rechteck mit Länge 0 cm und Breite 20 mm.')
        self.assertTrue(w.visual_group.isHidden())
        self.assertIsNone(w.canvas.drawing)
        fixture.run_question('Was ist ein Quadrat?')
        self.assertIsNone(w.canvas.measures)
        self.assertTrue(w.visual_group.isVisible())


if __name__=="__main__":
    unittest.main()
