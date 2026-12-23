"""Formelzeichen, SI-Einheiten, Rechenbeispiele und Textansicht."""
import math
import unittest
from unittest.mock import patch

from physical_quantities_fact import QUANTITY_GROUPS, UNITS, physical_quantities_html


class PhysicalQuantityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [q for _, group in QUANTITY_GROUPS for q in group]

    def test_inventory(self):
        self.assertEqual(len(QUANTITY_GROUPS), 6)
        self.assertEqual(len(self.rows), 42)
        self.assertEqual(len({q.name for q in self.rows}), 42)
        self.assertEqual({q.unit for q in self.rows}, set(UNITS))
        self.assertEqual([(q.symbol, q.unit) for q in QUANTITY_GROUPS[0][1]],
                         [('t', 's'), ('ℓ', 'm'), ('m', 'kg'), ('I', 'A'),
                          ('T', 'K'), ('n', 'mol'), ('Iᵥ', 'cd')])
        for q in self.rows:
            self.assertTrue(all(q), q.name)
            self.assertTrue(q.unit_name and q.unit_tex)
            self.assertIn(q.unit_tex, q.example_tex)

    def test_examples(self):
        # Reihenfolge wie in der Tafel. Rechenergebnisse in der angegebenen SI-Einheit.
        expected = (
            (3*40, 4*2, 6*0.5, 12/4, 20+273.15, 36/18, 60/2),
            (4*3, 2*3*4, 6/0.003, 200/10, 12/4, 5*2, 0.5*8, 40*0.3, 100/0.02),
            (20*3, 2*3**2/2, 2*9.81*5, 600/3, 50*4, 300/6, 1800/2),
            (2*5, 18/3, 12/2, 1/4, 0.01/5, 10/0.02, 12*2, 2*1e-6/1),
            (0.02/0.1, 0.5*0.04, 500*2/0.5, 0.1/2),
            (1/50, 120/2, 340/170, 2*math.pi*5, 0.5*8, 40*2, 600/3),
        )
        for (topic, quantities), results in zip(QUANTITY_GROUPS, expected):
            self.assertEqual(len(quantities), len(results), topic)
            for q, result in zip(quantities, results):
                with self.subTest(q.name):
                    number = float(q.result.rstrip('π').replace(',', '.'))
                    if q.result.endswith('π'):
                        number *= math.pi
                    self.assertAlmostEqual(number, result, places=12)
                    self.assertTrue(q.example.endswith(q.result + ' ' + q.unit))

    def test_mathjax(self):
        for dark in (True, False):
            page = physical_quantities_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertNotIn('CODATA', page)
            self.assertEqual(page.count(r'\(\displaystyle '), 3 * len(self.rows))
            self.assertEqual(page.count('<label '), 7)
            for i, (topic, _) in enumerate(QUANTITY_GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{topic}</label>', page)
                self.assertIn(f'<section id="group{i}"><h2>{topic}</h2>', page)
            for q in self.rows:
                for text in (q.name, q.meaning, q.context, q.unit_name, q.example_tex):
                    self.assertIn(text, page)

    def test_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = physical_quantities_html(True, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for q in self.rows:
                    self.assertIn(q.example, page)
                    self.assertIn(q.unit_name, page)


if __name__ == '__main__':
    unittest.main()
