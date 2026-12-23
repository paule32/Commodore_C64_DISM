"""Navigation und Gegenrechnungen für das Assoziativgesetz Addition."""
from decimal import Decimal
from fractions import Fraction
from html import unescape
from itertools import product
from ast import literal_eval
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from associative_addition_facts import BRANCHES, FIGURES, PAGES, ROOT, TABLES
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


class AssociativeAdditionTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra'):
            node = next(n for n in node.children if n.title == title)
        siblings = [c.key for c in node.children]
        i = siblings.index('law_associative_add')
        self.assertEqual(siblings[i-1:i+2], ['law_commutative', ROOT, 'law_associative_multiply'])
        root = node.children[i]
        self.assertEqual(root.title, 'Assoziativgesetz Addition')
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
            with patch('associative_addition_facts.mathjax_head', return_value=''):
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

    def check_result(self, topic, number):
        text = str(number).replace('.', ',').replace('-', '−')
        self.assertIn('= '+text, PAGES['assoc_add_'+topic].result, topic)

    def test_exact_arithmetic(self):
        for topic, nums in {
            'basics': (5,3,7), 'steps': (16,9,1), 'tree': (2,3,5), 'line': (2,3,4),
            'natural': (12,8,7), 'integer': (6,-9,4), 'numbers': (-2,Fraction(1,2),Fraction(3,2)),
            'fraction': (Fraction(1,3),Fraction(1,4),Fraction(3,4)),
            'decimal': (Decimal('2.35'),Decimal('1.65'),Decimal('0.80')),
            'strategy': (57,18,82), 'round': (468,37,63), 'inverse': (85,27,-27),
            'minus': (120,-17,-13), 'swap': (28,19,72), 'functions': (3**2,2*3,1),
            'variable': (9,14,6),
        }.items():
            a,b,c = nums
            self.assertEqual((a+b)+c, a+(b+c))
            self.check_result(topic, sum(nums))
        self.check_result('sigma', sum(i*i for i in range(1,6)))
        self.check_result('many', sum(range(1,7)))
        self.check_result('pairs', sum((15,35,28,22)))
        a,b,c = 1+2j,3-1j,-2+4j
        self.assertEqual((a+b)+c,a+(b+c))
        self.assertEqual(a+b+c,2+5j)
        self.check_result('complex','2 + 5i')

    def test_five_parenthesizations(self):
        def forms(items):
            if len(items) == 1:
                return {items[0]}
            return {f'({left} + {right})' for i in range(1, len(items))
                    for left in forms(items[:i]) for right in forms(items[i:])}
        rows = TABLES['assoc_add_four'][1:]
        self.assertEqual(len(rows),5)
        self.assertEqual({row[0] for row in rows},{t[1:-1] for t in forms('1234')})
        for original,partial,final in rows:
            for expr in (original,partial,final.split('=')[0]):
                self.assertEqual(sum(map(int, re.findall(r'\d+',expr))),10)
            self.assertTrue(final.endswith('= 10'))

    def test_polynomial_and_matrix(self):
        def add(a,b):
            return tuple(x+y for x,y in zip(a,b))
        for key in ('assoc_add_polynomial','assoc_add_matrix'):
            data = [tuple(int(v) for v in re.findall(r'-?\d+', ' '.join(row[1:]).replace('−','-')))
                    for row in TABLES[key][1:]]
            a,b,c,ab,bc,abc = data
            self.assertEqual(add(a,b),ab)
            self.assertEqual(add(b,c),bc)
            self.assertEqual(add(ab,c),abc)
            self.assertEqual(add(a,bc),abc)
        self.assertEqual(abc,(6,3,4,8))
        for x in range(-5,6):
            p,q,r = x*x+2*x,3*x+1,-x*x+4
            self.assertEqual((p+q)+r,5*x+5)
            self.assertEqual(p+(q+r),5*x+5)
        for row in TABLES['assoc_add_vector'][1:]:
            a,b,c = (literal_eval(v.replace('−','-')) for v in row[1:])
            self.assertEqual(add(a,b),c)

    def test_modular_examples(self):
        for key,a,b,c,m in [('clock',22,5,4,24), ('modulo',250,15,20,256)]:
            left = ((a+b)%m+c)%m
            right = (a+(b+c)%m)%m
            self.assertEqual(left,right)
            self.check_result(key,left)
        rows = TABLES['assoc_add_xor'][1:]
        self.assertEqual(len(rows),8)
        for row, bits in zip(rows, product(range(2),repeat=3)):
            self.assertEqual(tuple(map(int,row)),bits+(sum(bits)%2,)*2)
        a,b,c = 0b1010,0b1100,0b0110
        self.assertEqual((a^b)^c,a^(b^c))
        self.check_result('xor',format(a^b^c,'04b'))

    def test_counterexamples(self):
        def mean(a,b):
            return (a+b)/2
        for key,left,right in [
                ('limits',mean(mean(2,6),10),mean(2,mean(6,10))),
                ('subtract',(12-5)-2,12-(5-2)), ('mixed',(2+3)*4,2+3*4),
                ('sign',20-(7-3),20-(7+3))]:
            self.assertNotEqual(left,right)
            self.check_result(key,int(left))
            self.check_result(key,int(right))
        a,b,c = map(Decimal, ('0.1','0.3','0.4'))
        self.assertEqual((a+b)+c,a+(b+c))
        self.assertEqual(round(round(a+b)+c),0)
        self.assertEqual(round(a+round(b+c)),1)

    def test_floating_point(self):
        a,b,c = 1e16,-1e16,1.0
        self.assertEqual((a+b)+c,1.0)
        self.assertEqual(a+(b+c),0.0)
        for row,partial,final in zip(TABLES['assoc_add_float'][1:], (a+b,b+c),
                                     ((a+b)+c,a+(b+c))):
            self.assertEqual(float(row[1]),partial)
            self.assertEqual(float(row[2]),final)
        a,b,c = 10**16,-10**16,1
        self.assertEqual((a+b)+c,a+(b+c))
        self.assertEqual(a+(b+c),1)

    def test_diagrams(self):
        for key in FIGURES:
            html = new_fact_html(key, True)
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            self.assertTrue(svg.find('{*}title').text)
            self.assertIn(key, TABLES)
            points = svg.findall('.//{*}circle')
            labels = [p.text for p in svg.findall('.//{*}text')]
            if key == 'assoc_add_tree':
                self.assertEqual(len(points),10)
                self.assertEqual(labels[:5], ['10','5','2','3','5'])
                self.assertEqual(labels[6:11], ['10','8','2','3','5'])
            elif key == 'assoc_add_line':
                self.assertEqual([x for x in labels if x.startswith('+')],['+3','+4','+7'])
                self.assertEqual([int(p.get('cx')) for p in points],[118,426]*2)
            elif key == 'assoc_add_vector':
                for i,x0 in enumerate((28,268)):
                    coords = [((int(p.get('cx'))-x0)/30,(145-int(p.get('cy')))/30)
                              for p in points[i*3:i*3+3]]
                    self.assertEqual(coords,[(0,0),((3,3),(2,1))[i],(6,2)])


if __name__ == '__main__':
    unittest.main()
