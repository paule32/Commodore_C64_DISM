"""Rechenwege im Faktenblatt „Umrechnung von Zahlensystemen“."""
from itertools import permutations
from pathlib import Path
import unittest
from unittest.mock import patch

from number_conversions_fact import SYSTEMS, division_rows, number_conversions_html, place_rows


class ConversionTests(unittest.TestCase):
    def test_place_values(self):
        for system in SYSTEMS:
            with self.subTest(system.name):
                rows = list(place_rows(system))
                self.assertEqual([d for d, _, _ in rows], list(system.digits))
                self.assertEqual([e for _, e, _ in rows], list(reversed(range(len(rows)))))
                self.assertEqual(sum(v for _, _, v in rows), 90)
                for digit, exponent, value in rows:
                    self.assertEqual(digit * system.base ** exponent, value)

    def test_remainders(self):
        for system in SYSTEMS:
            with self.subTest(system.name):
                rows = list(division_rows(system))
                n = 90
                for dividend, quotient, remainder in rows:
                    self.assertEqual(dividend, n)
                    self.assertEqual(quotient * system.base + remainder, dividend)
                    self.assertTrue(0 <= remainder < system.base)
                    n = quotient
                self.assertEqual(n, 0)
                self.assertEqual(tuple(r for _, _, r in reversed(rows)), system.digits)

    def test_all_pairs(self):
        self.assertEqual(len({s.base for s in SYSTEMS}), 13)
        page = number_conversions_html(True)
        for source, target in permutations(SYSTEMS, 2):
            with self.subTest(source=source.base, target=target.base):
                if source.base != 10:
                    self.assertIn(f'<section data-from="{source.base}">', page)
                if target.base != 10:
                    self.assertIn(f'<section data-to="{target.base}">', page)
                total = sum(v for _, _, v in place_rows(source))
                result = 0
                for _, _, rest in reversed(list(division_rows(target))):
                    result = result * target.base + rest
                self.assertEqual(total, result)

    def test_local_page(self):
        self.assertTrue((Path(__file__).parent / 'data' / 'number_conversions.js').is_file())
        for dark in (True, False):
            page = number_conversions_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertIn('src="../number_conversions.js"', page)
            self.assertEqual(page.count('<option '), 26)
            self.assertEqual(page.count('<section '), 24)
            self.assertIn('id="swap"', page)
            for s in SYSTEMS:
                self.assertIn(s.numeral[1], page)
            self.assertIn(r'10\to\mathrm{A}', page)
            self.assertIn(r'5\cdot 16^{1}', page)
            self.assertIn(r'1{:}30_{60}', page)

    def test_text_fallback(self):
        with patch('number_conversions_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = number_conversions_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('5A₁₆ = 90₁₀', page)
                self.assertIn('90₁₀ = 1011010₂', page)
                self.assertIn('10 → A', page)
                self.assertIn('1:30₆₀ = 90₁₀', page)
                if not web:
                    self.assertNotIn('<script', page)
                    self.assertNotIn('<select', page)
                for s in SYSTEMS:
                    if s.base != 10:
                        self.assertIn(s.example, page)


if __name__ == '__main__':
    unittest.main()
