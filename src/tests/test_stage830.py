"""Navigation, Darstellung und Gegenrechnungen für die Trigonometrie."""
from fractions import Fraction
from html import unescape
import math
from math import pi, sqrt, cos, sin, tan, radians, degrees, atan
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from trig_facts import BRANCHES, NATIVE, PAGES, ROOT, TABLES
from trig_diagrams import GRAPHS, _sample
from test_stage810 import AREA_FACTS


def sketch(key):
    html = new_fact_html(key, True)
    return ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])


class TrigTests(unittest.TestCase):
    def test_structure(self):
        node = build_knowledge_tree(AREA_FACTS, ())
        for title in ('Mathematik', 'Trigonometrie'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, ROOT)
        self.assertEqual([b.key for b in node.children], list(BRANCHES))
        self.assertEqual([b.key for b in node.children[:1]], list(NATIVE))
        self.assertTrue(set(NATIVE).isdisjoint(NEW_FACT_PAGES))
        keys = [ROOT]
        for branch in node.children:
            self.assertIn(branch.title, new_fact_html(ROOT, True))
            if branch.key in NATIVE:
                self.assertEqual(branch.title, NATIVE[branch.key])
            else:
                keys.append(branch.key)
                self.assertEqual(branch.title, PAGES[branch.key].title)
            self.assertEqual(tuple(n.key for n in branch.children), BRANCHES[branch.key])
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                keys.append(leaf.key)
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (11, 74, 74))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_mathjax(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = unescape(new_fact_html(key, dark))
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]', html),
                                     [page.formula, page.example])
                    for text in page.title, page.definition, page.question, page.explanation:
                        self.assertTrue(text)
                        self.assertIn(text, html)
                    for title in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>' + title + '</h2>', html)

    def test_text_fallback(self):
        for key, page in PAGES.items():
            with patch('trig_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                self.assertIn(page.plain, unescape(html))
                self.assertIn(page.result, unescape(html))
                self.assertEqual(html.count('<tr>'), len(TABLES.get(key, ())))
                for row in TABLES.get(key, ()):
                    for cell in row:
                        self.assertIn(cell, unescape(html))

    def test_drawings(self):
        self.assertEqual(len({p.sketch for p in PAGES.values()}), 52)
        for key, page in PAGES.items():
            svg = sketch(key)
            self.assertEqual(svg.get('viewBox'), '0 0 480 246')
            self.assertEqual(svg.find('{*}title').text, page.title)
            self.assertNotIn('<svg ', new_fact_html(key, False, web=False))

    def check_value(self, key, value, digits=2):
        page = PAGES['trig_'+key]
        expected = f'{value:.{digits}f}'.replace('.', ',')
        self.assertIn(expected, page.result, key)
        self.assertIn(expected, page.example.replace('{,}', ','), key)

    def test_special_angles(self):
        for turn, deg, rad in TABLES['trig_measure'][1:]:
            self.assertAlmostEqual(float(Fraction(turn))*360, float(deg[:-1]))
            factor = rad.replace('π', '1' if rad.startswith('π') else '')
            self.assertEqual(Fraction(factor), 2*Fraction(turn))
        for i, (_, _, *row) in enumerate(TABLES['trig_quadrants'][1:]):
            a = radians(45+90*i)
            self.assertEqual(row, ['+' if f(a)>0 else '−' for f in (sin,cos,tan)])
        values = {'0':0, '1':1, '1/2':.5, '√3/2':sqrt(3)/2,
                  '√2/2':sqrt(2)/2, '√3/3':sqrt(3)/3, '√3':sqrt(3)}
        for deg, _, *row in TABLES['trig_values'][1:]:
            for f, answer in zip((sin, cos, tan), row):
                if deg == '90°' and f is tan:
                    self.assertEqual(answer, 'nicht definiert')
                else:
                    self.assertAlmostEqual(f(radians(int(deg[:-1]))), values[answer])
        self.check_value('deg', radians(150), 3)

    def test_circle_marks(self):
        for key, page in PAGES.items():
            if page.sketch.startswith('u'):
                marker = sketch(key).find('.//{*}circle[@class="point"]')
                x, y = float(marker.get('cx'))-156, 123-float(marker.get('cy'))
                a = radians(float(page.sketch[1:]))
                self.assertAlmostEqual(x, 96*cos(a), delta=.006)
                self.assertAlmostEqual(y, 96*sin(a), delta=.006)

    def test_poles(self):
        for name, poles, expected in [('tan', (pi/2, 3*pi/2), 3),
                                      ('cot', (0, pi, 2*pi), 2)]:
            fn = GRAPHS[name][0]
            paths = list(_sample(fn, 0, 2*pi, -3, 3))
            self.assertEqual(len(paths), expected)
            for x in poles:
                self.assertIsNone(fn(x))
                for line in paths:
                    self.assertFalse(line[0][0] <= x <= line[-1][0])
        self.assertAlmostEqual(GRAPHS['cot'][0](pi/2), 0)

    def test_equation_markers(self):
        for topic, level, angles in [
            ('eq_sin', .5, [30,150]), ('eq_cos', -.5, [120,240]),
            ('eq_tan', 1, [45,225]), ('eq_shift', 0, [45,135,225,315]),
            ('eq_factor', 0, [0,60,180,300]),
        ]:
            key = 'trig_'+topic
            fn = GRAPHS[PAGES[key].sketch][0]
            dots = sketch(key).findall('.//{*}circle[@class="point"]')
            self.assertEqual(len(dots), len(angles))
            for marker, degrees_x in zip(dots, angles):
                self.assertAlmostEqual(float(marker.get('cx')), 56+366*degrees_x/360, delta=.006)
                self.assertAlmostEqual(fn(radians(degrees_x)), level)
                bound = 3 if topic == 'eq_tan' else 1
                self.assertAlmostEqual(float(marker.get('cy')), 115-82*level/bound, delta=.006)

    def test_identities(self):
        for key, value in [
            ('sin_sum', sin(radians(75))), ('cos_sum', cos(radians(15))),
            ('tan_sum', tan(radians(15))), ('half', sin(radians(15))),
            ('product', sin(pi/4)*cos(pi/6)), ('sum', sin(radians(75))+sin(radians(15))),
        ]:
            self.check_value(key, value, 4)
        self.check_value('angle', degrees(math.asin(3/5)))
        self.check_value('angle', degrees(math.acos(3/5)))
        self.check_value('cot', 4/3)

    def test_triangle_solutions(self):
        self.check_value('sine_rule', 6*sin(pi/3)/sin(pi/4))
        self.check_value('area', sqrt(10*(10-5)*(10-8)*(10-7)))
        self.check_value('circum', 6/(2*sin(pi/3)))
        # Beide Lagen von B haben denselben Abstand von C.
        for x in [8*cos(pi/6)-3, 8*cos(pi/6)+3]:
            beta = degrees(math.atan2(4, x-8*cos(pi/6)))
            self.check_value('ssa', beta)
            self.assertGreater(180-30-beta, 0)
            self.assertAlmostEqual(math.hypot(x-8*cos(pi/6),4), 5)

    def test_wave_examples(self):
        self.assertAlmostEqual(GRAPHS['wave'][0](.5), 3)
        self.assertAlmostEqual(GRAPHS['wave'][0](1.5), -1)
        self.assertAlmostEqual(GRAPHS['fast'][0](1/16), 1)
        self.assertAlmostEqual(GRAPHS['phase'][0](.5), 0)
        for x in (1,5):
            self.assertAlmostEqual(GRAPHS['wavelength'][0](x), 1)
        for x in (0, pi/3, pi, 2*pi):
            self.assertAlmostEqual(GRAPHS['super'][0](x), 5*sin(x+atan(4/3)))

    def test_measurements(self):
        self.check_value('tower', 1.6+20*tan(radians(35)))
        self.check_value('depression', 30/tan(pi/6))
        self.check_value('practice', 4*sin(pi/3))
        self.check_value('bearing', 10*cos(pi/6))
        self.check_value('atan2', degrees(math.atan2(3,-4)))
        self.check_value('dot', degrees(math.acos(4/5)))
        self.check_value('slope', degrees(atan(.12)))
        for percent, _, angle in TABLES['trig_slope'][1:]:
            p = int(percent.split()[0])
            self.assertAlmostEqual(degrees(atan(p/100)), float(angle[:-1].replace(',','.')), places=2)


if __name__ == '__main__':
    unittest.main()
