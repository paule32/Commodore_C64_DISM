"""Stage 824 – Navigation, Formeln, Mengenbeispiele und Diagramme."""
from ast import literal_eval
from fractions import Fraction
from html import unescape
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from set_facts import BRANCHES, NUMBER_TOPICS, PAGES, RANGES, ROOT, TABLES, VENN
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


def diagram(key):
    html = new_fact_html(key, True)
    return ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])


class SetFactsTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra', 'Mengen'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, ROOT)
        self.assertEqual([n.key for n in node.children],
                         [*BRANCHES, 'number_sets', 'number_systems'])
        self.assertEqual(len(BRANCHES), 7)
        self.assertEqual(sum(map(len, BRANCHES.values())), 40)
        self.assertEqual(len(NUMBER_TOPICS), 7)
        keys = [ROOT]
        for branch in node.children:
            self.assertIn(branch.title, new_fact_html(ROOT, True))
            if branch.key == 'number_systems':
                self.assertEqual([n.key for n in branch.children
                                  if n.key in ('number_arithmetic', 'number_conversions')],
                                 ['number_arithmetic', 'number_conversions'])
                continue
            if branch.key == 'number_sets':
                children = NUMBER_TOPICS
                self.assertNotIn(branch.key, NEW_FACT_PAGES)
            else:
                keys.append(branch.key)
                children = BRANCHES[branch.key]
                self.assertEqual(branch.title, PAGES[branch.key].title)
            self.assertEqual(tuple(n.key for n in branch.children), children)
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                keys.append(leaf.key)
                if branch.key in BRANCHES:
                    self.assertIn(leaf.title, new_fact_html(branch.key, False))
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
        self.assertEqual(len(keys), 55)
        self.assertCountEqual(keys, list(PAGES))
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
            with patch('set_facts.mathjax_head', return_value=''):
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

    def test_membership_and_partition(self):
        rows = TABLES[ROOT][1:]
        self.assertEqual([int(x) for x,yes,_ in rows if yes == 'Ja'], [2,4,6])
        for x,yes,statement in rows:
            self.assertEqual(yes == 'Ja', int(x)%2 == 0)
            self.assertEqual('∈' in statement, yes == 'Ja')
        universe = set(range(1,7))
        blocks = [literal_eval(row[1]) for row in TABLES['sets_partition'][1:]]
        self.assertEqual(blocks, [{x for x in universe if x%3 == i} for i in range(3)])
        self.assertEqual(set.union(*blocks), universe)
        self.assertEqual(sum(map(len,blocks)), len(universe))

    def test_venn(self):
        u,a,b = set(range(1,7)),{1,2,3},{3,4,5}
        expected = {'sets_union': a|b, 'sets_intersection': a&b, 'sets_difference': a-b,
                    'sets_reverse': b-a, 'sets_symmetric': a^b, 'sets_complement': u-a}
        self.assertEqual(VENN, expected)
        for k,values in expected.items():
            self.assertEqual(literal_eval(PAGES[k].result.split(' = ')[-1]), values)
            svg = diagram(k)
            self.assertEqual(len(svg.findall('.//{*}circle')), 2)
            self.assertEqual({int(t.text) for t in svg.findall(".//{*}text[@font-weight='bold']")},
                             values)
        for row in TABLES['sets_operations'][1:]:
            x = int(row[0])
            self.assertEqual(list(map(int,row[1:])),
                             [int(x in s) for s in (a,b,*expected.values())])

    def test_laws(self):
        u = {1,2,3}
        subsets = [{x for x,flag in zip(sorted(u),mask) if flag}
                   for mask in product((False,True),repeat=3)]
        for a,b,c in product(subsets,repeat=3):
            self.assertEqual(a & (b | c), (a & b) | (a & c))
            self.assertEqual(a | (b & c), (a | b) & (a | c))
            self.assertEqual(u - (a | b), (u-a) & (u-b))
            self.assertEqual(u - (a & b), (u-a) | (u-b))
            self.assertEqual(a | (a & b), a)
            self.assertEqual(a & (a | b), a)
            self.assertEqual(len(a|b), len(a)+len(b)-len(a&b))
        self.assertIn('= {6}', PAGES['sets_demorgan'].result)
        self.assertIn('= {1, 2}', PAGES['sets_distributive'].result)

    def test_power_and_inclusion(self):
        rows = TABLES['sets_count'][1:]
        self.assertEqual([bits for bits,_,_ in rows], [f'{n:03b}' for n in range(8)])
        for bits,label,count in rows:
            subset = [k for k,b in zip('abc',bits) if b == '1']
            self.assertEqual(int(count), len(subset))
            self.assertEqual(label, '{'+', '.join(subset)+'}' if subset else '∅')
        counts = [int(row[1].split(' = ')[-1]) for row in TABLES['sets_inclusion'][1:]]
        self.assertEqual(counts, [14-5,11-5,5,24-(14+11-5)])
        self.assertIn(f'= {sum(counts[:3])},', PAGES['sets_inclusion'].result)

    def test_products_relations_and_functions(self):
        pairs = [literal_eval(v) for row in TABLES['sets_products'][1:] for v in row[1:]]
        self.assertEqual(pairs, list(product((1,2),(3,4,5))))
        self.assertEqual(set(pairs), literal_eval(PAGES['sets_products'].result.split(' = ')[1]))
        relation = {(a,b) for a,row in enumerate(TABLES['sets_relation'][1:],1)
                    for b,val in enumerate(row[1:],1) if val == 'Ja'}
        self.assertEqual(relation, {(a,b) for a,b in product((1,2,3),repeat=2) if a<b})
        self.assertEqual(relation, literal_eval(PAGES['sets_relation'].result.split(' = ')[1]))
        graph = literal_eval(PAGES['sets_function'].result.split(' = ')[1].replace('−','-'))
        self.assertEqual(graph, {(x,x*x) for x in (-2,0,2)})

    def test_intervals(self):
        cases = {
            'sets_intervals': lambda x: -2 <= x < 2,
            'sets_open': lambda x: x*x < 4,
            'sets_closed': lambda x: abs(x) <= 2,
            'sets_half': lambda x: -2 <= x < 0 or 0 <= x < 2,
            'sets_unbounded': lambda x: 2*x-3 >= 1,
            'sets_range': lambda x: -2 <= x <= 1 and 0 < x <= 2,
        }
        self.assertEqual(set(RANGES), set(cases))
        for key,(a,b,include_a,include_b) in RANGES.items():
            for n in range(-16,17):
                x = Fraction(n,4)
                inside = (a<x or (a==x and include_a)) and (
                    b is None or x<b or (x==b and include_b))
                self.assertEqual(inside,cases[key](x), (key,x))
            svg = diagram(key)
            endpoints = [(int(t.get('cx')), t.get('class')) for t in svg.findall('.//{*}circle')]
            self.assertEqual(endpoints, [(240+62*x,'closed' if closed else 'open')
                for x,closed in ((a,include_a),(b,include_b)) if x is not None])
            self.assertEqual(bool(svg.findall(".//{*}path[@class='marked']")), b is None)

    def test_number_domains(self):
        self.assertIn('ℕ₀', PAGES['sets_natural'].plain)
        self.assertEqual(Fraction('-0.75'), Fraction(-3,4))
        self.assertIn('−3/4', PAGES['sets_rational'].result)
        self.assertIn('−5 ∉ ℕ₀', PAGES['sets_integer'].result)
        self.assertIn('2 < √7 < 3', PAGES['sets_real'].result)
        self.assertTrue(2**2 < 7 < 3**2)
        self.assertEqual({z**2 for z in (-2j,2j)}, {-4})
        self.assertIn('L = {−2i, 2i}', PAGES['sets_complex'].result)


if __name__ == '__main__':
    unittest.main()
