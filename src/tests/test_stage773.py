import unittest
from fractions import Fraction
from agent_0002_units import UNITS, convert, answer_conversion
class Units(unittest.TestCase):
    def test_count(self): self.assertEqual(len(UNITS),100)
    def test_roundtrip(self):
        for a,(g,*_) in UNITS.items():
            for b,(h,*_) in UNITS.items():
                if g==h:self.assertEqual(convert(convert(17,a,b),b,a),17)
    def test_examples(self):
        for q,expected in [('100 cm nach m','100 cm = 1 m'),('Wie viele m sind 100 cm?','100 cm = 1 m'),('Rechne 36 km/h in m/s um','36 km/h = 10 m/s'),('32 °F in °C','32 °F = 0 °C'),('1 MiB in B','1 MiB = 1048576 B'),('1 nm in m','1 nm = 0,000000001 m')]:
            self.assertEqual(answer_conversion(q).answers[0],expected)
    def test_invalid(self):
        self.assertEqual(answer_conversion('1 kg in m').mode,'berechnungsfehler')
        self.assertIsNone(answer_conversion('Was ist ein Würfel?'))
        with self.assertRaises(ValueError):convert(1,'MB','Mb')
if __name__=='__main__':unittest.main()
