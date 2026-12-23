"""Prüft die Schaltzeichen, Wahrheitswerte und Beispiele der Logikgatter."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from logic_gates_fact import GATE_PAIRS, logic_gates_html


class LogicGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gates = [gate for _, pair in GATE_PAIRS for gate in pair]

    def test_tables(self):
        expected = {
            'A ∧ B': '0001', '¬(A ∧ B)': '1110',
            'A ∨ B': '0111', '¬(A ∨ B)': '1000',
            'A ⊕ B': '0110', 'A ↔ B': '1001',
            'A': '01', '¬A': '10',
        }
        self.assertEqual(len(self.gates), 8)
        self.assertEqual({g.table.expression for g in self.gates}, set(expected))
        for gate in self.gates:
            t = gate.table
            with self.subTest(t.name):
                self.assertEqual([row[:-1] for row in t.rows],
                                 list(product((0, 1), repeat=len(t.inputs))))
                self.assertEqual(''.join(str(row[-1]) for row in t.rows), expected[t.expression])

    def test_pairs(self):
        self.assertEqual(len(GATE_PAIRS), 4)
        for _, (direct, inverse) in GATE_PAIRS:
            self.assertEqual(direct.table.inputs, inverse.table.inputs)
            self.assertEqual(direct.symbol, inverse.symbol)
            self.assertFalse(direct.inverted)
            self.assertTrue(inverse.inverted)
            for x, y in zip(direct.table.rows, inverse.table.rows):
                self.assertEqual(x[:-1], y[:-1])
                self.assertEqual(x[-1] + y[-1], 1)

    def test_symbols_and_examples(self):
        for dark in (True, False):
            page = logic_gates_html(dark, web=False)
            articles = page.split('<article>')[1:]
            self.assertEqual(len(articles), 8)
            for gate, article in zip(self.gates, articles):
                t = gate.table
                with self.subTest(name=t.name, dark=dark):
                    data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                    svg = ElementTree.fromstring(b64decode(data))
                    self.assertEqual(len(svg.findall('.//{*}rect')), 1)
                    self.assertEqual(len(svg.findall('.//{*}circle')), int(gate.inverted))
                    texts = [node.text for node in svg.findall('.//{*}text')]
                    bits = next(row for row in t.rows if row[:-1] == t.inputs)
                    self.assertEqual(texts[:-2], [f'{k}={v}' for k, v in zip('AB', t.inputs)])
                    self.assertEqual(texts[-2], {'A ∧ B': '&', '¬(A ∧ B)': '&', 'A ∨ B': '≥1',
                        '¬(A ∨ B)': '≥1', 'A ⊕ B': '=1', 'A ↔ B': '=1', 'A': '1', '¬A': '1'}[t.expression])
                    self.assertEqual(texts[-1], f'Y={bits[-1]}')
                    cells = ''.join(f'<td>{x}</td>' for x in bits)
                    self.assertIn(f'<tr class="selected">{cells}</tr>', article)
                    self.assertEqual(article.count('class="selected"'), 1)
                    for text in (t.meaning, t.example, t.calculation):
                        self.assertTrue(text)
                        self.assertIn(text, article)

    def test_web(self):
        for dark in (True, False):
            page = logic_gates_html(dark)
            self.assertEqual(page.count('<label '), 5)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<table '), 8)
            self.assertEqual(page.count(r'\('), 118)
            self.assertEqual(page.count(r'\)'), 118)

    def test_fallback(self):
        with patch('logic_gates_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = logic_gates_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 8)
                self.assertEqual(page.count('<table '), 8)
                for gate in self.gates:
                    self.assertIn('Y = ' + gate.table.expression, page)


if __name__ == '__main__':
    unittest.main()
