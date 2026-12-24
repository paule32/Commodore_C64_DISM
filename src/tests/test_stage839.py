"""Regressionstests für die Flip-Flop-Lernseiten ohne Qt."""
from html import escape
from itertools import product
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from boolean_lessons import evaluate, parse
from ff_lessons import (BRANCHES, PAGES, ROOT, FLIPFLOPS, ff_overview_html,
                        symbol, waveform, tex)
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


def circuit(name):
    return PAGES['ff_'+name].circuit


class FlipFlopPages(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        tech = next(n for n in tree.children if n.title == 'Technik')
        self.assertEqual([n.key for n in tech.children[:3]],['logic_gates','flipflops','shift_registers'])
        root = tech.children[1]
        self.assertEqual((root.key, root.title), (ROOT, 'Flip-Flops'))
        self.assertEqual([n.key for n in root.children], list(BRANCHES))
        self.assertEqual([len(g.children) for g in root.children], [4]*7)
        keys = []
        for g in root.children:
            self.assertEqual(tuple(n.key for n in g.children), BRANCHES[g.key])
            keys.append(g.key)
            self.assertEqual(g.title, PAGES[g.key].name)
            for n in g.children:
                self.assertFalse(n.children)
                self.assertEqual(n.title, PAGES[n.key].name)
                keys.append(n.key)
        self.assertEqual(len(set(keys)),35)
        self.assertEqual(set(keys),set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_original(self):
        for dark in (True,False):
            overview = ff_overview_html(dark)
            self.assertEqual(overview.count('<article>'),4)
            self.assertEqual(overview.count('<label '),5)
            for page in PAGES.values():
                self.assertIn(page.name,overview)
        for ff in FLIPFLOPS:
            p = PAGES['ff_'+ff.kind.lower()]
            self.assertEqual((p.meaning,p.context),(ff.meaning,ff.example))
            self.assertEqual(p.circuit.advance(p.circuit.start),ff.after)
            for bits in product((0,1),repeat=len(ff.pins)+1):
                code = ''.join(map(str,bits))
                self.assertEqual(p.circuit.advance('1'+code),ff.transition(*bits))
                self.assertEqual(p.circuit.advance('0'+code),bits[-1])

    def test_equations(self):
        count=0
        for key,p in PAGES.items():
            c = p.circuit
            if key in BRANCHES or not c:
                continue
            with self.subTest(key):
                self.assertEqual(len(c.rows),2**len(c.names))
                self.assertEqual(len(c.names),len(set(c.names)))
                self.assertTrue(p.example.endswith(' = '+str(c.advance(c.start))))
                for code,value in c.rows:
                    count += 1
                    env = dict(zip(c.names,code))
                    invalid = ((key=='ff_rs' and code.startswith('111')) or
                               (key=='ff_nor_latch' and code.startswith('11')) or
                               (key=='ff_nand_latch' and code.startswith('00')) or
                               (key=='ff_enabled_rs' and code.startswith('111')) or
                               (key=='ff_preset_clear' and code[1:3]=='11'))
                    self.assertEqual(value is None,invalid,code)
                    if invalid:
                        continue
                    if c.edge and not c.asynchronous and env['F']=='0':
                        self.assertEqual(value,int(env['Q']))
                    else:
                        expr = p.rule.split(' = ')[1].replace('Qₙ','Q')
                        term = ''.join(env.get(x,x) for x in expr)
                        self.assertEqual(evaluate(parse(term),{},{}),value,(key,code,term))
        self.assertEqual(count,292)

    def test_controls(self):
        self.assertEqual(circuit('sync_reset').advance('0111'),1)
        self.assertEqual(circuit('clear').advance('0111'),0)
        self.assertEqual(circuit('preset').advance('0100'),1)
        self.assertIsNone(circuit('preset_clear').advance('01100'))
        self.assertEqual(circuit('d_latch').advance('110'),1)
        self.assertEqual(circuit('enable_d').advance('0110'),0)
        self.assertEqual(circuit('fall_jk').edge,'↓')
        self.assertEqual(circuit('master_slave').edge,'↓')
        for left,right in [('jk_as_d','d'),('jk_as_t','t'),('d_as_t','t'),('d_as_jk','jk')]:
            self.assertEqual(circuit(left).rows,circuit(right).rows)

    def test_sequences_and_svg(self):
        for name,expected in {'divider':'101010','t':'101010','parity':'1101',
                              'd_latch':'111011','alarm':'110110','sync_reset':'011001'}.items():
            self.assertEqual(''.join(str(v) for _,v in circuit(name).sequence),expected,name)
        for p in PAGES.values():
            c = p.circuit
            if not c:
                continue
            self.assertEqual(c.sequence[0][0],c.start)
            q = c.initial
            for code,result in c.sequence:
                self.assertEqual(int(code[-1]),q)
                self.assertIn(result,(0,1))
                q = result
            for dark in (True,False):
                drawing = ET.fromstring(symbol(c,dark))
                nodes = drawing.findall('.//{*}text[@data-signal]')
                self.assertEqual(''.join(n.get('data-signal') for n in nodes),c.names)
                self.assertEqual(nodes[-1].text,f'{c.initial} → {c.advance(c.start)}')
                plot = ET.fromstring(waveform(c,dark))
                self.assertEqual(len(plot.findall('.//{*}path[@stroke-width="2.5"]')),len(c.names))

    def test_timing(self):
        self.assertIn('3 ns ≥ 2 ns',PAGES['ff_setup'].example)
        self.assertIn('1 ns < 2 ns',PAGES['ff_hold'].example)
        self.assertEqual(1000/(3+5+2),100)
        self.assertIn(r'\frac{1}',tex(PAGES['ff_fmax'].example))
        self.assertIn('100 MHz',PAGES['ff_fmax'].example)

    def test_web_and_text(self):
        for key,p in PAGES.items():
            with self.subTest(key):
                html = new_fact_html(key,True)
                for part in ('Definition','Mathematische Formel','Beispiel','tex-svg-full.js',
                             'TeX für MathJax anzeigen',escape(tex(p.rule)),escape(tex(p.example))):
                    self.assertIn(part,html)
                self.assertEqual(html.count(r'\['),html.count(r'\]'))
                self.assertEqual('../ff_examples.js' in html,bool(p.circuit))
                if p.circuit:
                    c = p.circuit
                    self.assertIn(f'data-start="{c.start}"',html)
                    self.assertIn(f'data-input="{c.start}" class="selected"',html)
                    self.assertEqual(html.count('aria-current="true"'),1)
                    self.assertEqual(html.count('data-input="'),len(c.rows))
                    self.assertEqual(html.count('<td>verboten</td>'),sum(y is None for _,y in c.rows))
                with patch('boolean_lessons.mathjax_head',return_value=''):
                    for web in (True,False):
                        text = new_fact_html(key,False,web)
                        self.assertNotIn('<script',text)
                        self.assertNotIn(r'\[',text)
                        self.assertEqual(text.count('<img '),2 if p.circuit else 0)
                        for part in (p.name,p.meaning,p.rule,p.context,p.example):
                            self.assertIn(escape(part),text)


if __name__ == '__main__':
    unittest.main()
