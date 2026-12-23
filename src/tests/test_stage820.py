"""Navigation und Gegenrechnungen für das Kommutativgesetz."""
from decimal import Decimal
from fractions import Fraction
from html import unescape
from itertools import product
from math import prod
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from commutative_facts import BRANCHES, FIGURES, PAGES, ROOT, TABLES
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


class CommutativeTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra'):
            node = next(n for n in node.children if n.title == title)
        siblings = [c.key for c in node.children]
        i = siblings.index('law_commutative')
        self.assertEqual(siblings[i-1:i+2], ['root_rules', ROOT, 'law_associative_add'])
        root = node.children[i]
        self.assertEqual(root.title, 'Kommutativgesetz')
        keys = [ROOT]
        self.assertEqual([x.key for x in root.children], list(BRANCHES))
        for branch in root.children:
            keys.append(branch.key)
            self.assertIn(branch.title, new_fact_html(ROOT, True))
            self.assertEqual(tuple(n.key for n in branch.children), BRANCHES[branch.key])
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                keys.append(leaf.key)
                self.assertIn(leaf.title, new_fact_html(branch.key, True))
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (6, 38, 38))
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
            with patch('commutative_facts.mathjax_head', return_value=''):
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

    def check_value(self, suffix, value):
        answer = str(value).replace('-', '−').replace('.', ',').replace(' ', '')
        actual = PAGES['comm_'+suffix].result.replace(' ', '')
        self.assertIn('='+answer, actual, suffix)

    def test_arithmetic(self):
        cases = {
            'add': 9+6, 'add_signed': -9+4, 'add_terms': (4+2)+(3*4-1),
            'add_fraction': Fraction(1,4)+Fraction(1,3),
            'add_decimal': Decimal('0.85')+Decimal('1.75'),
            'mul': 5*8, 'mul_array': 4*3, 'mul_signed': -6*7,
            'mul_fraction': Fraction(3,5)*Fraction(2,3),
            'mul_decimal': Fraction(12,10)*Fraction(25,100),
            'mul_terms': (3*2)*(4*5), 'apply': 38+17+62, 'pair_sum': sum((26,37,74,63)),
            'pair_product': prod((25,8,4,125)), 'difference': 53-18+47,
            'group': 2+8+5, 'distribute': (20+3)*4, 'linear': -3+8,
        }
        for topic, value in cases.items():
            self.check_value(topic, float(value) if topic == 'mul_decimal' else value)

    def test_counterexamples(self):
        for topic, a, b in (
                ('sub', 10-3, 3-10), ('div', Fraction(12,3), Fraction(3,12)),
                ('power', 2**5, 5**2), ('limits', 2**3, 3**2),
                ('compose', 2*3+1, 2*(3+1)),
                ('text', '"'+('12'+'3')+'"', '"'+('3'+'12')+'"')):
            self.assertNotEqual(a,b)
            for result in (a,b):
                self.assertIn(str(result).replace('-', '−'), PAGES['comm_'+topic].result)
        self.assertEqual(2**4, 4**2)

    def test_sets_and_logic(self):
        a,b = {1,2,4}, {2,3,4}
        for topic, result in [('union',a|b), ('intersection',a&b)]:
            self.check_value(topic, '{'+', '.join(map(str,sorted(result)))+'}')
        for suffix, op in [('and', min), ('or', max), ('xor', lambda x,y:(x+y)%2),
                           ('logic', lambda x,y:x^y)]:
            rows = TABLES['comm_'+suffix][1:]
            self.assertEqual(len(rows), 4)
            for row, (x,y) in zip(rows, product(range(2),repeat=2)):
                self.assertEqual(tuple(map(int,row)), (x,y,op(x,y),op(y,x)))
        self.check_value('xor', format(0b1010^0b1100,'04b')+'₂')

    def test_vectors(self):
        u,v = (3,1), (1,2)
        self.check_value('vector', tuple(x+y for x,y in zip(u,v)))
        self.check_value('dot', sum(x*y for x,y in zip(u,v)))
        def cross(a,b):
            return tuple(a[i]*b[j]-a[j]*b[i] for i,j in [(1,2),(2,0),(0,1)])
        ex,ey = (1,0,0),(0,1,0)
        self.assertEqual(cross(ex,ey), (0,0,1))
        self.assertEqual(cross(ey,ex), (0,0,-1))
        self.assertIn('−e_z', PAGES['comm_cross'].result)

    def test_matrices(self):
        a,b = [[1,2],[3,4]], [[0,5],[-1,2]]
        self.check_value('matrix_sum', [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)])
        a,b = [[1,1],[0,1]], [[1,0],[1,1]]
        ab,ba = matmul(a,b),matmul(b,a)
        self.assertNotEqual(ab,ba)
        self.assertEqual(PAGES['comm_matrix_product'].result, f'AB = {ab} ≠ {ba} = BA')
        for row, matrix in zip(TABLES['comm_matrix_product'][1:],(a,b,ab,ba)):
            self.assertEqual(row[1:], tuple(str(tuple(r)) for r in matrix))
        d,e = [[2,0],[0,3]], [[5,0],[0,4]]
        self.assertEqual(matmul(d,e),matmul(e,d))
        self.check_value('diagonal',matmul(d,e))

    def test_figures(self):
        for key in FIGURES:
            html = new_fact_html(key, True)
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            self.assertTrue(svg.find('{*}title').text)
            self.assertIn(key, TABLES)
            points = svg.findall('.//{*}circle')
            if key == 'comm_mul_array':
                for offset, rows, cols in [(0,3,4),(12,4,3)]:
                    group = points[offset:offset+12]
                    self.assertEqual(len(group),rows*cols)
                    self.assertEqual(len({p.get('cx') for p in group}),cols)
                    self.assertEqual(len({p.get('cy') for p in group}),rows)
            elif key == 'comm_add_count':
                labels = [p.text for p in svg.findall('.//{*}text') if p.text.startswith('+')]
                self.assertEqual(labels, ['+2','+5','+5','+2'])
                self.assertEqual([p.get('cx') for p in points],['431','431'])
            elif key == 'comm_vector':
                labels = [p.text for p in svg.findall('.//{*}text')]
                for row in TABLES[key][1:]:
                    for cell in row[1:]:
                        self.assertIn(cell, labels)


if __name__ == '__main__':
    unittest.main()
