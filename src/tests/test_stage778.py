"""Tests für die Symboltafel ohne Qt-Abhängigkeit."""
from html import escape
import unittest
from unittest.mock import patch

from math_symbols_fact import SYMBOL_GROUPS, math_symbols_html


class MathSymbolsTests(unittest.TestCase):
    def test_entries(self):
        symbols = set()
        self.assertEqual(len(SYMBOL_GROUPS), 8)
        for topic, entries in SYMBOL_GROUPS:
            self.assertEqual(len(entries), 8, topic)
            for symbol, meaning, example in entries:
                self.assertTrue(meaning.strip())
                for value in (symbol, example):
                    if isinstance(value, tuple):
                        self.assertEqual(len(value), 2)
                        self.assertTrue(all(v.strip() for v in value))
                    else:
                        self.assertTrue(value.strip())
                symbols.add(symbol if isinstance(symbol, str) else symbol[0])
        self.assertEqual(len(symbols), 64)

    def test_offline_page(self):
        for dark in (True, False):
            page = math_symbols_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\('), 128)
            self.assertEqual(page.count(r'\)'), 128)
            self.assertIn('2&lt;5', page)
            self.assertIn(r'\sqrt[3]{27}=3', page)
            self.assertIn(r'\int_0^1', page)
            self.assertEqual(page.count('<label '), 9)
            for i, (topic, entries) in enumerate(SYMBOL_GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{topic}</label>', page)
                self.assertIn(f'<section id="group{i}"><h2>{topic}</h2>', page)
                for _, meaning, _ in entries:
                    self.assertIn(escape(meaning), page)

    def test_fallback(self):
        with patch('math_symbols_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = math_symbols_html(True, web)
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\(', page)
                self.assertEqual(page.count('class="example"'), 64)
                self.assertIn('³√27 = 3', page)
                self.assertIn('∫ von 0 bis 1', page)
                if not web:
                    self.assertNotIn('<input', page)


if __name__ == '__main__':
    unittest.main()
