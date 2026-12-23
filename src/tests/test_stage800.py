"""Rechenwege, Schaltzeichen und Wahrheitstabellen der Addierer."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from adders_fact import ADDERS, adders_html, full_adder


class AdderTests(unittest.TestCase):
    def test_truth_tables(self):
        counts = {'HA': 4, 'FA': 8, 'ADD': 16, 'RCA': 8, 'CLA': 8, 'SER': 8, 'BCD': 20}
        self.assertEqual([a.symbol for a in ADDERS], list(counts))
        for adder in ADDERS:
            with self.subTest(adder.kind):
                headers, rows, selected = adder.truth_table()
                self.assertEqual(len(rows), counts[adder.symbol])
                for i, row in enumerate(rows):
                    self.assertEqual(len(row), len(headers))
                    values = dict(zip(headers, row))
                    if adder.symbol == 'BCD':
                        self.assertEqual(int(values['T']), i)
                        expected = divmod(i, 10)
                    else:
                        base = 4 if adder.symbol == 'ADD' else 2
                        a, b = int(values['A'], 2), int(values['B'], 2)
                        cin = int(values.get('Cin', 0))
                        index = a * base + b
                        self.assertEqual(2 * index + cin if 'Cin' in values else index, i)
                        expected = divmod(a + b + cin, base)
                        if 'Cin' in values:
                            self.assertEqual(full_adder(a, b, cin), expected)
                        if 'P' in values:
                            self.assertEqual(int(values['P']), int(a != b))
                            self.assertEqual(int(values['G']), int(a + b == 2))
                    self.assertEqual((int(values['Cout']), int(values['S'], 2)), expected)

    def test_all_binary_inputs(self):
        for adder in ADDERS:
            if adder.symbol == 'BCD':
                continue
            base = 1 << adder.width
            carries = (0,) if adder.symbol in ('HA', 'ADD') else (0, 1)
            for a, b, cin in product(range(base), range(base), carries):
                case = adder._replace(a=a, b=b, cin=cin)
                self.assertEqual(case.result(), divmod(a+b+cin, base))
                carry = cin
                self.assertEqual(len(case.steps()), adder.width)
                for i, step in enumerate(case.steps()):
                    x, y = (a >> i) & 1, (b >> i) & 1
                    cout, s = divmod(x+y+carry, 2)
                    self.assertEqual(step, (i, x, y, carry, cout, s))
                    carry = cout

    def test_bcd(self):
        bcd, = (a for a in ADDERS if a.symbol == 'BCD')
        for a, b, cin in product(range(10), range(10), range(2)):
            case = bcd._replace(a=a, b=b, cin=cin)
            total = a+b+cin
            carry, digit = divmod(total, 10)
            self.assertEqual(case.result(), (carry, digit))
            _, rows, selected = case.truth_table()
            self.assertEqual(rows[selected], (str(total), str(carry), f'{digit:04b}'))
            first, second = case.example_table()[1]
            self.assertEqual(int(first[1], 2), total)
            self.assertEqual(second[1], f'{carry}{digit:04b}')

    def test_examples(self):
        expected = ['10', '11', '101', '10000', '10000', '10001', '10010']
        for adder, word in zip(ADDERS, expected):
            f = adder.fact(True)
            self.assertEqual(''.join(f.rows[f.selected][-2:]),
                             word[0] + word[1] if adder.symbol in ('RCA', 'CLA', 'SER') else word)
            if adder.width == 1:
                self.assertEqual(f.trace[-1][1], word)
            elif adder.symbol == 'BCD':
                self.assertEqual(f.trace[-1][-1], word)
            else:
                self.assertEqual(f.trace[-1][-2] + ''.join(r[-1] for r in reversed(f.trace)), word)
                for i, row in enumerate(f.trace):
                    self.assertEqual(int(row[0]), i + int(adder.symbol == 'SER'))
                    self.assertEqual(tuple(map(int, row[1:])), adder.steps()[i][1:])

    def test_symbols(self):
        for dark in (True, False):
            articles = adders_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 7)
            for adder, article in zip(ADDERS, articles):
                self.assertIn(adder.title, article)
                self.assertIn(adder.meaning, article)
                self.assertIn(adder.example, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                for pin in ('A', 'B', 'Σ', 'S', 'Cout'):
                    self.assertIn(pin, pins)
                if adder.symbol == 'SER':
                    for pin in ('CLK', 'D', 'Q', 'Cin=1', 'FA'):
                        self.assertIn(pin, pins)
                else:
                    self.assertIn(adder.symbol, pins)
                    c, s = adder.result()
                    self.assertIn(f'{c} | {s:0{adder.width}b}', pins)

    def test_mathjax(self):
        for dark in (True, False):
            page = adders_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 8)
            self.assertEqual(page.count('<table '), 14)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            self.assertIn(r'C_{\mathrm{out}} = G \lor  (P \land  C_{\mathrm{in}})', page)
            self.assertIn(r'S = A \oplus  B', page)

    def test_fallback(self):
        with patch('adders_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = adders_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertIn('Cout = G ∨ (P ∧ Cin)', page)
                self.assertEqual(page.count('<img '), 7)
                self.assertEqual(page.count('<table '), 14)
                for adder in ADDERS:
                    for row in adder.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
