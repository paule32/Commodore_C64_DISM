"""Prüft die symbolischen Tabellen und konkreten Taktfolgen der Schieberegister."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from shift_registers_fact import REGISTERS, shift_registers_html


def expected(kind, control, q, si, p):
    """Unabhängige Referenzrechnung mit ganzen Zahlen."""
    if kind in ('SISO', 'SIPO'):
        return (q >> 1) | (si << 3)
    if kind == 'Bidirektional':
        return ((q << 1) & 15) | si if control else (q >> 1) | (si << 3)
    if kind == 'Universal':
        return (q, (q >> 1) | (si << 3), ((q << 1) & 15) | si, p)[control]
    if control:
        return p
    if kind == 'PISO':
        return q >> 1
    if kind == 'PIPO':
        return q
    if kind in ('Ring', 'Johnson'):
        return (q >> 1) | (((q & 1) ^ (kind == 'Johnson')) << 3)
    raise ValueError(kind)


class ShiftRegisterTests(unittest.TestCase):
    def test_truth_tables(self):
        self.assertEqual(sum(len(list(r.rows)) for r in REGISTERS), 30)
        for reg in REGISTERS:
            rows = [dict(zip(reg.headers, row)) for row in reg.rows]
            for control, si, q, p in product(range(len(reg.modes)), range(2), range(16), range(16)):
                matches = [r for r in rows if r['CLK'] == '↑'
                           and (not reg.control or int(r[reg.control], 2) == control)
                           and r.get('SI', '*') in ('*', str(si))]
                self.assertEqual(len(matches), 1)
                row = matches[0]
                bits = f'{q:04b}'
                data = f'{p:04b}'
                next_bits = row['Q⁺'].replace('P', data).replace('¬d', str(1 - (q & 1)))
                next_bits = next_bits.translate(str.maketrans('abcd', bits))
                self.assertEqual(next_bits, f'{expected(reg.kind, control, q, si, p):04b}')
                if 'SO⁺' in row:
                    so = row['SO⁺'].replace('P₀', data[-1]).replace('c', bits[2])
                    self.assertEqual(so, next_bits[-1])

    def test_no_edge(self):
        for reg in REGISTERS:
            hold, = (r for r in reg.rows if r[0] == '–')
            values = dict(zip(reg.headers, hold))
            self.assertEqual(values['Q⁺'], 'abcd')
            if reg.serial_out:
                self.assertEqual(values['SO⁺'], 'd')
            for key in ('SI', reg.control):
                self.assertEqual(values.get(key, '*'), '*')

    def test_traces(self):
        traces = {
            'SISO': '0000 1000 0100 0010 0001',
            'SIPO': '0000 1000 1100 0110 1011',
            'PISO': '0000 1011 0101 0010 0001',
            'PIPO': '0000 1010 1010 0101',
            'Bidirektional': '0100 0010 0001 0010 0100',
            'Universal': '0000 1010 1010 1101 1010',
            'Ring': '1000 0100 0010 0001 1000',
            'Johnson': '0000 1000 1100 1110 1111 0111 0011 0001 0000',
        }
        self.assertEqual(set(traces), {r.kind for r in REGISTERS})
        for reg in REGISTERS:
            self.assertEqual([q for _, _, q in reg.trace], traces[reg.kind].split())
        self.assertEqual(sum(len(list(r.trace)) for r in REGISTERS), 43)

    def test_diagrams(self):
        for dark in (True, False):
            articles = shift_registers_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 8)
            for reg, article in zip(REGISTERS, articles):
                self.assertIn(reg.meaning, article)
                self.assertIn(reg.example, article)
                self.assertEqual(article.count('class="selected"'), 1)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                self.assertIn('CLK', pins)
                self.assertIn('SO' if reg.serial_out else 'Q', pins)
                self.assertEqual('SI' in pins, reg.serial_in or reg.kind in ('Ring', 'Johnson'))
                self.assertEqual('P' in pins, 'load' in reg.modes)
                if reg.control:
                    self.assertIn(reg.control, pins)
                self.assertEqual(len(svg.findall('.//{*}circle')), int(reg.kind == 'Johnson'))

    def test_mathjax(self):
        for dark in (True, False):
            page = shift_registers_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<label '), 9)
            self.assertEqual(page.count('<table '), 16)
            self.assertEqual(page.count(r'\('), 288)
            self.assertEqual(page.count(r'\)'), 288)
            self.assertIn(r'\overline{d}abc', page)

    def test_fallback(self):
        with patch('shift_registers_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = shift_registers_html(False, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('<img '), 8)
                self.assertEqual(page.count('<table '), 16)
                for reg in REGISTERS:
                    for _, _, q in reg.trace:
                        self.assertIn(f'<td>{q}</td>', page)


if __name__ == '__main__':
    unittest.main()
