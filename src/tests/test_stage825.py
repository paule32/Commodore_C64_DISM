"""Stage 825 – Zahlensysteme und Gegenrechnungen ohne Qt."""
from fractions import Fraction
from html import unescape
from math import factorial
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from radix_facts import BLOCKS, BRANCHES, PAGES, SYSTEMS, TABLES, SUBTOPICS
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


def bits(key):
    return ''.join(group for group, label in BLOCKS['radix_'+key])


class RadixFactsTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra', 'Mengen', 'Zahlen Systeme'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, 'number_systems')
        self.assertEqual([n.key for n in node.children], list(BRANCHES))
        self.assertEqual(len(BRANCHES), 8)
        self.assertEqual(sum(map(len,BRANCHES.values())), 52)
        self.assertTrue({'number_arithmetic','number_conversions'} <= set(BRANCHES))
        old = {'number_arithmetic', 'number_conversions', 'number_systems'}
        self.assertFalse(old.intersection(NEW_FACT_PAGES))
        keys = []
        for branch in node.children:
            self.assertEqual(tuple(n.key for n in branch.children), BRANCHES[branch.key])
            if branch.key not in old:
                self.assertEqual(branch.title, PAGES[branch.key].title)
                keys.append(branch.key)
            for leaf in branch.children:
                self.assertEqual(tuple(n.key for n in leaf.children), SUBTOPICS.get(leaf.key, ()))
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                keys.append(leaf.key)
                if branch.key not in old:
                    self.assertIn(leaf.title, new_fact_html(branch.key, False))
        self.assertEqual(len(keys), 58)
        self.assertCountEqual(keys + [k for group in SUBTOPICS.values() for k in group], list(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_mathjax(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = unescape(new_fact_html(key, dark))
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]', html),
                                     [page.formula, page.example])
                    for text in page.title, page.definition, page.question, page.explanation:
                        self.assertTrue(text)
                        self.assertIn(text, html)
                    for title in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>' + title + '</h2>', html)

    def test_text_fallback(self):
        for key, page in PAGES.items():
            with patch('radix_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                self.assertIn(page.plain, unescape(html))
                self.assertIn(page.result, unescape(html))
                self.assertEqual(html.count('<tr>'), len(TABLES.get(key, ())))
                for row in TABLES.get(key, ()):
                    for cell in row:
                        self.assertIn(cell, unescape(html))

    def test_bases(self):
        expected = {2:45, 3:23, 4:57, 5:104, 6:83, 7:100, 8:493, 9:80, 10:2048,
                    12:143, 16:0xD020, 20:399, 60:4530}
        self.assertEqual(set(SYSTEMS),set(expected))
        self.assertEqual(len(TABLES['radix_systems']),14)
        for base,value in expected.items():
            key = f'radix_base_{base}'
            page = PAGES[key]
            self.assertIn(SYSTEMS[base].name, page.title)
            raw = page.result.split(' = ')[0].rstrip('₀₁₂₃₄₅₆₇₈₉')
            if base == 60:
                h,m,s = map(int,raw.split(':'))
                self.assertEqual(3600*h+60*m+s,value)
            else:
                self.assertEqual(int(raw,base),value)
            rows = TABLES[key][1:]
            self.assertEqual([int(row[0]) for row in rows],list(reversed(range(len(rows)))))
            self.assertEqual(sum(int(row[-1]) for row in rows),value)
            self.assertTrue(page.result.endswith(f'= {value}₁₀'))
            for i,char,d,w,term in rows:
                self.assertEqual(int(char,base) if base<=36 else int(char),int(d))
                self.assertTrue(0<=int(d)<base)
                self.assertEqual(base**int(i),int(w))
                self.assertEqual(int(d)*int(w),int(term))

    def test_conversions(self):
        for topic,source,base,result in [('remainders',679,16,'2A7'),('between',64,5,'224')]:
            rows = TABLES['radix_'+topic][1:]
            n = source
            for value,b,q,r,char in rows:
                self.assertEqual((int(value),int(b)), (n,base))
                self.assertEqual(divmod(n,base),(int(q),int(r)))
                self.assertEqual(int(char,base),int(r))
                n = int(q)
            self.assertEqual(n,0)
            self.assertEqual(''.join(row[-1] for row in rows[::-1]),result)
        self.assertEqual(int('2101',3),int('224',5))
        n = 0
        for char,prev,work,total in TABLES['radix_horner'][1:]:
            self.assertEqual(int(prev),n)
            n = n*16+int(char,16)
            self.assertEqual(n,int(total))
        self.assertEqual(n,0x2A7)
        self.assertTrue(PAGES['radix_sum'].result.endswith(f'= {n}₁₀'))

    def test_arithmetic(self):
        for topic,expected in [('add',11+6),('sub',8-3)]:
            rows = TABLES['radix_'+topic][1:]
            result = ''.join(row[2] for row in reversed(rows))
            self.assertEqual(int(result,2),expected)
            self.assertIn('= '+result+'₂',PAGES['radix_'+topic].result)
        rows = TABLES['radix_div'][1:]
        q = int(''.join(row[1] for row in rows),2)
        self.assertEqual((q,int(rows[-1][2])),divmod(0b1101,0b11))
        self.assertIn(f'= {0b101*0b11:b}₂',PAGES['radix_mul'].result)
        self.assertIn(f'= {0x2F+0x1B:X}₁₆',PAGES['radix_hexadd'].result)
        self.assertIn(f'= {11<<2:b}₂',PAGES['radix_shift'].result)

    def test_blocks(self):
        self.assertEqual(len([k for k in BLOCKS if k.startswith('radix_')]),8)
        for key,groups in BLOCKS.items():
            html = new_fact_html(key, True)
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            self.assertEqual(len(svg.findall('.//{*}rect')),len(groups))
            self.assertEqual([node.text for node in svg.findall('.//{*}text')],
                             [ch for binary,label in groups for ch in (*binary,label)])
            self.assertEqual(TABLES[key][1:],groups)
            self.assertNotIn('<svg ',new_fact_html(key,True,web=False))
        for key,n in [('binary_hex',214),('binary_oct',214),('blocks',0o753),('nibble',183)]:
            self.assertEqual(int(bits(key),2),n)
            base = 8 if key=='binary_oct' else 16
            labels = ''.join(label for _,label in BLOCKS['radix_'+key])
            self.assertEqual(int(labels,base),n)

    def test_fractions(self):
        terms = TABLES['radix_fractions'][-1][1:]
        self.assertEqual(sum(map(Fraction,terms)),Fraction('5.625'))
        self.assertEqual(Fraction(0xA8,256),Fraction('0.65625'))
        for key,r,tail in [('fraction_mul',Fraction(5,8),0),('repeating',Fraction(1,3),Fraction(1,3))]:
            for _,_,digit,rest in TABLES['radix_'+key][1:]:
                d,r = divmod(2*r,1)
                self.assertEqual((d,r),(int(digit),Fraction(rest.replace(',','.'))))
            self.assertEqual(r,tail)
        x = Fraction(1,3)
        self.assertEqual(round(16*x),5)
        self.assertEqual(x-Fraction(5,16),Fraction(1,48))
        self.assertIn('1/48',PAGES['radix_round'].result)

    def test_signed(self):
        u = int(bits('twos'),2)
        self.assertEqual(u,251)
        self.assertEqual([int(row[-1].replace('−','-')) for row in TABLES['radix_signed'][1:]],
                         [u,-(u&127),u-255,u-256])
        self.assertEqual(int(bits('sign'),2),0x80|5)
        self.assertIn(f'{255-5:08b}', PAGES['radix_ones'].result)
        self.assertIn(f'{-5 & 65535:04X}',PAGES['radix_extend'].result)
        for expr,out,carry,overflow in TABLES['radix_overflow'][1:]:
            a,b = (int(t,16) for t in expr.split(' + '))
            s = sum(t-256 if t>=128 else t for t in (a,b))
            self.assertEqual(int(out,16),(a+b)%256)
            self.assertEqual(carry=='Ja',a+b>255)
            self.assertEqual(overflow=='Ja',not (-128<=s<=127))

    def test_computing(self):
        for base,expr,value in TABLES['radix_computing'][1:]:
            self.assertEqual(int(expr,0),int(value))
        for name,lo,hi in TABLES['radix_endian'][1:]:
            data = bytes.fromhex(lo[1:]+hi[1:])
            self.assertEqual(int.from_bytes(data,name.split()[0].lower()),0x1234)
        self.assertEqual(int(bits('bcd'),2),0x45)
        self.assertEqual(int(bits('fixed'),2)/16,3.25)
        for name,start,offset,end in TABLES['radix_address'][1:]:
            self.assertEqual(int(offset[1:],16),40*3+5)
            self.assertEqual(int(start[1:],16)+125,int(end[1:],16))

    def test_other(self):
        value = sum(d*factorial(i) for i,d in enumerate((1,0,2,1),1))
        self.assertTrue(PAGES['radix_factorial'].result.endswith(f'= {value}'))
        self.assertTrue(PAGES['radix_balanced'].result.endswith(f'= {3**2-1}'))
        self.assertIn(f'= {1000+900+90+4}',PAGES['radix_roman'].result)
        self.assertIn('|'*5, PAGES['radix_unary'].result)


if __name__ == '__main__':
    unittest.main()
