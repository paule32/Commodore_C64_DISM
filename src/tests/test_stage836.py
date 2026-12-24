"""Navigation und Wahrheitswerte der Booleschen Algebra ohne Qt prüfen."""
from html import escape
from itertools import product
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from boolean_algebra_fact import LAW_GROUPS
from boolean_lessons import (BRANCHES, CARRY, CATALOG, PAGES, ROOT, boolean_overview_html,
                             evaluate, parse)
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


def outputs(key):
    return ''.join(str(result[0]) for _, _, result in PAGES['bool_'+key].rows)


class BooleanLessons(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        info = next(n for n in tree.children if n.title == 'Informatik')
        root = next(n for n in info.children if n.key == ROOT)
        self.assertEqual(root.title, 'Boolesche Algebra')
        self.assertEqual(root.children[0].key, 'truth_tables')
        self.assertEqual(root.children[0].title, 'Wahrheits-Tabellen')
        self.assertNotIn(ROOT, NEW_FACT_PAGES)
        self.assertEqual([g.key for g in root.children[1:]], list(BRANCHES))
        self.assertEqual([len(g.children) for g in root.children[1:]], [8,6,7,6,6,5,6,6])
        keys = []
        for g in root.children[1:]:
            self.assertEqual(g.title, PAGES[g.key].name)
            self.assertEqual(tuple(n.key for n in g.children), BRANCHES[g.key])
            keys.append(g.key)
            for child in g.children:
                self.assertEqual(child.title, PAGES[child.key].name)
                self.assertFalse(child.children)
                keys.append(child.key)
        self.assertEqual(len(set(keys)), 58)
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_original_laws(self):
        lessons = {p.name:p for p in PAGES.values() if p.original}
        self.assertEqual(len(lessons), 25)
        for _, laws in LAW_GROUPS:
            for law in laws:
                p = lessons[law.name]
                self.assertEqual((p.meaning,p.rule,p.context,p.example),
                                 (law.meaning,law.rule,law.context,law.example))
                self.assertEqual(p.row(law.values)[1], (law.result, law.result))

    def test_overview(self):
        for dark in (True,False):
            html = boolean_overview_html(dark)
            self.assertEqual(html.count('<label '),9)
            self.assertEqual(html.count('class="calculation"'),50)
            self.assertEqual(html.count(r'\(\displaystyle '),100)
            fallback = boolean_overview_html(dark,False)
            self.assertNotIn('<script',fallback)
            for index,(name, entries) in enumerate(CATALOG,1):
                self.assertIn(f'<label for="topic{index}">{name}</label>',html)
                self.assertIn(f'#topic{index}:checked ~ section:not(#group{index})',html)
                for p in entries:
                    self.assertIn(p.name,html)
                    self.assertIn(escape(p.example_tex),html)
                    self.assertIn(escape(p.rule),fallback)

    def test_all_equations(self):
        count = 0
        for key,p in PAGES.items():
            self.assertEqual(len(p.names),len(p.values))
            self.assertEqual([v for v,_,_ in p.rows], list(product((0,1), repeat=len(p.names))))
            for v, steps, result in p.rows:
                self.assertEqual(len(set(result)),1,(key,v))
                self.assertTrue(set((*steps.values(),*result)) <= {0,1})
                count += 1
            expected = p.row(p.values)[1][0]
            for part in p.example.split(' = '):
                self.assertEqual(evaluate(parse(part),{},{}),expected,key)
        self.assertEqual(count,268)

    def test_expected_columns(self):
        # Zeilen folgen aufsteigenden Binärzahlen, A ist die erste Stelle.
        expected = {
            'and':'0001','or':'0111','not':'10','xor':'0110','xnor':'1001',
            'nand':'1110','nor':'1000','implies':'1101','contra':'1101',
            'not_implies':'0010','both':'1001','tollens':'1111','chain':'11111111',
            'minterm':'00000100','maxterm':'11111011','dnf':'00101111',
            'cnf':'00101111','kdnf':'1101','kcnf':'0110','nand_only':'0001',
            'nor_only':'0111','half':'0110','full':'01101001','mux':'00011011',
            'majority':'00010111',
        }
        for code, values in expected.items():
            self.assertEqual(outputs(code), values, code)

    def test_adders_and_selector(self):
        for key, carry in CARRY.items():
            page = PAGES[key]
            for v,_,result in page.rows:
                k = evaluate(parse(carry),dict(zip(page.names,v)),{})
                self.assertEqual(2*k+result[0],sum(v))
        for (a,b,c),_,r in PAGES['bool_mux'].rows:
            self.assertEqual(r[0], b if c else a)

    def test_parser(self):
        for bad in ('A B','D','0)','(A','A∧','A+B','', 'A==B','2'):
            with self.assertRaises(ValueError):
                parse(bad)
        self.assertEqual(evaluate(parse('¬0 ∨ 1 ∧ 0'),{},{}),1)
        self.assertEqual(evaluate(parse('0 → 1 → 0'),{},{}),1)

    def test_mathjax_and_rows(self):
        self.assertTrue(Path(__file__).with_name('data').joinpath('boolean_examples.js').is_file())
        for key,p in PAGES.items():
            for dark in (True,False):
                html = new_fact_html(key,dark)
                self.assertIn("src='tex-svg-full.js'",html)
                self.assertIn("src='config.js'",html)
                self.assertEqual('../boolean_examples.js' in html,bool(p.names))
                self.assertEqual(html.count('id="logic-demo"'),int(bool(p.names)))
                self.assertEqual(html.count('class="selected"'),1)
                self.assertEqual(html.count('<tr data-input='),len(p.rows))
                self.assertIn(f'data-input="{p.values}" class="selected"',html)
                self.assertEqual(html.count(r'\('),len(BRANCHES.get(key,())))
                equations = re.findall(r'\\\[(.*?)\\\]',html)
                self.assertEqual(len(equations),4 if key in CARRY else 2)
                self.assertEqual(equations,re.findall(r'<code>(.*?)</code>',html))
                for label in ('Definition','Mathematische Formel','Beispiel','Wahrheitstabelle'):
                    self.assertIn('<h2>'+label+'</h2>',html)
                for content in (p.meaning,p.note,p.context):
                    self.assertIn(escape(content),html)

    def test_text_fallback(self):
        for key,p in PAGES.items():
            with patch('boolean_lessons.mathjax_head',return_value=''):
                missing = new_fact_html(key,True)
            for html in (missing,new_fact_html(key,False,False)):
                for tag in ('<script','<button','<details',r'\[',r'\('):
                    self.assertNotIn(tag,html)
                for content in (p.rule,p.example,p.note):
                    self.assertIn(escape(content),html)
                self.assertIn('id="truth"',html)


if __name__ == '__main__':
    unittest.main()
