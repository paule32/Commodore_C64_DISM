"""Prüft die Potenzseiten ohne laufende IDE."""
from fractions import Fraction
from html import unescape
from math import comb, log2, sqrt
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from power_facts import BRANCHES, OVERVIEW_TEX, PAGES, ROOT, TABLES


def value(cell):
    return Fraction(cell.replace('−', '-').replace(',', '.'))


class PowerTests(unittest.TestCase):
    def test_navigation(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra'):
            node = next(child for child in node.children if child.title == title)
        siblings = [c.key for c in node.children]
        i = siblings.index('powers_rules')
        self.assertEqual(siblings[i-1:i+2], ['interest_calculation', ROOT, 'root_rules'])
        root = node.children[i]
        self.assertEqual(root.title, 'Potenzen')
        keys = [ROOT]
        self.assertEqual([x.key for x in root.children], list(BRANCHES))
        for branch in root.children:
            keys.append(branch.key)
            self.assertIn(branch.title, new_fact_html(ROOT, True))
            self.assertEqual(tuple(x.key for x in branch.children), BRANCHES[branch.key])
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                self.assertIn(leaf.title, new_fact_html(branch.key, True))
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                keys.append(leaf.key)
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (6, 43, 43))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_formulas(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = unescape(new_fact_html(key, dark))
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]', html),
                                     [page.formula, page.example])
                    self.assertEqual(tuple(re.findall(r'\\\((.*?)\\\)', html)),
                                     OVERVIEW_TEX if key == ROOT else ())
                    for text in page.title, page.definition, page.question, page.explanation:
                        self.assertTrue(text)
                        self.assertIn(text, html)
                    for title in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>' + title + '</h2>', html)

    def test_fallback(self):
        for key, page in PAGES.items():
            with patch('power_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                self.assertNotIn(r'\(', html)
                self.assertIn(page.plain, unescape(html))
                self.assertIn(page.result, unescape(html))
                self.assertEqual(html.count('<tr>'), len(TABLES.get(key, ())))
                for row in TABLES.get(key, ()):
                    for cell in row:
                        self.assertIn(cell, unescape(html))

    def ends(self, key, answer):
        ending = str(answer).replace('-', '−').replace('.', ',')
        result = PAGES[key].result.replace(' ', '').replace('cm²', '').replace('cm³', '')
        self.assertTrue(result.endswith('=' + ending), (key, result, ending))

    def test_basics(self):
        self.ends(ROOT, sum(comb(4, k) for k in range(5)))
        self.ends('pow_basics', 3**4)
        self.ends('pow_square', 7*7)
        self.ends('pow_cube', 4**3)
        self.ends('pow_first', Fraction(-5, 7)**1)
        self.ends('pow_unit', (-1)**20 + (-1)**21)
        self.assertIn('0⁵ = 0', PAGES['pow_zero_base'].result)
        self.assertIn('undefiniert', PAGES['pow_zero_base'].definition)
        self.ends('pow_zero_base', 5**0)

    def test_exponents(self):
        self.ends('pow_zero', (-4)**0)
        self.ends('pow_negative', Fraction(2, 3)**-3)
        self.assertEqual(3**4, 81)
        self.assertIn('⁴√81 = 3', PAGES['pow_root'].result)
        self.ends('pow_fraction', round(27**(2/3)))
        self.ends('pow_negative_fraction', Fraction(1, 2)**3)
        reduced = Fraction(4, 6)
        self.assertEqual((-2)**reduced.denominator, -8)
        self.ends('pow_negative_radical', (-2)**reduced.numerator)
        self.assertIn(f'{2**sqrt(2):.5f}'.replace('.', ','), PAGES['pow_real'].result)
        rows = TABLES['pow_exponents']
        for k, y in zip(rows[0][1:], rows[1][1:]):
            self.assertEqual(Fraction(2)**int(value(k)), value(y))

    def test_laws(self):
        self.ends('pow_laws', 2**3*5**3)
        self.ends('pow_multiply', 3**2*3**3)
        self.ends('pow_divide', Fraction(5**2, 5**4))
        self.ends('pow_nested', (2**3)**2)
        self.ends('pow_product', 25**2*4**2)
        self.ends('pow_quotient', Fraction(3, 4)**3)
        self.ends('pow_combine', 7*9+2*9-4*9)
        self.ends('pow_factor', 2**7+2**5)

    def test_parentheses(self):
        rows = TABLES['pow_signs']
        for k in range(1, 5):
            self.assertEqual(value(rows[1][k]), (-3)**k)
            self.assertEqual(value(rows[2][k]), -3**k)
        self.ends('pow_signs', -3**2)
        self.ends('pow_even', (-2)**6)
        self.ends('pow_odd', (-2)**5)
        self.ends('pow_minus', Fraction(-2)**-2)
        self.assertIn(str(2**(3**2)), PAGES['pow_tower'].result)
        self.ends('pow_tower', (2**3)**2)
        self.assertIn(str((3+4)**2), PAGES['pow_sum'].result)
        self.ends('pow_sum', 3**2+4**2)

    def test_decimal(self):
        rows = TABLES['pow_ten']
        self.assertEqual(sum(map(value, rows[3][1:])), Fraction('305.2'))
        self.ends('pow_ten', 305.2)
        self.assertIn('3 750 m', PAGES['pow_large'].result)
        self.assertIn('0,0075 s', PAGES['pow_small'].result)
        self.ends('pow_sci_quotient', Fraction(6, 1000)/Fraction(2, 100000))
        for key, expected in [('pow_scientific', Fraction('0.000072')),
                              ('pow_sci_product', 400000*Fraction(3, 100)),
                              ('pow_sci_add', 32000+5000)]:
            last = PAGES[key].result.split(' = ')[-1]
            c, n = last.split(' · 10')
            power = int(n.translate(str.maketrans('⁻⁴⁵', '-45')))
            self.assertEqual(value(c)*Fraction(10)**power, expected)

    def test_functions(self):
        for key in ('pow_graph', 'pow_functions'):
            for x, square, y in zip(*(row[1:] for row in TABLES[key])):
                x = int(value(x))
                self.assertEqual(value(square), x**2)
                self.assertEqual(value(y), x**3 if key == 'pow_graph' else 2**x)
        self.ends('pow_functions', 2**5)
        self.ends('pow_graph', 2**3)
        self.assertIn('1/16', PAGES['pow_inverse'].result)
        for x in (-3, 3):
            self.assertIn(str(x).replace('-', '−'), PAGES['pow_solve_even'].result)
            self.assertEqual(x**4, 81)
        self.ends('pow_solve_odd', -5)
        self.assertEqual((-5)**3, -125)
        self.ends('pow_log', int(log2(1024)))
        self.ends('pow_growth', 80*Fraction(1, 2)**3)

    def test_plots(self):
        html = new_fact_html('pow_graph', True)
        svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
        points = svg.findall('.//{*}circle')
        curves = svg.findall(".//{*}path[@class='line']")
        self.assertEqual(len(points), 10)
        self.assertEqual(len(curves), 2)
        for j, (cx, cy, scale) in enumerate(((135, 222, 42), (405, 138, 10.5))):
            coords = list(map(float, re.findall(r'-?\d+(?:\.\d+)?', curves[j].get('d'))))
            for i, x in enumerate(range(-2, 3)):
                circle = points[5*j+i]
                self.assertEqual(float(circle.get('cx')), cx+46*x)
                self.assertEqual(float(circle.get('cy')), cy-scale*x**(j+2))
                t = i/4
                for dim, attr in enumerate(('cx', 'cy')):
                    actual = sum(coords[2*k+dim]*comb(3, k)*t**k*(1-t)**(3-k)
                                 for k in range(4))
                    self.assertAlmostEqual(actual, float(circle.get(attr)), delta=.001)


if __name__ == '__main__':
    unittest.main()
