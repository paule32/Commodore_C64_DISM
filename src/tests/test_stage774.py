import unittest
from agent_0002_mathjax import answer_html, mathjax_head, MATHJAX_DIR
from agent_0002_training import TrainingStore, default_weight, tokens
from tempfile import TemporaryDirectory

class MathJaxTests(unittest.TestCase):
    def test_markup(self):
        self.assertEqual(answer_html(r'A<br>B <b>Text</b> \(\frac{1}{2}\)'), r'A<br>B <b>Text</b> \(\frac{1}{2}\)')
        self.assertEqual(answer_html('<script>alert(1)</script><br onclick="x">'), '&lt;script&gt;alert(1)&lt;/script&gt;&lt;br onclick=&quot;x&quot;&gt;')
    def test_assets(self):
        self.assertGreater((MATHJAX_DIR/'tex-svg-full.js').stat().st_size, 1000000)
        self.assertIn('tex-svg-full.js', mathjax_head())
        self.assertIn('config.js', mathjax_head())
    def test_storage(self):
        with TemporaryDirectory() as d:
            store = TrainingStore(d)
            q = 'Was ist Mathematik?'
            a = r'Formel:<br>\(\frac{1}{2}\)' + '\n<b>Text</b>'
            store.train('mathe', q, a, ['1'] * len(tokens(q)))
            self.assertEqual(store.answer('mathe', q), (a,))

if __name__ == '__main__': unittest.main()
