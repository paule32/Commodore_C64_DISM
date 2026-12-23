"""Prüft die gedruckten Gleichungen und Beispiele über ihre Wahrheitstabellen."""
import ast
from itertools import product
import unittest
from unittest.mock import patch

from boolean_algebra_fact import LAW_GROUPS, boolean_algebra_html


def truth(expression, assignment):
    """Wertet nur die in der Tafel verwendeten logischen Verknüpfungen aus."""
    def visit(node):
        if isinstance(node, ast.Name):
            return assignment[node.id]
        if isinstance(node, ast.Constant) and node.value in (0, 1):
            return bool(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return not visit(node.operand)
        if isinstance(node, ast.BoolOp) and isinstance(node.op, (ast.And, ast.Or)):
            combine = all if isinstance(node.op, ast.And) else any
            return combine(visit(term) for term in node.values)
        raise ValueError(expression)

    code = expression.replace('¬', 'not ').replace('∧', 'and').replace('∨', 'or')
    return int(visit(ast.parse(code, mode='eval').body))


class BooleanAlgebraTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [row for _, rows in LAW_GROUPS for row in rows]

    def test_inventory(self):
        self.assertEqual(len(self.rows), 25)
        self.assertEqual(len({law.rule for law in self.rows}), 25)
        self.assertEqual(len({law.name for law in self.rows}), 25)
        for law in self.rows:
            self.assertTrue(law.meaning and law.context)
            self.assertEqual(len(law.values), len(set(law.rule) & set('ABC')))
            self.assertTrue(set(law.values) <= {'0', '1'})

    def test_truth_tables(self):
        checked = 0
        for law in self.rows:
            left, right = law.rule.split(' = ')
            names = sorted(set(law.rule) & set('ABC'))
            for values in product((False, True), repeat=len(names)):
                env = dict(zip(names, values))
                with self.subTest(law=law.name, values=env):
                    self.assertEqual(truth(left, env), truth(right, env))
                checked += 1
        self.assertEqual(checked, 92)

    def test_examples(self):
        for law in self.rows:
            with self.subTest(law.name):
                env = {key: value == '1' for key, value in zip('ABC', law.values)}
                for expr in law.rule.split(' = '):
                    self.assertEqual(truth(expr, env), law.result)
                for expr in law.example.split(' = '):
                    self.assertEqual(truth(expr, {}), law.result)
                self.assertTrue(law.example.endswith(' = ' + str(law.result)))

    def test_mathjax(self):
        for dark in (True, False):
            page = boolean_algebra_html(dark)
            self.assertIn("src='config.js'", page)
            self.assertIn("src='tex-svg-full.js'", page)
            self.assertEqual(page.count(r'\(\displaystyle '), 50)
            self.assertEqual(page.count('<label '), 5)
            for i, (topic, _) in enumerate(LAW_GROUPS, 1):
                self.assertIn(f'<label for="topic{i}">{topic}</label>', page)
            for law in self.rows:
                for text in (law.name, law.meaning, law.context):
                    self.assertIn(text, page)
            for tex in (r'\land', r'\lor', r'\neg'):
                self.assertIn(tex, page)

    def test_fallback(self):
        with patch('math_constants_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = boolean_algebra_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertNotIn('<script', page)
                for law in self.rows:
                    self.assertIn(law.rule, page)
                    self.assertIn(law.example, page)


if __name__ == '__main__':
    unittest.main()
