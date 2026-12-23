"""Navigation und unabhängige Gegenrechnungen für die Zinsbeispiele."""
from decimal import Decimal
from html import unescape
from math import ceil, exp, log, sqrt
import re
import unittest
from unittest.mock import patch

from interest_facts import BRANCHES, PAGES, TABLES
from knowledge_tree import build_knowledge_tree, new_fact_html, NEW_FACT_PAGES


def amount(text):
    return Decimal(text.replace(' ', '').replace('€', '').replace(',', '.'))


class InterestTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra', 'Zinsrechnung'):
            node = next(child for child in node.children if child.title == title)
        self.assertEqual(node.key, 'interest_calculation')
        self.assertNotIn(node.key, NEW_FACT_PAGES)
        self.assertEqual([x.key for x in node.children], list(BRANCHES))
        keys = []
        for branch in node.children:
            keys.append(branch.key)
            self.assertEqual(branch.title, PAGES[branch.key].title)
            self.assertEqual(tuple(n.key for n in branch.children), BRANCHES[branch.key])
            for leaf in branch.children:
                self.assertFalse(leaf.children)
                keys.append(leaf.key)
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                self.assertIn(leaf.title, new_fact_html(branch.key, False))
        self.assertEqual((len(BRANCHES), len(keys), len(set(keys))), (6, 40, 40))
        self.assertEqual(set(keys), set(PAGES))
        self.assertTrue(set(keys).issubset(NEW_FACT_PAGES))

    def test_mathjax(self):
        for key, page in PAGES.items():
            for dark in (True, False):
                with self.subTest(key=key, dark=dark):
                    html = new_fact_html(key, dark)
                    self.assertIn("src='config.js'", html)
                    self.assertIn("src='tex-svg-full.js'", html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]', unescape(html)),
                                     [page.formula, page.example])
                    for label in ('Definition', 'Mathematische Formel', 'Beispiel'):
                        self.assertIn('<h2>' + label + '</h2>', html)
                    for text in page.title, page.definition, page.question, page.explanation:
                        self.assertTrue(text)
                        self.assertIn(text, unescape(html))

    def test_text_rendering(self):
        for key, page in PAGES.items():
            with patch('interest_facts.mathjax_head', return_value=''):
                missing = new_fact_html(key, False)
            for html in (missing, new_fact_html(key, True, web=False)):
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\[', html)
                for text in page.plain, page.result:
                    self.assertIn(text, unescape(html))
                self.assertEqual(html.count('<tr>'), len(TABLES.get(key, ())))

    def check_result(self, topic, number, precision=2):
        """Vergleicht den Endwert in der TeX- und in der Textfassung."""
        page = PAGES['int_' + topic]
        expected = Decimal(f'{number:.{precision}f}')
        for expression in (page.result, page.example):
            normalized = expression.replace(r'\,', '').replace(' ', '').replace('{,}', ',')
            last = re.split(r'=|≈|\\approx', normalized)[-1]
            self.assertEqual(amount(re.match(r'[\d,]+', last).group()), expected, topic)

    def test_basics_and_simple(self):
        for topic, value in {
            'basics': 2000*.05, 'principal': 824-800, 'rate': 24/800*100,
            'factor': 1200*1.025, 'period': 18/3, 'points': (3/2-1)*100,
            'simple': 2000+3*100, 'year': 2400*.03, 'month': 72/12*5,
            'day': 72/360*45, 'find_principal': 50/.04*2,
            'find_rate': 2*50/2500*100, 'find_time': 12*50/(2500*.04)
        }.items():
            self.check_result(topic, value)
        self.assertIn('8,88 €', PAGES['int_day'].explanation)
        self.assertAlmostEqual(round(72/365*45, 2), 8.88)

    def test_compounding(self):
        balance = Decimal('2000')
        for year, simple, compound, delta in TABLES['int_compound'][1:]:
            self.assertEqual(amount(simple), 2000 + int(year)*100)
            self.assertEqual(amount(compound), balance)
            self.assertEqual(amount(delta), balance - amount(simple))
            balance *= Decimal('1.05')
        self.check_result('compound', 2100*.05)
        self.check_result('future', 2000*1.05**3)
        self.check_result('present', 2315.25/1.05**3)
        self.check_result('growth_rate', ((2315.25/2000)**(1/3)-1)*100)
        self.check_result('duration', log(2315.25/2000, 1.05))
        self.check_result('double', ceil(log(2, 1.05)))
        self.check_result('variable', 1000*1.02*1.04)

    def test_periods(self):
        self.check_result('conventions', 2*12)
        self.check_result('subannual', 1000*1.01**4)
        self.check_result('effective', (1.01**4-1)*100, 6)
        self.check_result('equivalent', (sqrt(1.0404)-1)*100)
        self.check_result('mixed', 4000*1.05**2*1.025)
        self.check_result('continuous', 1000*exp(.05))
        self.check_result('real', (1.04/1.02-1)*100)

    def test_savings(self):
        def simulate(start, payment, due=False):
            balance = start
            for _ in range(3):
                if due:
                    balance += payment
                balance *= 1.04
                if not due:
                    balance += payment
            return balance
        self.check_result('savings', 500*1.04+100)
        self.check_result('arrears', simulate(0, 100))
        self.check_result('advance', simulate(0, 100, True))
        self.check_result('target', 624.32/simulate(0, 1))
        self.check_result('deposit', simulate(500, 100))
        self.check_result('pension', (108.16/1.04+108.16)/1.04)
        for k, row in enumerate(TABLES['int_advance'][1:4]):
            for j in (1, 2):
                self.assertEqual(amount(row[j]), round(Decimal(100)*Decimal('1.04')**(1+j-k), 2))
        for j in (1, 2):
            self.assertEqual(sum(amount(r[j]) for r in TABLES['int_advance'][1:4]),
                             amount(TABLES['int_advance'][4][j]))

    def test_amortization(self):
        balance = Decimal('2050')
        interest = Decimal(0)
        for row in TABLES['int_schedule'][1:]:
            start, charge, payment, repaid, end = map(amount, row[1:])
            self.assertEqual(start, balance)
            self.assertEqual(charge, start*Decimal('0.05'))
            self.assertEqual(payment, Decimal('1102.50'))
            self.assertEqual(payment, charge+repaid)
            interest += charge
            balance -= repaid
            self.assertEqual(end, balance)
        self.assertEqual(balance, 0)
        self.check_result('loans', 1102.50-2050*.05)
        self.check_result('payment', 2050*.05/(1-1.05**-2))
        self.check_result('balance', 2050*1.05-1102.5)
        self.check_result('schedule', 1102.5-1050*.05)
        self.check_result('fixed', 1000+1000*.05)
        self.check_result('bullet', 2000*1.05)
        self.check_result('cost', interest)


if __name__ == '__main__':
    unittest.main()
