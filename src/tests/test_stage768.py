"""Stage 768: solid facts, geometry, rendering, editor size and old stages."""
import os
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from agent_0002_core import SOLID_EXAMPLES, recognize_association
from agent_0002_logic import SOLID_SHAPES, knowledge_path, check_geometric_consistency
from agent_0002_prolog import geometry_request, Facts
from agent_0002_training import TrainingStore
from agent_0002_hybrid import Hybrid
from d64prolog import PrologKnowledgeBase, KnowledgePredicate
from test_stage766 import QT
if QT:
    from PyQt5.QtWidgets import QApplication
    from agent_0002 import AssociationCanvas

class Bodies(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h=Hybrid(TrainingStore(Path(__file__).parent/"data"))

    def test_definitions_and_formulas(self):
        forms=("a³","a · b · h","(4/3) · π · r³","π · r² · h","(1/3) · π · r² · h","G · h / 3")
        surfaces=("6 · a²","2 · (a · b","4 · π · r²","2 · π · r² +","π · r² + π · r · s","O = G + M")
        for cat in ("mathe","mathe_grund"):
            for q,shape,v,o in zip(SOLID_EXAMPLES,SOLID_SHAPES,forms,surfaces):
                with self.subTest(cat=cat,shape=shape):
                    self.assertEqual(recognize_association(q).shape, shape)
                    self.assertEqual(self.h.decide(cat,q).mode,"logisch")
                    for prop,part in (("Volumen",v),("Oberfläche",o)):
                        article="einer" if shape in ("kugel","pyramide") else "eines"
                        query=f"Wie berechnet man {'das' if prop=='Volumen' else 'die'} {prop} {article} {shape}?"
                        r=self.h.decide(cat,query)
                        self.assertEqual(r.mode,"logisch")
                        self.assertIn(part,r.answers[0])

    def test_inflected_questions_and_guards(self):
        for question,shape in (("Was sind Würfel?","würfel"),("Zeige Quadern","quader"),
            ("Wie sieht eine Kugel aus?","kugel"),("Was ist ein Kreiszylinder?","zylinder"),
            ("Zeichne Kreiskegel","kegel"),("Was sind Pyramiden?","pyramide")):
            self.assertEqual(recognize_association(question).shape,shape)
        for q in ("Würfel und Kugel","Zeige keinen Kegel","kugelförmiger Würfel","würfelförmiger Kreis"):
            self.assertIsNone(recognize_association(q).shape)
        self.assertEqual(recognize_association("würfelförmiger Quader").shape,"würfel")
        self.assertEqual(recognize_association("quadratische Pyramide").shape,"pyramide")
        self.assertEqual(check_geometric_consistency("quadratisch","würfel").status,"unbekannt")
        self.assertFalse(self.h.decide("technik","Was ist ein Würfel?").answers)
        self.assertIsNone(geometry_request("Wie groß ist das Volumen eines Würfels mit 5 cm?"))
        self.assertEqual(geometry_request("Wie lautet die Volumenformel für eine Kugel?"),("eigenschaft_antwort",["kugel","volumen"]))
        self.assertEqual(geometry_request("Wie wird die Oberfläche einer quadratischen Pyramide berechnet?"),("eigenschaft_antwort",["pyramide","oberflaeche"]))

    def test_direct_prolog(self):
        kb=PrologKnowledgeBase.from_file(knowledge_path())
        for pred,args in (("ecken",("würfel","acht")),("ecken",("kugel","null")),
            ("kanten",("pyramide","acht")),("dimension",("kegel","3")),
            ("ist_ein",("würfel","quader")),("volumenformel",("kugel",'"4*pi*r^3/3"'))):
            self.assertTrue(kb.accepts(KnowledgePredicate(pred,len(args)),[kb.parse_value(x) for x in args]))

    def test_local_override(self):
        with TemporaryDirectory() as d:
            f=Facts(TrainingStore(Path(d)),"mathe")
            f.add("definition","würfel","","Eigener Würfel-Fakt")
            a,_=f.query(self.h.analyze("Was ist ein Würfel?"))
            self.assertEqual(a,("Eigener Würfel-Fakt",))

@unittest.skipUnless(QT,"Qt5 unavailable")
class BodyQt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])

    def test_real_render(self):
        w=AssociationCanvas()
        w.resize(500,300)
        w.show()
        try:
            for dark,background in ((False,"#ffffff"),(True,"#1b1f26")):
                w.set_dark_mode(dark)
                samples=set()
                for q,shape in zip(SOLID_EXAMPLES,SOLID_SHAPES):
                    w.set_association(recognize_association(q))
                    self.app.processEvents()
                    self.assertEqual(w.shape,shape)
                    im=w.grab().toImage()
                    pixels=tuple(im.pixelColor(x,y).name() for y in range(30,210,10) for x in range(110,390,10))
                    self.assertGreater(sum(c!=background for c in pixels),40)
                    self.assertGreater(len(set(pixels)),3)
                    samples.add(pixels)
                self.assertEqual(len(samples),6)
        finally:
            w.close()

    def test_layout_and_font(self):
        from test_stage765 import LayoutTests
        t=LayoutTests()
        t.app=self.app
        t.setUp()
        try:
            w=t.widget
            for dark in (True,False):
                w.set_dark_mode(dark)
                self.app.processEvents()
                self.assertAlmostEqual(w.training_edit.font().pointSizeF(),10)
                self.assertAlmostEqual(w.training_edit.document().defaultFont().pointSizeF(),10)
            for q,shape in zip(SOLID_EXAMPLES,SOLID_SHAPES):
                self.assertGreaterEqual(w.example_combo.findText(q),0)
                t.run_question(q)
                self.assertEqual(w.canvas.shape,shape)
                self.assertTrue(w.visual_group.isVisible())
                self.assertIs(w.knowledge_splitter.widget(2),w.visual_group)
        finally:
            t.doCleanups()

if __name__=="__main__":
    unittest.main(verbosity=2)
