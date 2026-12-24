import unittest
from knowledge_tree import build_knowledge_tree, new_fact_html
from counter_lessons import PAGES, BRANCHES, counter_overview_html
from counters_fact import COUNTERS

class CounterLessons(unittest.TestCase):
    def test_tree(self):
        tech=next(n for n in build_knowledge_tree({},()).children if n.title=='Technik')
        root=next(n for n in tech.children if n.key=='counters')
        self.assertEqual(len(root.children),6)
        self.assertEqual({n.key for g in root.children for n in (g,*g.children)},set(PAGES))
        self.assertEqual(sum(len(g.children) for g in root.children),24)
    def test_pages(self):
        for key,p in PAGES.items():
            for dark in (True,False):
                for web in (True,False):
                    h=new_fact_html(key,dark,web)
                    for part in ('Definition','Mathematische Formel','Beispiel'):
                        self.assertIn(part,h)
                    self.assertEqual(h.count(r'\['),h.count(r'\]'))
                    if not web: self.assertNotIn('<script',h)
                    if p.counter: self.assertIn('Zustandsübergänge',h)
    def test_overview(self):
        h=counter_overview_html(True)
        for p in PAGES.values(): self.assertIn(p.name,h)
        self.assertEqual(h.count('<article>'),len(COUNTERS))
    def test_cycles(self):
        for c in COUNTERS:
            for i,q in enumerate(c.cycle):
                self.assertEqual(c.advance(q),c.cycle[(i+1)%len(c.cycle)])
