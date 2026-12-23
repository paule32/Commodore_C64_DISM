"""Regressionstests für die Vektorhierarchie und die Rechenblätter."""
from html import unescape
import re
from unittest import TestCase, main
from unittest.mock import patch

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from vector_facts import VECTOR_TITLES, VECTOR_TOPICS
from vector_operations import OPERATIONS


class VectorArithmeticTests(TestCase):
    def test_branches(self):
        tree = build_knowledge_tree({}, ())
        math = next(n for n in tree.children if n.title == 'Mathematik')
        root = next(n for n in math.children if n.key == 'vectors')
        self.assertEqual([(n.key, n.title) for n in root.children],
                         [('vector_types', 'Arten von Vektoren'),
                          ('vector_calculations', 'Rechnen mit Vektoren')])
        self.assertEqual(len(VECTOR_TITLES), 49)
        self.assertEqual(len(OPERATIONS), 16)
        for node, topics in zip(root.children, (VECTOR_TOPICS, OPERATIONS)):
            self.assertEqual([n.key for n in node.children], list(topics))
            for child in node.children:
                self.assertFalse(child.children)
                self.assertEqual(child.title, NEW_FACT_PAGES[child.key][0])
                self.assertIn(child.title, new_fact_html(node.key, True))
                self.assertIn(child.title, new_fact_html(root.key, True))

    def test_mathjax(self):
        for key, op in OPERATIONS.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    page = new_fact_html(key, dark)
                    self.assertIn("src='config.js'", page)
                    self.assertIn("src='tex-svg-full.js'", page)
                    self.assertIn('#151e2b' if dark else '#f8f6f1', page)
                    self.assertIn('<h1>' + op.title + '</h1>', page)
                    self.assertEqual(re.findall(r'<h2>(.*?)</h2>', page),
                                     ['Rechenregel', 'Mathematische Formel', 'Beispiel', 'Ergebnis'])
                    tex = re.findall(r'\\\[(.*?)\\\]', unescape(page))
                    self.assertEqual(tex, [op.rule.tex, op.substitution.tex, op.result.tex])
                    for line in (op.method, op.task, op.interpretation):
                        self.assertTrue(line)
                        self.assertIn(line, unescape(page))
                    for expr in tex:
                        self.assertEqual(expr.count('{'), expr.count('}'))

    def test_text_presentation(self):
        for key, op in OPERATIONS.items():
            with patch('vector_facts.mathjax_head', return_value=''):
                no_script = new_fact_html(key, True)
            for page in (no_script, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\[', page)
                for expr in (op.rule, op.substitution, op.result):
                    self.assertIn(expr.text, unescape(page))

    def test_results(self):
        expected = {
            'add': '(2, 3)', 'subtract': '(3, 3)', 'scale': '(-4, 6)',
            'divide': '(2, -3, 1)', 'combination': '(5, 4)', 'norm': '= 7',
            'normalize': '(-3/5, 4/5)', 'dot': '= 9', 'angle': '45°',
            'projection': '(22/5, 11/5)', 'reflection': '(1, 3)',
            'cross': '(-3, 6, -3)', 'triple': '= 24', 'distance': '= 7',
            'midpoint': 'M(2 | 5)', 'matrix': '(8, -5)'
        }
        self.assertEqual(set(OPERATIONS), {'vector_calc_' + name for name in expected})
        for name, result in expected.items():
            self.assertIn(result, OPERATIONS['vector_calc_' + name].result.text.replace('−', '-'))

    def test_domain_restrictions(self):
        for op in ('divide', 'normalize', 'projection'):
            self.assertIn(r'\ne', OPERATIONS['vector_calc_' + op].rule.tex)
        self.assertIn('von null verschieden', OPERATIONS['vector_calc_angle'].method)
        self.assertIn('ungleich null', OPERATIONS['vector_calc_reflection'].method)
        self.assertIn('dreidimensional', OPERATIONS['vector_calc_cross'].method)


if __name__ == '__main__':
    main()
