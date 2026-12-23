"""Prüft die Datenverteilung und die Zuordnung zwischen Grafik und Tabellen."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from demultiplexers_fact import DEMULTIPLEXERS, demultiplexers_html


class DemultiplexerTests(unittest.TestCase):
    def test_all_input_combinations(self):
        self.assertEqual([d.count for d in DEMULTIPLEXERS], [2, 4, 8, 16, 4, 2])
        for d in DEMULTIPLEXERS:
            width = len(d.data)
            for i, value, enabled in product(range(d.count), range(1 << width),
                                              (True, False) if d.enable else (True,)):
                with self.subTest(d.kind, address=i, data=value, enabled=enabled):
                    data = format(value, f'0{width}b')
                    out = d.outputs(i, data, enabled)
                    self.assertEqual(len(out), d.count)
                    self.assertTrue(all(len(word) == width for word in out))
                    word = int(''.join(reversed(out)), 2)
                    self.assertEqual(word, value << (width * i) if enabled else 0)

    def test_truth_tables(self):
        for d in DEMULTIPLEXERS[:2]:
            heads, rows, _ = d.truth_table()
            self.assertEqual(len(rows), d.count * 2)
            self.assertEqual(heads[2:], tuple(f'Y{i}' for i in reversed(range(d.count))))
            for n, (s, bit, *out) in enumerate(rows):
                self.assertEqual((int(s, 2), int(bit)), divmod(n, 2))
                self.assertEqual(int(''.join(out), 2), int(bit) << int(s, 2))
        for d in DEMULTIPLEXERS[2:4]:
            _, rows, _ = d.truth_table()
            self.assertEqual(rows[0], ('*', '0', '–'))
            self.assertEqual(len(rows), d.count + 1)
            for i, (s, bit, active) in enumerate(rows[1:]):
                self.assertEqual((int(s, 2), bit, active), (i, '1', f'Y{i}'))

    def test_enable_and_bus(self):
        enable, bus = DEMULTIPLEXERS[-2:]
        _, rows, _ = enable.truth_table()
        self.assertEqual(rows[0], ('0', '*', '0', '0', '0', '0'))
        for i, (en, s, *out) in enumerate(rows[1:]):
            self.assertEqual((en, int(s, 2)), ('1', i))
            self.assertEqual(out, ['D' if j == i else '0' for j in (3, 2, 1, 0)])
        self.assertEqual(enable.example_table()[1][0], ('0', '11', '1', '0000'))
        self.assertEqual(bus.truth_table()[1], (('0', '0000', 'D'), ('1', 'D', '0000')))

    def test_examples(self):
        expected = ('10', '0100', '00100000', '0010000000000000', '1000', '00001010')
        for d, word in zip(DEMULTIPLEXERS, expected):
            f = d.fact(False)
            selected = f.trace[f.trace_selected]
            self.assertEqual(f.rows[f.selected][int(d.enable)], d.bits(d.address))
            self.assertEqual(selected[int(d.enable)], d.bits(d.address))
            start = 1 if len(d.data) > 1 else 2 + int(d.enable)
            self.assertEqual(''.join(selected[start:]), word)
            for row in f.trace:
                address = int(row[int(d.enable)], 2)
                value = 0 if d.enable and row[0] == '0' else int(d.data, 2)
                self.assertEqual(int(''.join(row[start:]), 2), value << (len(d.data) * address))

    def test_symbols(self):
        for dark in (True, False):
            articles = demultiplexers_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 6)
            for d, article in zip(DEMULTIPLEXERS, articles):
                self.assertIn(d.meaning, article)
                self.assertIn(d.example, article)
                self.assertEqual(article.count('class="selected"'), 2)
                image = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(image))
                labels = svg.findall('.//{*}text')
                texts = [t.text for t in labels]
                self.assertIn('DEMUX', texts)
                self.assertIn('S=' + d.bits(d.address), texts)
                self.assertEqual('EN=1' in texts, d.enable)
                active = [t.text for t in labels if t.get('font-weight') == 'bold']
                if len(d.data) == 1:
                    self.assertEqual(active, [f'Y{d.address}=1', 'D=1'])
                    for i in range(d.count):
                        self.assertIn(f'Y{i}={int(i == d.address)}', texts)
                else:
                    self.assertEqual(active, ['Y0', '1010', 'D', '1010'])
                for t in labels:
                    if t.text.startswith('Y'):
                        self.assertGreater(int(t.get('x')), 110)
                    if t.text in ('D', 'D=1'):
                        self.assertLess(int(t.get('x')), 110)

    def test_mathjax(self):
        for dark in (True, False):
            page = demultiplexers_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 7)
            self.assertEqual(page.count('<table '), 12)
            self.assertEqual(page.count(r'\('), 354)
            self.assertEqual(page.count(r'\)'), 354)
            self.assertIn(r'Y_{15}\ldots Y_{8}', page)
            self.assertNotIn('Taktfolge', page)

    def test_fallback(self):
        with patch('demultiplexers_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = demultiplexers_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 6)
                self.assertEqual(page.count('<table '), 12)
                for d in DEMULTIPLEXERS:
                    for row in d.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
