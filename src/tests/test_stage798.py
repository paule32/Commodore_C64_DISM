"""Prüft die Abdeckung der Wahrheitstabellen, Beispiele und Schaltzeichen."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from encoders_fact import ENCODERS, encoders_html
from shift_registers_fact import shift_registers_html


def expected(enc, mask):
    active = [i for i in range(enc.count) if mask & (1 << i)]
    if not active or (enc.mode != 'PRI' and len(active) != 1):
        return '0', '–'
    value = max(active)
    if enc.mode == 'GRAY':
        return '1', ('000', '001', '011', '010', '110', '111', '101', '100')[value]
    return '1', format(value, f'0{enc.width}b')


class EncoderTests(unittest.TestCase):
    def test_all_inputs(self):
        self.assertEqual([e.count for e in ENCODERS], [2, 4, 8, 16, 10, 8, 4, 8])
        for enc in ENCODERS:
            with self.subTest(enc.kind):
                for mask in range(1 << enc.count):
                    self.assertEqual(enc.encode(mask), expected(enc, mask), mask)

    def test_truth_table_coverage(self):
        for enc in ENCODERS:
            with self.subTest(enc.kind):
                seen = set()
                for pattern, v, y in enc.truth_table():
                    if pattern == '≥ 2 Einsen':
                        masks = (m for m in range(1 << enc.count) if bin(m).count('1') >= 2)
                    else:
                        self.assertEqual(len(pattern), enc.count)
                        choices = ('01' if digit == '*' else digit for digit in pattern)
                        masks = (int(''.join(bits), 2) for bits in product(*choices))
                    for mask in masks:
                        self.assertNotIn(mask, seen)
                        seen.add(mask)
                        self.assertEqual((v, y), expected(enc, mask))
                self.assertEqual(len(seen), 1 << enc.count)

    def test_examples(self):
        codes = ('1', '10', '101', '1101', '0111', '111', '11', '110')
        for enc, code in zip(ENCODERS, codes):
            fact = enc.fact(False)
            pattern, valid, output = fact.rows[fact.selected]
            bits = format(enc.mask, f'0{enc.count}b')
            self.assertTrue(all(p in ('*', b) for p, b in zip(pattern, bits)))
            self.assertEqual((valid, output), ('1', code))
            self.assertEqual(fact.trace[fact.trace_selected][1:], ('1', code))
            for active, v, y in fact.trace:
                mask = 0 if active == '–' else sum(1 << int(pin[1:]) for pin in active.split(','))
                self.assertEqual((v, y), expected(enc, mask))
            self.assertEqual(fact.trace[0], ('–', '0', '–'))
            self.assertEqual(fact.trace[1], ('D0', '1', '0' * enc.width))

    def test_diagrams(self):
        for dark in (True, False):
            articles = encoders_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 8)
            for enc, article in zip(ENCODERS, articles):
                self.assertIn(enc.title, article)
                self.assertIn(enc.meaning, article)
                self.assertIn(enc.example, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                self.assertIn('ENC', pins)
                self.assertIn(enc.mode, pins)
                self.assertIn('V=1', pins)
                for pin in range(enc.count):
                    self.assertIn(f'D{pin}={int(pin in enc.active)}', pins)
                for pin, bit in enumerate(reversed(expected(enc, enc.mask)[1])):
                    self.assertIn(f'Y{pin}={bit}', pins)

    def test_mathjax(self):
        for dark in (True, False):
            page = encoders_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 9)
            self.assertEqual(page.count('<table '), 16)
            self.assertEqual(page.count(r'\('), 360)
            self.assertEqual(page.count(r'\)'), 360)
            self.assertIn(r'D_{15}\ldots D_{0}', page)
            self.assertIn(r'D_{0},\,D_{2},\,D_{6}', page)
            self.assertIn(r'\geq 2\ \text{Einsen}', page)

    def test_control_signals_keep_their_names(self):
        self.assertIn(r'\mathrm{DIR=0,\,SI=0}', shift_registers_html(True))

    def test_fallback(self):
        with patch('encoders_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = encoders_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 8)
                self.assertEqual(page.count('<table '), 16)
                for enc in ENCODERS:
                    for row in enc.truth_table():
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
