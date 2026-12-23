"""Prüft Auswahladressen, Beispielwerte, Schaltzeichen und lokale MathJax-Ausgabe."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from multiplexers_fact import MULTIPLEXERS, multiplexers_html


class MultiplexerTests(unittest.TestCase):
    def test_binary_table(self):
        mux = MULTIPLEXERS[0]
        fact = mux.fact(False)
        self.assertEqual(fact.headers, ('S0', 'D0', 'D1', 'Y'))
        self.assertEqual([row[:-1] for row in fact.rows], list(product('01', repeat=3)))
        self.assertEqual(''.join(row[-1] for row in fact.rows), '00110101')

    def test_all_addresses(self):
        self.assertEqual([len(m.data) for m in MULTIPLEXERS], [2, 4, 8, 16, 4, 2])
        for mux in MULTIPLEXERS[1:]:
            with self.subTest(mux.kind):
                fact = mux.fact(True)
                self.assertEqual(1 << mux.select_width, len(mux.data))
                selects = tuple(f'S{i}' for i in reversed(range(mux.select_width)))
                self.assertEqual(fact.headers[int(mux.enable):-1], selects)
                rows = fact.rows[int(mux.enable):]
                self.assertEqual(len(rows), len(mux.data))
                for i, row in enumerate(rows):
                    self.assertEqual(int(''.join(row[int(mux.enable):-1]), 2), i)
                    self.assertEqual(row[-1], f'D{i}')
                    self.assertEqual(fact.trace[i + int(mux.enable)][-1], mux.data[i])

    def test_enable_and_bus(self):
        enabled, bus = MULTIPLEXERS[-2:]
        self.assertEqual(enabled.fact(True).rows[0], ('0', '*', '*', '0'))
        for i in range(4):
            self.assertEqual(enabled.output(i, False), '0')
            self.assertEqual(enabled.output(i, True), enabled.data[i])
        for a, b in product(range(16), repeat=2):
            words = (f'{a:04b}', f'{b:04b}')
            instance = bus._replace(data=words)
            self.assertEqual(instance.output(0), words[0])
            self.assertEqual(instance.output(1), words[1])

    def test_marked_examples(self):
        expected = [('1', 'D1', '1'), ('10', 'D2', '1'), ('101', 'D5', '0'),
                    ('1101', 'D13', '1'), ('11', 'D3', '1'), ('0', 'D0', '1010')]
        for mux, answer in zip(MULTIPLEXERS, expected):
            f = mux.fact(False)
            self.assertEqual(f.trace[f.trace_selected][-3:], answer)
            row = f.rows[f.selected]
            self.assertEqual(row[-1], answer[2] if mux.kind == '2:1' else answer[1])
            self.assertEqual(''.join(row[int(mux.enable):][:mux.select_width]), answer[0])

    def test_diagrams(self):
        for dark in (True, False):
            articles = multiplexers_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 6)
            for mux, article in zip(MULTIPLEXERS, articles):
                with self.subTest(mux.kind, dark=dark):
                    self.assertIn(mux.meaning, article)
                    self.assertIn(mux.example, article)
                    self.assertEqual(article.count('class="selected"'), 2)
                    data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                    svg = ElementTree.fromstring(b64decode(data))
                    self.assertEqual(int(svg.get('height')), mux.height)
                    labels = svg.findall('.//{*}text')
                    texts = [t.text for t in labels]
                    active = [t.text for t in labels if t.get('font-weight') == 'bold']
                    self.assertIn('S=' + mux.bits(mux.address), texts)
                    self.assertEqual('EN=1' in texts, mux.enable)
                    if mux.word_width == 1:
                        for index, value in enumerate(mux.data):
                            self.assertIn(f'D{index}={value}', texts)
                        self.assertEqual(active, [f'D{mux.address}={mux.output(mux.address)}',
                                                  'Y=' + mux.output(mux.address)])
                    else:
                        self.assertEqual(active, ['D0', '1010', 'Y', '1010'])

    def test_web(self):
        for dark in (True, False):
            page = multiplexers_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 7)
            self.assertEqual(page.count('<table '), 12)
            self.assertEqual(page.count(r'\('), 334)
            self.assertEqual(page.count(r'\)'), 334)
            self.assertIn(r'D_{15}', page)
            self.assertNotIn('Taktfolge', page)

    def test_fallback(self):
        with patch('multiplexers_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = multiplexers_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 6)
                self.assertEqual(page.count('<table '), 12)
                for mux in MULTIPLEXERS:
                    for row in mux.fact(False).rows:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
