"""Vergleich der Zahlensysteme im Mathematik-Dock."""
import math
import unittest
from unittest.mock import patch

from number_systems_fact import SYSTEM_GROUPS, number_systems_html


class NumberSystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [row for _, rows in SYSTEM_GROUPS for row in rows]

    def test_inventory(self):
        self.assertEqual(sorted(row.base for row in self.rows), [*range(2, 11), 12, 16, 20, 60])
        self.assertEqual(len({r.name for r in self.rows}), 13)
        self.assertEqual([r.base for r in SYSTEM_GROUPS[0][1]], [2, 8, 10, 16])
        for row in self.rows:
            self.assertTrue(row.name and row.meaning and row.digit_range)
            self.assertTrue(all(0 <= n < row.base for n in row.digits))

    def test_numerals(self):
        expected = {2: '1011010₂', 3: '10100₃', 4: '1122₄', 5: '330₅', 6: '230₆',
                    7: '156₇', 8: '132₈', 9: '110₉', 10: '90₁₀', 12: '76₁₂',
                    16: '5A₁₆', 20: '4A₂₀', 60: '1:30₆₀'}
        for row in self.rows:
            with self.subTest(row.name):
                plain, tex = row.numeral
                self.assertEqual(plain, expected[row.base])
                self.assertTrue(tex.endswith('_{' + str(row.base) + '}'))
                digits = plain.rstrip('₀₁₂₃₄₅₆₇₈₉')
                if row.base == 60:
                    hours, minutes = map(int, digits.split(':'))
                    self.assertEqual(hours * 60 + minutes, 90)
                else:
                    self.assertEqual(int(digits, row.base), 90)

    def test_expansions(self):
        for row in self.rows:
            with self.subTest(row.name):
                expression, result = row.example.split(' = ')
                terms = [math.prod(map(int, term.split(' · '))) for term in expression.split(' + ')]
                places = [d * row.base**n for n, d in enumerate(reversed(row.digits)) if d]
                self.assertEqual(terms, places[::-1])
                self.assertEqual(sum(terms), 90)
                self.assertEqual(result, '90')

    def test_mathjax(self):
        for dark in (True, False):
            page = number_systems_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\(\displaystyle '), 3 * len(self.rows))
            self.assertEqual(page.count('<label '), len(SYSTEM_GROUPS) + 1)
            for i, (title, _) in enumerate(SYSTEM_GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{title}</label>', page)
            for row in self.rows:
                for text in (row.name, row.meaning, row.digit_range, row.numeral[1],
                             row.example_tex, f'b={row.base}'):
                    self.assertIn(text, page)

    def test_text_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = number_systems_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for row in self.rows:
                    self.assertIn(row.numeral[0], page)
                    self.assertIn(row.example, page)


if __name__ == '__main__':
    unittest.main()
