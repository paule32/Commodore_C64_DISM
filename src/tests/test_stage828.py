"""Navigation, Darstellung und Gegenrechnungen für die Flächenlehre."""
from fractions import Fraction
from html import unescape
from math import pi, sqrt, tan
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from plane_facts import BRANCHES, NATIVE, PAGES, ROOT, TABLES
from test_stage810 import AREA_FACTS


def sketch(key):
    html = new_fact_html(key, True)
    return ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])


class PlaneTests(unittest.TestCase):
    def test_structure(self):
        node = build_knowledge_tree(AREA_FACTS, ())
        for title in ('Mathematik', 'Geometrie', 'Flächen'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, ROOT)
        self.assertEqual([b.key for b in node.children], list(BRANCHES))
        self.assertEqual([b.key for b in node.children[:8]], list(NATIVE))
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
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (14, 66, 66))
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
            with patch('plane_facts.mathjax_head', return_value=''):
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
        self.assertEqual(len({p.sketch for p in PAGES.values()}), 36)
        for key, page in PAGES.items():
            svg = sketch(key)
            self.assertEqual(svg.get('viewBox'), '0 0 480 246')
            self.assertEqual(svg.find('{*}title').text, page.title)
            self.assertNotIn('<svg ', new_fact_html(key, False, web=False))

    def test_scale_by_polygon_area(self):
        # Kontrolliere die beschrifteten Maße über die Eckpunkte der SVG-Polygone.
        keys = {p.sketch: key for key, p in PAGES.items()}
        for name, scale, area in [
            ('grid', 45, 24), ('rect', 30, 48), ('square', 36, 25), ('tri', 44, 12),
            ('right', 45, 6), ('equilateral', 208/6, 9*sqrt(3)), ('rhombus', 32, 24),
            ('trap', 38, 28), ('para', 38, 28), ('angle', 30, 24), ('kite', 22, 36),
            ('coords', 32, 24), ('coords_tri', 32, 12), ('coords_para', 32, 10),
            ('coords_poly', 32, 15),
        ]:
            with self.subTest(name=name):
                poly = sketch(keys[name]).find('.//{*}polygon')
                pts = [tuple(map(float, s.split(','))) for s in poly.get('points').split()]
                cross = sum(x*v-y*u for (x,y),(u,v) in zip(pts, pts[1:]+pts[:1]))
                self.assertAlmostEqual(abs(cross)/(2*scale**2), area, delta=0.001)

    def check_rounded(self, topic, value):
        page = PAGES['plane_'+topic]
        text = f'{value:.2f}'.replace('.', ',')
        self.assertIn(text, page.result, topic)
        self.assertIn(text, page.example.replace('{,}', ','), topic)

    def test_round_shapes(self):
        for topic, value in [
            ('circle_area', 16*pi), ('circle_per', 8*pi), ('sector', 6*pi),
            ('segment', 4*pi-8), ('ring', (25-9)*pi), ('quarter', 4*pi),
            ('quarter', 2*pi+8), ('half_area', 8*pi), ('half_per', 4*pi+8),
            ('ellipse_area', 5*3*pi), ('ellipse_per', pi*(24-sqrt(18*14))),
            ('hole', 60-4*pi), ('stadium', 32+4*pi), ('stadium', 16+4*pi),
        ]:
            self.check_rounded(topic, value)

    def test_polygons(self):
        for topic, n, a in [('pentagon', 5, 4), ('hexagon', 6, 4), ('octagon', 8, 3)]:
            self.check_rounded(topic, n*a*a/(4*tan(pi/n)))
        for topic, value in [('square_diag', sqrt(50)), ('tri_equal', 9*sqrt(3)),
                             ('tri_sine', 9*sqrt(3)), ('kite_per', 2*(5+sqrt(52))),
                             ('polygon_radius', sqrt(16-4))]:
            self.check_rounded(topic, value)
        for _, n, center, inner in TABLES['plane_regular'][1:]:
            self.assertEqual(center, f'{360//int(n)}°')
            self.assertEqual(inner, f'{180-360//int(n)}°')

    def test_composite_areas(self):
        for topic, value in [('composite', 8*6-3*2), ('lshape', 8*4+5*2),
                             ('frame', 12*8-10*6), ('overlap', 2*6*4-3*2),
                             ('para_cut', 4*4+3*4), ('tri_heron', int(sqrt(8*3*3*2)))]:
            self.assertTrue(PAGES['plane_'+topic].result.endswith(f'= {value} cm²'))

    def test_shoelace(self):
        pts = [(1,1), (7,1), (5,4), (1,4)]
        left, right = zip(*[(x*v,y*u) for (x,y),(u,v) in zip(pts, pts[1:]+pts[:1])])
        self.assertEqual(TABLES['plane_coords_poly'][-1][1:], (str(sum(left)), str(sum(right))))
        area = abs(sum(left)-sum(right))//2
        self.assertTrue(PAGES['plane_coords_poly'].result.endswith(f'= {area} FE'))

    def test_units_and_similarity(self):
        values = [float(row[2].split(' m²')[0].replace(' ', '').replace(',', '.'))
                  for row in TABLES['plane_units'][1:]]
        self.assertEqual(values, [1e-6, 1e-4, .01, 1, 100, 10000, 1000000])
        for length, perimeter, area in TABLES['plane_similar'][1:]:
            self.assertEqual(Fraction(length), Fraction(perimeter))
            self.assertEqual(Fraction(length)**2, Fraction(area))
        self.assertTrue(PAGES['plane_scale'].result.endswith('= 24 m²'))
        self.assertTrue(PAGES['plane_hectare'].result.endswith('= 3 ha'))


if __name__ == '__main__':
    unittest.main()
