"""Prüft die Navigation, den Formelsatz und ausgewählte Zahlenbeispiele."""
from fractions import Fraction
from xml.etree import ElementTree
from html import unescape
from itertools import product, permutations
from math import comb, erf, exp, factorial, sqrt
from statistics import mean, pvariance
import re
import unittest
from unittest.mock import patch

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from probability_facts import BRANCHES, PAGES, ROOT, TABLES


class ProbabilityTests(unittest.TestCase):
    def test_paths(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra', 'Wahrscheinlichkeit'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, 'probability')
        self.assertEqual([n.key for n in node.children], list(BRANCHES))
        self.assertEqual([n.title for n in node.children], [
            'Grundlagen', 'Rechenregeln', 'Kombinatorik',
            'Zufallsgrößen und Kennzahlen', 'Wahrscheinlichkeitsverteilungen'])
        keys = [ROOT]
        for branch in node.children:
            keys.append(branch.key)
            self.assertEqual(tuple(n.key for n in branch.children), BRANCHES[branch.key])
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                keys.append(leaf.key)
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                self.assertIn(leaf.title, new_fact_html(branch.key, True))
        self.assertEqual(len(keys), 46)
        self.assertEqual(len(set(keys)), len(keys))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_render(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key,dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn('#151e2b' if dark else '#f8f6f1', html)
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]', unescape(html)),
                                     [page.rule.tex, page.example.tex])
                    for label in ('Definition','Mathematische Formel','Beispiel'):
                        self.assertIn('<h2>' + label + '</h2>', html)
                    for text in (page.title, page.definition, page.question, page.explanation):
                        self.assertIn(text, unescape(html))

    def test_fallback(self):
        for key, lesson in PAGES.items():
            with patch('probability_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                for formula in (lesson.rule, lesson.example):
                    self.assertIn(formula.plain, unescape(html))
                if key in TABLES:
                    self.assertEqual(html.count('<tr>'),len(TABLES[key]))

    def assert_example(self, key, answer):
        lesson = PAGES[key]
        self.assertIn(str(answer), lesson.example.plain, key)

    def test_dice(self):
        pairs = list(product(range(1,7), repeat=2))
        self.assert_example('prob_laplace', Fraction(sum(a+b==7 for a,b in pairs),len(pairs)))
        self.assert_example('prob_complement', Fraction(sum(6 in pair for pair in pairs),len(pairs)))
        a, b = {2,4,6}, {4,5,6}
        self.assert_example('prob_addition', Fraction(len(a|b),6))
        self.assert_example('prob_conditional', Fraction(len(a&b),len(a)))
        self.assert_example('prob_mean', str(mean(range(1,7))).replace('.',','))

    def test_urn_and_paths(self):
        pairs = list(permutations('RRRBB',2))
        mixed = Fraction(sum(x!=y for x,y in pairs), len(pairs))
        self.assertEqual(mixed,Fraction(comb(3,1)*comb(2,1),comb(5,2)))
        self.assert_example('prob_hypergeometric', '60 %')
        self.assert_example('prob_tree',mixed)
        self.assert_example('prob_multiply',Fraction(pairs.count(('R','R')), len(pairs)))
        text = new_fact_html('prob_tree', True, False)
        for code in ('RR','RB','BR','BB'):
            self.assertIn(code + '  ' + str(pairs.count(tuple(code))//2) + '/10', text)
        self.assertEqual(text.count('✓'),2)
        web = new_fact_html('prob_tree', True)
        svg = ElementTree.fromstring(web[web.index('<svg '):web.index('</svg>')+6])
        self.assertEqual(len(svg.findall('.//{*}line')), 6)
        self.assertEqual(len(svg.findall('.//{*}circle')), 6)
        labels = [node.text for node in svg.findall('.//{*}text')]
        for label in ('RR  3/10', 'RB  3/10  ✓', 'BR  3/10  ✓', 'BB  1/10'):
            self.assertIn(label, labels)

    def test_counts(self):
        self.assert_example('prob_factorial',factorial(5))
        self.assert_example('prob_permutations',factorial(4))
        self.assert_example('prob_repeated_permutations',len(set(permutations('ANNA'))))
        self.assert_example('prob_variations',len(list(permutations(range(8),3))))
        self.assert_example('prob_repeated_variations',3**4)
        self.assert_example('prob_combinations',comb(8,3))
        self.assert_example('prob_repeated_combinations',comb(6,3))

    def test_tables_and_bayes(self):
        rows = TABLES['prob_table'][1:]
        for row in rows:
            self.assertEqual(int(row[1])+int(row[2]),int(row[3]))
        for col in range(1,4):
            self.assertEqual(int(rows[0][col])+int(rows[1][col]),int(rows[2][col]))
        self.assert_example('prob_table','60 %')
        fp = Fraction(6,10)*Fraction(2,100)+Fraction(4,10)*Fraction(5,100)
        self.assertEqual(fp,Fraction(32,1000))
        self.assert_example('prob_total','3,2 %')
        self.assertEqual(Fraction(4,10)*Fraction(5,100)/fp,Fraction(5,8))
        self.assert_example('prob_bayes','62,5 %')

    def test_distributions(self):
        counts = [comb(4,k) for k in range(5)]
        self.assertEqual(tuple(map(str, counts)), TABLES['prob_binomial'][1][1:])
        self.assertEqual(tuple(Fraction(n,16) for n in counts),
                         tuple(map(Fraction, TABLES['prob_binomial'][2][1:])))
        self.assertEqual(sum(counts),16)
        self.assert_example('prob_chain','6,25 %')
        self.assert_example('prob_binomial','25 %')
        self.assert_example('prob_variance',pvariance([1,5]))
        self.assert_example('prob_std','2 min')
        for key,value in [('prob_geometric',(5/6)**2/6),('prob_poisson',2*exp(-2)),
                          ('prob_normal',erf(1/sqrt(2))),('prob_exponential',1-exp(-1))]:
            self.assert_example(key,format(value*100,'.2f').replace('.',',')+' %')


if __name__ == '__main__':
    unittest.main()
