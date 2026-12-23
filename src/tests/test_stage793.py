"""Prüft Zustandswechsel, Beschriftungen und Darstellung der Flipflops."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from flipflops_fact import FLIPFLOPS, flipflops_html


class FlipFlopTests(unittest.TestCase):
    def test_rising_edge(self):
        # Eingänge in der Reihenfolge am Symbol, dann der vorherige Zustand.
        expected = {
            'RS': ('SR', '010011--'), 'JK': ('JK', '01001110'),
            'D': ('D', '0011'), 'T': ('T', '0110'),
        }
        self.assertEqual(len(FLIPFLOPS), 4)
        self.assertEqual({f.kind for f in FLIPFLOPS}, set(expected))
        for ff in FLIPFLOPS:
            with self.subTest(ff.kind):
                pins, values = expected[ff.kind]
                self.assertEqual(ff.pins, pins)
                active = [r for r in ff.rows if r[0] == '↑']
                self.assertEqual([r[1:-1] for r in active], list(product((0, 1), repeat=len(pins)+1)))
                self.assertEqual([r[-1] for r in active],
                                 [None if x == '-' else int(x) for x in values])

    def test_hold(self):
        self.assertEqual(sum(len(list(ff.rows)) for ff in FLIPFLOPS), 32)
        for ff in FLIPFLOPS:
            self.assertEqual([r for r in ff.rows if r[0] == '–'],
                             [('–', *('*' * len(ff.pins)), q, q) for q in (0, 1)])

    def test_sequences(self):
        rs, jk, d, t = FLIPFLOPS
        self.assertIsNone(rs.transition(1, 1, 0))
        self.assertEqual(rs.transition(0, 0, rs.after), 1)
        self.assertEqual(rs.transition(0, 1, rs.after), 0)
        self.assertEqual(jk.transition(1, 1, jk.after), 1)
        self.assertEqual(d.transition(0, d.after), 0)
        q = 0
        values = []
        for _ in range(8):
            q = t.transition(1, q)
            values.append(q)
        self.assertEqual(values, [1, 0] * 4)

    def test_symbols_and_examples(self):
        for dark in (True, False):
            articles = flipflops_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 4)
            for ff, article in zip(FLIPFLOPS, articles):
                with self.subTest(kind=ff.kind, dark=dark):
                    data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                    svg = ElementTree.fromstring(b64decode(data))
                    self.assertEqual(len(svg.findall('.//{*}rect')), 1)
                    self.assertEqual(len(svg.findall('.//{*}circle')), 1)
                    texts = [node.text for node in svg.findall('.//{*}text')]
                    self.assertIn('CLK', texts)
                    self.assertIn('C1', texts)
                    for pin, value in zip(ff.pins, ff.inputs):
                        self.assertIn(f'{pin}={value}', texts)
                        self.assertIn('1' + pin, texts)
                    self.assertEqual(texts[-2:], [str(ff.after), str(1 - ff.after)])
                    row = ('↑', *ff.inputs, ff.before, ff.after)
                    cells = ''.join(f'<td>{x}</td>' for x in row)
                    self.assertEqual(article.count('class="selected"'), 1)
                    self.assertIn(f'<tr class="selected">{cells}</tr>', article)
                    self.assertIn(ff.example, article)
                    self.assertIn(ff.meaning, article)

    def test_web(self):
        for dark in (True, False):
            page = flipflops_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 5)
            self.assertEqual(page.count('<table '), 4)
            self.assertEqual(page.count('<td class="invalid">verboten</td>'), 2)
            self.assertEqual(page.count(r'\('), 178)
            self.assertEqual(page.count(r'\)'), 178)
            for tex in (r'Q_{n+1}', r'\uparrow', r'\oplus', r'\neg', r'\land', r'\lor'):
                self.assertIn(tex, page)

    def test_fallback(self):
        with patch('flipflops_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = flipflops_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 4)
                self.assertEqual(page.count('<table '), 4)
                for ff in FLIPFLOPS:
                    self.assertIn('Qₙ₊₁ = ' + ff.equation, page)


if __name__ == '__main__':
    unittest.main()
