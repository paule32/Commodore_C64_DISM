"""Griechisches Alphabet – Inhalt und HTML mit und ohne WebEngine."""
import unittest
from unittest.mock import patch

from greek_alphabet_fact import LETTERS, greek_alphabet_html


class GreekAlphabetTests(unittest.TestCase):
    def test_letters(self):
        upper, lower, names = zip(*LETTERS)
        self.assertEqual(''.join(upper), 'ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ')
        self.assertEqual(''.join(lower), 'αβγδεζηθικλμνξοπρστυφχψω')
        self.assertEqual(' '.join(names),
                         'Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu '
                         'Nu Xi Omicron Pi Rho Sigma Tau Upsilon Phi Chi Psi Omega')

    def test_columns_and_mathjax(self):
        for dark in (True, False):
            html = greek_alphabet_html(dark)
            self.assertIn("src='config.js'", html)
            self.assertIn("src='tex-svg-full.js'", html)
            columns = html.split('<table ')[1:]
            self.assertEqual([col.count('<tr>') for col in columns], [12, 12])
            for i, (upper, lower, name) in enumerate(LETTERS):
                col = columns[i // 12]
                self.assertIn(r'\(\mathrm{' + upper + r'}\)', col)
                self.assertIn(r'\(' + lower + r'\)', col)
                self.assertIn('>' + name + '</td>', col)
            self.assertIn(r'\(σ\) \(ς\)<sup>*</sup>', html)
            self.assertIn(r'Am Wortende schreibt man \(ς\) statt \(σ\)', html)

    def test_plain_text_fallback(self):
        with patch('greek_alphabet_fact.mathjax_head', return_value=''):
            for web in (True, False):
                html = greek_alphabet_html(True, web)
                self.assertEqual(html.count('<tr>'), 24)
                self.assertNotIn('<script', html)
                self.assertNotIn(r'\(', html)
                self.assertIn('σ ς<sup>*</sup>', html)


if __name__ == '__main__':
    unittest.main()
