"""Navigation und unabhängige Rechenproben für Stage 827."""
from fractions import Fraction
from html import unescape
import re
import unittest

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from radix_conversions import BASES, BLOCKS, PAGES, ROUTES, SUBTOPICS, TABLES
from radix_facts import BRANCHES


def decode(token, base):
    suffix = str(base).translate(str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉'))
    if not token.endswith(suffix):
        raise ValueError(token)
    raw = token[:-len(suffix)]
    if base != 60:
        return int(raw, base)
    parts = list(map(int, raw.split(':')))
    if not all(0 <= d < 60 for d in parts):
        raise ValueError(raw)
    return sum(d * 60**i for i, d in enumerate(reversed(parts)))


def exact(raw, base):
    integral, _, fractional = raw.partition(',')
    return Fraction(int(integral + fractional, base), base**len(fractional))


class ConversionTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra', 'Mengen', 'Zahlen Systeme',
                      'Umrechnung von Zahlen-Systemen'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key, 'number_conversions')
        self.assertNotIn(node.key, NEW_FACT_PAGES)
        self.assertEqual(tuple(n.key for n in node.children), BRANCHES[node.key])
        self.assertEqual([len(n.children) for n in node.children], [14,14,14,6,6,6,16])
        keys = []
        for parent in node.children:
            self.assertEqual(tuple(n.key for n in parent.children), SUBTOPICS[parent.key])
            overview = new_fact_html(parent.key, True)
            for leaf in parent.children:
                self.assertFalse(leaf.children)
                self.assertIn(leaf.title, overview)
                self.assertEqual(leaf.title, PAGES[leaf.key].title)
                keys.append(leaf.key)
        self.assertCountEqual(keys, list(PAGES))
        self.assertEqual(len(keys), 76)
        self.assertTrue(set(keys) <= set(NEW_FACT_PAGES))

    def test_html(self):
        self.assertEqual((len(TABLES)-len(BLOCKS),len(BLOCKS)), (58,14))
        for key,page in PAGES.items():
            for dark in (True,False):
                with self.subTest(key=key,dark=dark):
                    html = unescape(new_fact_html(key,dark))
                    self.assertIn("src='tex-svg-full.js'",html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]',html),[page.formula,page.example])
                    self.assertEqual('<svg ' in html,key in BLOCKS)
                    plain = unescape(new_fact_html(key,dark,web=False))
                    self.assertNotIn('<script',plain)
                    self.assertIn(page.plain,plain)
                    self.assertIn(page.result,plain)
                    for text in page.title,page.definition,page.question,page.explanation:
                        self.assertTrue(text)
                        self.assertIn(text,html)
                        self.assertIn(text,plain)

    def test_weights_and_horner(self):
        self.assertEqual(set(BASES), {*range(2,10),12,16,20,60})
        for b in BASES:
            k = f'conv_sum_{b}'
            raw,terms,total = PAGES[k].result.split(' = ')
            x = decode(raw,b)
            self.assertEqual(x,decode(total,10))
            rows = TABLES[k][1:]
            self.assertEqual([int(row[2]) for row in rows],list(reversed(range(len(rows)))))
            for char,d,i,w,v in rows:
                self.assertEqual(int(char) if b==60 else int(char,b),int(d))
                self.assertEqual(int(w),b**int(i))
                self.assertEqual(int(v),int(d)*int(w))
            self.assertEqual(sum(int(row[-1]) for row in rows),x)
            self.assertEqual(sum(int(a)*int(w) for a,w in re.findall(r'(\d+) · (\d+)',terms)),x)
            v = 0
            h = f'conv_horner_{b}'
            for char,old,calc,new in TABLES[h][1:]:
                self.assertEqual(v,int(old))
                v = v*b+(int(char) if b==60 else int(char,b))
                self.assertEqual(v,int(new))
            self.assertEqual(v,x)
            self.assertTrue(PAGES[h].result.endswith(f'{raw} = {total}'))

    def check_remainders(self,key,x,b,target):
        rows = TABLES[key][1:]
        n = x
        for value,divisor,q,r,symbol in rows:
            self.assertEqual((n,b),(int(value),int(divisor)))
            self.assertEqual(divmod(n,b),(int(q),int(r)))
            self.assertEqual(int(r),int(symbol) if b==60 else int(symbol,b))
            n = int(q)
        self.assertEqual(n,0)
        output = (':' if b==60 else '').join(row[-1] for row in reversed(rows))
        self.assertEqual(output,target.rstrip('₀₁₂₃₄₅₆₇₈₉'))
        self.assertEqual(decode(target,b),x)

    def test_rest_division(self):
        for b in BASES:
            k = f'conv_rest_{b}'
            n,raw = PAGES[k].result.split(',  ')[-1].split(' = ')
            self.check_remainders(k,decode(n,10),b,raw)
            self.assertTrue(PAGES[f'conv_sum_{b}'].result.startswith(raw+' = '))
        self.check_remainders('conv_exact_power',4096,16,'1000₁₆')
        self.assertIn('00000000₂',PAGES['conv_zero'].result)
        self.assertIn(str(int('1A5',11))+'₁₀',PAGES['conv_invalid'].result)
        with self.assertRaises(ValueError):
            int('1A5',10)

    def test_round_trips(self):
        self.assertEqual({a for a,b in ROUTES},set(BASES))
        for a,b in ROUTES:
            k = f'conv_via_{a}_{b}'
            src,terms,decimal,dst = PAGES[k].result.split(' = ')
            x = decode(src,a)
            self.assertEqual(decode(decimal,10),x)
            self.assertEqual(sum(int(d)*int(w) for d,w in re.findall(r'(\d+) · (\d+)',terms)),x)
            self.check_remainders(k,x,b,dst)
            reverse = PAGES[f'conv_via_{b}_{a}'].result.split(' = ')
            self.assertEqual((reverse[0],reverse[-1]),(dst,src))
        self.assertEqual(int('210112',3),int('715',9))
        for ternary,_,digit in TABLES['conv_direct'][1:]:
            self.assertEqual(int(ternary,3),int(digit))

    def test_bit_groups(self):
        expected = {
            '2_16':0b10111100,'16_2':0xA07,'hex_pad':0b101101,
            'hex_byte':1024,'hex_signed':(-37)&255,
            '2_8':0b110101001,'8_2':0o407,'oct_pad':0b1010110,
            'oct_byte':255,'oct_rights':0o754,'8_16':0o5724,'16_8':0x9E3,
            'twelve':4095,'internal_zero':0xF01,
        }
        self.assertEqual(set(BLOCKS),{'conv_'+name for name in expected})
        for name,value in expected.items():
            key = 'conv_'+name
            groups = BLOCKS[key]
            self.assertEqual(int(''.join(bits for bits,_ in groups),2),value)
            for bits,label in groups:
                self.assertEqual(int(bits,2),int(label,2**len(bits)))
            self.assertIn(''.join(label for _,label in groups),PAGES[key].result)
        self.assertEqual(0o5724,0xBD4)
        self.assertEqual(0xF1,0o361)

    def test_fractions(self):
        for key,a,b,base in [('hex_point','101,10111','5,B8',16),
                             ('oct_point','11,1011','3,54',8),
                             ('regroup_point','111,011100','7,7',16)]:
            self.assertEqual(exact(a,2),exact(b,base))
            self.assertIn(b,PAGES['conv_'+key].result)
        self.assertEqual(exact('7,34',8),exact('7,7',16))
        self.assertEqual(exact('2,A8',16),Fraction('2.65625'))
        self.assertEqual(exact('3,24',8),Fraction('3.3125'))
        self.assertEqual(exact('23,34',5),Fraction('13.76'))
        self.assertEqual(0x1203,18*256+3)
        for start,_,digit,end in TABLES['conv_mixed'][1:]:
            self.assertEqual(5*Fraction(start.replace(',','.')),
                             int(digit)+Fraction(end.replace(',','.')))

    def test_period_and_rounding(self):
        r,bits = 1,''
        for _,twice,bit,rest in TABLES['conv_period'][1:]:
            self.assertEqual(int(twice),2*r)
            self.assertEqual(divmod(2*r,10),(int(bit),int(rest)))
            bits += bit
            r = int(rest)
        self.assertEqual((r,bits),(2,'00011'))
        self.assertEqual(Fraction(int(bits[1:],2),2*(2**4-1)),Fraction(1,10))
        for _,raw,decimal,error in TABLES['conv_round'][1:]:
            x = exact(raw,2)
            self.assertEqual(x,Fraction(decimal.replace(',','.')))
            self.assertEqual(abs(x-Fraction(1,10)),Fraction(error.replace(',','.')))


if __name__ == '__main__':
    unittest.main()
