"""Formate, Rundungsgrenzen, Sonderfälle und Darstellung der FPU-Lernmodelle."""
from base64 import b64decode
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import re
import struct
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from fpu_fact import FPUS, OPS, fpu_html, model_data


class FPUTests(unittest.TestCase):
    def test_examples(self):
        words = ('4000', '4380', '3EAAAAAB', '3FF6A09E667F3BCD', 'BFFE' + '0'*28)
        flags = ('–', 'NX', 'NX', 'NX', '–')
        for unit, word, status in zip(FPUS, words, flags):
            result = unit.fmt.execute(unit.a, unit.b, unit.operation)
            self.assertEqual((result.raw, result.status), (int(word, 16), status))
            fact = unit.fact(True)
            self.assertEqual(fact.rows[fact.selected][1], unit.operation)
            self.assertEqual(fact.rows[fact.selected][2:], (unit.fmt.display(result.raw), status))
            _, v, e, m = fact.trace[-1]
            self.assertEqual(unit.fmt.fields(result.raw), (int(v), int(e), int(m, 16)))

    def test_native_formats(self):
        for unit, code in zip((FPUS[0], FPUS[2], FPUS[3]), ('e', 'f', 'd')):
            for x in (0, 1, -1, 0.1, -0.75, 65504, 1/3, 2**-24, 2**-25, -2**-30, 2**0.5):
                raw = int.from_bytes(struct.pack('>'+code, x), 'big')
                self.assertEqual(unit.fmt.rounded(x).raw, raw)

    def test_ties_and_limits(self):
        for unit in FPUS:
            f = unit.fmt
            one = f.bias << f.fraction
            gap = Fraction(1, 1 << f.fraction)
            self.assertEqual(f.rounded(1 + gap/2), (one, 'NX'))
            self.assertEqual(f.rounded(1 + 3*gap/2), (one+2, 'NX'))
            self.assertEqual(f.rounded(f.smallest), (1, '–'))
            self.assertEqual(f.rounded(f.smallest/2), (0, 'UF+NX'))
            self.assertEqual(f.rounded(3*f.smallest/2), (2, 'UF+NX'))
            self.assertEqual(f.rounded(((1 << f.fraction)-Fraction(1, 2))*f.smallest),
                             (1 << f.fraction, 'NX'))
            self.assertEqual(f.rounded(f.largest), (f.infinity-1, '–'))
            self.assertEqual(f.rounded(2*f.largest), (f.infinity, 'OF+NX'))
            self.assertEqual(f.execute(0, -1, 'DIV').raw, 1 << (f.width-1))

    def test_every_selectable_operation(self):
        # Unabhängige Kontrolle anhand der Mittelpunkte zu den beiden Nachbarwerten.
        for unit in FPUS:
            f = unit.fmt
            self.assertEqual(len(unit.operands()), 11)
            for x in unit.operands():
                for y in unit.operands():
                    a, b = Fraction(x), Fraction(y)
                    for op, (raw, status) in zip(OPS, unit.calculate(a, b)):
                        if (op == 'DIV' and not b) or (op == 'SQRT' and a < 0):
                            if op == 'DIV' and a:
                                self.assertEqual(status, 'DZ')
                                self.assertEqual(f.display(raw), '−∞' if a < 0 else '∞')
                            else:
                                self.assertEqual((status, f.display(raw)), ('NV', 'NaN'))
                            continue
                        value = {'ADD': a+b, 'SUB': a-b, 'MUL': a*b, 'DIV': a/b if b else 0,
                                 'SQRT': a, 'ABS': abs(a), 'MIN': min(a,b), 'MAX': max(a,b)}[op]
                        if value:
                            self.assertEqual(raw >> (f.width-1), int(value < 0))
                        index = raw % (1 << (f.width-1))
                        target = abs(value)
                        if index == f.infinity:
                            self.assertGreaterEqual(target, (f.largest + (1 << (f.bias+1)))/2)
                            self.assertEqual(status, 'OF+NX')
                            continue
                        center = f.value(index)
                        before = f.value(max(0, index-1))
                        after = f.value(index+1) if index+1 < f.infinity else 1 << (f.bias+1)
                        lo, hi = (before+center)/2, (center+after)/2
                        if op == 'SQRT':
                            lo, hi, center = lo*lo, hi*hi, center*center
                        self.assertTrue(lo <= target <= hi)
                        if target == lo or target == hi:
                            self.assertEqual(index % 2, 0)
                        expected = '–' if center == target else ('UF+NX' if index < 1 << f.fraction else 'NX')
                        self.assertEqual(status, expected)

    def test_web_data(self):
        data = json.loads(model_data())
        self.assertEqual(len(data), 5)
        for unit, model in zip(FPUS, data):
            self.assertEqual(len(model['pairs']), 121)
            self.assertEqual(model['labels'][-2:], ['Min+', 'Max'])
            self.assertEqual(model['selected'], unit.control)
            for i, a in enumerate(unit.operands()):
                for j, b in enumerate(unit.operands()):
                    keys = model['pairs'][11*i+j]
                    self.assertEqual(len(keys), 8)
                    for k, item in zip(keys, unit.calculate(a,b)):
                        text, status, code = model['results'][k]
                        self.assertEqual((int(code, 16), status), item)
                        self.assertEqual(len(code), unit.fmt.width // 4)
                        self.assertEqual(text, unit.fmt.display(item.raw))
                        if text not in ('NaN', '∞', '−∞', '−0'):
                            value = Fraction(Decimal(text.replace(',', '.')))
                            self.assertEqual(unit.fmt.rounded(value).raw, item.raw)

    def test_symbols(self):
        for dark in (True, False):
            articles = fpu_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 5)
            for unit, article in zip(FPUS, articles):
                for part in (unit.title, unit.meaning, unit.example):
                    self.assertIn(part, article)
                self.assertEqual(article.count('class="selected"'), 2)
                image = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(image))
                labels = [node.text for node in svg.findall('.//{*}text')]
                row = unit.truth_table()[1][unit.control]
                for pin in ('A', 'B', 'F', 'FPU', unit.kind, row[1], 'S = '+row[0], 'ST = '+row[3]):
                    self.assertIn(pin, labels)

    def test_mathjax_and_fallback(self):
        self.assertTrue((Path(__file__).parent / 'data' / 'fpu.js').is_file())
        page = fpu_html(True)
        self.assertIn("src='config.js'", page)
        self.assertIn("src='tex-svg-full.js'", page)
        self.assertIn('src="../fpu.js"', page)
        self.assertIn(r'\sqrt{A}', page)
        self.assertIn(r'\div', page)
        self.assertEqual(page.count('<label for="type'), 6)
        with patch('fpu_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = fpu_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('F = √A', page)
                self.assertIn('F = A ÷ B', page)
                self.assertEqual(page.count('<table '), 10)
                if not web:
                    self.assertNotIn('<script', page)


if __name__ == '__main__':
    unittest.main()
