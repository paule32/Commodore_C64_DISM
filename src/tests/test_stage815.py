"""Matrixarten – Inhalts-, Darstellungs- und Rechenprüfungen ohne Qt."""
from html import unescape
import re
from unittest import TestCase, main
from unittest.mock import patch

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from matrix_types_fact import TYPES
from test_stage810 import MATRIX_TYPES


def example(name):
    def number(token):
        return complex(token.replace(',', '.').replace('i', 'j'))
    return [[number(v) for v in row] for row in TYPES['matrix_' + name].rows]


def transpose(a):
    return [list(row) for row in zip(*a)]


def adjoint(a):
    return [[x.conjugate() for x in row] for row in transpose(a)]


def product(a, b):
    assert len(a[0]) == len(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def neg(a):
    return [[-x for x in row] for row in a]


class MatrixTypeTests(TestCase):
    def test_all_leaves(self):
        node = build_knowledge_tree({}, MATRIX_TYPES)
        for label in ('Mathematik', 'Matrizen', 'Arten von Matrizen'):
            node = next(n for n in node.children if n.title == label)
        self.assertEqual(len(node.children), 39)
        self.assertEqual(set(TYPES), {key for key, *_ in MATRIX_TYPES})
        self.assertEqual({n.key for n in node.children}, set(TYPES) | {'harmonic_matrix'})
        for child in node.children:
            self.assertFalse(child.children)
            self.assertEqual(NEW_FACT_PAGES[child.key][0], child.title)
            html = new_fact_html(child.key, True)
            self.assertIn('<h1>' + child.title + '</h1>', html)
            self.assertIn('<h2>Definition</h2>', html)
            self.assertIn('<h2>Mathematische Formel</h2>', html)
            self.assertIn('<h2>Beispiel', html)
            self.assertIn("src='tex-svg-full.js'", html)

    def test_mathjax(self):
        for key, page in TYPES.items():
            for dark in (True, False):
                with self.subTest(key=key,dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn('#151e2b' if dark else '#f8f6f1', html)
                    self.assertIn("src='config.js'", html)
                    self.assertIn(page.definition, unescape(html))
                    self.assertIn(page.explanation, unescape(html))
                    exprs = re.findall(r'\\\[(.*?)\\\]', unescape(html))
                    self.assertEqual(len(exprs), 3)
                    self.assertEqual(exprs[0], page.formula.tex)
                    self.assertEqual(exprs[2], page.check.tex)
                    self.assertIn(r'\begin{array}' if key == 'matrix_block' else r'\begin{pmatrix}', exprs[1])
                    self.assertNotIn('@(', html)
                    for expr in exprs:
                        self.assertEqual(expr.count('{'), expr.count('}'))

    def test_fallback(self):
        for key, page in TYPES.items():
            with patch('matrix_types_fact.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                self.assertIn(page.formula.text, unescape(html))
                self.assertIn(page.check.text, unescape(html))
                self.assertEqual(html.count('<tr>'), len(page.rows))
                self.assertEqual(html.count('<td align="center"'), len(page.rows)*len(page.rows[0]))
                self.assertTrue(all(len(row)==len(page.rows[0]) for row in page.rows))

    def test_shapes(self):
        self.assertEqual(transpose(example('row')), example('column'))
        self.assertEqual(len(example('row')), 1)
        self.assertEqual(len(example('rectangular')[0]), 3)
        self.assertEqual(len(example('rectangular')), 2)
        self.assertEqual(len(example('square')), len(example('square')[0]))
        for name, value in [('zero',0),('one',1)]:
            self.assertTrue(all(x==value for r in example(name) for x in r))
        self.assertEqual(example('identity'), [[1,0],[0,1]])
        self.assertEqual(product(example('diagonal'), [[3],[4]]), [[6],[20]])
        self.assertEqual(product(example('scalar'), [[2],[-1]]), [[6],[-3]])
        upper = example('upper_triangular')
        self.assertEqual(transpose(upper), example('lower_triangular'))
        self.assertTrue(all(upper[i][j]==0 for i in range(3) for j in range(i)))

    def test_symmetry(self):
        for name, op, sign in [('symmetric',transpose,1),('skew_symmetric',transpose,-1),
                               ('hermitian',adjoint,1),('skew_hermitian',adjoint,-1)]:
            a = example(name)
            self.assertEqual(op(a), a if sign==1 else neg(a))
        for name, op in [('orthogonal',transpose),('unitary',adjoint)]:
            a = example(name)
            self.assertEqual(product(op(a),a),example('identity'))
        a = example('normal')
        self.assertEqual(product(a,adjoint(a)),product(adjoint(a),a))
        self.assertNotEqual(product(a,adjoint(a)),example('identity'))

    def test_algebra(self):
        self.assertEqual(product(example('invertible'),[[1,-1],[-1,2]]),example('identity'))
        self.assertEqual(product(example('singular'),[[-2],[1]]),[[0],[0]])
        self.assertEqual(example('positive_definite'),[[2,0],[0,3]])
        self.assertEqual(example('positive_semidefinite'),[[1,0],[0,0]])
        a = example('idempotent')
        self.assertEqual(product(a,a),a)
        a = example('involutory')
        self.assertEqual(product(a,a),example('identity'))
        a = example('nilpotent')
        self.assertEqual(product(a,a)[0][2],1)
        self.assertEqual(product(product(a,a),a),[[0]*3 for _ in range(3)])

    def test_structure(self):
        a = example('permutation')
        self.assertEqual(product(a,[[2],[5],[7]]),[[5],[7],[2]])
        self.assertEqual(set(x for r in example('binary') for x in r),{0,1})
        for name, density in [('sparse',.05),('dense',1)]:
            entries = [x for r in example(name) for x in r]
            self.assertEqual(sum(x!=0 for x in entries)/len(entries),density)
        for name, q in [('band',2), ('tridiagonal',1)]:
            a = example(name)
            self.assertTrue(all(-q <= i-j <= 1 for i,r in enumerate(a)
                                for j,x in enumerate(r) if x))
        for name,offset in [('toeplitz',1),('hankel',-1)]:
            a = example(name)
            for i in range(2):
                for j in range(3):
                    if 0 <= j+offset < 3:
                        self.assertEqual(a[i][j],a[i+1][j+offset])
        self.assertEqual(example('vandermonde'), [[x**i for i in range(3)] for x in (1,2,3)])
        a = example('block')
        self.assertTrue(all(a[i][j]==0 for i in range(4) for j in range(4) if (i<2)!=(j<2)))
        a = example('circulant')
        self.assertEqual(a, [a[0][-i:]+a[0][:-i] for i in range(3)])

    def test_stochastic(self):
        for name in ('stochastic','doubly_stochastic'):
            a = example(name)
            self.assertTrue(all(x.real >= 0 and not x.imag for row in a for x in row))
            self.assertTrue(all(abs(sum(row)-1) < 1e-12 for row in a))
            self.assertEqual(all(abs(sum(col)-1) < 1e-12 for col in transpose(a)),
                             name=='doubly_stochastic')


if __name__ == '__main__':
    main()
