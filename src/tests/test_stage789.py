"""Ergebniskontrolle für die 8-Bit-Beispiele im Mathematik-Dock."""
import unittest
from unittest.mock import patch

from bit_operations_fact import A, B, BIT_GROUPS, bit_operations_html


class BitOperationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [row for _, rows in BIT_GROUPS for row in rows]

    def test_inventory(self):
        self.assertEqual([len(rows) for _, rows in BIT_GROUPS], [7, 5, 4, 2])
        self.assertEqual(len({r.name for r in self.rows}), 18)
        for row in self.rows:
            self.assertTrue(row.expression and row.tex and row.meaning and row.context)
            self.assertTrue(0 <= row.result <= 255)
            self.assertEqual(int(row.example.split(' = ')[-1].replace(' ', ''), 2), row.result)
            self.assertIn(format(row.result, '08b'), row.example_tex.replace(r'\,', ''))

    def test_logic(self):
        rows = BIT_GROUPS[0][1]
        self.assertEqual((A, B), (0xB5, 0x63))
        for i in range(8):
            x, y = bool(A & (1 << i)), bool(B & (1 << i))
            expected = (x and y, x or y, x != y, not x, not (x and y), not (x or y), x == y)
            self.assertEqual(tuple(bool(r.result & (1 << i)) for r in rows), expected)

    def test_shifts_and_carry(self):
        bits = format(A, '08b')
        results = [format(r.result, '08b') for r in BIT_GROUPS[1][1]]
        self.assertEqual(results, [bits[1:] + '0', '0' + bits[:-1], bits[0] + bits[:-1],
                                   bits[1:] + bits[0], bits[-1] + bits[:-1]])
        self.assertEqual(int(results[2], 2) - 256, -75 // 2)
        left, right = BIT_GROUPS[3][1]
        self.assertEqual((left.result, left.carry), (0x6A, (0, 1)))
        self.assertEqual((right.result, right.carry), (0x5A, (0, 1)))
        self.assertNotEqual(left.result, int(results[3], 2))
        self.assertNotEqual(right.result, int(results[4], 2))

    def test_masks(self):
        rows = BIT_GROUPS[2][1]
        self.assertTrue(all(r.mask for r in rows))
        self.assertEqual([r.operand for r in rows], [0x02, 0xFB, 0x80, 0x10])
        self.assertEqual([r.result for r in rows], [0xB7, 0xB1, 0x35, 0x10])

    def test_mathjax(self):
        for dark in (True, False):
            page = bit_operations_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\(\displaystyle '), 36)
            self.assertEqual(page.count(r'\begin{array}'), 18)
            for i, (topic, _) in enumerate(BIT_GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{topic}</label>', page)
            for row in self.rows:
                for text in (row.name, row.meaning, row.tex, row.context):
                    self.assertIn(text, page)

    def test_text_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = bit_operations_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for row in self.rows:
                    self.assertIn(row.example, page)
                    self.assertIn(row.expression, page)


if __name__ == '__main__':
    unittest.main()
