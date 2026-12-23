"""Regressionstests für die vier Zahlenmuster, auch ohne Qt ausführbar."""
import unittest
from number_patterns_fact import NUMBER_PATTERNS, pattern_rows, pattern_html


class NumberPatternTests(unittest.TestCase):
    def test_roots_and_powers(self):
        squares = ('1', '121', '12321', '1234321', '123454321', '12345654321',
                   '1234567654321', '123456787654321', '12345678987654321')
        ones = ['1' * n for n in range(1, 10)]
        self.assertEqual(list(pattern_rows('math_roots_ones')),
                         [('√' + s, '=', a) for a, s in zip(ones, squares)])
        self.assertEqual(list(pattern_rows('math_powers_ones')),
                         [(a, '×', a, '=', s) for a, s in zip(ones, squares)])

    def test_nines(self):
        self.assertEqual(list(pattern_rows('math_times_nine')), [
            ('123456789'[:n], '×', '9', '+', str(n + 1), '=', '1' * (n + 1))
            for n in range(1, 10)])
        self.assertEqual(list(pattern_rows('math_nines')), [
            ('12345679', '×', str(n * 9), '=', str(n) * 9) for n in range(1, 10)])

    def test_web_and_text(self):
        self.assertEqual(list(NUMBER_PATTERNS.values()), [
            'Wurzel und Eins', 'Potenzen und Eins', 'Alles mal Neun', 'Neuner-Reihe'])
        for key, title in NUMBER_PATTERNS.items():
            for dark in (True, False):
                page = pattern_html(key, dark)
                self.assertIn(f'<h1>{title}</h1>', page)
                self.assertEqual(page.count('<tr>'), 9)
                self.assertIn("src='config.js'", page)
                self.assertIn("src='tex-svg-full.js'", page)
                self.assertEqual(page.count(r'\(=\)'), 9)
                self.assertEqual(page.count(r'\sqrt' if key == 'math_roots_ones' else r'\times'), 9)
                plain = pattern_html(key, dark, web=False)
                self.assertNotIn('<script', plain)
                self.assertNotIn(r'\(', plain)
                self.assertEqual(plain.count('<tr>'), 9)


if __name__ == '__main__':
    unittest.main()
