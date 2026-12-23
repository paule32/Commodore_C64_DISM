"""Prüft die Wahrheitstabellen, Beispielzeilen und die Offline-Darstellung."""
from itertools import product
import unittest
from unittest.mock import patch

from truth_tables_fact import TABLE_GROUPS, truth_tables_html


# Der Index besteht aus Eingangsanzahl und angezeigter Formel.
# Die Stellen stehen für 0, 1 bzw. 00, 01, 10, 11.
EXPECTED = {
    (1, '¬A'): '10', (1, 'A'): '01',
    (2, 'A ∧ B'): '0001', (2, 'A ∨ B'): '0111',
    (2, 'A ⊕ B'): '0110', (2, 'A ↔ B'): '1001',
    (2, '¬(A ∧ B)'): '1110', (2, '¬(A ∨ B)'): '1000',
    (2, 'A → B'): '1101', (2, 'B → A'): '1011',
    (2, 'A ∧ ¬B'): '0010', (2, 'B ∧ ¬A'): '0100',
    (2, 'A'): '0011', (2, 'B'): '0101',
    (2, '¬A'): '1100', (2, '¬B'): '1010',
    (2, '0'): '0000', (2, '1'): '1111',
}


class TruthTableTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tables = [t for _, group in TABLE_GROUPS for t in group]

    def test_inventory(self):
        self.assertEqual(len(self.tables), 18)
        self.assertEqual(len({t.name for t in self.tables}), 18)
        self.assertEqual({(len(t.inputs), t.expression) for t in self.tables}, set(EXPECTED))
        self.assertEqual(sum(len(t.rows) for t in self.tables), 68)
        binary = {tuple(row[-1] for row in t.rows) for t in self.tables if len(t.inputs) == 2}
        self.assertEqual(binary, set(product((0, 1), repeat=4)))

    def test_values(self):
        for t in self.tables:
            with self.subTest(t.name):
                n = len(t.inputs)
                self.assertEqual([row[:-1] for row in t.rows], list(product((0, 1), repeat=n)))
                self.assertEqual(''.join(str(row[-1]) for row in t.rows), EXPECTED[n, t.expression])

    def test_examples(self):
        page = truth_tables_html(False, web=False)
        self.assertEqual(page.count('<tr class="selected">'), 18)
        for t, article in zip(self.tables, page.split('<article>')[1:]):
            with self.subTest(t.name):
                self.assertTrue(t.meaning and t.example)
                n = len(t.inputs)
                index = list(product((0, 1), repeat=n)).index(t.inputs)
                y = EXPECTED[n, t.expression][index]
                self.assertTrue(t.calculation.endswith(' = ' + y))
                cells = ''.join(f'<td>{x}</td>' for x in (*t.inputs, y))
                self.assertIn(f'<tr class="selected">{cells}</tr>', article)

    def test_mathjax(self):
        for dark in (True, False):
            page = truth_tables_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count('<script '), 2)
            self.assertEqual(page.count('<table '), 18)
            self.assertEqual(page.count(r'\('), 288)
            self.assertEqual(page.count(r'\)'), 288)
            self.assertEqual(page.count('<label '), 5)
            for i, (topic, _) in enumerate(TABLE_GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{topic}</label>', page)
            for tex in (r'\land', r'\lor', r'\neg', r'\to', r'\leftrightarrow', r'\oplus'):
                self.assertIn(tex, page)

    def test_fallback(self):
        with patch('truth_tables_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = truth_tables_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for t in self.tables:
                    for part in (t.name, t.expression, t.meaning, t.example, t.calculation):
                        self.assertIn(part, page)


if __name__ == '__main__':
    unittest.main()
