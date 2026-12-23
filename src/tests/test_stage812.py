"""Lernblätter und Navigation für Vektoren, ohne Qt ausführbar."""
from html import unescape
import re
import unittest
from unittest.mock import patch

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from vector_facts import GROUPS, VECTOR_TOPICS


class VectorTests(unittest.TestCase):
    def test_tree(self):
        tree = build_knowledge_tree({}, ())
        maths = next(node for node in tree.children if node.title == 'Mathematik')
        parents = [node for node in maths.children if node.key == 'vectors']
        self.assertEqual(len(parents), 1)
        self.assertEqual(parents[0].title, 'Vektoren')
        # Seit Stage 813 liegen die 30 bisherigen Seiten im ersten Unterzweig.
        types = next(c for c in parents[0].children if c.key == 'vector_types')
        self.assertEqual(len(types.children), 30)
        self.assertEqual([node.key for node in types.children], list(VECTOR_TOPICS))
        self.assertEqual(sum(map(len, GROUPS.values())), len(VECTOR_TOPICS))
        for node in types.children:
            self.assertFalse(node.children)
            self.assertEqual(NEW_FACT_PAGES[node.key][0], node.title)
            self.assertEqual(node.title, VECTOR_TOPICS[node.key].title)

    def test_overview(self):
        overview = new_fact_html('vectors', True)
        for group in GROUPS:
            self.assertIn(group, overview)
        for topic in VECTOR_TOPICS.values():
            self.assertIn(topic.title, overview)
        self.assertIn(r'\sqrt{3^2+4^2}=5', overview)
        self.assertIn(r'2\binom23=\binom46', overview)

    def test_pages(self):
        for key, topic in VECTOR_TOPICS.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn('#151e2b' if dark else '#f8f6f1', html)
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    for heading in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>' + heading + '</h2>', html)
                    for line in (topic.definition, topic.task, topic.conclusion):
                        self.assertTrue(line)
                        self.assertIn(line, unescape(html))
                    equations = re.findall(r'\\\[(.*?)\\\]', unescape(html))
                    self.assertEqual(equations, [topic.rule.tex, topic.example.tex])
                    for tex in equations:
                        self.assertEqual(tex.count('{'), tex.count('}'))
                        self.assertEqual(re.findall(r'\\begin{(.*?)}', tex),
                                         re.findall(r'\\end{(.*?)}', tex))

    def test_fallback(self):
        for key in ('vectors', *VECTOR_TOPICS):
            with patch('vector_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for page in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', page)
                self.assertNotIn(r'\[', page)
                self.assertIn(NEW_FACT_PAGES[key][1], page)
                if key != 'vectors':
                    for expr in (VECTOR_TOPICS[key].rule, VECTOR_TOPICS[key].example):
                        self.assertIn(expr.text, unescape(page))

    def test_examples(self):
        def example(key):
            return VECTOR_TOPICS['vector_' + key].example.text.replace('−', '-')
        self.assertIn(f'{3*(-4)+4*3}', example('orthogonal').split(' = ')[-1])
        self.assertIn(f'({5-1}, {-1-2})', example('displacement'))
        self.assertIn(f'({2+4}, {3+1})', example('sum'))
        self.assertIn(f'({2-4}, {3-1})', example('difference'))
        self.assertIn(f'(0, 0, {2*3})', example('cross'))
        self.assertIn(f'({2*1+1}, {1+2*1})', example('eigen'))
        self.assertIn(f'(2, {2*3})', example('velocity'))


if __name__ == '__main__':
    unittest.main()
