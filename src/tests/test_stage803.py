"""Rechenwege, Fehlerfälle, Schaltzeichen und Tabellen der Dividierer."""
from base64 import b64decode
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from dividers_fact import DIVIDERS, divide, dividers_html


def decode(word, signed):
    return int(word, 2) - ((1 << len(word)) if signed and word[0] == '1' else 0)


class DividerTests(unittest.TestCase):
    def test_all_inputs(self):
        sizes = {'DIV': 4, 'PAR': 16, 'DIV4': 16, 'SUB': 256, 'REST': 256, 'NREST': 256, 'SIGNED': 256}
        self.assertEqual([c.symbol for c in DIVIDERS], list(sizes))
        counts = {'00': 0, '01': 0, '10': 0}
        for c in DIVIDERS:
            headers, rows, selected = c.truth_table()
            self.assertEqual(len(rows), sizes[c.symbol])
            self.assertEqual(len({r[:1 if c.fixed else 2] for r in rows}), len(rows))
            for index, row in enumerate(rows):
                self.assertEqual(len(headers), len(row))
                cells = dict(zip(headers, row))
                for key in ('A', 'B', 'Q', 'R'):
                    if key in cells and cells[key] != '–':
                        self.assertEqual(len(cells[key]), c.width)
                        self.assertTrue(set(cells[key]) <= set('01'))
                a = decode(cells['A'], c.signed)
                b = 4 if c.fixed else decode(cells['B'], c.signed)
                self.assertEqual(index == selected, (a, b) == (c.a, c.b))
                case = c._replace(a=a, b=b)
                error = cells.get('E', '00')
                counts[error] += 1
                expected = '01' if b == 0 else '10' if (a, b) == (-8, -1) else '00'
                self.assertEqual(error, expected)
                if error != '00':
                    self.assertEqual((cells['Q'], cells['R']), ('–', '–'))
                    with self.assertRaises(ValueError):
                        case.steps()
                    continue
                q, r = decode(cells['Q'], c.signed), decode(cells['R'], c.signed)
                self.assertEqual(q, int(a/b))
                self.assertEqual(b*q + r, a)
                self.assertLess(abs(r), abs(b))
                self.assertGreaterEqual(r*a, 0)
                self.assertEqual(case.steps()[-1][1:], (q, r))
        self.assertEqual(counts, {'00': 989, '01': 70, '10': 1})

    def test_partial_remainders(self):
        for c in DIVIDERS:
            if c.symbol not in ('REST', 'NREST'):
                continue
            for a in range(16):
                for b in range(1, 16):
                    steps = c._replace(a=a, b=b).steps()
                    for i, (_, q, r) in enumerate(steps[:4]):
                        prefix = a >> (3-i)
                        self.assertEqual(q, prefix // b)
                        self.assertEqual(r if r >= 0 else r+b, prefix % b)
                        if c.symbol == 'REST':
                            self.assertGreaterEqual(r, 0)
                    self.assertEqual(len(steps), 4 + int(steps[3][-1] < 0))
                    self.assertEqual(steps[-1][1:], divmod(a, b))

    def test_errors_and_signs(self):
        self.assertEqual(divide(-8, -1, 4, True), (None, None, '10'))
        self.assertEqual(divide(0, 0, 4), (None, None, '01'))
        self.assertEqual(divide(-8, 1, 4, True), (-8, 0, '00'))
        self.assertEqual(divide(-7, -3, 4, True), (2, -1, '00'))
        self.assertEqual(divide(7, -3, 4, True), (-2, 1, '00'))
        with self.assertRaises(ValueError):
            DIVIDERS[3]._replace(b=-1).steps()
        with self.assertRaises(ValueError):
            DIVIDERS[2]._replace(b=3).steps()

    def test_examples(self):
        expected = [(1, 0), (1, 1), (3, 1), (4, 1), (4, 1), (4, 1), (-2, -1)]
        for c, result in zip(DIVIDERS, expected):
            f = c.fact(True)
            self.assertEqual(tuple(map(int, f.trace[-1][-2:])), result)
            cells = dict(zip(f.headers, f.rows[f.selected]))
            self.assertEqual((decode(cells['Q'], c.signed), decode(cells['R'], c.signed)), result)
            self.assertEqual(len(f.trace), len(c.steps()))
            for i, row in enumerate(f.trace):
                self.assertEqual(row[-3:], tuple(map(str, c.steps()[i])))
                if not c.fixed:
                    self.assertEqual(int(row[0]), i+1 if c.clocked else c.width-1-i)
        self.assertEqual([r[-1] for r in DIVIDERS[5].steps()], [-2, 0, -3, -2, 1])

    def test_symbols(self):
        for dark in (True, False):
            articles = dividers_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 7)
            for c, article in zip(DIVIDERS, articles):
                for text in (c.title, c.meaning, c.example):
                    self.assertIn(text, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                self.assertEqual('CLK' in pins, c.clocked)
                self.assertEqual('E' in pins, not c.fixed)
                headers, rows, selected = c.truth_table()
                for pin in (*headers, *rows[selected], c.symbol, '÷4' if c.fixed else '÷'):
                    self.assertIn(pin, pins)

    def test_groups_and_mathjax(self):
        for dark in (True, False):
            page = dividers_html(dark)
            self.assertEqual(page.count('class="choices"'), 4)
            self.assertEqual(page.count('<label for="type'), 8)
            self.assertEqual(page.count('<label for="factor'), 64)
            self.assertEqual(page.count('class="selected"'), 14)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            self.assertIn(r'\times', page)
            for i, c in enumerate(DIVIDERS[3:], 4):
                _, rows, index = c.truth_table()
                key = f'factor{i}-{index // 16 * 16}'
                self.assertIn(f'id="{key}" checked>', page)
                self.assertIn(f'<label for="{key}">{rows[index][0]}</label>', page)

    def test_plain_text(self):
        with patch('dividers_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = dividers_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertIn('A = B × Q + R', page)
                self.assertEqual(page.count('<img '), 7)
                if not web:
                    self.assertNotIn('<input', page)
                    self.assertEqual(page.count('<table '), 14)
                for article, c in zip(page.split('<article>')[1:], DIVIDERS):
                    for row in c.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), article)


if __name__ == '__main__':
    unittest.main()
