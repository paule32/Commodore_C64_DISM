"""Prüft die Wahrheitstabellen, Beispiele und SVG-Schaltzeichen der Decoder."""
from base64 import b64decode
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from decoders_fact import DECODERS, decoders_html
from encoders_fact import ENCODERS


# Reihenfolge der Segmente von a (höchstes Bit) bis g.
DIGITS = (0x7e, 0x30, 0x6d, 0x79, 0x33, 0x5b, 0x5f, 0x70, 0x7f, 0x7b)


def reference(d, value, enabled=True):
    if d.mode == '7SEG':
        return DIGITS[value] if value < 10 else 0
    if d.mode == 'GRAY':
        return (0, 1, 3, 2, 7, 6, 4, 5)[value]
    if d.mode == 'LOW':
        return 255 ^ (1 << value)
    if not enabled or value >= d.count:
        return 0
    return 1 << value


class DecoderTests(unittest.TestCase):
    def test_all_inputs(self):
        self.assertEqual(len(DECODERS), 9)
        self.assertEqual(sum(len(d.truth_table()[1]) for d in DECODERS), 83)
        for d in DECODERS:
            with self.subTest(d.kind):
                headers, rows, selected = d.truth_table()
                for enabled in ((False, True) if d.mode == 'EN' else (True,)):
                    for value in range(1 << d.width):
                        digits = format(value, f'0{d.width}b')
                        candidates = [r for r in rows if d.mode != 'EN' or r[0] == str(int(enabled))]
                        offset = int(d.mode == 'EN')
                        matching = [r for r in candidates if r[offset] in (digits, '*')]
                        self.assertEqual(len(matching), 1)
                        self.assertEqual(len(matching[0]), len(headers))
                        word = format(reference(d, value, enabled), f'0{d.count}b')
                        self.assertEqual(''.join(matching[0][offset+1:]), word)
                        self.assertEqual(d.decode(value, enabled), word)
                for invalid in (-1, 1 << d.width):
                    with self.assertRaises(ValueError):
                        d.decode(invalid)

    def test_encoder_roundtrip(self):
        for encoder in ENCODERS:
            if encoder.mode == 'PRI':
                continue
            decoder, = (d for d in DECODERS if d.width == encoder.width and d.mode == encoder.mode)
            for i in range(encoder.count):
                valid, code = encoder.encode(1 << i)
                self.assertEqual(valid, '1')
                decoded = decoder.decode(int(code, 2))
                self.assertEqual(int(decoded, 2), i if encoder.mode == 'GRAY' else 1 << i)

    def test_examples(self):
        expected = ('Y1', 'Y2', 'Y5', 'Y13', 'Y7', 'acdfg', '5', '1000', 'Y5')
        self.assertEqual(sum(len(d.example_table()[1]) for d in DECODERS), 36)
        for d, result in zip(DECODERS, expected):
            f = d.fact(True)
            offset = int(d.mode == 'EN')
            self.assertEqual(f.rows[f.selected][offset], d.bits(d.value))
            self.assertEqual(f.trace[f.trace_selected][offset], d.bits(d.value))
            self.assertEqual(f.trace[f.trace_selected][-1], result)
            for row in f.trace:
                value = int(row[offset], 2)
                if d.mode == 'EN':
                    self.assertEqual(int(row[-1], 2), reference(d, value, row[0] == '1'))
                elif d.mode == '7SEG':
                    self.assertEqual(row[1], str(value) if value < 10 else '–')
                    bits = ''.join('1' if c in row[-1] else '0' for c in 'abcdefg')
                    self.assertEqual(int(bits, 2), reference(d, value))
                elif d.mode == 'GRAY':
                    self.assertEqual(int(row[1], 2), reference(d, value))
                    self.assertEqual(int(row[-1]), reference(d, value))
                else:
                    self.assertEqual(row[-1], f'Y{value}' if value < d.count else '–')

    def test_symbols(self):
        for dark in (True, False):
            articles = decoders_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 9)
            for d, article in zip(DECODERS, articles):
                self.assertIn(d.title, article)
                self.assertIn(d.meaning, article)
                self.assertIn(d.example, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                self.assertIn('DEC', pins)
                self.assertEqual('EN=1' in pins, d.mode == 'EN')
                self.assertEqual(len(svg.findall('.//{*}circle')), 8 if d.mode == 'LOW' else 0)
                for index, bit in enumerate(reversed(d.bits(d.value))):
                    self.assertIn(f'D{index}={bit}', pins)
                for index, bit in enumerate(d.decode(d.value)):
                    pin = 'abcdefg'[index] if d.mode == '7SEG' else f'Y{d.count-1-index}'
                    self.assertIn(f'{pin}={bit}', pins)

    def test_segment_display(self):
        decoder, = (d for d in DECODERS if d.mode == '7SEG')
        for value in range(16):
            d = decoder._replace(value=value)
            svg = ElementTree.fromstring(d.fact(True).svg)
            paths = [p for p in svg.findall('.//{*}path') if p.get('id')]
            self.assertEqual([p.get('id') for p in paths], ['segment-' + c for c in 'abcdefg'])
            lit = ''.join('1' if p.get('stroke') == '#edcc8f' else '0' for p in paths)
            self.assertEqual(int(lit, 2), reference(d, value))

    def test_mathjax(self):
        for dark in (True, False):
            page = decoders_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 10)
            self.assertEqual(page.count('<table '), 18)
            self.assertEqual(page.count(r'\('), 305)
            self.assertEqual(page.count(r'\)'), 305)
            self.assertIn(r'Y_{15}\ldots Y_{8}', page)
            self.assertNotIn('Taktfolge', page)

    def test_fallback(self):
        with patch('decoders_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = decoders_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 9)
                self.assertEqual(page.count('<table '), 18)
                for d in DECODERS:
                    for row in d.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), page)


if __name__ == '__main__':
    unittest.main()
