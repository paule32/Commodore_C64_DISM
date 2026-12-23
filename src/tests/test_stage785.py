"""Binärpräfixe nach IEC 80000-13, Bytewerte und Anzeige."""
import unittest
from unittest.mock import patch

from binary_prefixes_fact import BINARY_GROUPS, binary_prefixes_html


class BinaryPrefixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [row for _, rows in BINARY_GROUPS for row in rows]

    def test_inventory(self):
        names = 'Kibi Mebi Gibi Tebi Pebi Exbi Zebi Yobi Robi Quebi'.split()
        symbols = 'Ki Mi Gi Ti Pi Ei Zi Yi Ri Qi'.split()
        self.assertEqual([(r.name, r.symbol, r.exponent) for r in self.rows],
                         list(zip(names, symbols, range(10, 101, 10))))
        self.assertEqual(self.rows[-1].power, ('2¹⁰⁰', '2^{100}'))
        self.assertEqual(self.rows[0].power, ('2¹⁰', '2^{10}'))

    def test_meanings_and_examples(self):
        sizes = {'B': 1}
        for index, row in enumerate(self.rows, 1):
            with self.subTest(row.name):
                size = 1024 ** index
                count, unit_name = row.meaning.split(' Byte pro ')
                self.assertEqual(int(count.replace(' ', '')), size)
                self.assertEqual(unit_name, row.name + 'byte')
                self.assertTrue(row.context)
                left, right = row.example.split(' = ')
                self.assertEqual(left, f'{row.amount} {row.symbol}B')
                number, target = right.rsplit(' ', 1)
                self.assertEqual(int(number.replace(' ', '')) * sizes[target], row.amount * size)
                self.assertEqual(sizes[target] * 1024, size)
                sizes[row.symbol + 'B'] = size
                self.assertEqual(row.power[1], '2^{' + str(row.exponent) + '}')
                self.assertEqual(row.example_tex.replace(r'\,', ' ').replace(r'\mathrm', '')
                                 .replace('{', '').replace('}', '').replace('=', ' = '), row.example)
        self.assertEqual(self.rows[0].example, '64 KiB = 65 536 B')
        self.assertEqual(self.rows[-1].example, '1 QiB = 1 024 RiB')

    def test_mathjax(self):
        for dark in (True, False):
            page = binary_prefixes_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertIn('Zweierpotenz und Bedeutung', page)
            self.assertNotIn('Zehnerpotenz', page)
            self.assertEqual(page.count(r'\(\displaystyle '), 30)
            for i, label in enumerate(('Alle', 'Kibi bis Tebi', 'Pebi bis Quebi')):
                self.assertIn(f'<label for="topic{i}">{label}</label>', page)
            for row in self.rows:
                for text in (row.name, row.meaning, row.context, row.power[1], row.example_tex,
                             r'\mathrm{' + row.symbol + '}'):
                    self.assertIn(text, page)

    def test_text_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = binary_prefixes_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for row in self.rows:
                    self.assertIn(row.power[0], page)
                    self.assertIn(row.example, page)


if __name__ == '__main__':
    unittest.main()
