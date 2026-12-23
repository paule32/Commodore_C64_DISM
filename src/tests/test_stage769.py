"""Numerical geometry: real Prolog, unit handling, guard and UI integration."""
from pathlib import Path
from unittest import TestCase
import unittest
from agent_0002_calculation import calculate_geometry
from agent_0002_hybrid import Hybrid
from agent_0002_training import TrainingStore
from d64prolog import PrologKnowledgeBase, KnowledgePredicate

DATA=Path(__file__).parent/"data"
Q="Wie groß ist das Volumen eines Würfels mit einer Kantenlänge von 5 cm?"

class CalculationTests(TestCase):
    def calc(self,q):
        r=calculate_geometry(q,DATA)
        self.assertIsNotNone(r)
        self.assertTrue(r.success,r.answer)
        return r.answer

    def test_numeric_solids(self):
        for q,part in (
          (Q,"V = 125 cm³"),
          ("Berechne die Oberfläche eines Würfels mit Kantenlänge 5 cm","O = 150 cm²"),
          ("Wie groß ist das Volumen eines Quaders mit Länge 5 cm, Breite 20 mm und Höhe 3 cm?","V = 30 cm³"),
          ("Wie groß ist die Oberfläche eines Quaders mit Länge 5 cm und Breite 2 cm und Höhe 3 cm?","O = 62 cm²"),
          ("Wie groß ist das Volumen einer Kugel mit Durchmesser 6 cm?","113,097"),
          ("Wie groß ist die Oberfläche einer Kugel mit Radius 2,5 cm?","78,539"),
          ("Wie groß ist das Volumen eines Zylinders mit Radius 3 cm und Höhe 10 cm?","282,743"),
          ("Wie groß ist die Oberfläche eines Kegels mit Radius 3 cm und Höhe 4 cm?","75,398"),
          ("Wie groß ist das Volumen eines Kegels mit Radius 3 cm und Höhe 4 cm?","37,699"),
          ("Wie groß ist das Volumen einer Pyramide mit Grundfläche 20 cm² und Höhe 6 cm?","40 cm³"),
          ("Wie groß ist die Oberfläche einer quadratischen Pyramide mit Seitenlänge 6 cm und Höhe 4 cm?","96 cm²"),
        ):
            with self.subTest(q=q):self.assertIn(part,self.calc(q))

    def test_plane(self):
        for q,part in (
          ("Berechne den Flächeninhalt eines Quadrats mit Seitenlänge 5 cm","25 cm²"),
          ("Berechne den Umfang eines Rechtecks mit Länge 4 cm und Breite 5 cm","18 cm"),
          ("Berechne den Flächeninhalt eines Dreiecks mit Grundseite 4 cm und Höhe 3 cm","6 cm²"),
          ("Berechne den Umfang eines Kreises mit Durchmesser 10 cm","31,415"),
          ("Berechne den Flächeninhalt einer Ellipse mit erster Halbachse 5 cm und zweiter Halbachse 3 cm","47,123"),
          ("Berechne den Flächeninhalt eines Trapezes mit a=6 cm und c=4 cm und h=3 cm","15 cm²"),
          ("Berechne den Flächeninhalt einer Raute mit erster Diagonale 4 cm und zweiter Diagonale 6 cm","12 cm²"),
          ("Berechne den Flächeninhalt eines Parallelogramms mit Grundseite 5 cm und Höhe 4 cm","20 cm²"),
        ):
            with self.subTest(q=q):self.assertIn(part,self.calc(q))

    def test_fail_closed(self):
        for q in (
            "Berechne das Volumen eines Würfels mit Kantenlänge -5 cm",
            "Berechne das Volumen eines Würfels mit Kantenlänge 0 cm",
            "Berechne das Volumen eines Würfels mit Kantenlänge 5 cm²",
            "Berechne das Volumen eines Würfels mit Kantenlänge 5",
            "Berechne das Volumen eines Quaders mit Länge 5 cm",
            "Berechne das Volumen eines Würfels mit Kantenlänge 5 cm und Höhe 4 cm",
            "Berechne das Volumen eines Würfels mit Kantenlänge 5 cm und Kantenlänge 6 cm",
            "Berechne das Volumen einer Kugel mit Radius 5 cm und Durchmesser 10 cm",
            "Berechne das Volumen eines Würfels mit Kantenlänge 5 cm; halt.",
            "Berechne den Umfang eines Dreiecks mit a=2 cm und b=3 cm und c=10 cm",
            "Berechne die Oberfläche eines Kegels mit r=5 cm und s=3 cm",
        ):
            with self.subTest(q=q):
                r=calculate_geometry(q,DATA)
                self.assertIsNotNone(r)
                self.assertFalse(r.success,r.answer)
        self.assertIsNone(calculate_geometry("Wie groß ist das Volumen eines Würfels?",DATA))

    def test_direct_prolog(self):
        kb=PrologKnowledgeBase.from_file(DATA/"0002"/"semantics"/"calculation.pl")
        r=kb.query(KnowledgePredicate("geometrie_berechnen",5),[kb.parse_value(x) for x in ('würfel','volumen','"a"','[5]')])
        self.assertEqual(r.alternatives,("125",))

    def test_hybrid_routing(self):
        h=Hybrid(TrainingStore(DATA))
        for cat in ("mathe","mathe_grund"):
            decision=h.decide(cat,Q)
            self.assertEqual(decision.mode,"berechnet")
            self.assertIn("125 cm³",decision.answers[0])
            self.assertEqual(h.decide(cat,"Wie groß ist das Volumen eines Würfels?").mode,"logisch")
            self.assertEqual(h.decide(cat,Q.replace("5 cm","-5 cm")).mode,"berechnungsfehler")
        self.assertNotEqual(h.decide("technik",Q).mode,"berechnet")

if __name__=="__main__":unittest.main()
