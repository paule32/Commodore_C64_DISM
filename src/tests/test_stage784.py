"""SI-Präfixe, Zehnerpotenzen und Rechenbeispiele im Mathematik-Dock."""
from decimal import Decimal
import unittest
from unittest.mock import patch

from si_prefixes_fact import PREFIX_GROUPS, si_prefixes_html


class PrefixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [row for _, rows in PREFIX_GROUPS for row in rows]

    def test_inventory(self):
        self.assertEqual([title for title, _ in PREFIX_GROUPS], ['Vielfache', 'Teile'])
        powers = [1, 2, *range(3, 31, 3)]
        for (title, rows), sign, names, symbols in zip(
            PREFIX_GROUPS, (1, -1),
            ('Deka Hekto Kilo Mega Giga Tera Peta Exa Zetta Yotta Ronna Quetta',
             'Dezi Zenti Milli Mikro Nano Piko Femto Atto Zepto Yocto Ronto Quecto'),
            ('da h k M G T P E Z Y R Q', 'd c m µ n p f a z y r q')
        ):
            self.assertEqual([(r.name, r.symbol, r.exponent) for r in rows],
                             list(zip(names.split(), symbols.split(), [sign*n for n in powers])), title)
        for row in self.rows:
            self.assertTrue(all(row), row.name)
            self.assertEqual(row.power[1], '10^{' + str(row.exponent) + '}')

    def test_examples(self):
        expected = ('50 101300 3500 2000000 3.2e9 5e12 2e15 4e18 8e21 7.3e25 5.97e27 1.898e30 '
                    '0.2 0.3 0.004 0.00008 5.5e-7 2.2e-11 2.5e-14 8e-17 3e-21 1.673e-24 9.11e-28 7e-30').split()
        self.assertEqual(len(expected), len(self.rows))
        digits = str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹', '-0123456789')
        for row, value in zip(self.rows, expected):
            with self.subTest(row.name):
                left, right = row.example.split(' = ')
                self.assertEqual(left, row.amount.replace('.', ',') + ' ' + row.symbol + row.unit)
                number, unit = right.rsplit(' ', 1)
                self.assertEqual(unit, row.unit)
                shown = number.replace(',', '.').replace(' · 10', 'e').translate(digits)
                self.assertEqual(Decimal(shown), Decimal(value))
                self.assertEqual(Decimal(row.amount).scaleb(row.exponent), Decimal(value))

    def test_mathjax(self):
        for dark in (True, False):
            page = si_prefixes_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\(\displaystyle '), 72)
            self.assertIn(r'\mu\mathrm{m}', page)
            for i, label in enumerate(('Alle', 'Vielfache', 'Teile')):
                self.assertIn(f'<label for="topic{i}">{label}</label>', page)
            for row in self.rows:
                for text in (row.name, row.meaning, row.context, row.power[1], row.example_tex):
                    self.assertIn(text, page)

    def test_text_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = si_prefixes_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for row in self.rows:
                    self.assertIn(row.power[0], page)
                    self.assertIn(row.example, page)


if __name__ == '__main__':
    unittest.main()
