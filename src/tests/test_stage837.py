"""Navigation, Beispiele, Schaltfunktionen und kanonische Normalformen ohne Qt prüfen."""
import re
import unittest
from itertools import product
from unittest.mock import patch

from boolean_lessons import evaluate, parse
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from truth_lessons import BRANCHES, GROUPS, PAGES, ROOT, normal_form, truth_overview_html
from truth_tables_fact import TABLE_GROUPS


class TruthLessons(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        info = next(n for n in tree.children if n.title == 'Informatik')
        algebra = next(n for n in info.children if n.key == 'boolean_algebra')
        root = algebra.children[0]
        self.assertEqual((root.key, root.title), (ROOT, 'Wahrheits-Tabellen'))
        self.assertEqual([n.key for n in root.children], list(BRANCHES))
        self.assertEqual([len(n.children) for n in root.children], [4,4,4,6,6,6,6])
        keys = []
        for g in root.children:
            keys.append(g.key)
            self.assertEqual(g.title, PAGES[g.key].name)
            self.assertEqual(tuple(n.key for n in g.children), BRANCHES[g.key])
            for n in g.children:
                self.assertEqual(n.title, PAGES[n.key].name)
                self.assertFalse(n.children)
                keys.append(n.key)
        self.assertEqual(len(set(keys)), 43)
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_inventory_and_overview(self):
        self.assertEqual(GROUPS[:4], TABLE_GROUPS)
        self.assertEqual(sum(len(t.rows) for _, tables in GROUPS for t in tables), 212)
        for dark in (True, False):
            html = truth_overview_html(dark)
            self.assertEqual(html.count('<table '), 36)
            self.assertEqual(html.count('<label '), 8)
            self.assertEqual(html.count('class="selected"'), 36)
            plain = truth_overview_html(dark, False)
            self.assertNotIn('<script', plain)
            for i, (name, tables) in enumerate(GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{name}</label>', html)
                for t in tables:
                    self.assertIn(t.name, html)
                    self.assertIn(t.calculation, plain)

    def test_equivalent_forms_and_examples(self):
        for _, tables in GROUPS:
            for t in tables:
                with self.subTest(t.name):
                    terms = [t.expression, normal_form(t, 1), normal_form(t, 0)]
                    self.assertEqual([r[:-1] for r in t.rows],
                                     list(product((0,1), repeat=len(t.inputs))))
                    for row in t.rows:
                        env = dict(zip('ABC', row[:-1]))
                        self.assertIn(row[-1], (0,1))
                        for term in terms:
                            self.assertEqual(evaluate(parse(term), env, {}), row[-1], term)
                    self.assertNotRegex(t.calculation, '[ABC]')
                    self.assertTrue(t.calculation.endswith(' = '+str(int(t.evaluate(*t.inputs)))))
        self.assertEqual(normal_form(PAGES['truth_false'].table, 1), '0')
        self.assertEqual(normal_form(PAGES['truth_true'].table, 0), '1')

    def test_circuits(self):
        for a,b,c in product((0,1), repeat=3):
            def y(slug):
                return int(PAGES['truth_'+slug].table.evaluate(a,b,c))
            self.assertEqual(y('sum')+2*y('carry'), a+b+c)
            self.assertEqual(y('difference')-2*y('borrow'), a-b-c)
            self.assertEqual(y('majority'), y('carry'))
            self.assertEqual(y('odd')+y('even'), 1)
            self.assertEqual(y('equal')+y('different'), 1)
            self.assertEqual(y('mux'), (a,b)[c])
            self.assertEqual(y('one'), int(a+b+c == 1))

    def test_pages(self):
        for key,p in PAGES.items():
            with self.subTest(key):
                html = new_fact_html(key, True)
                for part in ('Definition','Mathematische Formel','Beispiel','Wahrheitstabelle',
                             'tex-svg-full.js', '../boolean_examples.js', 'TeX für MathJax anzeigen'):
                    self.assertIn(part, html)
                self.assertGreaterEqual(html.count(r'\['), 2)
                self.assertEqual(html.count(r'\['), html.count(r'\]'))
                self.assertEqual(html.count('aria-current="true"'), 1)
                code = ''.join(map(str,p.table.inputs))
                self.assertIn(f'data-start="{code}"', html)
                self.assertIn(f'data-input="{code}" class="selected"', html)
                rows = re.findall(r'<tr data-input="([01]+)"[^>]*>(.*?)</tr>',html)
                self.assertEqual(len(rows), len(p.table.rows))
                for i,(bits, cells) in enumerate(rows):
                    self.assertEqual(int(bits,2), i)
                    numbers = [int(x) for x in re.findall(r'<td>(\d+)</td>',cells)]
                    column = -2 if key in ('truth_sum','truth_difference') else -1
                    self.assertEqual(numbers[0], i)
                    self.assertEqual(numbers[column], p.table.rows[i][-1])
                with patch('boolean_lessons.mathjax_head',return_value=''):
                    for web in (True,False):
                        plain = new_fact_html(key, False, web)
                        self.assertNotIn('<script', plain)
                        self.assertNotIn('logic-reset" type=', plain)
                        for part in (p.name, p.meaning, p.rule, p.example, p.table.example):
                            self.assertIn(part, plain)
                        if key not in BRANCHES:
                            for target in (0,1):
                                self.assertIn(normal_form(p.table, target), plain)


if __name__ == '__main__':
    unittest.main()
