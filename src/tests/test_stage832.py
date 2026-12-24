"""Prüfung der Konstantentafel, Werte, Aufgaben und Navigation."""
from html import escape, unescape
import math
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from math_constants_fact import CONSTANT_GROUPS, constant_value
from constant_facts import BRANCHES, CATALOG, PAGES, ROOT, constant_overview_html, tree_label


class ConstantTests(unittest.TestCase):
    def test_tree(self):
        root = build_knowledge_tree({}, ())
        math_node = next(n for n in root.children if n.title == 'Mathematik')
        titles = [n.title for n in math_node.children]
        i = titles.index('Konstanten')
        self.assertEqual(titles[i-1:i+2], ['Symbole', 'Konstanten', 'Formeln'])
        node = math_node.children[i]
        self.assertEqual(node.key, ROOT)
        self.assertNotIn(ROOT, NEW_FACT_PAGES)
        self.assertEqual([n.key for n in node.children], list(BRANCHES))
        keys = []
        for group in node.children:
            keys.append(group.key)
            self.assertEqual(group.title, PAGES[group.key].title)
            self.assertEqual(tuple(n.key for n in group.children), BRANCHES[group.key])
            self.assertEqual(len(group.children), 6)
            for leaf in group.children:
                self.assertFalse(leaf.children)
                self.assertEqual(leaf.title, tree_label(leaf.key))
                keys.append(leaf.key)
        self.assertEqual((len(keys), len(set(keys))), (56, 56))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

        physics = next(n for n in root.children if n.title == 'Physik')
        node = next(n for n in physics.children if n.title == 'Konstanten')
        self.assertEqual(node.key, 'physical_constants')
        self.assertFalse(node.children)

    def test_catalog(self):
        self.assertEqual(len(CATALOG), 8)
        self.assertEqual(tuple((title, rows[:4]) for title, rows in CATALOG[:4]), CONSTANT_GROUPS)
        self.assertEqual(len({c.symbol for _, rows in CATALOG for c in rows}), 48)
        for (name, rows), (key, children) in zip(CATALOG, BRANCHES.items()):
            self.assertEqual(PAGES[key].title, name)
            self.assertEqual(rows, tuple(PAGES[c].entry for c in children))
            html = new_fact_html(key, True, False)
            for entry in rows:
                self.assertIn(escape(entry.name), html)
                self.assertIn(escape(constant_value(entry)[0]), html)

    def test_filters(self):
        for dark in (True, False):
            root = constant_overview_html(dark)
            self.assertEqual(root.count('<label '), 9)
            self.assertEqual(root.count('class="example"'), 48)
            self.assertEqual(root.count(r'\(\displaystyle '), 96)
            for i, (name, _) in enumerate(CATALOG, 1):
                self.assertIn(f'<label for="topic{i}">{name}</label>', root)
                self.assertIn(f'#topic{i}:checked ~ section:not(#group{i})', root)
                self.assertIn(f'<section id="group{i}"><h2>{name}</h2>', root)
            fallback = constant_overview_html(dark, False)
            self.assertEqual(fallback.count('class="example"'), 48)
            self.assertNotIn('<input', fallback)

    def test_mathjax_and_source(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertIn("src='config.js'", html)
                    for text in (page.title, page.definition, page.question, page.explanation):
                        self.assertTrue(text)
                        self.assertIn(escape(text), html)
                    expected = [page.formula, page.example]
                    if page.entry:
                        expected.insert(0, constant_value(page.entry)[1])
                        if page.entry.example_tex != page.example:
                            expected.append(page.entry.example_tex)
                    actual = re.findall(r'\\\[(.*?)\\\]', html)
                    self.assertEqual(list(map(unescape, actual)), expected)
                    code = re.findall(r'<code>(.*?)</code>', html)
                    self.assertEqual(list(map(unescape, code)), expected)
                    if key in BRANCHES:
                        self.assertEqual(html.count(r'\('), 6)
                    for h in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>'+h+'</h2>', html)
        self.assertIn('&lt;', new_fact_html('constant_catalan', True))

    def test_text_fallback(self):
        for key, page in PAGES.items():
            with patch('constant_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                for tag in ('<script', '<svg', '<details', r'\[', r'\('):
                    self.assertNotIn(tag, html)
                for text in (page.plain, page.result):
                    self.assertIn(escape(text), html)

    def test_diagrams(self):
        total = 0
        for key, page in PAGES.items():
            html = new_fact_html(key, True)
            if '<svg ' not in html:
                continue
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            total += 1
            self.assertEqual(svg.get('viewBox'), '0 0 480 246')
            self.assertEqual(svg.find('{*}title').text, page.title)
        self.assertEqual(total, 30)

    def test_values(self):
        # Die ersten 16 Einträge prüft test_stage779. Für die neuen Werte
        # zusätzlich trigonometrische Funktionen und definierende Gleichungen nutzen.
        pi, sqrt = math.pi, math.sqrt
        expected = {
            'rt5': math.hypot(2, 1), 'rt10': math.hypot(3, 1),
            'cube3': 3**(1/3), 'fourth': sqrt(sqrt(2)),
            'ln3': math.log(3), 'log2e': 1/math.log(2),
            'z4': math.fsum(1/n**4 for n in range(1, 10001)),
            'z6': math.fsum(1/n**6 for n in range(1, 1001)),
            'deg': math.radians(1), 'rad': math.degrees(1),
            's45': math.sin(pi/4), 's60': math.sin(pi/3),
            't30': math.tan(pi/6), 't22': math.tan(pi/8),
            'area': pi/4, 'triangle': math.sin(pi/3)/2, 'hex': 3*math.sin(pi/3),
            'ball': 4*pi/3, 'diam': (4*pi/3)/8, 'tetra': 1/(6*sqrt(2)),
            'gauss': sqrt(2*pi), 'density': 1/sqrt(2*pi), 'absmean': sqrt(2/pi),
            'poisson': 1/math.e, 'uniform': 1/3-1/4, 'projection': 2/pi,
            'bronze': (3+sqrt(13))/2, 'small': 2/(1+sqrt(5)),
        }
        for name, value in expected.items():
            entry = PAGES['constant_'+name].entry
            self.assertEqual(entry.decimal, f'{value:.8f}'.replace('.', ','), name)
        functions = {
            'dottie': lambda x: x-math.cos(x), 'omega': lambda x: x*math.exp(x)-1,
            'tribo': lambda x: x**3-x**2-x-1, 'plastic': lambda x: x**3-x-1,
        }
        for name, f in functions.items():
            x = float(PAGES['constant_'+name].entry.decimal.replace(',', '.'))
            self.assertGreater(x, 0)
            self.assertLess(f(x-5e-9), 0)
            self.assertGreater(f(x+5e-9), 0)

    def test_examples(self):
        pi, sqrt = math.pi, math.sqrt
        for key, result, digits in (
            ('pi', pi*3**2, 2), ('tau', 8*pi/2, 2), ('rt5', math.hypot(6,3), 2),
            ('rt10', math.hypot(6,2), 2), ('ln3', math.log(3)/.2, 4),
            ('e', 1.01**100, 5), ('z4', pi**4/96, 5), ('z6', pi**6/(945*64), 6),
            ('ball', 4*pi*27/3, 2), ('diam', pi*216/6, 2), ('tetra', 18*sqrt(2), 2),
            ('density', 1/sqrt(8*pi), 5), ('absmean', 3*sqrt(2/pi), 5),
            ('poisson', 1-math.exp(-1), 5), ('projection', 10/pi, 5),
            ('dottie', math.cos(math.cos(1)), 5), ('bronze', 2/(3+sqrt(13)), 5),
        ):
            page = PAGES['constant_'+key]
            formatted = f'{result:.{digits}f}'.replace('.', ',')
            self.assertIn(formatted, page.result, key)
            self.assertIn(formatted.replace(',', '{,}'), page.example, key)
        self.assertEqual(1j**23, -1j)
        self.assertIn('= −i', PAGES['constant_imag'].result)


if __name__ == '__main__':
    unittest.main()
