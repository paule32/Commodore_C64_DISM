"""Schriftliche Rechenwege in den 13 Zahlensystemen des Mathematik-Docks."""
from pathlib import Path
import unittest
from unittest.mock import patch

from number_arithmetic_fact import (
    SYSTEMS, OPERATIONS, columns, digits, products, division, numeral, number_arithmetic_html,
)


def from_digits(values, base):
    result = 0
    for d in values:
        assert 0 <= d < base
        result = result * base + d
    return result


class ArithmeticTests(unittest.TestCase):
    def test_notation(self):
        self.assertEqual(len({s.base for s in SYSTEMS}), 13)
        for system in SYSTEMS:
            self.assertEqual(numeral(90, system.base)[0], system.numeral[0])
            self.assertEqual(digits(0, system.base), (0,))
        self.assertEqual(numeral(119, 2)[0], '1110111₂')
        self.assertEqual(numeral(29, 16)[0], '1D₁₆')
        self.assertEqual(numeral(61, 60)[0], '1:1₆₀')

    def test_add_and_subtract(self):
        for system in SYSTEMS:
            base = system.base
            for subtract in (False, True):
                with self.subTest(base=base, subtract=subtract):
                    rows = list(columns(90, 29, base, subtract))
                    expected = 61 if subtract else 119
                    self.assertEqual(from_digits((r.digit for r in reversed(rows)), base), expected)
                    carry = 0
                    for i, row in enumerate(rows):
                        a, b = 90 // (base ** i) % base, 29 // (base ** i) % base
                        sign = -1 if subtract else 1
                        self.assertEqual(a + sign * (b + carry), row.digit + sign * row.carry * base)
                        carry = row.carry
                    self.assertEqual(carry, 0)
        self.assertEqual([r.digit for r in columns(7, 1, 2)], [0, 0, 0, 1])
        self.assertEqual([r.digit for r in columns(8, 1, 2, True)], [1, 1, 1, 0])

    def test_partial_products(self):
        for system in SYSTEMS:
            base = system.base
            with self.subTest(base=base):
                total = 0
                for shift, factor, rows, partial in products(15, 6, base):
                    self.assertEqual(factor, 6 // base**shift % base)
                    value = from_digits((r.digit for r in reversed(rows)), base)
                    self.assertEqual(value, 15 * factor)
                    self.assertEqual(partial, value * base**shift)
                    self.assertEqual(rows[-1].carry, 0)
                    total += partial
                self.assertEqual(total, 90)

    def test_long_division(self):
        for system in SYSTEMS:
            base = system.base
            with self.subTest(base=base):
                rows = list(division(90, 7, base))
                self.assertEqual(len(rows), len(system.digits))
                remainder = 0
                for d, row in zip(system.digits, rows):
                    self.assertEqual(remainder * base + d, 7 * row.digit + row.carry)
                    self.assertTrue(0 <= row.carry < 7)
                    remainder = row.carry
                self.assertEqual((from_digits((r.digit for r in rows), base), remainder), divmod(90, 7))

    def test_mathjax(self):
        self.assertTrue((Path(__file__).parent / 'data' / 'number_arithmetic.js').is_file())
        for dark in (True, False):
            page = number_arithmetic_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertIn('src="../number_arithmetic.js"', page)
            self.assertEqual(page.count('<section '), 13)
            self.assertEqual(page.count('<article '), 52)
            self.assertEqual(page.count('Dezimalprobe'), 52)
            for op in OPERATIONS:
                self.assertEqual(page.count(f'<h2>{op}</h2>'), 13)
            for system in SYSTEMS:
                for value in (90, 29, 119, 61, 15, 6, 7, 12):
                    self.assertIn(r'\(' + numeral(value, system.base)[1] + r'\)', page)

    def test_fallback(self):
        with patch('number_arithmetic_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = number_arithmetic_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('1011010₂ + 11101₂', page)
                self.assertIn('5A₁₆ − 1D₁₆', page)
                self.assertIn('F₁₆ · 6₁₆', page)
                self.assertIn('Rest 6₁₀', page)
                if not web:
                    self.assertNotIn('<script', page)
                    self.assertNotIn('<select', page)


if __name__ == '__main__':
    unittest.main()
