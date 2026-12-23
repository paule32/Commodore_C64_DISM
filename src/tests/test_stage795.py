"""Prüft die Zählermodellierung unabhängig von der HTML-Ausgabe."""
from base64 import b64decode
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from counters_fact import COUNTERS, counters_html


class CounterTests(unittest.TestCase):
    def test_complete_truth_tables(self):
        # Index ist der aktuelle Zustand als Binärzahl, Wert ist das nächste Bitmuster.
        up = [1, 2, 3, 4, 5, 6, 7, 0]
        down = [7, 0, 1, 2, 3, 4, 5, 6]
        expected = {
            'Vorwärts': [up], 'Rückwärts': [down], 'Auf/Ab': [up, down],
            'Asynchron': [up], 'BCD': [list(range(1, 10)) + [0] * 7],
            'Modulo 6': [[1, 2, 3, 4, 5, 0, 0, 0]],
            'Gray': [[1, 3, 6, 2, 0, 4, 7, 5]],
            'Ring': [[0, 4, 1, 5, 2, 6, 3, 7]],
            'Johnson': [[4, 0, 5, 1, 6, 2, 7, 3]],
        }
        self.assertEqual({c.kind for c in COUNTERS}, set(expected))
        self.assertEqual(sum(len(c.rows) for c in COUNTERS), 80)
        for c in COUNTERS:
            with self.subTest(c.kind):
                rows = sorted(c.rows)
                self.assertEqual([int(row[0], 2) for row in rows], list(range(2**c.width)))
                self.assertTrue(all(len(item) == c.width for row in rows for item in row))
                columns = [[int(v, 2) for v in column] for column in list(zip(*rows))[1:]]
                self.assertEqual(columns, expected[c.kind])

    def test_cycles(self):
        for c in COUNTERS:
            state = c.initial
            seen = set()
            for _ in c.cycle:
                self.assertNotIn(state, seen)
                seen.add(state)
                nxt = c.advance(state)
                if c.kind == 'Gray':
                    self.assertEqual(bin(state ^ nxt).count('1'), 1)
                state = nxt
            self.assertEqual(state, c.initial)
            self.assertEqual(seen, set(c.cycle))

    def test_traces(self):
        traces = {
            'Vorwärts': (5, 6, 7, 0), 'Rückwärts': (2, 1, 0, 7),
            'Auf/Ab': (3, 4, 5, 4, 3), 'Asynchron': (0, 1, 2, 3, 4),
            'BCD': (7, 8, 9, 0), 'Modulo 6': (3, 4, 5, 0),
            'Gray': (0, 1, 3, 2, 6, 7, 5, 4, 0), 'Ring': (4, 2, 1, 4),
            'Johnson': (0, 4, 6, 7, 3, 1, 0),
        }
        for c in COUNTERS:
            f = c.fact(True)
            self.assertEqual(tuple(int(row[-1], 2) for row in f.trace), traces[c.kind])
            if c.kind == 'Gray':
                self.assertEqual([int(row[1]) for row in f.trace], list(range(8)) + [0])
            self.assertEqual(f.rows[f.selected][0], f.trace[-2][-1])
            self.assertEqual(f.rows[f.selected][1 + c.steps[-1]], f.trace[-1][-1])

    def test_diagrams(self):
        for dark in (True, False):
            articles = counters_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 9)
            for c, article in zip(COUNTERS, articles):
                self.assertIn(c.title, article)
                self.assertIn(c.meaning, article)
                self.assertIn(c.example, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [t.text for t in svg.findall('.//{*}text')]
                self.assertIn('CLK', pins)
                self.assertIn(c.symbol, pins)
                self.assertEqual('DIR' in pins, c.kind == 'Auf/Ab')
                self.assertEqual('SI' in pins, c.kind in ('Ring', 'Johnson'))
                circles = {'Asynchron': 2, 'Johnson': 1}.get(c.kind, 0)
                self.assertEqual(len(svg.findall('.//{*}circle')), circles)
                if c.kind == 'Asynchron':
                    self.assertTrue({'Q0', 'Q1', 'Q2'} <= set(pins))
                else:
                    self.assertIn('Q', pins)
                    self.assertIn(str(c.width), pins)

    def test_mathjax(self):
        for dark in (True, False):
            page = counters_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 10)
            self.assertEqual(page.count('<table '), 18)
            self.assertEqual(page.count(r'\('), 326)
            self.assertEqual(page.count(r'\)'), 326)

    def test_fallback(self):
        with patch('counters_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = counters_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 9)
                self.assertEqual(page.count('<table '), 18)
                for c in COUNTERS:
                    for row in c.rows:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
