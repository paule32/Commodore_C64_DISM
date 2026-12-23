"""Prüfungen zur Einheitenübersicht im Mathematik-Dock."""
import math
import unittest
from unittest.mock import patch

from agent_0002_units import UNITS
from physical_quantities_fact import UNITS as QUANTITY_UNITS
from physical_units_fact import UNIT_GROUPS, physical_units_html


class PhysicalUnitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r.symbol: r for _, group in UNIT_GROUPS for r in group}

    def test_inventory(self):
        self.assertEqual(len(self.rows), 117)
        self.assertEqual(sum(len(group) for _, group in UNIT_GROUPS), len(self.rows))
        self.assertEqual([r.symbol for r in UNIT_GROUPS[0][1]], 's m kg A K mol cd'.split())
        named = 'rad sr Hz N Pa J W C V F Ω S Wb T H °C lm lx Bq Gy Sv kat'.split()
        self.assertTrue(set(named).issubset(self.rows))
        self.assertTrue(set(QUANTITY_UNITS).issubset(self.rows))
        for symbol, (group, *_) in UNITS.items():
            self.assertEqual(symbol in self.rows, group != 'data', symbol)
        for row in self.rows.values():
            self.assertTrue(all(row) and row.name and all(row.conversion), row.symbol)

    def test_conversions(self):
        for symbol, text in {
            'm': '1 m = 100 cm', 'm²': '1 m² = 10000 cm²', 'm³': '1 m³ = 1000 L',
            'km/h': '1 km/h ≈ 0,2777778 m/s', 'kWh': '1 kWh = 3,6 MJ',
            'K': 't_C = T_K − 273,15', '°C': 'T_K = t_C + 273,15',
            '°F': 't_C = (t_F − 32) · 5/9', 'Ω': '1 Ω = 1000 mΩ', 'lx': '1 lx = 1 lm/m²',
        }.items():
            self.assertEqual(self.rows[symbol].conversion[0], text)

    def test_examples(self):
        # Vergleichswerte in der Zieleinheit, unabhängig vom Umrechnungsmodul.
        expected = (
            (2500, 180, 2500, 350, 20, 250, 400),
            (.15, .5, .55, .08, 3.5, 1.75, 40, 3500, 60.96, 3.048, 91.44, 8.04672, 22.224),
            (2.5, 1200, 600, 25000, 320, 700, 24000, 9.290304, 25.8064),
            (25, 125, 18, 750, 2000000, .25, .33, 250, 300, 1500, 250, 3*231*2.54**3/1000),
            (.75, .125, .75, 1600, 4.5359237, 453.59237/4, .5, 800),
            (.5, .25, .125, 210, 90, 60, 21, .44, 44100, 2500, 2400),
            (36, 25, 96.56064, 22.224, .35, 250, 8, 250, 3500, .045, 250),
            (2.5, 101300, 25000, 25, 200000, 1200, 202650, 30*.45359237*9.80665/.0254**2/1000),
            (293.15, 20, .75, 4500, 2500, 54000, 9, 209.2, 1046, 2500, 4.2),
            (.75, 1800, 3500, 75*75*9.80665, .35, .25, 1500, .75, 6, 4700, 250, 2200, 750, 2),
            (350, .025, 800, 47),
            (250, 20, 2500, 120, 500),
            (2.5, .025, 2, .003),
        )
        self.assertEqual(len(UNIT_GROUPS), len(expected))
        for (topic, group), values in zip(UNIT_GROUPS, expected):
            self.assertEqual(len(group), len(values), topic)
            for row, value in zip(group, values):
                with self.subTest(row.symbol):
                    amount, source, op, result, target = row.example.split()
                    self.assertEqual((source, target), (row.symbol, row.target))
                    self.assertEqual(float(amount.replace(',', '.')), float(row.amount))
                    shown = float(result.replace(',', '.'))
                    self.assertTrue(math.isclose(shown, value, rel_tol=5e-7))
                    self.assertEqual(op, '=' if math.isclose(shown, value, rel_tol=1e-12) else '≈')

    def test_mathjax(self):
        for dark in (True, False):
            page = physical_units_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\(\displaystyle '), 3 * len(self.rows))
            self.assertEqual(page.count('<label '), len(UNIT_GROUPS) + 1)
            for key in ('value', 'conversion', 'calculation'):
                self.assertEqual(page.count(f'class="{key}"'), len(self.rows))
            for row in self.rows.values():
                for text in (row.name, row.meaning, row.context, row.conversion[1], row.example_tex):
                    self.assertIn(text, page)

    def test_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = physical_units_html(True, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for row in self.rows.values():
                    self.assertIn(row.example, page)
                    self.assertIn(row.conversion[0], page)


if __name__ == '__main__':
    unittest.main()
