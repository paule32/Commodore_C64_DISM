"""Alle Bitmuster, Teilprodukte und Schaltzeichen der Multiplizierer prüfen."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from multipliers_fact import MULTIPLIERS, multipliers_html


def read_word(word, signed):
    return int(word, 2) - ((1 << len(word)) if signed and word[0] == '1' else 0)


class MultiplierTests(unittest.TestCase):
    def test_truth_tables(self):
        counts = {'AND': 4, 'PAR': 16, 'SIGNED': 16, 'K5': 8, 'ARRAY': 256, 'SER': 256, 'BOOTH': 256}
        self.assertEqual([c.symbol for c in MULTIPLIERS], list(counts))
        for c in MULTIPLIERS:
            headers, rows, selected = c.truth_table()
            self.assertEqual(len(rows), counts[c.symbol])
            self.assertEqual(len({r[:-1] for r in rows}), len(rows))
            for i, row in enumerate(rows):
                self.assertEqual(len(row), len(headers))
                self.assertTrue(all(len(inp) == c.width for inp in row[:-1]))
                self.assertEqual(len(row[-1]), 1 if c.symbol == 'AND' else 2*c.width)
                self.assertTrue(set(''.join(row)) <= {'0', '1'})
                signed = c.symbol in ('SIGNED', 'BOOTH')
                a = read_word(row[0], signed)
                b = 5 if c.symbol == 'K5' else read_word(row[1], signed)
                self.assertEqual(read_word(row[-1], signed), a*b)
                self.assertEqual(i == selected, (a, b) == (c.a, c.b))

    def test_partial_products(self):
        for c in MULTIPLIERS:
            factors = [5] if c.symbol == 'K5' else c.inputs()
            for a, b in product(c.inputs(), factors):
                case = c._replace(a=a, b=b)
                total = 0
                for bit, selector, part, partial in case.steps():
                    if c.symbol == 'BOOTH':
                        pair = ((b << 1) >> bit) & 3
                        self.assertEqual(selector, f'{pair:02b}')
                        weight = (0, 1, -1, 0)[pair]
                    else:
                        self.assertEqual(int(selector), (b >> bit) & 1)
                        weight = int(selector) * (-1 if c.symbol == 'SIGNED' and bit == 1 else 1)
                    self.assertEqual(part, a * weight * 2**bit)
                    total += part
                    self.assertEqual(total, partial)
                self.assertEqual(total, a*b)

    def test_examples(self):
        products = ('1', '1001', '0010', '011110', '10001111', '10001111', '11110001')
        for c, word in zip(MULTIPLIERS, products):
            f = c.fact(True)
            self.assertEqual(f.rows[f.selected][-1], word)
            if c.symbol == 'K5':
                self.assertEqual(f.trace, (('6×4', '24', '011000'), ('24+6', '30', '011110')))
            else:
                self.assertEqual(int(f.trace[-1][-1]), c.a*c.b)
                self.assertEqual(len(f.trace), c.width)
                for i, row in enumerate(f.trace):
                    self.assertEqual(int(row[0]), i + int(c.clocked))
                    self.assertEqual(row[1:], tuple(map(str, c.steps()[i][1:])))
        self.assertEqual([r[-1] for r in MULTIPLIERS[-1].steps()], [-5, 5, -15, -15])

    def test_symbols(self):
        for dark in (True, False):
            articles = multipliers_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 7)
            for c, article in zip(MULTIPLIERS, articles):
                for text in (c.title, c.meaning, c.example):
                    self.assertIn(text, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                self.assertEqual('CLK' in pins, c.symbol in ('SER', 'BOOTH'))
                self.assertEqual('B' in pins, c.symbol != 'K5')
                for text in ('A', 'P', c.symbol, {'K5': '×5', 'AND': '&'}.get(c.symbol, '×')):
                    self.assertIn(text, pins)
                _, rows, index = c.truth_table()
                for word in rows[index]:
                    self.assertIn(word, pins)

    def test_factor_groups(self):
        page = multipliers_html(True)
        self.assertEqual(page.count('class="choices"'), 3)
        self.assertEqual(page.count('<label for="type'), 8)
        self.assertEqual(page.count('<label for="factor'), 48)
        self.assertEqual(page.count('<table '), 59)
        self.assertEqual(page.count('class="selected"'), 14)
        for i, c in enumerate(MULTIPLIERS[4:], 5):
            _, rows, index = c.truth_table()
            key = f'factor{i}-{index // 16 * 16}'
            self.assertIn(f'id="{key}" checked>', page)
            self.assertIn(f'<label for="{key}">{rows[index][0]}</label>', page)
            self.assertEqual(page.count(f'name="factor{i}"'), 16)

    def test_mathjax(self):
        for dark in (True, False):
            page = multipliers_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            self.assertIn(r'\times', page)
            self.assertIn(r'\land', page)

    def test_plain_text(self):
        with patch('multipliers_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = multipliers_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertIn('P = A × B', page)
                self.assertEqual(page.count('<img '), 7)
                if not web:
                    self.assertNotIn('<input', page)
                    self.assertEqual(page.count('<table '), 14)
                for article, c in zip(page.split('<article>')[1:], MULTIPLIERS):
                    for row in c.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), article)


if __name__ == '__main__':
    unittest.main()
