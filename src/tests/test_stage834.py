"""Prüfung der Lernseiten und Umrechnungen, ausführbar ohne Qt."""
from decimal import Decimal
from html import escape, unescape
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from binary_prefix_lessons import BRANCHES, PAGES, ROOT, APPLICATIONS
from binary_prefixes_fact import BINARY_GROUPS, binary_prefixes_html
from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html


class BinaryLessonTests(unittest.TestCase):
    def test_nodes(self):
        tree = build_knowledge_tree({}, ())
        info = next(n for n in tree.children if n.title == 'Informatik')
        root = info.children[0]
        self.assertEqual(root.title, 'Binäre Präfixe')
        self.assertEqual(root.key, ROOT)
        self.assertNotIn(ROOT, NEW_FACT_PAGES)
        self.assertEqual([n.key for n in info.children], [ROOT, 'bit_operations', 'boolean_algebra'])
        self.assertEqual([n.key for n in root.children], list(BRANCHES))
        self.assertEqual([len(n.children) for n in root.children], [4, 6, 8])
        keys = []
        for node in root.children:
            self.assertEqual(node.title, PAGES[node.key].title)
            self.assertEqual(tuple(n.key for n in node.children), BRANCHES[node.key])
            keys.append(node.key)
            for leaf in node.children:
                self.assertFalse(leaf.children)
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                keys.append(leaf.key)
        self.assertEqual(len(set(keys)), 21)
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_shared_overview(self):
        root = binary_prefixes_html(False, False)
        for key, (title, rows) in zip(BRANCHES, BINARY_GROUPS):
            self.assertEqual(PAGES[key].title, title)
            page = new_fact_html(key, True, False)
            for child, row in zip(BRANCHES[key], rows, strict=True):
                lesson = PAGES[child]
                self.assertEqual(lesson.prefix, row)
                self.assertIn(lesson.title, page)
                self.assertIn(row.power[0], page)
                self.assertIn(row.example, root)
                self.assertEqual(lesson.result, (row.example, row.example_tex))
        self.assertEqual(tuple(APPLICATIONS), BRANCHES['binary_practice'])

    def test_exact_powers_and_bits(self):
        prefixes = [v for v in PAGES.values() if v.prefix]
        self.assertEqual(len(prefixes), 10)
        unit = 'B'
        for n, lesson in enumerate(prefixes, 1):
            p = lesson.prefix
            amount = 1024**n
            self.assertEqual(p.target, unit)
            self.assertEqual(p.exponent, 10*n)
            self.assertEqual(int(lesson.formula.plain.split(' = ')[-1][:-2].replace(' ', '')), amount)
            self.assertIn(f'{amount:,}'.replace(',', r'\,'), lesson.formula.tex)
            self.assertEqual(amount*p.amount, p.amount*1024*1024**(n-1))
            page = new_fact_html('binary_'+p.name.lower(), True, False)
            self.assertIn(f'8 {p.symbol}bit = 2^{10*n+3} bit', page)
            unit = p.symbol+'B'

    def test_decimal_comparison(self):
        for n, symbol in enumerate('kMGTPEZYRQ', 1):
            row = [l.prefix for l in PAGES.values() if l.prefix and l.prefix.exponent == 10*n][0]
            key = 'binary_'+row.name.lower()
            page = new_fact_html(key, False, False)
            self.assertIn(f'{row.symbol}B und {symbol}B im Vergleich', page)
            self.assertIn(f'{1000**n:,}'.replace(',', ' ')+' Byte', page)
            expected = (Decimal('1.024')**n - 1)*100
            percent = re.search(r'([=≈]) ([0-9,]+) %', page)
            self.assertIsNotNone(percent)
            self.assertEqual(percent[1], '=' if n == 1 else '≈')
            self.assertEqual(Decimal(percent[2].replace(',', '.')), round(expected, 3))

    def test_exercises(self):
        answers = ['256 Seiten','1 024 KiB','8 Dateien','768 GiB','724 TiB',
                   '2 EiB','64 EiB','1 048 576 EiB','89 Bit','4 Bereiche']
        rows = [k for k, item in PAGES.items() if item.prefix]
        for k, answer in zip(rows, answers, strict=True):
            self.assertIn('Lösung anzeigen', new_fact_html(k, True))
            self.assertIn(answer+'</div>', new_fact_html(k, False, False))

    def test_applications(self):
        self.assertEqual(len(APPLICATIONS), 8)
        answers = {
            'bits': f'{64//8} KiB',
            'steps': f'{3*1024**2:,} KiB'.replace(',', ' '),
            'fraction': f'{11*1024//4:,} KiB'.replace(',', ' '),
            'si': f'{10**12/2**30:.2f} GiB'.replace('.', ','),
            'address': f'{(0xffff+1)//1024} KiB',
            'blocks': f'{((10+3)//4)*4} KiB',
            'rate': f'{12*2**20*8/8_000_000:.6f} s'.replace('.', ','),
            'image': f'{1024*768*32//8//2**20} MiB',
        }
        for key, answer in answers.items():
            row = APPLICATIONS['binary_'+key]
            self.assertIn(answer, row.result.plain)
            self.assertIn(answer.split()[0].replace(',', '{,}'), row.result.tex)

    def test_mathjax(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                html = new_fact_html(key, dark)
                self.assertIn("src='tex-svg-full.js'", html)
                self.assertIn("src='config.js'", html)
                expected = [page.formula.tex, page.step.tex, page.result.tex]
                formulas = [unescape(s) for s in re.findall(r'\\\[(.*?)\\\]', html)]
                self.assertEqual(len(formulas), 6 if page.prefix else 3)
                for expr in expected:
                    self.assertIn(expr, formulas)
                codes = re.findall(r'<code>(.*?)</code>', html)
                self.assertEqual(formulas, list(map(unescape, codes)))
                for t in (page.definition, page.question, page.note):
                    self.assertIn(escape(t), html)

    def test_plain_text(self):
        for key, lesson in PAGES.items():
            with patch('binary_prefix_lessons.mathjax_head', return_value=''):
                missing = new_fact_html(key, True)
            for html in (missing, new_fact_html(key, False, False)):
                for tag in ('<script', '<svg', '<details', r'\[', r'\('):
                    self.assertNotIn(tag, html)
                for expr in (lesson.formula, lesson.step, lesson.result):
                    self.assertIn(escape(expr.plain), html)
                if lesson.prefix:
                    self.assertIn('<b>Lösung</b>', html)

    def test_diagrams(self):
        count = 0
        for key, lesson in PAGES.items():
            html = new_fact_html(key, False)
            if '<svg ' not in html:
                continue
            svg = ElementTree.fromstring(html[html.index('<svg '):html.index('</svg>')+6])
            self.assertEqual(svg.get('viewBox'), '0 0 480 246')
            self.assertEqual(svg.find('{*}title').text, lesson.title)
            if lesson.prefix:
                n = lesson.prefix.exponent//10
                width = float(re.search(r'M94 46 h([\d.]+)', html)[1])
                self.assertAlmostEqual(width/340, (1000/1024)**n, places=5)
            count += 1
        self.assertEqual(count, 18)


if __name__ == '__main__':
    unittest.main()
