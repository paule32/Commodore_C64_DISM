"""Subtrahierer mit direkter Ganzzahlsubtraktion als Referenz."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from subtractors_fact import SUBTRACTORS, subtractors_html


class SubtractorTests(unittest.TestCase):
    def test_all_binary_inputs(self):
        for circuit in SUBTRACTORS:
            if circuit.symbol == 'BCD':
                continue
            base = 1 << circuit.width
            incoming = (0,) if circuit.symbol in ('HS', 'SUB') else (0, 1)
            for a, b, borrow in product(range(base), range(base), incoming):
                case = circuit._replace(a=a, b=b, incoming=borrow)
                value = a - b - borrow
                self.assertEqual(case.result(), (int(value < 0), value % base))
                self.assertEqual(len(case.steps()), case.width)
                for i, step in enumerate(case.steps()):
                    x, y = (a >> i) & 1, (b >> i) & 1
                    local = x - y - borrow
                    self.assertEqual(step, (i, x, y, borrow, int(local < 0), local % 2))
                    borrow = int(local < 0)

    def test_bcd(self):
        bcd, = (c for c in SUBTRACTORS if c.symbol == 'BCD')
        for a, b, borrow in product(range(10), range(10), range(2)):
            case = bcd._replace(a=a, b=b, incoming=borrow)
            value = a - b - borrow
            out, digit = int(value < 0), value % 10
            self.assertEqual(case.result(), (out, digit))
            _, rows, index = case.truth_table()
            self.assertEqual(rows[index], (str(value), str(out), f'{digit:04b}'))
            self.assertEqual([int(row[1]) for row in case.example_table()[1]], [value, digit])

    def test_truth_tables(self):
        sizes = {'HS': 4, 'FS': 8, 'SUB': 16, 'RBS': 8, 'BLA': 8, 'SER': 8, 'BCD': 20}
        self.assertEqual([s.symbol for s in SUBTRACTORS], list(sizes))
        for circuit in SUBTRACTORS:
            headers, rows, _ = circuit.truth_table()
            self.assertEqual(len(rows), sizes[circuit.symbol])
            for i, row in enumerate(rows):
                self.assertEqual(len(row), len(headers))
                cells = dict(zip(headers, row))
                if 'T' in cells:
                    base, value = 10, int(cells['T'])
                    self.assertEqual(value, i-10)
                else:
                    base = 4 if circuit.symbol == 'SUB' else 2
                    a, b = int(cells['A'], 2), int(cells['B'], 2)
                    borrow = int(cells.get('Bin', 0))
                    index = a * base + b
                    self.assertEqual(2*index + borrow if 'Bin' in cells else index, i)
                    value = a - b - borrow
                    if 'P' in cells:
                        self.assertEqual(int(cells['P']), int(a == b))
                        self.assertEqual(int(cells['G']), int(a < b))
                self.assertEqual(int(cells['Bout']), int(value < 0))
                self.assertEqual(int(cells['D'], 2), value % base)

    def test_examples(self):
        results = [(1, 1), (1, 0), (0, 1), (0, 7), (0, 7), (1, 14), (1, 6)]
        for circuit, result in zip(SUBTRACTORS, results):
            self.assertEqual(circuit.result(), result)
            f = circuit.fact(True)
            marked = dict(zip(f.headers, f.rows[f.selected]))
            out, d = result
            if circuit.symbol in ('RBS', 'BLA', 'SER'):
                d >>= 3
                for pin, value in zip(('A', 'B', 'Bin'), circuit.steps()[-1][1:4]):
                    self.assertEqual(int(marked[pin]), value)
            self.assertEqual((int(marked['Bout']), int(marked['D'], 2)), (out, d))
            if circuit.width == 1:
                self.assertEqual(tuple(map(int, f.trace[-1][-2:])), result)
            elif circuit.symbol != 'BCD':
                self.assertEqual(len(f.trace), circuit.width)
                for i, row in enumerate(f.trace):
                    self.assertEqual(int(row[0]), i + int(circuit.symbol == 'SER'))
                    self.assertEqual(tuple(map(int, row[1:])), circuit.steps()[i][1:])

    def test_symbols(self):
        for dark in (True, False):
            articles = subtractors_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 7)
            for circuit, article in zip(SUBTRACTORS, articles):
                for text in (circuit.title, circuit.meaning, circuit.example):
                    self.assertIn(text, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                for pin in ('A', 'B', '−', 'D', 'Bout'):
                    self.assertIn(pin, pins)
                if circuit.symbol == 'SER':
                    for pin in ('FS', 'CLK', 'Q', 'Bin=1'):
                        self.assertIn(pin, pins)
                else:
                    self.assertIn(circuit.symbol, pins)
                    out, d = circuit.result()
                    self.assertIn(f'Bout={out}, D={d:0{circuit.width}b}', pins)
                    present = circuit.symbol not in ('HS', 'SUB')
                    self.assertEqual(f'Bin={circuit.incoming}' in pins, present)

    def test_mathjax(self):
        for dark in (True, False):
            page = subtractors_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 8)
            self.assertEqual(page.count('<table '), 14)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            for tex in (r'B_{\mathrm{out}}', r'B_{\mathrm{in}}', r'\neg A', r'\oplus'):
                self.assertIn(tex, page)

    def test_fallback(self):
        with patch('subtractors_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = subtractors_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertIn('Bout = G ∨ (P ∧ Bin)', page)
                self.assertEqual(page.count('<img '), 7)
                self.assertEqual(page.count('<table '), 14)
                for circuit in SUBTRACTORS:
                    for row in circuit.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
