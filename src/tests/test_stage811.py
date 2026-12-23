"""Tests zum Harmonic-Matrix-Lernblatt, unabhängig von Qt."""
from fractions import Fraction
from itertools import product
from unittest import TestCase, main
from unittest.mock import patch

from harmonic_matrix_fact import harmonic_matrix, matrix_tex
from knowledge_tree import NEW_FACT_PAGES, new_fact_html


class HarmonicMatrixTests(TestCase):
    def test_exact_example(self):
        z, h, t = Fraction(0), Fraction(1,2), Fraction(1,3)
        self.assertEqual(harmonic_matrix(4), (
            (z, 1, h, t), (1, z, 1, h), (h, 1, z, 1), (t, h, 1, z)))
        self.assertEqual(harmonic_matrix(1), ((z,),))

    def test_properties(self):
        for n in range(1, 21):
            matrix = harmonic_matrix(n)
            self.assertEqual(len(matrix), n)
            self.assertTrue(all(len(row) == n for row in matrix))
            for i, j in product(range(n), repeat=2):
                self.assertIsInstance(matrix[i][j], Fraction)
                self.assertEqual(matrix[i][j], matrix[j][i])
                self.assertEqual(matrix[i][j], 0 if i == j else Fraction(1, abs(i-j)))
                if i+1 < n and j+1 < n:
                    self.assertEqual(matrix[i][j], matrix[i+1][j+1])

    def test_invalid_order(self):
        for n in (False, True, 0, -1, 3.5, '4', None):
            with self.assertRaises(ValueError):
                harmonic_matrix(n)

    def test_mathjax_page(self):
        self.assertIn('harmonic_matrix', NEW_FACT_PAGES)
        for dark in (True, False):
            page = new_fact_html('harmonic_matrix', dark, web=True)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            for part in ('Definition', 'Mathematische Formel', 'Beispiel',
                         'Eigenschaften', '10.1515/auom-2017-0036',
                         r'\begin{cases}', r'\dfrac{1}{|i-j|}',
                         r'a_{14}=\frac{1}{|1-4|}=\frac13',
                         r'\begin{pmatrix}', r'\frac{1}{3}', '&amp;'):
                self.assertIn(part, page)
            self.assertEqual(page.count(r'\['), 4)
            self.assertEqual(page.count(r'\]'), 4)
            self.assertNotIn('Dieser Knoten ist vorbereitet', page)
            self.assertIn('#151e2b' if dark else '#f8f6f1', page)

    def test_text_fallback(self):
        for dark in (True, False):
            plain = new_fact_html('harmonic_matrix', dark, web=False)
            with patch('harmonic_matrix_fact.mathjax_head', return_value=''):
                missing = new_fact_html('harmonic_matrix', dark, web=True)
            for page in (plain, missing):
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\[', page)
                self.assertIn('1 / |i − j|', page)
                self.assertIn('1/3', page)
                self.assertEqual(page.count('<tr>'), 4)
                self.assertEqual(page.count('<td '), 16)

    def test_matrix_tex(self):
        self.assertEqual(matrix_tex(harmonic_matrix(2)),
                         r'\begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}')


if __name__ == '__main__':
    main()
