"""Stage 767: real Prolog answers, geometry guards and Qt5 drawing."""
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
import unittest
from pathlib import Path
from agent_0002_core import recognize_association, NEW_GEOMETRY_EXAMPLES
from agent_0002_logic import check_geometric_consistency
from agent_0002_hybrid import Hybrid
from agent_0002_training import TrainingStore
from agent_0002_prolog import geometry_request
from test_stage766 import QT
if QT:
    from PyQt5.QtWidgets import QApplication
    from agent_0002 import AssociationCanvas

FORMS=("ellipse","trapez","raute","parallelogramm")

class Geometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hybrid=Hybrid(TrainingStore(Path(__file__).parent/"data"))

    def test_answers(self):
        for cat in ("mathe","mathe_grund"):
            for q,shape in zip(NEW_GEOMETRY_EXAMPLES, FORMS):
                with self.subTest(q=q,cat=cat):
                    self.assertEqual(recognize_association(q).shape, shape)
                    result=self.hybrid.decide(cat,q)
                    self.assertEqual(result.mode,"logisch")
                    self.assertTrue(result.answers)
            for q,part in (
                ("Wie viele Ecken hat eine Ellipse?", "(0)"),
                ("Wie viele Brennpunkte hat eine Ellipse?", "zwei"),
                ("Wie berechnet man den Flächeninhalt einer Raute?", "e · f / 2"),
                ("Wie groß ist die Winkelsumme eines Trapezes?", "360°"),
                ("Welche Diagonalen hat ein Parallelogramm?", "halbieren"),
                ("Wie viele parallele Seitenpaare hat eine Raute?", "zwei"),
            ):
                with self.subTest(q=q,cat=cat):
                    r=self.hybrid.decide(cat,q)
                    self.assertEqual(r.mode,"logisch")
                    self.assertIn(part,r.answers[0])

    def test_guards(self):
        for q in ("Ellipse und Raute","Zeige kein Trapez","Eine Raute ist rund","Eine Ellipse ist quadratisch"):
            self.assertIsNone(recognize_association(q).shape)
        for q in ("Wie viele Ecken hat eine Ellipse mit 12 cm?", "Was ist eine Ellipse und eine Raute?", "Was ist keine Raute?"):
            self.assertIsNone(geometry_request(q))
        self.assertFalse(self.hybrid.decide("technik","Was ist eine Ellipse?").answers)
        self.assertEqual(check_geometric_consistency("elliptisch","ellipse").status,"vereinbar")
        self.assertEqual(check_geometric_consistency("rund","raute").status,"widerspruch")
        self.assertEqual(recognize_association("rechteckige Raute").shape,"quadrat")
        self.assertEqual(recognize_association("kreisförmige Ellipse").shape,"kreis")

@unittest.skipUnless(QT,"PyQt5 not installed")
class Render(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])

    def test_shapes_both_themes(self):
        w=AssociationCanvas()
        w.resize(500,300)
        w.show()
        try:
            for dark,fill in ((False,"#dcebfa"),(True,"#274966")):
                w.set_dark_mode(dark)
                images=[]
                for q,shape in zip(NEW_GEOMETRY_EXAMPLES, FORMS):
                    w.set_association(recognize_association(q))
                    self.app.processEvents()
                    im=w.grab().toImage()
                    self.assertEqual(w.shape,shape)
                    self.assertEqual(im.pixelColor(250,110).name(),fill)
                    rows=[]
                    for y in (70,110,160):
                        xs=[x for x in range(im.width()) if im.pixelColor(x,y).name()==fill]
                        self.assertTrue(xs)
                        rows.append((min(xs),max(xs)))
                    images.append(tuple(rows))
                self.assertEqual(len(set(images)),4)
        finally:
            w.close()

    def test_layout(self):
        from test_stage765 import LayoutTests
        t=LayoutTests()
        t.app=self.app
        t.setUp()
        try:
            for q,shape in zip(NEW_GEOMETRY_EXAMPLES,FORMS):
                t.run_question(q)
                self.assertEqual(t.widget.canvas.shape,shape)
                self.assertTrue(t.widget.visual_group.isVisible())
                self.assertIs(t.widget.knowledge_splitter.widget(2),t.widget.visual_group)
        finally:
            t.doCleanups()

if __name__=="__main__":
    unittest.main(verbosity=2)
