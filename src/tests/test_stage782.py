"""Formeltafeln, Rechenergebnisse und Textdarstellung ohne GUI testen."""
from fractions import Fraction
from html import escape
import math
import re
import unittest
from unittest.mock import patch

from formula_facts import (
    MATH_FORMULAS, PHYSICS_FORMULAS, math_formulas_html, physical_formulas_html,
)


PAGES = (
    (MATH_FORMULAS, math_formulas_html, 'Mathematische Formeln'),
    (PHYSICS_FORMULAS, physical_formulas_html, 'Physikalische Formeln'),
)


class FormulaTests(unittest.TestCase):
    def test_inventory(self):
        for groups, _, _ in PAGES:
            self.assertEqual(len(groups), 6)
            rows = [r for _, entries in groups for r in entries]
            self.assertEqual(len(rows), 30)
            self.assertEqual(len({r.name for r in rows}), 30)
            for row in rows:
                self.assertTrue(all(field.strip() for field in row), row.name)

    def test_local_mathjax(self):
        for groups, render, title in PAGES:
            for dark in (True, False):
                page = render(dark)
                self.assertIn(f'<h1>{title}</h1>', page)
                self.assertIn("src='config.js'", page)
                self.assertIn("src='tex-svg-full.js'", page)
                self.assertEqual(page.count(r'\(\displaystyle '), 60)
                self.assertEqual(page.count('<label '), 7)
                for col in ('Formel', 'Bedeutung', 'Beispiel'):
                    self.assertEqual(page.count(f'<th scope="col">{col}</th>'), 6)
                for i, (topic, entries) in enumerate(groups, 1):
                    self.assertIn(f'<label for="topic{i}">{topic}</label>', page)
                    self.assertIn(f'<section id="group{i}"><h2>{topic}</h2>', page)
                    for row in entries:
                        for field in (row.name, row.tex, row.meaning, row.context, row.example_tex):
                            self.assertIn(escape(field), page)

    def test_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for groups, render, _ in PAGES:
                for web in (True, False):
                    page = render(True, web)
                    self.assertNotIn(r'\(', page)
                    self.assertNotIn('<script', page)
                    for _, rows in groups:
                        for row in rows:
                            self.assertIn(escape(row.plain), page)
                            self.assertIn(escape(row.example), page)

    def check_results(self, groups, expected):
        for (_, entries), answers in zip(groups, expected, strict=True):
            for row, answer in zip(entries, answers, strict=True):
                with self.subTest(row.name):
                    if isinstance(answer, tuple):
                        self.assertIn('{2, 3}', row.example)
                        self.assertIn(r'\{2,3\}', row.example_tex)
                        for x in answer:
                            self.assertEqual(x**2-5*x+6, 0)
                        continue
                    if answer == math.pi/2:
                        self.assertTrue(row.example.endswith('π/2'))
                        self.assertTrue(row.example_tex.endswith(r'\frac{\pi}{2}'))
                        continue
                    if answer == Fraction(5, 6):
                        self.assertTrue(row.example.endswith('5/6'))
                        self.assertTrue(row.example_tex.endswith(r'\frac56'))
                        continue
                    result = re.split('[=≈]', row.example)[-1].strip().split()[0]
                    self.assertAlmostEqual(float(result.replace('−', '-').replace(',', '.')),
                                           float(answer), places=8)
                    tex = re.split(r'=|\\approx', row.example_tex)[-1]
                    self.assertTrue(tex.startswith(result.replace('−', '-').replace(',', '{,}')), tex)

    def test_math_results(self):
        self.check_results(MATH_FORMULAS, (
            ((10+2)**2, (10-2)**2, 13*7, 12/3, ((5-1)/2, (5+1)/2)),
            (0.15*240, (100/80-1)*100, 3+5*4, sum(range(1,11)), 3*2**4),
            (8*5/2, math.hypot(3,4), round(8*math.pi,2), round(9*math.pi,2), round(36*math.pi,2)),
            (3/5, 4/5, 3/4, 0.5**2+(math.sqrt(3)/2)**2, math.radians(90)),
            ((9-1)/2, 3*2**2, 2*3+1, 4*(2*2+1), 3**2-0**2),
            (sum([2,4,9])/3, 13-4, 3/6, 1-Fraction(1,6), math.comb(5,2)),
        ))

    def test_physics_results(self):
        self.check_results(PHYSICS_FORMULAS, (
            (5*12, (16-4)/3, 3+2*4, 3*4**2/2, 6**2/3),
            (8*3, 4*9.81, -200*0.03, 150/0.05, 30*0.4/0.6),
            (20*5*math.cos(math.radians(60)), 4*5**2/2, 2*9.81*3, 900/6, 100*400/500),
            (2*500*3, 0.5*200, 1e-5*2*50*1000, round(8.314*300/0.025/1000,2), 100*6/2),
            (24*0.5, 12*3, 8*60, 10+15, 1/(1/6+1/3)),
            (1/0.02, 2*170, 1/(2/3), 1/(1/30+1/15), 15/30),
        ))


if __name__ == '__main__':
    unittest.main()
