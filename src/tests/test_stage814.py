"""Prüfung der Lernblätter, Rechenbeispiele und Navigation ohne Qt."""
from html import unescape
import re
from unittest import TestCase, main
from unittest.mock import patch

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from matrix_operations import (LESSONS, LEGACY, MATRIX_ITEMS, MATRIX_TITLES,
                               OVERVIEW, PRODUCT, eq)


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def matrix_literal(rows):
    return '[' + ' ; '.join(', '.join(str(v) for v in row) for row in rows) + ']'


class MatrixArithmeticTests(TestCase):
    def test_branches(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Matrizen', 'Rechnen mit Matrizen'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, OVERVIEW)
        self.assertEqual([(n.key, n.title) for n in node.children], list(MATRIX_ITEMS))
        self.assertEqual(len(node.children), 32)
        self.assertEqual(len({n.key for n in node.children}), 32)
        self.assertEqual(set(LEGACY), {'matrix_rotation', 'matrix_multiplication'})
        self.assertTrue(set(LEGACY).isdisjoint(NEW_FACT_PAGES))
        for child in node.children:
            self.assertFalse(child.children)
            self.assertIn(child.title, new_fact_html(OVERVIEW, True))
            if child.key not in LEGACY:
                self.assertEqual(child.title, NEW_FACT_PAGES[child.key][0])

    def test_mathjax(self):
        for key, lesson in {OVERVIEW: PRODUCT, **LESSONS}.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn('#151e2b' if dark else '#f8f6f1', html)
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertIn('<h1>' + MATRIX_TITLES[key] + '</h1>', html)
                    self.assertNotIn('@(', html)
                    for heading in ('Mathematische Formel', 'Beispiel', 'Ergebnis'):
                        self.assertIn('<h2>' + heading + '</h2>', html)
                    self.assertGreaterEqual(len(lesson.steps), 2)
                    expressions = re.findall(r'\\\[(.*?)\\\]', unescape(html))
                    self.assertEqual(expressions, [f.tex for f in (lesson.formula, *lesson.steps)])
                    for tex in expressions:
                        self.assertEqual(tex.count('{'), tex.count('}'))
                        self.assertEqual(re.findall(r'\\begin{(.*?)}', tex),
                                         re.findall(r'\\end{(.*?)}', tex))

    def test_fallback(self):
        for key, lesson in {OVERVIEW: PRODUCT, **LESSONS}.items():
            with patch('matrix_operations.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for page in (missing, new_fact_html(key, False, False)):
                self.assertNotIn('<script', page)
                self.assertNotIn('@(', page)
                self.assertNotIn('\\', unescape(page.split('<body>')[1]))
                for f in (lesson.formula, *lesson.steps):
                    self.assertIn(f.text, unescape(page))

    def test_input_validation(self):
        for literal in ('@(1 2;3)', '@(1 2;)', '@( )'):
            with self.assertRaises(ValueError):
                eq(literal)
        with self.assertRaises(ValueError):
            eq('@(1;2)', '@(1;3)')
        self.assertEqual(eq('@(1 2;3 4)').tex, r'\begin{pmatrix}1 & 2\\3 & 4\end{pmatrix}')

    def test_products(self):
        a, b = [[1,2],[3,4]], [[5,0],[-1,2]]
        self.assertIn(matrix_literal(multiply(a,b)), PRODUCT.steps[-1].text)
        elementwise = [[a[i][j]*b[i][j] for j in range(2)] for i in range(2)]
        self.assertIn(matrix_literal(elementwise), LESSONS['matrix_calc_hadamard'].steps[-1].text.replace('−','-'))
        a = [[1,2],[0,1]]
        self.assertIn(matrix_literal(multiply(multiply(a,a),a)), LESSONS['matrix_calc_power'].steps[-1].text)
        t = [[1,0,0,4],[0,1,0,-2],[0,0,1,1],[0,0,0,1]]
        self.assertIn(matrix_literal(multiply(t, [[1],[2],[3],[1]])),
                      LESSONS['matrix_calc_translation'].steps[-1].text)

    def test_linear_systems_and_determinants(self):
        def det(rows):
            if len(rows) == 1:
                return rows[0][0]
            return sum((-1)**j * v * det([row[:j] + row[j+1:] for row in rows[1:]])
                       for j,v in enumerate(rows[0]))
        for key, a in [('det2', [[4,7],[2,6]]), ('sarrus', [[1,2,3],[0,4,5],[1,0,6]]),
                       ('laplace', [[0,2,0],[3,1,4],[5,0,6]])]:
            op = LESSONS['matrix_calc_'+key]
            self.assertIn(matrix_literal(a), op.steps[0].text)
            self.assertTrue(op.steps[-1].text.endswith('= ' + str(det(a))))
        self.assertEqual(multiply([[4,7],[2,6]], [[6,-7],[-2,4]]), [[10,0],[0,10]])
        self.assertEqual(multiply([[1,1],[2,-1]], [[2],[3]]), [[5],[1]])
        self.assertIn('[2 ; 3]', LESSONS['matrix_calc_gauss'].steps[-1].text)
        self.assertIn('x = −6 / (−3) = 2', LESSONS['matrix_calc_cramer'].steps[-1].text)

    def test_factorizations(self):
        self.assertEqual(multiply([[1,0],[3,1]], [[2,1],[0,2]]), [[2,1],[6,5]])
        self.assertEqual(multiply([[3,-4],[4,3]], [[5,0],[0,10]]), [[15,-40],[20,30]])
        p = [[1,1],[1,-1]]
        self.assertEqual(multiply([[2,1],[1,2]], p), multiply(p, [[3,0],[0,1]]))
        self.assertIn('[3, 0 ; 0, 1]', LESSONS['matrix_calc_diagonalization'].steps[-1].text)


if __name__ == '__main__':
    main()
