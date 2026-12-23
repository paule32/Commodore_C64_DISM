import unittest
from itertools import product
from xml.etree import ElementTree
from npu_fact import NPUS, npu_html, npu_svg

class NPUTests(unittest.TestCase):
    def test_tables(self):
        expected = [8,16,8,4,16,8]
        for m,n in zip(NPUS,expected):
            self.assertEqual(len(m.rows()),n)
            self.assertEqual(m.rows()[m.fact(False).selected][-1],m.trace[-1][-1])
        self.assertEqual([r[-1] for r in NPUS[3].rows()],list('0100'))
        self.assertEqual([r[-1] for r in NPUS[4].rows()],['0']+['1']*15)
    def test_render(self):
        for dark,web in product((False,True),repeat=2):
            page=npu_html(dark,web)
            self.assertEqual(page.count('<article>'),6)
            self.assertEqual(page.count('<table '),12)
            for m in NPUS:
                ElementTree.fromstring(npu_svg(m,dark))
                self.assertIn(m.title,page)
