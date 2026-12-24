"""Schieberegister – Baumstruktur, Bitzuordnung, Taktfolgen und Offline-Ausgabe."""
from html import escape
from itertools import product
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from shift_lessons import (ROOT,BRANCHES,PAGES,LABEL,advance,diagram,expression,
                           shift_overview_html,tex)
from shift_registers_fact import REGISTERS


def words(slug):
    return [word for _,_,word in PAGES['shift_'+slug].model.trace]


class ShiftLessons(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        tech = next(n for n in tree.children if n.title=='Technik')
        self.assertEqual([n.key for n in tech.children[1:4]],['flipflops',ROOT,'counters'])
        root = tech.children[2]
        self.assertEqual(root.title,'Schieberegister')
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
            overview = shift_overview_html(dark)
            self.assertEqual(overview.count('<article>'),8)
            self.assertEqual(overview.count('<label '),9)
            for page in PAGES.values():
                self.assertIn(page.name,overview)
        for reg in REGISTERS:
            p = next(p for k,p in PAGES.items() if k not in BRANCHES and p.context==reg.example)
            self.assertEqual(reg.meaning,p.meaning)
            self.assertEqual(reg.modes,p.model.modes)
            self.assertEqual([row[-1] for row in reg.trace],[row[-1] for row in p.model.trace])

    def test_transfers(self):
        # Unabhängige Referenzrechnung mit vorzeichenlosen Ganzzahlen.
        for n in (4,8):
            high = 1 << (n-1)
            mask = 2*high-1
            for q,si in product(range(mask+1),(0,1)):
                word = format(q,f'0{n}b')
                expected = {
                    'right':(q>>1)|(si*high), 'left':((q<<1)&mask)|si,
                    'hold':q, 'clear':0, 'zero':q>>1, 'zleft':(q<<1)&mask,
                    'sign':(q>>1)|(q&high), 'ring':(q>>1)|((q&1)*high),
                    'rol':((q<<1)&mask)|(q//high),
                    'johnson':(q>>1)|((1-(q&1))*high),
                    'xor':(q>>1)|(((q^(q>>1))&1)*high),
                }
                self.assertEqual(set(expected)|{'load'},set(LABEL))
                for mode,value in expected.items():
                    data = str(si) if mode in ('left','right') else ''
                    self.assertEqual(advance(mode,word,data),format(value,f'0{n}b'),(mode,word,data))
                for value in (0,mask,mask-q):
                    p = format(value,f'0{n}b')
                    self.assertEqual(advance('load',word,p),p)
        for case in [('right','0101',''),('load','1100','10'),('left','0110','2')]:
            with self.assertRaises(ValueError):
                advance(*case)

    def test_feedback_and_order(self):
        for key,length in [('ring',4),('johnson',8),('xor',15)]:
            seq=words(key)
            self.assertEqual(seq[0],seq[-1])
            self.assertEqual(len(set(seq[:-1])),length)
        self.assertEqual(advance('xor','0000'),'0000')
        self.assertEqual([x[-1] for x in words('piso')[1:]],list('1101'))
        self.assertEqual([x[0] for x in words('msb')[1:]],list('1011'))
        self.assertEqual(words('cascade')[1],'00001000')
        self.assertEqual(words('sipo')[-1],'1011')
        self.assertEqual(words('enable')[1:3],['1100','1100'])
        self.assertEqual(words('priority'),['1110','0000','1010','1101','1101'])

    def test_signed_and_timing(self):
        for i in range(-8,8):
            word = format(i&15,'04b')
            self.assertEqual(int(advance('sign',word),2),(i//2)&15)
            self.assertEqual(word[0]!=word[1], not -8<=2*i<=7)
        self.assertEqual(words('signed_right')[1],'1101')
        self.assertEqual(words('signed_left')[1],'1010')
        self.assertEqual(words('delay').index('0001'),4)
        self.assertIn('500 ns',PAGES['shift_period'].example)
        self.assertIn('4 µs',PAGES['shift_duration'].example)
        self.assertIn('125000 Hz',PAGES['shift_rate'].example)
        self.assertIn('256',PAGES['shift_capacity'].example)
        for key in ('duration','period','rate','logical_right','signed_right'):
            self.assertIn(r'\frac',tex(PAGES['shift_'+key].example))

    def test_diagrams(self):
        for p in PAGES.values():
            if not p.model:
                continue
            m = p.model
            self.assertEqual(len(m.labels),len(m.modes))
            used = {k for k,_ in m.steps}
            self.assertTrue(used.issubset(m.modes))
            # Ring und Johnson beginnen bereits mit dem geladenen Startwert.
            extra = tuple((mode,m.initial) for mode in set(m.modes)-used)
            self.assertTrue(all(mode=='load' for mode,_ in extra))
            for dark in (True,False):
                for mode,data in m.steps+extra:
                    svg = ET.fromstring(diagram(m,mode,data,dark))
                    cells = {t.get('data-cell'):t.text for t in svg.findall('.//{*}text[@data-cell]')}
                    self.assertEqual(len(cells),2*m.width)
                    for tag,word in [('old',m.initial),('new',advance(mode,m.initial,data))]:
                        self.assertEqual(''.join(cells[tag+str(i)] for i in range(m.width)),word)

    def test_pages(self):
        for key,p in PAGES.items():
            with self.subTest(key):
                html = new_fact_html(key, True)
                for part in ('Definition','Mathematische Formel','Beispiel','tex-svg-full.js',
                             'TeX für MathJax anzeigen',escape(tex(p.rule)),escape(tex(p.example))):
                    self.assertIn(part,html)
                self.assertEqual(html.count(r'\['),html.count(r'\]'))
                self.assertEqual('../shift_examples.js' in html,bool(p.model))
                if p.model:
                    m = p.model
                    self.assertEqual(html.count('data-tick="'),len(m.steps)+1)
                    self.assertEqual(html.count('aria-current="true"'),1)
                    for mode in m.modes:
                        self.assertIn(escape(tex(expression(mode,m.width))),html)
                with patch('boolean_lessons.mathjax_head',return_value=''):
                    for web in (True,False):
                        text = new_fact_html(key,False,web)
                        self.assertNotIn('<script',text)
                        self.assertNotIn(r'\[',text)
                        self.assertEqual(text.count('<img '),int(bool(p.model)))
                        for part in (p.name,p.meaning,p.rule,p.context,p.example):
                            self.assertIn(escape(part),text)


if __name__ == '__main__':
    unittest.main()
