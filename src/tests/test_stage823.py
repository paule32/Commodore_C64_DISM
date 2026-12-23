"""Navigation und Gegenrechnungen für das Distributivgesetz."""
from decimal import Decimal
from fractions import Fraction
from html import unescape
from itertools import product
from ast import literal_eval
from math import gcd, sqrt
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from distributive_facts import BRANCHES, FIGURES, PAGES, ROOT, TABLES
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


class DistributiveTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra'):
            node = next(n for n in node.children if n.title == title)
        siblings = [c.key for c in node.children]
        i = siblings.index('law_distributive')
        self.assertEqual(siblings[i-1:i+2], ['law_associative_multiply', ROOT, 'sets_overview'])
        self.assertEqual(node.children[i+1].title, 'Mengen')
        root = node.children[i]
        self.assertEqual(root.title, 'Distributivgesetz')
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
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (7, 46, 46))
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
            with patch('distributive_facts.mathjax_head', return_value=''):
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

    def test_examples(self):
        for topic, value in {
            'basics': 4*(7+3), 'left': 5*(12+4), 'right': (30+2)*7,
            'difference': 9*(20-2), 'many': 3*(10+5-2+1), 'numbers': 8*17,
            'place': 6*243, 'near': 37*98, 'decimal': 6*Decimal('2.40'),
            'fraction': 12*(Fraction(1,3)+Fraction(1,4)), 'numerator': Fraction(96,6),
            'factor': 17*6+17*4, 'variable': 5*2*3+5*2, 'products': 13*12,
            'binom_plus': (5+2)**2, 'binom_minus': (100-2)**2, 'squares': 53*47,
            'algebra': 3*(5+4)+2, 'sigma': sum(5*i for i in range(1,5)),
            'minus': 20-(7-3+2),
        }.items():
            result = PAGES['dist_'+topic].result.replace(' ', '').split('=')[-1]
            self.assertEqual(result, str(value).replace('.', ','), topic)
        self.assertTrue(PAGES[ROOT].result.endswith('= ' + str(6*(8+2))))

    def test_factoring_and_products(self):
        self.assertIn(f'ggT(18, 24) = {gcd(18,24)}', PAGES['dist_gcd'].result)
        for x in range(-5, 6):
            for topic, left, right, result in [
                ('powers', 12*x**5+8*x**3, 4*x**3*(3*x*x+2), '4x³ · (3x² + 2)'),
                ('negative', -12*x+20, -4*(3*x-5), '−4 · (3x − 5)'),
                ('bracket', 7*(x+2)+3*(x+2), 10*(x+2), '10(x + 2)'),
                ('group', x*x+3*x+2*x+6, (x+2)*(x+3), '(x + 2)(x + 3)'),
                ('double', (x+2)*(x+5), x*x+7*x+10, 'x² + 7x + 10'),
                ('signs', (2*x-3)*(x-4), 2*x*x-11*x+12, '2x² − 11x + 12'),
                ('poly', (x+2)*(x*x+3*x+4), x**3+5*x*x+10*x+8, 'x³ + 5x² + 10x + 8'),
                ('like', 8*x+5*x-3*x+2*x*x, 10*x+2*x*x, '10x + 2x²'),
            ]:
                self.assertEqual(left, right, topic)
                self.assertTrue(PAGES['dist_'+topic].result.endswith(result), topic)

    def test_equations(self):
        for key, check in [('dist_equation', lambda x: 4*(x+3)==32),
                           ('dist_both', lambda x: 3*(x+2)==2*(x+5)),
                           ('dist_zero', lambda x: 3*x*x-12*x==0)]:
            solutions = list(map(int, re.findall(r'x = (\d+)', PAGES[key].result.split('⇔')[-1])))
            self.assertEqual(solutions, [i for i in range(-10,11) if check(i)])
        for row in TABLES['dist_zero'][1:]:
            x, a, b, total = map(int, (s.replace('−','-') for s in row))
            self.assertEqual((a,b,total), (3*x*x,-12*x,0))
            self.assertEqual(a+b,total)

    def test_vectors_and_matrices(self):
        def add(a,b):
            return tuple(x+y for x,y in zip(a,b))
        def dot(a,b):
            return sum(x*y for x,y in zip(a,b))
        def plus(a,b):
            return tuple(map(add,a,b))
        def times(a,b):
            return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)
        u,v = (2,-1),(1,4)
        self.assertTrue(PAGES['dist_vector'].result.endswith(str(tuple(3*x for x in add(u,v)))))
        u,v,w = (2,1),(3,4),(-1,2)
        self.assertEqual(dot(u,add(v,w)), dot(u,v)+dot(u,w))
        self.assertTrue(PAGES['dist_dot'].result.endswith('= '+str(dot(u,add(v,w)))))
        m = {label: tuple(map(literal_eval, rows)) for label,*rows in TABLES['dist_matrix'][1:]}
        a,b,c = m['A'],m['B'],m['C']
        self.assertEqual(m['B + C'], plus(b,c))
        self.assertEqual((m['AB'],m['AC']), (times(a,b),times(a,c)))
        self.assertEqual(m['A(B + C)'], times(a,plus(b,c)))
        self.assertEqual(m['A(B + C)'], plus(m['AB'],m['AC']))
        self.assertEqual(times(plus(b,c),a), plus(times(b,a),times(c,a)))
        self.assertNotEqual(times(plus(b,c),a), m['A(B + C)'])

    def test_sets_logic_and_bits(self):
        a,b,c = {1,2,3},{2,4},{3,4}
        self.assertEqual(a & (b | c), (a & b) | (a & c))
        self.assertEqual(a | (b & c), (a | b) & (a | c))
        self.assertEqual(literal_eval(PAGES['dist_sets'].result.split(' = ')[-1]), a & (b | c))
        expected = []
        for p,q,r in product((0,1), repeat=3):
            first, second = min(p,max(q,r)), max(p,min(q,r))
            expected.append((p,q,r,first,first,second,second))
        self.assertEqual([tuple(map(int,row)) for row in TABLES['dist_logic'][1:]], expected)
        m,x,y = 0b1100,0b1010,0b0110
        values = [x|y,m&x,m&y,m&(x|y),(m&x)|(m&y)]
        self.assertEqual([row[1:] for row in TABLES['dist_bits'][1:]],
                         [(f'{n:04b}', str(n)) for n in values])

    def test_counterexamples(self):
        for key, left, right in [('pitfalls', 2+3*4, (2+3)*(2+4)),
                                 ('missing', 3*(4+5), 3*4+5),
                                 ('denominator', 12/(2+4), 12/2+12/4),
                                 ('power', (3+4)**2, 3**2+4**2),
                                 ('root', sqrt(16+9), sqrt(16)+sqrt(9))]:
            self.assertNotEqual(left,right)
            result = PAGES['dist_'+key].result
            for number in (left,right):
                self.assertRegex(result, rf'\b{int(number)}\b')

    def test_area_models(self):
        totals = {'dist_area': 50, 'dist_products': 156, 'dist_binom_plus': 49}
        self.assertEqual(set(totals), set(FIGURES))
        for key,(title,rows,cols) in FIGURES.items():
            html = new_fact_html(key, True)
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            self.assertEqual(svg.find('{*}title').text, title)
            labels = [int(t.text) for t in svg.findall(".//{*}text[@font-weight='bold']")]
            self.assertEqual(labels, [h*w for h,w in product(rows,cols)])
            self.assertEqual(sum(labels), totals[key])
            rects = svg.findall('.//{*}rect')
            self.assertEqual(len(rects), len(labels))
            scale = float(rects[0].get('width')) / cols[0]
            self.assertGreater(scale, 0)
            for rect,(h,w) in zip(rects, product(rows,cols)):
                self.assertAlmostEqual(float(rect.get('width')), w*scale)
                self.assertAlmostEqual(float(rect.get('height')), h*scale)


if __name__ == '__main__':
    unittest.main()
