"""Tests für die erweiterte Symboltafel und ihre Fachseiten."""
from fractions import Fraction
from html import escape, unescape
import itertools
import math
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from math_symbols_fact import SYMBOL_GROUPS
from symbol_facts import BRANCHES, CATALOG, PAGES, ROOT, symbol_overview_html, tree_label


def glyph(value):
    return value[0] if isinstance(value, tuple) else value


class SymbolTests(unittest.TestCase):
    def test_tree(self):
        root = build_knowledge_tree({}, ())
        math_node = next(n for n in root.children if n.title == 'Mathematik')
        titles = [n.title for n in math_node.children]
        i = titles.index('Symbole')
        self.assertEqual(titles[i-1:i+2], ['Trigonometrie', 'Symbole', 'Konstanten'])
        node = math_node.children[i]
        self.assertEqual(node.key, ROOT)
        self.assertNotIn(ROOT, NEW_FACT_PAGES)
        self.assertEqual([n.key for n in node.children], list(BRANCHES))
        keys = []
        for group in node.children:
            keys.append(group.key)
            self.assertEqual(group.title, PAGES[group.key].title)
            self.assertEqual(tuple(n.key for n in group.children), BRANCHES[group.key])
            self.assertEqual(len(group.children), 8)
            for leaf in group.children:
                self.assertFalse(leaf.children)
                self.assertEqual(leaf.title, tree_label(leaf.key))
                keys.append(leaf.key)
        self.assertEqual((len(keys), len(set(keys))), (108,108))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_catalog_matches_branches(self):
        self.assertEqual(CATALOG[:8], SYMBOL_GROUPS)
        self.assertEqual(len(CATALOG), 12)
        self.assertEqual(len(BRANCHES), len(CATALOG))
        for (name, rows), (key, children) in zip(CATALOG, BRANCHES.items()):
            self.assertEqual(PAGES[key].title, name)
            self.assertEqual([glyph(row[0]) for row in rows], [PAGES[k].symbol for k in children])
            html = new_fact_html(key, True, False)
            for k in children:
                self.assertIn(escape(PAGES[k].title), html)
                self.assertIn(escape(PAGES[k].symbol), html)
        self.assertEqual(len({p.symbol for p in PAGES.values() if p.symbol}), 96)

    def test_filters(self):
        for dark in (True, False):
            root = symbol_overview_html(dark)
            self.assertEqual(root.count('<label '), 13)
            self.assertEqual(root.count('class="example"'), 96)
            self.assertEqual(root.count(r'\(\displaystyle '), 192)
            for i, (name, _) in enumerate(CATALOG, 1):
                self.assertIn(f'<label for="topic{i}">{name}</label>', root)
                self.assertIn(f'#topic{i}:checked ~ section:not(#group{i})', root)
                self.assertIn(f'<section id="group{i}"><h2>{name}</h2>', root)
            fallback = symbol_overview_html(dark, False)
            self.assertEqual(fallback.count('class="example"'), 96)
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
                    expected = [s for s in (page.tex, page.formula, page.example) if s]
                    actual = re.findall(r'\\\[(.*?)\\\]', html)
                    self.assertEqual(list(map(unescape, actual)), expected)
                    code = re.findall(r'<code>(.*?)</code>', html)
                    self.assertEqual(list(map(unescape, code)), expected)
                    if key in BRANCHES:
                        self.assertEqual(html.count(r'\('), 8)
                    for h in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>'+h+'</h2>', html)
        self.assertIn('&lt;', new_fact_html('symbol_less', True))
        self.assertIn('&amp;', new_fact_html('symbol_transpose', False))

    def test_text_fallback(self):
        for key, page in PAGES.items():
            with patch('symbol_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                for tag in ('<script', '<svg', '<details', r'\[', r'\('):
                    self.assertNotIn(tag, html)
                for text in (page.symbol, page.plain, page.result):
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
            if key in ('symbol_closed','symbol_open','symbol_halfopen'):
                markers = [c.get('class') for c in svg.findall('.//{*}circle')]
                self.assertEqual(markers, {'symbol_closed':['point','point'],
                                          'symbol_open':['hollow','hollow'],
                                          'symbol_halfopen':['point','hollow']}[key])
        self.assertEqual(total, 36)

    def test_logic(self):
        html = new_fact_html('symbol_logic', True, False)
        rows = re.findall(r'<tr>(.*?)</tr>', html)
        self.assertEqual(len(rows), 14)
        for row, (p,q) in zip(rows[1:5], itertools.product((True,False),repeat=2)):
            values = re.findall(r'<td>([WF])</td>',row)
            self.assertEqual([v == 'W' for v in values],
                             [p,q,not p,p and q,p or q,not (p and not q),p == q])
            self.assertEqual(not (p and q), (not p) or (not q))

    def test_set_operations(self):
        a,b = {1,2,3}, {3,4,5}
        for key, result in [('union',a|b), ('intersect',a&b), ('difference',a-b)]:
            answer = '{'+', '.join(map(str,sorted(result)))+'}'
            self.assertIn(answer, PAGES['symbol_'+key].result)
        self.assertTrue(PAGES['symbol_size'].result.endswith('= '+str(len(a|b))))
        self.assertEqual(PAGES['symbol_powerset'].result.count('∅'), 1)

    def test_numeric_examples(self):
        for topic, value in {
            'add':-2+5, 'subtract':7-(-3), 'times':4*3, 'dot':6*14,
            'fraction':(8+4)//(2+1), 'percent':80//4, 'power':2**7,
            'factorial':math.factorial(5), 'mod':29%6, 'delta':7-12,
            'sum':sum(i*i for i in range(1,5)), 'product':math.prod(range(2,9,2)),
            'det':2*4-3, 'mean':(2+4+4+6)//4, 'variance':(2**2+(-2)**2)//2,
            'gcd':math.gcd(18,12), 'lcm':math.lcm(6,8), 'binomial':math.comb(5,2),
            'floor':math.floor(-2.3), 'ceil':math.ceil(23/5),
        }.items():
            answer = str(value).replace('-', '−')
            self.assertTrue(PAGES['symbol_'+topic].result.endswith('= '+answer), topic)
        self.assertEqual(abs(Fraction(1,3)-Fraction(33,100)), Fraction(1,300))

    def test_probability(self):
        omega = set(range(1,7))
        even = {x for x in omega if x%2==0}
        self.assertIn(str(Fraction(len(even & {4,5,6}), len(even))),
                      PAGES['symbol_conditional'].result)
        self.assertIn(str(Fraction(len(omega-{6}), len(omega))),
                      PAGES['symbol_complement'].result)
        self.assertIn(str(Fraction(2,6)), PAGES['symbol_prob'].result)
        self.assertIn('22,5 %', PAGES['symbol_stats'].result)


if __name__ == '__main__':
    unittest.main()
