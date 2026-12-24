"""Formelkapitel, gemeinsame Datenbasis, Rechenwege und Darstellungsvarianten."""
from html import escape, unescape
import math
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from formula_facts import MATH_FORMULAS, physical_formulas_html
from formula_lessons import BRANCHES, CATALOG, PAGES, ROOT, formula_overview_html
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


class FormulaLessonTests(unittest.TestCase):
    def test_tree(self):
        tree = build_knowledge_tree({}, ())
        def formulas(category):
            parent = next(n for n in tree.children if n.title == category)
            return next(n for n in parent.children if n.title == 'Formeln')
        root = formulas('Mathematik')
        self.assertEqual(root.key, ROOT)
        self.assertNotIn(ROOT, NEW_FACT_PAGES)
        self.assertEqual([n.key for n in root.children], list(BRANCHES))
        self.assertEqual(len(root.children), 10)
        keys = []
        for group in root.children:
            self.assertEqual(group.title, PAGES[group.key].title)
            self.assertEqual(tuple(n.key for n in group.children), BRANCHES[group.key])
            self.assertEqual(len(group.children), 8)
            keys.append(group.key)
            for leaf in group.children:
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                self.assertFalse(leaf.children)
                keys.append(leaf.key)
        self.assertEqual(len(set(keys)), 90)
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))
        self.assertEqual(formulas('Physik').key, 'physical_formulas')
        self.assertFalse(formulas('Physik').children)
        self.assertEqual(physical_formulas_html(True).count('class="calculation"'), 30)

    def test_catalog(self):
        self.assertEqual(tuple((name, rows[:5]) for name, rows in CATALOG[:6]), MATH_FORMULAS)
        self.assertEqual(len({entry.name for _, rows in CATALOG for entry in rows}), 80)
        for (title, rows), (key, children) in zip(CATALOG, BRANCHES.items(), strict=True):
            self.assertEqual(title, PAGES[key].title)
            self.assertEqual(rows, tuple(PAGES[c].row for c in children))
            table = new_fact_html(key, True, False)
            for row in rows:
                self.assertIn(escape(row.name), table)
                self.assertIn(escape(row.plain), table)

    def test_overview(self):
        for dark in (True, False):
            root = formula_overview_html(dark)
            self.assertEqual(root.count('<label '), 11)
            self.assertEqual(root.count('class="calculation"'), 80)
            self.assertEqual(root.count(r'\(\displaystyle '), 160)
            self.assertIn('table-layout: fixed', root)
            fallback = formula_overview_html(dark, False)
            self.assertNotIn('<input', fallback)
            self.assertNotIn('<script', fallback)
            for i, (topic, entries) in enumerate(CATALOG, 1):
                self.assertIn(f'<label for="topic{i}">{topic}</label>', root)
                self.assertIn(f'#topic{i}:checked ~ section:not(#group{i})', root)
                for entry in entries:
                    self.assertIn(escape(entry.tex), root)
                    self.assertIn(escape(entry.example_tex), root)
                    self.assertIn(escape(entry.example), fallback)

    def test_mathjax(self):
        for key, page in PAGES.items():
            row = page.row
            for dark in (False, True):
                with self.subTest(key=key, dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn("src='tex-svg-full.js'", html)
                    for text in (row.name, row.meaning, row.context, page.explanation):
                        self.assertTrue(text)
                        self.assertIn(escape(text), html)
                    expected = [row.tex, page.step_tex, row.example_tex]
                    for pattern in (r'\\\[(.*?)\\\]', r'<code>(.*?)</code>'):
                        self.assertEqual(list(map(unescape, re.findall(pattern, html))), expected)
                    self.assertEqual(html.count(r'\('), 8 if key in BRANCHES else 0)
                    for title in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>'+title+'</h2>', html)
        self.assertIn('&amp;', new_fact_html('formula_matrix', True))
        self.assertIn('&lt;', new_fact_html('formula_division', True))

    def test_fallback(self):
        for key, page in PAGES.items():
            with patch('formula_lessons.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                for tag in ('<script', '<svg', '<details', r'\[', r'\('):
                    self.assertNotIn(tag, html)
                for value in (page.row.plain, page.step, page.row.example):
                    self.assertIn(escape(value), html)

    def test_sketches(self):
        count = 0
        for key, page in PAGES.items():
            html = new_fact_html(key, True)
            if '<svg ' in html:
                svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
                self.assertEqual(svg.get('viewBox'), '0 0 480 246')
                self.assertEqual(svg.find('{*}title').text, page.title)
                count += 1
        self.assertEqual(count, 34)

    def test_examples(self):
        from math import pi, sqrt, sin, radians
        for key, value, places in (
            ('sequences', 200*1.1**2, 0), ('compound', 1000*1.05**2, 2),
            ('gsum', sum(3*2**n for n in range(5)), 0),
            ('trapezoid', (10+6)*4/2, 0), ('cylinder', pi*4*6, 2), ('cone', pi*4*6/3, 2),
            ('trig', math.degrees(math.atan2(3,4)), 2),
            ('sinerule', 5*sin(radians(45))/sin(radians(30)), 2),
            ('cosrule', sqrt(25+64-80*math.cos(radians(60))), 0),
            ('sumangle', sin(radians(75)), 5), ('norm', math.hypot(2,-3,6), 0),
            ('negative', 5**-3, 3), ('log_base', math.log(8,4), 1),
            ('variation', math.perm(8,3), 0), ('repeat', 3**4, 0),
            ('perm', math.factorial(6)//(math.factorial(3)*2), 0),
            ('lcm', math.lcm(12,18), 0), ('gcd', math.gcd(48,18), 0),
            ('factorial', math.factorial(5), 0), ('inclusion', 14+9-4, 0),
        ):
            row = PAGES['formula_'+key].row
            answer = f'{value:.{places}f}'.replace('.', ',')
            plain = row.example.replace(' ', '')
            tex = row.example_tex.replace(r'\,', '')
            self.assertIn(answer, plain, key)
            self.assertIn(answer.replace(',', '{,}'), tex, key)

    def test_matrix_product_and_inverse(self):
        def product(a, b):
            return [[sum(x*y for x,y in zip(row, col)) for col in zip(*b)] for row in a]
        a = [[1,2], [0,1]]
        b = [[3,1], [2,4]]
        self.assertIn(str(product(a,b)), PAGES['formula_matrix'].row.example)
        adj = [[4,-1], [-2,3]]
        self.assertEqual(product(b, adj), [[10,0],[0,10]])
        self.assertIn(str(adj).replace('-', '−'), PAGES['formula_inv'].row.example)


if __name__ == '__main__':
    unittest.main()
