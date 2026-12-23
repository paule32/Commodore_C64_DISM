"""Werte, Beispiele und beide Ausgabewege der Konstantentafel."""
import math
import unittest
from unittest.mock import patch

from math_constants_fact import CONSTANT_GROUPS, math_constants_html


class MathConstantsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = {c.symbol: c for _, group in CONSTANT_GROUPS for c in group}
        n = 100000
        # Unabhängige Kontrolle der Rundungen aus den definierenden Summen.
        gamma = math.fsum(1/k for k in range(1, n+1)) - math.log(n) - 1/(2*n)
        cls.values = {
            'π': math.pi, 'τ': math.tau, '√2': math.sqrt(2), '√3': math.sqrt(3),
            'φ': (1+math.sqrt(5))/2, 'δₛ': 1+math.sqrt(2), '∛2': 2**(1/3),
            'e': math.e, 'ln 2': math.log(2), 'ln 10': math.log(10),
            'log₁₀ e': math.log10(math.e), 'ζ(2)': math.pi**2/6,
            'ζ(3)': math.fsum(1/k**3 for k in range(1, n+1)),
            'G': math.fsum((-1)**k/(2*k+1)**2 for k in range(n)), 'γ': gamma,
        }

    def test_constants(self):
        self.assertEqual(len(CONSTANT_GROUPS), 4)
        self.assertEqual(sum(len(group) for _, group in CONSTANT_GROUPS), 16)
        self.assertEqual(set(self.entries), set(self.values) | {'i'})
        for symbol, value in self.values.items():
            self.assertEqual(self.entries[symbol].decimal, f'{value:.8f}'.replace('.', ','), symbol)
        self.assertEqual(self.entries['i'].decimal, '')
        self.assertIn(r'i=\sqrt{-1}', math_constants_html(True))

    def test_examples(self):
        v = self.values
        results = {
            'π': 6*v['π'], '√2': 5*v['√2'], '√3': 4*v['√3'], 'φ': 10*v['φ'],
            'δₛ': 1/v['δₛ'], '∛2': 3*v['∛2'], 'e': 100*math.e, 'ln 2': 10*math.log(2),
            'ln 10': math.log(1000), 'log₁₀ e': math.log10(math.e**2),
            'ζ(2)': v['ζ(2)']/4, 'ζ(3)': 7*v['ζ(3)']/8, 'G': 1-v['G'],
            'γ': math.fsum(1/k for k in range(1, 101)),
        }
        for symbol, result in results.items():
            digits = 2 if symbol in ('π', '√2', '√3', 'φ', '∛2', 'e', 'ln 2') else 4
            rounded = f'{result:.{digits}f}'.replace('.', ',')
            self.assertIn(rounded, self.entries[symbol].example)
            self.assertIn(rounded.replace(',', '{,}'), self.entries[symbol].example_tex)
        self.assertEqual(self.entries['τ'].example, 'τ/4 = π/2')
        self.assertEqual(self.entries['i'].example, '(3i)² = 9i² = −9')

    def test_page(self):
        for dark in (True, False):
            page = math_constants_html(dark)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\(\displaystyle '), 32)
            self.assertEqual(page.count('<label '), 5)
            self.assertEqual(page.count('class="value"'), 16)
            self.assertEqual(page.count('class="calculation"'), 16)
            for c in self.entries.values():
                self.assertIn(c.name, page)
                self.assertIn(c.meaning, page)
                self.assertIn(c.context, page)

    def test_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = math_constants_html(True, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('i = √(−1)', page)
                for c in self.entries.values():
                    self.assertIn(c.example, page)
                    if c.decimal:
                        self.assertIn(c.symbol + ' ≈ ' + c.decimal, page)


if __name__ == '__main__':
    unittest.main()
