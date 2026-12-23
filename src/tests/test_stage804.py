"""Vergleichsergebnisse, Schaltzeichen und Darstellung der Komparatoren."""
from base64 import b64decode
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from comparators_fact import COMPARATORS, comparators_html


def signed(word):
    return int(word, 2) - (1 << len(word)) if word.startswith('1') else int(word, 2)


def reference(a, b):
    return ('1', '0', '0') if a < b else ('0', '0', '1') if a > b else ('0', '1', '0')


class ComparatorTests(unittest.TestCase):
    def test_truth_tables(self):
        sizes = [4, 4, 4, 16, 16, 256, 256, 256, 256]
        self.assertEqual([len(c.truth_table()[1]) for c in COMPARATORS], sizes)
        for c in COMPARATORS:
            headers, rows, selected = c.truth_table()
            inputs = 1 if c.symbol == 'WIN' else 2
            self.assertEqual(len({r[:inputs] for r in rows}), len(rows))
            for i, row in enumerate(rows):
                self.assertEqual(len(row), len(headers))
                for word in row[:inputs]:
                    self.assertEqual(len(word), c.width)
                    self.assertTrue(set(word) <= {'0', '1'})
                a = int(row[0], 2)
                b = None if inputs == 1 else int(row[1], 2)
                self.assertEqual(i == selected, (a, b) == (c.a, c.b))
                if c.symbol == 'WIN':
                    expected = ('1' if a in range(4, 10) else '0',)
                elif c.symbol == 'XOR':
                    expected = (str(a ^ b),)
                elif c.symbol in ('EQ', 'XNOR'):
                    expected = ('0' if a ^ b else '1',)
                elif c.symbol == 'SIGNED':
                    expected = reference(signed(row[0]), signed(row[1]))
                else:
                    expected = reference(a, b)
                self.assertEqual(row[inputs:], expected)

    def test_steps_for_all_word_pairs(self):
        for c in COMPARATORS:
            if c.symbol in ('WIN', 'XNOR', 'XOR'):
                continue
            for row in c.truth_table()[1]:
                a, b = row[:2]
                case = c._replace(a=int(a, 2), b=int(b, 2))
                _, steps, _ = case.example_table()
                size = 2 if c.symbol == 'CAS' else 1
                self.assertEqual(len(steps), c.width // size)
                for i, step in enumerate(steps):
                    end = size * (i+1)
                    x, y = a[:end], b[:end]
                    self.assertEqual(step[1:3], (x[-size:], y[-size:]))
                    if c.symbol == 'EQ':
                        self.assertEqual(step[3], str(int(x[-1] != y[-1])))
                        self.assertEqual(step[4], str(int(x == y)))
                    elif c.symbol == 'SIGNED':
                        self.assertEqual(step[3:], reference(signed(x), signed(y)))
                    else:
                        self.assertEqual(step[3:], reference(int(x, 2), int(y, 2)))
                self.assertEqual(steps[-1][-len(c.pins):], row[2:])

    def test_window_and_sign(self):
        window = next(c for c in COMPARATORS if c.symbol == 'WIN')
        self.assertEqual(window.example_table()[1], (
            ('3', '0', '1', '0'), ('4', '1', '1', '1'),
            ('9', '1', '1', '1'), ('10', '1', '0', '0')))
        unsigned, twos, cascade = COMPARATORS[-3:]
        self.assertEqual(unsigned.truth_table()[1], cascade.truth_table()[1])
        self.assertEqual(unsigned.outputs(13, 5), ('0', '0', '1'))
        self.assertEqual(twos.outputs(13, 5), ('1', '0', '0'))
        self.assertEqual(twos.outputs(8, 7), ('1', '0', '0'))
        self.assertEqual(twos.outputs(15, 15), ('0', '1', '0'))

    def test_examples(self):
        for c in COMPARATORS:
            f = c.fact(True)
            trace = f.trace[f.trace_selected if f.trace_selected is not None else -1]
            self.assertEqual(trace[-len(c.pins):], f.rows[f.selected][-len(c.pins):])
            if c.symbol == 'WIN':
                self.assertEqual(int(trace[0]), c.a)
            elif c.width == 1:
                cells = dict(zip(f.trace_headers, trace))
                self.assertEqual((cells['A'], cells['B']), (str(c.a), str(c.b)))

    def test_symbols(self):
        for dark in (True, False):
            articles = comparators_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 9)
            for c, article in zip(COMPARATORS, articles):
                for part in (c.title, c.meaning, c.example):
                    self.assertIn(part, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                self.assertEqual(len(svg.findall('.//{*}circle')), int(c.symbol == 'XNOR'))
                self.assertEqual(len(svg.findall('.//{*}rect')), 2 if c.symbol == 'CAS' else 1)
                self.assertIn('A', pins)
                self.assertEqual('B' in pins, c.symbol != 'WIN')
                for pin, value in zip(c.pins, c.outputs(c.a, c.b)):
                    self.assertIn(f'{pin}={value}', pins)

    def test_mathjax_and_groups(self):
        for dark in (True, False):
            page = comparators_html(dark)
            self.assertEqual(page.count('class="choices"'), 4)
            self.assertEqual(page.count('<label for="type'), 10)
            self.assertEqual(page.count('<label for="factor'), 64)
            self.assertEqual(page.count('class="selected"'), 18)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            for part in (r'\neg', r'\land', r'\oplus', 'A &lt; B', 'A &gt; B'):
                self.assertIn(part, page)
            for i, c in enumerate(COMPARATORS[5:], 6):
                _, rows, index = c.truth_table()
                key = f'factor{i}-{index // 16 * 16}'
                self.assertIn(f'id="{key}" checked>', page)
                self.assertIn(f'<label for="{key}">{rows[index][0]}</label>', page)

    def test_fallback(self):
        with patch('comparators_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = comparators_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertIn('E = ¬(A ⊕ B)', page)
                self.assertEqual(page.count('<img '), 9)
                if not web:
                    self.assertNotIn('<input', page)
                    self.assertEqual(page.count('<table '), 18)
                for article, c in zip(page.split('<article>')[1:], COMPARATORS):
                    for row in c.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), article)


if __name__ == '__main__':
    unittest.main()
