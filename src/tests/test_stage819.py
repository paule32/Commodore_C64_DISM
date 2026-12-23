"""Navigation, Darstellung und mathematische Gegenproben für Stage 819."""
from fractions import Fraction
from html import unescape
from math import comb, sqrt
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from root_facts import BRANCHES, OVERVIEW, PAGES, ROOT, TABLES


def integer(text):
    return int(text.replace('−', '-'))


class RadicalTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra'):
            node = next(n for n in node.children if n.title == title)
        siblings = [c.key for c in node.children]
        i = siblings.index('root_rules')
        self.assertEqual(siblings[i-1:i+2], ['powers_rules', ROOT, 'law_commutative'])
        root = node.children[i]
        self.assertEqual(root.title, 'Wurzel Gesetze')
        self.assertEqual([x.key for x in root.children], list(BRANCHES))
        keys = [ROOT]
        for branch in root.children:
            keys.append(branch.key)
            self.assertIn(branch.title, new_fact_html(ROOT, True))
            self.assertEqual(tuple(n.key for n in branch.children), BRANCHES[branch.key])
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                keys.append(leaf.key)
                self.assertIn(leaf.title, new_fact_html(branch.key, True))
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (7, 48, 48))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_mathjax(self):
        overview = [tex for k in OVERVIEW for tex in (PAGES[k].formula, PAGES[k].example)]
        self.assertEqual(len(overview), 10)
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = unescape(new_fact_html(key, dark))
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]', html),
                                     [page.formula, page.example])
                    self.assertEqual(re.findall(r'\\\((.*?)\\\)', html),
                                     overview if key == ROOT else [])
                    for text in page.title, page.definition, page.question, page.explanation:
                        self.assertTrue(text)
                        self.assertIn(text, html)
                    for title in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>' + title + '</h2>', html)

    def test_fallback(self):
        for key, page in PAGES.items():
            with patch('root_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                self.assertNotIn(r'\(', html)
                self.assertIn(page.plain, unescape(html))
                self.assertIn(page.result, unescape(html))
                rows = 6 if key == ROOT else len(TABLES.get(key, ()))
                self.assertEqual(html.count('<tr>'), rows)
                if key == ROOT:
                    for k in OVERVIEW:
                        self.assertIn(PAGES[k].result, unescape(html))
                        self.assertIn(PAGES[k].plain, unescape(html))

    def test_powers_and_signs(self):
        for degree, radicand, answer, _ in TABLES['rad_basics'][1:]:
            self.assertEqual(int(answer)**int(degree), int(radicand))
        for x, y, z in zip(*(row[1:] for row in TABLES['rad_abs'])):
            self.assertEqual(integer(x)**2, integer(y))
            self.assertEqual(abs(integer(x)), integer(z))
        for topic, degree, radicand in [('odd', 3, -64), ('perfect', 2, 144),
                                        ('nth', 5, 32), ('nested', 4, 16),
                                        ('powers', 4, 256), ('reduce', 6, 8**2),
                                        ('fraction', 3, 8**4), ('cube', 3, 216)]:
            answer = PAGES['rad_'+topic].result.split(' = ')[-1].split()[0]
            self.assertEqual(integer(answer)**degree, radicand, topic)
        self.assertIn('keine reelle Lösung', PAGES['rad_even'].result)

    def test_laws(self):
        for topic, value in [('product', sqrt(4)*sqrt(9)), ('quotient', sqrt(36)/sqrt(4)),
                             ('square_root', sqrt(7)**2), ('abs', sqrt((-5)**2)),
                             ('mixed', sqrt(64)*64**(1/3)), ('use', sqrt(36)/sqrt(9)),
                             ('pythagoras', sqrt(5**2+12**2)), ('mean', sqrt(4*9))]:
            answer = PAGES['rad_'+topic].result.split(' = ')[-1].split()[0]
            self.assertAlmostEqual(integer(answer), value)
        self.assertAlmostEqual(sqrt(2)**6, 8)
        self.assertAlmostEqual((3**(1/3))**6, 9)
        self.assertAlmostEqual(float(Fraction(PAGES['rad_reciprocal'].result.split(' = ')[-1])),
                               27**(-2/3))

    def test_simplifying(self):
        for topic, expected, answer, value in [
                ('simplify', '5√2', 5*sqrt(2), sqrt(50)),
                ('extract', '3 · ³√2', 3*2**(1/3), 54**(1/3)),
                ('insert', '√45', sqrt(45), 3*sqrt(5)),
                ('add', '5√2', 5*sqrt(2), sqrt(8)+sqrt(18)),
                ('subtract', '−√3', -sqrt(3), sqrt(12)-sqrt(27)),
                ('variables', '6√3', 6*sqrt(3), sqrt(12*(-3)**2))]:
            self.assertTrue(PAGES['rad_'+topic].result.endswith(' = '+expected))
            self.assertAlmostEqual(answer, value)
        self.assertNotEqual(sqrt(9+16), sqrt(9)+sqrt(16))

    def test_rationalization(self):
        for topic, expression, answer, denominator, numerator in [
                ('rational', '√2/2', sqrt(2)/2, sqrt(2), 1),
                ('denominator', '2√3', 2*sqrt(3), sqrt(3), 6),
                ('conjugate', '(3 − √5)/4', (3-sqrt(5))/4, 3+sqrt(5), 1),
                ('two_roots', '√7 + √6', sqrt(7)+sqrt(6), sqrt(7)-sqrt(6), 1),
                ('cube_den', '³√4/2', 4**(1/3)/2, 2**(1/3), 1)]:
            self.assertTrue(PAGES['rad_'+topic].result.endswith(' = '+expression))
            self.assertAlmostEqual(answer*denominator, numerator)

    def test_equations(self):
        for candidate, left, right, verdict in TABLES['rad_check'][1:]:
            x = integer(candidate)
            self.assertEqual(x+2, x*x)
            self.assertEqual(integer(left), sqrt(x+2))
            self.assertEqual(integer(right), x)
            self.assertEqual(verdict == 'Lösung', sqrt(x+2) == x)
        for topic, func in [('equations', lambda x: sqrt(x+5) == 4),
                            ('isolate', lambda x: 2+sqrt(3*x+1) == 7),
                            ('pair', lambda x: sqrt(2*x+3) == sqrt(x+7)),
                            ('solve_odd', lambda x: 2*x-1 == (-3)**3)]:
            x = re.search('x = (−?[0-9]+)', PAGES['rad_'+topic].result).group(1)
            self.assertTrue(func(integer(x)))
        for x in range(-3, 14):
            self.assertEqual(2*x-6 > 0, x > 3)
            self.assertEqual(x >= 1 and sqrt(x-1) <= 3, 1 <= x <= 10)

    def test_approximation(self):
        x = Fraction(1)
        for k, exact, rounded in TABLES['rad_heron'][1:]:
            self.assertEqual(x, Fraction(exact))
            self.assertEqual(rounded, f'{float(x):.5f}'.replace('.', ','))
            self.assertEqual(round(float(x), 5) == round(sqrt(2), 5), k == '4')
            x = (x + 2/x)/2
        self.assertLess(4.4, sqrt(20))
        self.assertLess(sqrt(20), 4.5)
        self.assertLess(3*sqrt(2), 2*sqrt(5))

    def test_plots(self):
        html = new_fact_html('rad_graph', True)
        svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
        points = svg.findall('.//{*}circle')
        curves = svg.findall(".//{*}path[@class='line']")
        self.assertEqual((len(points), len(curves)), (10, 2))
        for j, (cx, cy, dx) in enumerate(((36, 222, 12), (405, 138, 13))):
            degree = j+2
            coords = list(map(float, re.findall(r'-?\d+(?:\.\d+)?', curves[j].get('d'))))
            for i, cell in enumerate(TABLES['rad_graph'][j+1][1:]):
                x, y = map(integer, cell.strip('()').split(', '))
                self.assertEqual(y**degree, x)
                t = i/4
                for dim, attr, expected in ((0, 'cx', cx+dx*x), (1, 'cy', cy-42*y)):
                    self.assertEqual(float(points[j*5+i].get(attr)), expected)
                    actual = sum(coords[2*k+dim]*comb(degree,k)*t**k*(1-t)**(degree-k)
                                 for k in range(degree+1))
                    self.assertAlmostEqual(actual, expected)


if __name__ == '__main__':
    unittest.main()
