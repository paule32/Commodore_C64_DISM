"""Rechenbeispiele und Offline-Ausgabe der physikalischen Konstanten."""
import math
import unittest
from unittest.mock import patch

from physical_constants_fact import (
    PHYSICAL_GROUPS, EXACT, STANDARD, DERIVED, MEASURED,
    physical_constants_html, physical_value,
)


class PhysicalConstantsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = [c for _, group in PHYSICAL_GROUPS for c in group]
        cls.v = {c.symbol: float(c.number) for c in cls.entries}

    def test_definitions_and_units(self):
        self.assertEqual(len(PHYSICAL_GROUPS), 5)
        self.assertEqual(len(self.entries), 20)
        self.assertEqual(len(self.v), 20)
        self.assertEqual([c.unit for c in self.entries], [
            'm/s', 'm³/(kg·s²)', 'm/s²', 'Pa', 'J·s', 'J·s', 'm', 'm⁻¹',
            'kg', 'kg', 'kg', 'kg', 'C', 'F/m', 'N/A²', 'C/mol',
            'J/K', 'mol⁻¹', 'J/(mol·K)', 'W/(m²·K⁴)'])
        for c in self.entries:
            self.assertTrue(all(c))
            self.assertIn(c.status, (EXACT, STANDARD, DERIVED, MEASURED))
            self.assertIn(' = ' if c.status in (EXACT, STANDARD) else ' ≈ ', physical_value(c)[0])

    def test_derived_values(self):
        v = self.v
        self.assertAlmostEqual(v['ℏ'] / (v['h']/(2*math.pi)), 1, places=9)
        self.assertAlmostEqual(v['F'], v['e']*v['N_A'], places=5)
        self.assertAlmostEqual(v['R'], v['k_B']*v['N_A'], places=9)
        sigma = 2*math.pi**5*v['k_B']**4 / (15*v['h']**3*v['c']**2)
        self.assertAlmostEqual(v['σ']/sigma, 1, places=9)
        self.assertAlmostEqual(v['μ₀']*v['ε₀']*v['c']**2, 1, places=9)

    def test_examples(self):
        v = self.v
        # Die Faktoren berücksichtigen Vorsätze wie Mikro, Piko und Kilo.
        results = (
            v['c']*1e-6, v['G']*5*8/2**2*1e10, v['gₙ']*2, v['pₐₜₘ']*0.01,
            v['h']*500e12*1e19, v['ℏ']*1e12*1e22, 4*v['a₀']*1e12, 4e9/(3*v['R∞']),
            v['mₑ']*v['c']**2*1e14, v['mₚ']/v['mₑ'], (v['mₙ']-v['mₚ'])*1e30,
            12*v['mᵤ']*1e26, -1e6*v['e']*1e13, v['ε₀']*0.01/0.001*1e12,
            v['μ₀']*2/(2*math.pi*0.1)*1e6, v['F']*0.5/1000,
            v['k_B']*300*1e21, 0.5*v['N_A']*1e-23, v['R']*300/0.025/1000,
            v['σ']*300**4,
        )
        self.assertEqual(len(results), len(self.entries))
        for c, result in zip(self.entries, results):
            with self.subTest(c.name):
                places = {'mᵤ': 3, 'σ': 1}.get(c.symbol, 2)
                expected = f'{result:.{places}f}'.replace('.', ',')
                self.assertIn(expected.replace('-', '−'), c.example)
                self.assertIn(expected.replace(',', '{,}'), c.example_tex)

    def test_page(self):
        for dark in (True, False):
            page = physical_constants_html(dark)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertIn('CODATA 2022', page)
            self.assertEqual(page.count(r'\(\displaystyle '), 60)
            self.assertEqual(page.count('class="unit"'), 20)
            self.assertEqual(page.count('<label '), 6)
            for c in self.entries:
                self.assertIn(c.name, page)
                self.assertIn(c.meaning, page)
                self.assertIn(c.context, page)
                self.assertIn(c.unit_tex, page)

    def test_text_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = physical_constants_html(True, web)
                self.assertNotIn(r'\(', page)
                for c in self.entries:
                    self.assertIn(physical_value(c)[0], page)
                    self.assertIn(c.unit, page)
                    self.assertIn(c.example, page)


if __name__ == '__main__':
    unittest.main()
