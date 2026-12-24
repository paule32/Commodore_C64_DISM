"""Navigation, Darstellung und Gegenrechnungen für die Volumenlehre."""
from fractions import Fraction
from html import unescape
import ast
import math
from math import pi, sqrt
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from solid_facts import BRANCHES, NATIVE, PAGES, ROOT, TABLES
from test_stage810 import AREA_FACTS, MODULE, attr


def sketch(key):
    html = new_fact_html(key, True)
    return ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])


class SolidTests(unittest.TestCase):
    def test_structure(self):
        node = build_knowledge_tree(AREA_FACTS, ())
        for title in ('Mathematik', 'Geometrie', 'Volumen'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, ROOT)
        self.assertEqual([b.key for b in node.children], list(BRANCHES))
        self.assertEqual([b.key for b in node.children[:11]], list(NATIVE))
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
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (16, 68, 68))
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
            with patch('solid_facts.mathjax_head', return_value=''):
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
        self.assertEqual(len({p.sketch for p in PAGES.values()}), 43)
        for key, page in PAGES.items():
            svg = sketch(key)
            self.assertEqual(svg.get('viewBox'), '0 0 480 246')
            self.assertEqual(svg.find('{*}title').text, page.title)
            self.assertNotIn('<svg ', new_fact_html(key, False, web=False))

    def test_native_calculators(self):
        # Gleicher Rechenkern wie im Qt-Dialog, ohne Start der IDE.
        code = [n for n in ast.walk(MODULE)
                if (isinstance(n, ast.FunctionDef) and n.name == '_solve_geometry_fact')
                or (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name)
                    and t.id == '_GEOMETRY_INPUTS' for t in n.targets))]
        namespace = {'math': math}
        exec(compile(ast.Module(body=code, type_ignores=[]), 'd64_dism.py', 'exec'), namespace)
        solve = namespace['_solve_geometry_fact']
        inputs = {
            'volume_cube': (dict(a=4), 64, 96),
            'volume_rectangular': (dict(l=12, b=4, h=3), 144, 192),
            'volume_cylinder': (dict(r=3, h=8), 72*pi, 66*pi),
            'volume_sphere': (dict(r=3), 36*pi, 36*pi),
            'volume_hemisphere': (dict(r=3), 18*pi, 27*pi),
            'volume_ellipsoid': (dict(a=5, b=4, c=3), 80*pi, 199.50),
            'volume_cone': (dict(r=3, h=4), 12*pi, 24*pi),
            'volume_frustum': (dict(R=5, r=2, h=4), 52*pi, 64*pi),
            'volume_square_pyramid': (dict(a=6, h=4), 48, 96),
            'volume_rectangular_pyramid': (dict(l=18, b=10, h=12), 720, 564),
            'volume_triangular_prism': (dict(b=6, h=4, l=8, p=16), 96, 152),
        }
        self.assertEqual(list(inputs), list(NATIVE))
        self.assertEqual(list(inputs), list(ast.literal_eval(attr('VolumeFactWidget', 'FACTS'))))
        for key, (given, volume, surface) in inputs.items():
            with self.subTest(key=key):
                values, supplied = solve(key, given)
                self.assertEqual(supplied, set(given))
                self.assertAlmostEqual(values['V'], volume)
                self.assertAlmostEqual(values['O'], surface, places=2)
                page = PAGES[BRANCHES[key][0]]
                result = str(volume) if isinstance(volume, int) else f'{volume:.2f}'.replace('.', ',')
                self.assertIn(result, page.result)
                self.assertIn(result, page.example.replace('{,}', ','))

    def rounded(self, key, value):
        page = PAGES['solid_'+key]
        expected = f'{value:.2f}'.replace('.', ',')
        self.assertIn(expected, page.result, key)
        self.assertIn(expected, page.example.replace('{,}', ','), key)

    def test_cut_sphere(self):
        # Kugelabschnitt über den Schnittkreis statt über den Kugelradius.
        a, h = 4, 2
        cap = pi*h*(3*a*a+h*h)/6
        self.rounded('cap', cap)
        self.rounded('cap_o', pi*(a*a+2*5*h))
        self.rounded('zone', 4*pi*5**3/3-2*cap)
        self.rounded('shell', (5**3-4**3)*4*pi/3)
        self.rounded('half_o', 3*pi*3**2)

    def test_curved_surfaces(self):
        p = 1.6075
        for key, value in {
            'ell_o': 4*pi*((20**p+15**p+12**p)/3)**(1/p),
            'ell_rot': 4*pi*3**2*2/3, 'cyl_o': 2*pi*3*(8+3),
            'cone_o': pi*3*(3+5), 'fr_o': pi*((5+2)*5+25+4),
            'ball_o': 4*pi*3**2,
        }.items():
            self.rounded(key, value)

    def test_rotations(self):
        for key, value in {
            'rotation': pi*9*4, 'paraboloid': pi*9*8/2, 'torus': (4*pi)*(10*pi),
            'tube': 8*pi*(16-9), 'washer': 8*pi*(16-9),
            'bore': 8*6*4-4*pi, 'capsule': pi*9*6+36*pi,
        }.items():
            self.rounded(key, value)

    def test_polyhedra(self):
        for key, value in [('cube_d', sqrt(32)), ('cube_d', sqrt(48)), ('sq_s', sqrt(34)),
                           ('regular_tetra', 6**3/(6*sqrt(2))), ('hex', 6*sqrt(3)*6)]:
            self.rounded(key, value)
        for key, value, unit in [
            ('step', 8*4*5-3*4*2, 'cm³'), ('composite', 8*4*3+5*4*2, 'cm³'),
            ('roof', (6*4+6)*10, 'm³'), ('slant', 24*4, 'cm³'), ('trap', 5*2*10, 'm³'),
            ('tetra', 6*4*6//6, 'cm³'), ('pyr_fr', (36*12-9*6)//3, 'cm³'),
            ('rp_o', 18*13+10*15+18*10, 'cm²'), ('tri_o', 16*8+2*12, 'm²'),
        ]:
            page = PAGES['solid_'+key]
            self.assertTrue(page.result.endswith(f'= {value} {unit}'), key)
            self.assertIn(f'={value}\\,', page.example, key)

    def test_units_and_scale(self):
        for _, cm, liters in TABLES['solid_units'][1:]:
            a, b = [Fraction(t.rsplit(' ', 1)[0].replace(' ', '').replace(',', '.'))
                    for t in (cm, liters)]
            self.assertEqual(a, 1000*b)
        for factor, area, volume in TABLES['solid_scale'][1:]:
            self.assertEqual(Fraction(factor)**2, Fraction(area))
            self.assertEqual(Fraction(factor)**3, Fraction(volume.replace(' ', '')))
        for height, liters, percent in TABLES['solid_tank'][1:]:
            h, v, p = [int(x.split()[0]) for x in (height, liters, percent)]
            self.assertEqual(h*80*40, v*1000)
            self.assertEqual(v*100, p*160)
        self.assertIn('45 cm³', PAGES['solid_displace'].result)
        self.assertIn('24 l', PAGES['solid_scale'].result)


if __name__ == '__main__':
    unittest.main()
