"""Navigation, Rechenregeln, Sonderfälle und Offline-Darstellung von Bitoperationen."""
import json
import re
import shutil
import subprocess
import unittest
from html import escape, unescape
from pathlib import Path
from unittest.mock import patch

from bit_operations_fact import A, B, BIT_GROUPS
from bit_lessons import (BRANCHES, PAGES, CATALOG, ROOT, WORD, LOGIC,
                         bit_overview_html, calculate, bits)
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


class BitLessons(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        info = next(n for n in tree.children if n.title == 'Informatik')
        node = next(n for n in info.children if n.key == ROOT)
        self.assertEqual(node.title, 'Bitoperationen')
        self.assertEqual([g.key for g in node.children], list(BRANCHES))
        self.assertEqual([len(g.children) for g in node.children], [7, 5, 6, 6, 6, 6])
        self.assertNotIn(ROOT, NEW_FACT_PAGES)
        keys = []
        for g in node.children:
            self.assertEqual(g.title, PAGES[g.key].name)
            self.assertEqual(tuple(n.key for n in g.children), BRANCHES[g.key])
            keys.append(g.key)
            for child in g.children:
                self.assertFalse(child.children)
                self.assertEqual(child.title, PAGES[child.key].name)
                keys.append(child.key)
        self.assertEqual(len(set(keys)), 42)
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_overview(self):
        for dark in (True, False):
            html = bit_overview_html(dark)
            self.assertEqual(html.count('<label '), 7)
            self.assertEqual(html.count(r'\(\displaystyle '), 72)
            self.assertEqual(html.count('class="calculation"'), 36)
            self.assertNotIn('<script', bit_overview_html(dark, False))
            for i, (name, rows) in enumerate(CATALOG, 1):
                self.assertIn(f'<label for="topic{i}">{name}</label>', html)
                self.assertIn(f'#topic{i}:checked ~ section:not(#group{i})', html)
                for row in rows:
                    self.assertIn(row.name, html)
                    self.assertIn(escape(row.tex), html)
            for _, rows in BIT_GROUPS:
                for row in rows:
                    self.assertIn(escape(row.example_tex), html)
                    self.assertIn(row.example, bit_overview_html(dark, False))

    def test_original_examples(self):
        lessons = {p.name: p for p in PAGES.values()}
        for _, rows in BIT_GROUPS:
            for row in rows:
                p = lessons[row.name]
                value, carry = calculate(p.op, A, p.other, p.carry)
                if p.op == 'test':
                    self.assertEqual(value, int(row.result != 0))
                    self.assertEqual(A & p.other, row.result)
                else:
                    self.assertEqual(value, row.result)
                self.assertEqual(carry, row.carry[1] if row.carry else None)
                self.assertEqual(row.meaning, p.meaning)

    def test_counts_and_shifts(self):
        for a in range(256):
            pattern = f'{a:08b}'
            expected = {
                'clz': 8-len(pattern.lstrip('0')), 'ctz': 8-len(pattern.rstrip('0')),
                'popcount': pattern.count('1'), 'parity': pattern.count('1') % 2,
                'isolate': 1 << pattern[::-1].index('1') if a else 0,
                'shl': int(pattern[1:]+'0', 2), 'shr': a//2,
                'sar': (int.from_bytes(bytes([a]), 'big', signed=True)//2) % 256,
                'rol8': int(pattern[1:]+pattern[0], 2),
                'ror8': int(pattern[-1]+pattern[:-1], 2),
                'swap': int(pattern[4:]+pattern[:4], 2), 'high': a//16,
                'low': a%16, 'extract': int(pattern[3:6], 2),
            }
            expected['remove'] = a-expected['isolate']
            for op, value in expected.items():
                self.assertEqual(calculate(op, a), (value, None), (op, a))
            for c in (0,1):
                self.assertEqual(calculate('rol',a,c=c), (int(pattern[1:]+str(c),2), a//128))
                self.assertEqual(calculate('ror',a,c=c), (int(str(c)+pattern[:-1],2), a%2))
            self.assertEqual(calculate('asl',a), calculate('rol',a,c=0))
            self.assertEqual(calculate('lsr',a), calculate('ror',a,c=0))

    def test_two_bytes(self):
        for w in range(65536):
            b, a = divmod(w, 256)
            self.assertEqual(calculate('left16',a,b), (2*w % 65536, w//32768))
            self.assertEqual(calculate('right16',a,b), (w//2, w%2))
            self.assertEqual(calculate('join',a,b)[0], (a%16)*16+b%16)
            r = calculate('insert',a,b)[0]
            self.assertEqual(calculate('extract',r)[0], b%8)
            self.assertEqual(r & 227, a & 227)
        self.assertEqual(calculate('left16', A, B), (0xC76A,0))
        self.assertEqual(calculate('right16', A, B), (0x31DA,1))

    def test_masks_and_logic(self):
        for a in range(256):
            for b in (0,1,2,4,8,16,32,64,128,255,170,85):
                expected = [a & b, a | b, a ^ b, 255-a, 255-(a & b), 255-(a | b), 255-(a ^ b)]
                self.assertEqual([calculate(op,a,b)[0] for op in LOGIC], expected)
                self.assertEqual(calculate('test',a,b), (int(bool(a & b)),None))
                self.assertEqual(calculate('any',a,b), (int(bool(a & b)),None))
                self.assertEqual(calculate('all',a,b), (int((a & b)==b),None))
                self.assertEqual(calculate('set',a,b)[0], a | b)
                self.assertEqual(calculate('clear',a,b)[0], a & b)
                self.assertEqual(calculate('toggle',a,b)[0], a ^ b)

    def test_mathjax(self):
        for k, p in PAGES.items():
            for dark in (False, True):
                html = new_fact_html(k,dark)
                self.assertIn("src='tex-svg-full.js'", html)
                self.assertIn("src='config.js'", html)
                self.assertEqual(list(map(unescape, re.findall(r'\\\[(.*?)\\\]',html))),
                                 [p.tex,p.example_tex])
                self.assertEqual(html.count(r'\('), len(BRANCHES.get(k, ())))
                self.assertEqual('Wahrheitstabelle für ein Bit' in html, p.op in LOGIC)
                self.assertEqual('../bit_examples.js' in html, bool(p.op))
                if p.op:
                    self.assertIn(f'data-op="{p.op}"',html)
                    result = calculate(p.op,A,p.other,p.carry)[0]
                    self.assertIn(bits(result,16 if p.op in WORD else 8),p.example)
                for content in (p.meaning,p.note,p.context):
                    self.assertIn(escape(content),html)

    def test_fallback(self):
        for k, p in PAGES.items():
            with patch('bit_lessons.mathjax_head',return_value=''):
                missing = new_fact_html(k,True)
            for html in (missing, new_fact_html(k,False,False)):
                for tag in ('<script','<button','<details',r'\[',r'\('):
                    self.assertNotIn(tag,html)
                for content in (p.expression,p.example,p.asm):
                    self.assertIn(escape(content),html)

    @unittest.skipUnless(shutil.which('node'), 'JavaScript-Vergleich benötigt Node.js')
    def test_live_calculator(self):
        # Jeder A-Wert, bei B und M einschließlich voller und leerer Masken.
        script = Path(__file__).with_name('data') / 'bit_examples.js'
        js = script.read_text(encoding='utf-8') + """
const queries = JSON.parse(require("fs").readFileSync(0,"utf8"));
for (const [op,b,c] of queries) {
    const rows = Array.from({length:256},(_,a) => {
        const [r, carry=null] = bitResult(op,a,b,c);
        return [r,carry];
    });
    console.log(JSON.stringify(rows));
}"""
        queries = [(p.op,b,c) for p in PAGES.values() if p.op
                   for b in ((None,) if p.other is None else (0,1,p.other,85,170,255))
                   for c in ((None,) if p.carry is None else (0,1))]
        run = subprocess.run(['node','-e',js], input=json.dumps(queries),
                             text=True, capture_output=True, check=True)
        for args,line in zip(queries,run.stdout.splitlines(),strict=True):
            op,b,c = args
            self.assertEqual(json.loads(line),[list(calculate(op,a,b,c)) for a in range(256)],args)


if __name__ == '__main__':
    unittest.main()
