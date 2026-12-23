"""Navigation und Gegenrechnungen für das Assoziativgesetz Multiplikation."""
from decimal import Decimal
from fractions import Fraction
from html import unescape
from itertools import product
from ast import literal_eval
from math import prod, sqrt
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from associative_multiplication_facts import BRANCHES, FIGURES, PAGES, ROOT, TABLES
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


class AssociativeMultiplicationTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra'):
            node = next(n for n in node.children if n.title == title)
        siblings = [c.key for c in node.children]
        i = siblings.index('law_associative_multiply')
        self.assertEqual(siblings[i-1:i+2], ['law_associative_add', ROOT, 'law_distributive'])
        root = node.children[i]
        self.assertEqual(root.title, 'Assoziativgesetz Multiplikation')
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
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (6, 39, 39))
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
            with patch('associative_multiplication_facts.mathjax_head', return_value=''):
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
        number = str(number).replace('.', ',').replace('-', '−').replace(' ', '')
        self.assertIn('='+number, PAGES['assoc_mul_'+topic].result.replace(' ', ''), topic)

    def test_arithmetic(self):
        for topic, nums in {
            'basics': (3,4,5), 'steps': (6,5,2), 'tree': (2,3,4), 'blocks': (2,3,4),
            'numbers': (-8,Fraction(1,4),Fraction(1,2)), 'natural': (5,3,2),
            'signed': (-3,4,-5), 'fractions': (Fraction(2,3),Fraction(3,5),Fraction(5,7)),
            'decimal': (Decimal('3.6'),Decimal('0.25'),4), 'strategy': (37,5,2),
            'hundred': (48,8,125), 'inverse': (19,7,Fraction(1,7)), 'split': (25,4,9),
            'swap': (25,13,4), 'algebra': (2,5,7), 'variable': (6,7,3),
            'powers': (2**2,2**3,2), 'functions': (4,5,3), 'examples': (800,Fraction(1,2),3),
            'percent': (200,Fraction(6,5),Fraction(4,5)),
        }.items():
            a,b,c = nums
            self.assertEqual((a*b)*c, a*(b*c))
            result = prod(nums)
            self.check_result(topic, result.normalize() if isinstance(result, Decimal) else result)
        self.check_result('many',prod(range(1,7)))
        self.check_result('pairs',prod((4,25,5,6)))
        self.check_result('pi',prod(range(2,11,2)))
        self.assertAlmostEqual(5*sqrt(3)*sqrt(3),15)
        self.check_result('real',15)
        a,b,c = 2j,1+1j,1-1j
        self.assertEqual((a*b)*c,a*(b*c))
        self.assertEqual(a*b*c,4j)
        self.check_result('complex','4i')

    def test_five_parenthesizations(self):
        def forms(items):
            if len(items) == 1:
                return {items[0]}
            return {f'({left} · {right})' for i in range(1,len(items))
                    for left in forms(items[:i]) for right in forms(items[i:])}
        rows = TABLES['assoc_mul_four'][1:]
        self.assertEqual(len(rows),5)
        self.assertEqual({row[0] for row in rows},{t[1:-1] for t in forms('2345')})
        for original,partial,final in rows:
            for expr in (original,partial,final.split('=')[0]):
                self.assertEqual(prod(map(int, re.findall(r'\d+',expr))),120)
            self.assertTrue(final.endswith('= 120'))

    def test_polynomial(self):
        self.assertEqual(PAGES['assoc_mul_polynomial'].result.count('x³ + 2x² − x − 2'),2)
        for x in range(-10,11):
            a,b,c = x+1,x-1,x+2
            self.assertEqual(a*b,x*x-1)
            self.assertEqual(b*c,x*x+x-2)
            self.assertEqual((a*b)*c,a*(b*c))
            self.assertEqual(a*b*c,x**3+2*x*x-x-2)

    @staticmethod
    def multiply(a,b):
        assert len(a[0]) == len(b)
        count = 0
        result = []
        for row in a:
            out = []
            for col in zip(*b):
                total = 0
                for x,y in zip(row,col):
                    total += x*y
                    count += 1
                out.append(total)
            result.append(out)
        return result,count

    def test_matrix(self):
        a,b,c,ab,bc,abc = [[list(literal_eval(row)) for row in rec[1:]]
                           for rec in TABLES['assoc_mul_matrix'][1:]]
        self.assertEqual(self.multiply(a,b)[0],ab)
        self.assertNotEqual(self.multiply(b,a)[0],ab)
        self.assertEqual(self.multiply(b,c)[0],bc)
        self.assertEqual(self.multiply(ab,c)[0],abc)
        self.assertEqual(self.multiply(a,bc)[0],abc)
        self.check_result('matrix',abc)

    def test_matrix_chain_cost(self):
        def matrix(rows,cols):
            return [[(2*i+3*j)%7-3 for j in range(cols)] for i in range(rows)]
        a,b,c = matrix(10,2),matrix(2,20),matrix(20,3)
        ab,n1 = self.multiply(a,b)
        left,n2 = self.multiply(ab,c)
        bc,n3 = self.multiply(b,c)
        right,n4 = self.multiply(a,bc)
        self.assertEqual(left,right)
        self.assertEqual((len(left),len(left[0])),(10,3))
        self.assertEqual(n1+n2-(n3+n4),820)
        for row,first,second in zip(TABLES['assoc_mul_cost'][1:],(n1,n3),(n2,n4)):
            self.assertEqual(tuple(int(x.replace(' ','')) for x in row[2:]),
                             (first,second,first+second))

    def test_modulo_and_bits(self):
        self.assertEqual((17*8%10)*9%10,17*(8*9%10)%10)
        self.check_result('modulo',17*8*9%10)
        rows = TABLES['assoc_mul_and'][1:]
        self.assertEqual(len(rows),8)
        for row,bits in zip(rows,product(range(2),repeat=3)):
            self.assertEqual(tuple(map(int,row)),bits+(prod(bits),)*2)
        a,b,c = 0b1110,0b1011,0b0111
        self.assertEqual((a&b)&c,a&(b&c))
        self.check_result('and',format(a&b&c,'04b'))

    def test_counterexamples(self):
        for key,left,right in [
                ('limits',sqrt(sqrt(1*1)*16),sqrt(1*sqrt(1*16))),
                ('division',(24/6)/2,24/(6/2)), ('mixed',4*(5+2),4*5+2),
                ('tower',(2**3)**2,2**(3**2))]:
            self.assertNotEqual(left,right)
            self.check_result(key,int(left))
            self.check_result(key,int(right))
        def cross(a,b):
            return tuple(a[i]*b[j]-a[j]*b[i] for i,j in [(1,2),(2,0),(0,1)])
        x,y = (1,0,0),(0,1,0)
        self.assertEqual(cross(cross(x,y),y),(-1,0,0))
        self.assertEqual(cross(x,cross(y,y)),(0,0,0))
        self.assertIn('−eₓ',PAGES['assoc_mul_cross'].result)

    def test_floating_point(self):
        a,b,c = 0.1,0.2,0.3
        self.assertNotEqual((a*b)*c,a*(b*c))
        for row,partial,final in zip(TABLES['assoc_mul_float'][1:],(a*b,b*c),
                                     ((a*b)*c,a*(b*c))):
            self.assertEqual(row[1],repr(partial))
            self.assertEqual(row[2],repr(final))
            self.assertIn(row[0]+' ergibt '+row[2],PAGES['assoc_mul_float'].result)
        a,b,c = map(Decimal, ('0.1','0.2','0.3'))
        self.assertEqual((a*b)*c,a*(b*c))
        self.assertEqual(a*b*c,Decimal('0.006'))

    def test_diagrams(self):
        for key in FIGURES:
            html = new_fact_html(key, True)
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            self.assertTrue(svg.find('{*}title').text)
            self.assertIn(key, TABLES)
            points = svg.findall('.//{*}circle')
            labels = [p.text for p in svg.findall('.//{*}text')]
            if key == 'assoc_mul_tree':
                self.assertEqual(len(points),10)
                self.assertEqual(labels[:5], ['24','6','2','3','4'])
                self.assertEqual(labels[6:11], ['24','12','2','3','4'])
            elif key == 'assoc_mul_blocks':
                self.assertEqual(len(points),24)
                for x in [125,355]:
                    for y in [55,92,129]:
                        self.assertEqual(sum(abs(int(p.get('cx'))-x)<76 and int(p.get('cy'))==y
                                             for p in points),4)
            elif key == 'assoc_mul_cost':
                bars = svg.findall('.//{*}rect')[:4]
                for bar, count in zip(bars, (400,600,120,60)):
                    self.assertAlmostEqual(float(bar.get('width')),count*.32)


if __name__ == '__main__':
    unittest.main()
