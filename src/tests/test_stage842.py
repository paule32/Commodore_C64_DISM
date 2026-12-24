import unittest
from combinational_lessons import BRANCHES, PAGES, overview_html
from knowledge_tree import build_knowledge_tree, new_fact_html, NEW_FACT_PAGES

class Stage842(unittest.TestCase):
    def test_tree(self):
        tech=next(n for n in build_knowledge_tree({},()).children if n.title=='Technik')
        for root, keys in BRANCHES.items():
            node=next(n for n in tech.children if n.key==root)
            self.assertEqual(tuple(n.key for n in node.children),keys)
        self.assertEqual(len(PAGES),36)
    def test_pages(self):
        for key in PAGES:
            self.assertIn(key,NEW_FACT_PAGES)
            for dark in (True,False):
                for web in (True,False):
                    h=new_fact_html(key,dark,web)
                    for part in ('Definition','Mathematische Formel','Beispiel','data:image/svg+xml'):
                        self.assertIn(part,h)
                    self.assertEqual(h.count(r'\['),h.count(r'\]'))
                    if not web: self.assertNotIn('<script',h)
    def test_overviews(self):
        for root,keys in BRANCHES.items():
            h=overview_html(root,True)
            self.assertIn('Unterthemen',h)
            for key in keys: self.assertIn(PAGES[key].name,h)
