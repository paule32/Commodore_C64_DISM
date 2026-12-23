"""Prüfung der sechs ALU-Modelle und ihrer Darstellungen."""
from base64 import b64decode
from itertools import product
from pathlib import Path
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from alu_fact import ALUS, OPS, alu_html, execute, word


def reference(width, a, b):
    """Referenz mit vorzeichenbehafteter Ganzzahlarithmetik statt Übertragslogik."""
    limit = 2 ** width
    half = limit // 2
    x = a - limit if a >= half else a
    y = b - limit if b >= half else b
    values = (a & b, a | b, a ^ b, limit-1-a, a+b, a-b, 2*a, a//2)
    carries = (0, 0, 0, 0, (a+b)//limit, int(a >= b), a//half, a % 2)
    for s, value in enumerate(values):
        result = value % limit
        exact = x+y if s == 4 else x-y if s == 5 else 0
        overflow = int(exact < -half or exact >= half)
        yield result, f'{carries[s]}{int(result == 0)}{result//half}{overflow}'


class ALUTests(unittest.TestCase):
    def test_all_small_inputs(self):
        for width in (1, 2, 4, 8):
            for a, b in product(range(1 << width), repeat=2):
                for s, expected in enumerate(reference(width, a, b)):
                    self.assertEqual(execute(width, a, b, s), expected, (width, a, b, s))

    def test_wide_inputs(self):
        for width in (16, 32):
            top = (1 << width) - 1
            high = 1 << (width-1)
            values = [0, 1, 2, top//3, 2*(top//3), high-1, high, high+1, top-1, top]
            for a, b in product(values, repeat=2):
                for s, expected in enumerate(reference(width, a, b)):
                    self.assertEqual(execute(width, a, b, s), expected, (width, a, b, s))

    def test_flags_and_range(self):
        self.assertEqual(execute(4, 7, 1, 4), (8, '0011'))
        self.assertEqual(execute(4, 15, 1, 4), (0, '1100'))
        self.assertEqual(execute(4, 8, 1, 5), (7, '1001'))
        self.assertEqual(execute(4, 0, 1, 5), (15, '0010'))
        self.assertEqual(execute(4, 5, 5, 5), (0, '1100'))
        self.assertEqual(execute(32, 0x80000001, 0, 7), (0x40000000, '1000'))
        for args in ((-1, 0, 0), (0, 16, 1), (16, 0, 2), (0, 0, -1), (0, 0, 8)):
            with self.assertRaises(ValueError):
                execute(4, *args)

    def test_tables_and_examples(self):
        self.assertEqual([u.width for u in ALUS], [1, 2, 4, 8, 16, 32])
        self.assertEqual(OPS, ('AND', 'OR', 'XOR', 'NOT', 'ADD', 'SUB', 'SHL', 'SHR'))
        outputs = [('0', '0100'), ('10', '0011'), ('1000', '0011'), ('AA', '0010'),
                   ('0002', '1000'), ('00000000', '1100')]
        for unit, marked in zip(ALUS, outputs):
            f = unit.fact(True)
            self.assertEqual(f.headers, ('S', 'OP', 'F', 'CZNV'))
            self.assertEqual(len(f.rows), 8)
            self.assertEqual(f.rows[f.selected][2:], marked)
            self.assertEqual(f.rows[f.selected][1], unit.operation)
            for s, (result, flags) in enumerate(reference(unit.width, unit.a, unit.b)):
                self.assertEqual(f.rows[s], (f'{s:03b}', OPS[s], word(result, unit.width), flags))
            self.assertEqual(f.trace[-1][1], marked[0])
            for _, value, number in f.trace:
                self.assertEqual(int(value, 2 if unit.width <= 4 else 16), int(number))

    def test_symbols(self):
        for dark in (True, False):
            articles = alu_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 6)
            for unit, article in zip(ALUS, articles):
                for value in (unit.title, unit.meaning, unit.example):
                    self.assertIn(value, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                row = unit.truth_table()[1][unit.control]
                for pin in ('A', 'B', 'F', 'ALU', unit.kind, unit.operation,
                            word(unit.a, unit.width), word(unit.b, unit.width),
                            'S = '+row[0], row[2], 'CZNV = '+row[3]):
                    self.assertIn(pin, pins)

    def test_web(self):
        self.assertTrue((Path(__file__).parent / 'data' / 'alu.js').is_file())
        for dark in (True, False):
            page = alu_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertIn('src="../alu.js"', page)
            self.assertEqual(page.count('<label for="type'), 7)
            self.assertEqual(page.count('<table '), 12)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            for part in (r'\land', r'\oplus', r'\bmod 2^{32}', r'\times'):
                self.assertIn(part, page)

    def test_fallback(self):
        with patch('alu_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = alu_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('F = A ∧ B', page)
                self.assertIn('F = (A + B) mod 2^32', page)
                self.assertEqual(page.count('<img '), 6)
                if not web:
                    self.assertNotIn('<script', page)
                    self.assertNotIn('<input', page)
                for article, unit in zip(page.split('<article>')[1:], ALUS):
                    for row in unit.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), article)


if __name__ == '__main__':
    unittest.main()
