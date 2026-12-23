"""Steuerlogik, Pixelbeispiele und Darstellung der Grafikprozessoren."""
from base64 import b64decode
from itertools import product
from pathlib import Path
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from gpu_fact import GPUS, gpu_html


def expected_outputs(mode, bits):
    if mode == 'BLIT':
        return (int(bits == (1, 1, 0)),)
    if mode == 'SPR':
        s, h, p = bits
        return (int(s and h), int(s and (p or not h)))
    if mode == 'ZBUF':
        d, t, z = bits
        return (int(d and (z or not t)),)
    if mode == 'MIX':
        return (int(''.join(map(str, bits)), 2), int(any(bits)))
    if mode == 'SHD':
        return ({(0,0): 'RGB', (0,1): 'INV', (1,0): 'GRAU', (1,1): 'ROT'}[bits[1:]], bits[0])
    if mode == 'SIMD':
        return (bits.count(1),)
    raise AssertionError(mode)


class GPUTests(unittest.TestCase):
    def test_control_logic(self):
        self.assertEqual([len(g.truth_table()[1]) for g in GPUS], [8, 8, 8, 4, 8, 16])
        for gpu in GPUS:
            headers, rows, selected = gpu.truth_table()
            self.assertEqual(headers, gpu.inputs + gpu.outputs)
            self.assertEqual(selected, gpu.pixel(*gpu.focus).row)
            for i, inputs in enumerate(product((0,1), repeat=len(gpu.inputs))):
                expected = expected_outputs(gpu.mode, inputs)
                self.assertEqual(rows[i], tuple(map(str, inputs + expected)))

    def test_all_pixels(self):
        for gpu in GPUS:
            _, rows, _ = gpu.truth_table()
            covered = set()
            for y, x in product(range(8), repeat=2):
                p = gpu.pixel(x, y)
                covered.add(p.row)
                for color in (p.source, p.target, p.result):
                    self.assertEqual(len(color), 3)
                    self.assertTrue(all(isinstance(n, int) and 0 <= n <= 255 for n in color))
                if gpu.mode == 'SIMD':
                    self.assertEqual(p.row, 2*y + x//4)
                    write = rows[p.row][x % 4] == '1'
                else:
                    write = rows[p.row][-1] == '1'
                if not write:
                    self.assertEqual(p.result, p.target)
                elif gpu.mode == 'MIX':
                    a = x//2
                    self.assertEqual(p.row, a)
                    self.assertEqual(p.result, tuple(round(d + (s-d)*a/3) for d,s in zip(p.target,p.source)))
                elif gpu.mode == 'SHD':
                    r,g,b = p.source
                    expected = ((r,g,b), (255-r,255-g,255-b), (round((r+g+b)/3),)*3, (r,0,0))
                    self.assertEqual(p.result, expected[2*(y//4) + x//4])
                else:
                    self.assertEqual(p.result, p.source)
                self.assertTrue(p.effect)
            self.assertEqual(covered, set(range(len(rows))))
            for xy in ((-1,0), (0,-1), (0,8), (8,0)):
                with self.assertRaises(ValueError):
                    gpu.pixel(*xy)

    def test_mask_and_priority(self):
        blit, sprite, depth = GPUS[:3]
        for x in range(8):
            for p in (blit.pixel(x,2), blit.pixel(3,x)):
                self.assertEqual(p.result, p.target)
        left, right = sprite.pixel(3,2), sprite.pixel(4,2)
        self.assertEqual(left.result, left.target)
        self.assertEqual(right.result, right.source)
        self.assertEqual(sprite.truth_table()[1][left.row][-2:], ('1','0'))
        self.assertEqual(sprite.truth_table()[1][right.row][-2:], ('1','1'))
        self.assertEqual(depth.pixel(3,5).result, depth.pixel(3,5).source)
        self.assertEqual(depth.pixel(5,5).result, depth.pixel(5,5).target)
        self.assertEqual(depth.pixel(5,6).result, depth.pixel(5,6).source)
        self.assertEqual(depth.pixel(5,4).result, depth.pixel(5,4).target)

    def test_examples(self):
        colors = ((255,162,65), (70,224,204), (44,94,143), (176,126,88), (121,93,77), (60,218,172))
        for gpu, expected in zip(GPUS, colors):
            pixel = gpu.pixel(*gpu.focus)
            self.assertEqual(pixel.result, expected)
            f = gpu.fact(True)
            self.assertEqual(f.trace, pixel.trace())
            self.assertEqual(tuple(map(int, f.trace[-1][1:])), expected)
            self.assertEqual(f.selected, pixel.row)

    def test_symbols(self):
        for dark in (True, False):
            articles = gpu_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 6)
            for gpu, article in zip(GPUS, articles):
                for part in (gpu.title, gpu.meaning, gpu.example):
                    self.assertIn(part, article)
                self.assertEqual(article.count('class="selected"'), 2)
                image = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(image))
                pins = [node.text for node in svg.findall('.//{*}text')]
                for pin in ('GPU', gpu.mode, 'F', '24', *gpu.inputs, *gpu.outputs):
                    self.assertIn(pin, pins)

    def test_web(self):
        self.assertTrue((Path(__file__).parent / 'data' / 'gpu.js').is_file())
        for dark in (True, False):
            page = gpu_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertIn('src="../gpu.js"', page)
            self.assertEqual(page.count('<label for="type'), 7)
            self.assertEqual(page.count('<table '), 12)
            self.assertEqual(page.count(r'\('), page.count(r'\)'))
            for part in (r'\land', r'\lor', r'\neg', r'\times'):
                self.assertIn(part, page)

    def test_fallback(self):
        with patch('gpu_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = gpu_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('W = E ∧ M ∧ ¬K', page)
                self.assertEqual(page.count('<table '), 12)
                if not web:
                    self.assertNotIn('<script', page)
                for article, gpu in zip(page.split('<article>')[1:], GPUS):
                    for row in gpu.truth_table()[1]:
                        self.assertIn(''.join(f'<td>{x}</td>' for x in row), article)


if __name__ == '__main__':
    unittest.main()
