"""Logikgatter – Navigation, Schaltfunktionen, Signalwerte und Offline-Ausgabe."""
from base64 import b64decode
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from boolean_lessons import evaluate, parse
from gate_lessons import BRANCHES, PAGES, ROOT, circuit_svg, gate_overview_html
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from logic_gates_fact import GATE_PAIRS


class GateLessons(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        tech = next(n for n in tree.children if n.title == 'Technik')
        root = tech.children[0]
        self.assertEqual((root.key, root.title), (ROOT, 'Logikgatter'))
        self.assertEqual(tech.children[1].key, 'flipflops')
        self.assertEqual([n.key for n in root.children], list(BRANCHES))
        self.assertEqual([len(g.children) for g in root.children], [2,2,2,2,4,4,4,3,3,4])
        keys = []
        for g in root.children:
            self.assertEqual(tuple(n.key for n in g.children), BRANCHES[g.key])
            keys.append(g.key)
            self.assertEqual(g.title, PAGES[g.key].name)
            for n in g.children:
                self.assertFalse(n.children)
                self.assertEqual(n.title, PAGES[n.key].name)
                keys.append(n.key)
        self.assertEqual(len(set(keys)), 40)
        self.assertEqual(set(keys),set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_original_gates(self):
        for _, gates in GATE_PAIRS:
            for gate in gates:
                t = gate.table
                p = next(p for p in PAGES.values() if p.name == t.name)
                self.assertEqual(p.rule, 'Y = '+t.expression)
                self.assertEqual((p.example,p.context), (t.calculation,t.example))
                self.assertEqual(tuple(row for _,row in p.rows),t.rows)

    def test_expressions_and_steps(self):
        count = 0
        for key,p in PAGES.items():
            if key in BRANCHES:
                continue
            with self.subTest(key):
                self.assertEqual([bits for bits,_ in p.rows], list(product((0,1), repeat=len(p.bits))))
                for bits, row in p.rows:
                    count += 1
                    env = dict(zip(p.names,bits))
                    result = evaluate(parse(p.expression),env,{})
                    if p.enable and env['E'] != int(p.enable):
                        result = 'Z'
                    self.assertEqual(row[-1],result)
                    self.assertEqual(row[:len(p.names)],bits)
                    self.assertEqual(len(row),len(p.columns))
                example = dict(zip(p.columns,p.signals(p.bits)))
                self.assertTrue(p.example.endswith(' = '+str(example['Y'])))
                for line in p.steps:
                    signal, expr, numeric, value = line.split(' = ')
                    self.assertEqual(''.join(str(example.get(c,c)) for c in expr),numeric)
                    self.assertEqual(evaluate(parse(numeric),{},{}),int(value))
                    self.assertEqual(int(value),example[signal])
        self.assertEqual(count,160)

    def test_special_functions(self):
        for name,expected in {
            'nand_not':'10','nand_direct':'0001','nand_dual':'0111',
            'nor_not':'10','nor_direct':'0111','nor_dual':'0001',
            'buf_en1':'Z0Z1','buf_en0':'0Z1Z','not_en1':'Z1Z0','not_en0':'1Z0Z',
            'odd':'01101001','even':'10010110','one':'01101000','majority':'00010111',
            'ao21':'01010111','aoi21':'10101000','oa21':'00010101','oai21':'11101010',
        }.items():
            page = PAGES['gate_'+name]
            self.assertEqual(''.join(str(row[-1]) for _,row in page.rows),expected,name)

    def test_diagrams(self):
        for key, p in PAGES.items():
            for dark in (True,False):
                with self.subTest(key,dark=dark):
                    svg = ET.fromstring(circuit_svg(p,dark))
                    self.assertEqual(len(svg.findall('.//{*}rect')),len(p.stages))
                    labels = {int(t.get('data-wire')):t.text for t in svg.findall('.//{*}text[@data-wire]')}
                    self.assertEqual([labels[i] for i in range(len(p.columns))],
                                     [f'{k}={v}' for k,v in zip(p.columns,p.signals(p.bits))])
                    inverted = sum(op in ('not','nand','nor','xnor','even') for _,op,_ in p.stages)
                    self.assertEqual(len(svg.findall('.//{*}circle[@fill="none"]')),inverted+(p.enable=='0'))

    def test_overview(self):
        for dark in (True,False):
            page = gate_overview_html(dark)
            self.assertEqual(page.count('<article>'),30)
            self.assertEqual(page.count('<table '),30)
            self.assertEqual(page.count('class="selected"'),30)
            self.assertEqual(page.count('<label '),11)
            for i,key in enumerate(BRANCHES,1):
                self.assertIn(f'<label for="pair{i}">{PAGES[key].name}</label>',page)
            text = gate_overview_html(dark,False)
            self.assertNotIn('<script',text)
            for k,p in PAGES.items():
                if k not in BRANCHES:
                    for part in (p.name,p.meaning,p.rule,p.context,p.example):
                        self.assertIn(part,text)

    def test_pages(self):
        for k,p in PAGES.items():
            with self.subTest(k):
                html = new_fact_html(k,True)
                for part in ('Definition','Mathematische Formel','Beispiel','Schaltbild',
                             'Wahrheitstabelle','tex-svg-full.js','../boolean_examples.js',
                             'id="gate-diagram"',f'data-start="{p.bits}"'):
                    self.assertIn(part,html)
                self.assertGreaterEqual(html.count(r'\['),2)
                self.assertEqual(html.count(r'\['),html.count(r'\]'))
                self.assertEqual(html.count('aria-current="true"'),1)
                self.assertIn(f'data-input="{p.bits}" class="selected"',html)
                self.assertEqual(html.count('data-input="'),2**len(p.names))
                with patch('boolean_lessons.mathjax_head',return_value=''):
                    for web in (True,False):
                        plain = new_fact_html(k,False,web)
                        self.assertNotIn('<script',plain)
                        self.assertNotIn(r'\[',plain)
                        for part in (p.name,p.meaning,p.rule,p.context,p.example,*p.steps):
                            self.assertIn(part,plain)
                        data = re.search(r'data:image/svg\+xml;base64,([^"]+)',plain).group(1)
                        self.assertEqual(b64decode(data).decode(),circuit_svg(p,False))


if __name__ == '__main__':
    unittest.main()
