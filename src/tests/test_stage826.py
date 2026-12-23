"""Rechenproben und Navigation für die Verfahrensseiten aus Stage 826."""
from fractions import Fraction
from html import unescape
import re
import unittest

from knowledge_tree import NEW_FACT_PAGES, build_knowledge_tree, new_fact_html
from radix_arithmetic import BLOCKS, EXERCISES, OPERATIONS, PAGES, SUBTOPICS, TABLES
from radix_facts import BRANCHES


def decode(token, base):
    suffix = str(base).translate(str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉'))
    if not token.endswith(suffix):
        raise ValueError(token)
    raw = token[:-len(suffix)]
    if base != 60:
        return int(raw,base)
    value = 0
    for part in raw.split(':'):
        if not 0 <= int(part) < 60:
            raise ValueError(raw)
        value = 60*value + int(part)
    return value


def digit(s, base):
    return int(s) if base==60 else int(s,base)


def block(key):
    return ''.join(bits for bits,_ in BLOCKS['calc_'+key])


class ArithmeticTests(unittest.TestCase):
    def test_tree(self):
        node = build_knowledge_tree({}, ())
        for title in ('Mathematik', 'Algebra', 'Mengen', 'Zahlen Systeme',
                      'Rechnen mit Zahlen-Systemen'):
            node = next(n for n in node.children if n.title == title)
        self.assertEqual(node.key,'number_arithmetic')
        self.assertNotIn(node.key,NEW_FACT_PAGES)
        self.assertEqual(tuple(n.key for n in node.children),BRANCHES[node.key])
        self.assertEqual([len(n.children) for n in node.children],[17,17,17,17,6,6])
        keys = []
        for n in node.children:
            self.assertEqual(tuple(k.key for k in n.children),SUBTOPICS[n.key])
            overview = new_fact_html(n.key,True)
            for k in n.children:
                self.assertEqual(k.title,PAGES[k.key].title)
                self.assertIn(k.title, overview)
                self.assertFalse(k.children)
                keys.append(k.key)
        self.assertEqual(len(keys),80)
        self.assertCountEqual(keys, list(PAGES))
        self.assertTrue(set(keys) <= set(NEW_FACT_PAGES))
        self.assertEqual(set(EXERCISES), {*range(2,11),12,16,20,60})

    def test_lesson_modes(self):
        for key,page in PAGES.items():
            for dark in (True,False):
                with self.subTest(key=key,dark=dark):
                    html = unescape(new_fact_html(key,dark))
                    self.assertIn("src='tex-svg-full.js'",html)
                    self.assertEqual(re.findall(r'\\\[(.*?)\\\]',html),[page.formula,page.example])
                    plain = unescape(new_fact_html(key,dark,web=False))
                    for s in page.title,page.definition,page.question,page.explanation:
                        self.assertTrue(s)
                        self.assertIn(s,html)
                        self.assertIn(s,plain)
                    self.assertIn(page.plain,plain)
                    self.assertIn(page.result,plain)
                    self.assertNotIn('<script',plain)
                    self.assertEqual('<svg ' in html,key in BLOCKS)
                    self.assertEqual(plain.count('<tr>'),len(TABLES.get(key,())))
        self.assertEqual((len(TABLES),len(BLOCKS)), (65,6))

    def test_carries_and_borrows(self):
        for base,ex in EXERCISES.items():
            for op,x,y,z in [('add',ex.a,ex.b,ex.a+ex.b),('sub',ex.a+ex.b,ex.b,ex.a)]:
                key = f'radix_{op}_base_{base}'
                tokens = PAGES[key].result.split(',  ')[0].split()
                self.assertEqual([decode(t,base) for t in tokens[::2]],[x,y,z])
                carry = 0
                total = 0
                for index,calc,s,c in TABLES[key][1:]:
                    weight = base**int(index)
                    a,b = x//weight%base,y//weight%base
                    t = a+b+carry if op=='add' else a-b-carry
                    carry = int(t>=base) if op=='add' else int(t<0)
                    self.assertEqual((digit(s,base),int(c)),(t%base,carry))
                    self.assertEqual(int(calc.split(' = ')[1]), t if op=='add' else t%base)
                    total += digit(s,base)*weight
                self.assertEqual((total,carry),(z,0))

    def test_products(self):
        for base,ex in EXERCISES.items():
            key = f'radix_mul_base_{base}'
            total = 0
            for pos,f,initial,part in TABLES[key][1:]:
                weight = base**int(pos)
                factor = ex.multiplier//weight%base
                self.assertEqual(digit(f,base),factor)
                self.assertEqual(decode(initial,base),ex.multiplicand*factor)
                self.assertEqual(decode(part,base),ex.multiplicand*factor*weight)
                total += decode(part,base)
            self.assertEqual(total,ex.multiplier*ex.multiplicand)
            self.assertEqual(decode(PAGES[key].result.split(' = ')[-1],base),total)

    def test_divisions(self):
        for base,ex in EXERCISES.items():
            key = f'radix_div_base_{base}'
            x = q = r = 0
            for s,expr,out,rest in TABLES[key][1:]:
                d = digit(s,base)
                x = x*base+d
                t = r*base+d
                self.assertEqual(int(expr.split(' = ')[-1]),t)
                v,r = divmod(t,ex.multiplier)
                self.assertEqual((digit(out,base),int(rest)),(v,r))
                q = q*base+v
            self.assertEqual((q,r),(ex.multiplicand,ex.remainder))
            self.assertEqual(x,q*ex.multiplier+r)
            tokens = PAGES[key].result.split(',  ')[0].split()
            self.assertEqual([decode(t,base) for t in tokens[::2]],[x,q,ex.multiplier,r])

    def test_multi_addition(self):
        for key,expected in [('calc_chain',0b1111+1),('calc_many',4*0b11)]:
            out = ''
            for _,calc,bit,carry in TABLES[key][1:]:
                self.assertEqual(divmod(int(calc.split(' = ')[-1]),2),(int(carry),int(bit)))
                out = bit+out
            self.assertEqual(int(out,2),expected)
            self.assertIn(f'= {out}₂',PAGES[key].result)
        for _,binary,octal,decimal,hexadecimal in TABLES['calc_add_bases'][1:]:
            self.assertEqual({int(binary,2),int(octal,8),int(hexadecimal,16)}, {int(decimal)})

    def test_fractions(self):
        for key,value,expected in [
            ('add_point',Fraction(11,4)+Fraction(3,2),'100,01'),
            ('sub_point',2-Fraction(3,4),'1,01'),
            ('mul_point',Fraction(3,2)*Fraction(3,4),'1,001'),
            ('div_point',Fraction(9,4)/Fraction(3,2),'1,1'),
        ]:
            a,b = expected.split(',')
            self.assertEqual(value,Fraction(int(a+b,2),2**len(b)))
            self.assertTrue(PAGES['calc_'+key].result.endswith(expected+'₂'))
        r = 1
        period = ''
        for _,t,d,rest in TABLES['calc_period'][1:]:
            self.assertEqual(2*r,int(t))
            self.assertEqual(divmod(int(t),5),(int(d),int(rest)))
            period += d
            r = int(rest)
        self.assertEqual((r,period),(1,'0011'))
        self.assertEqual(Fraction(int(period,2),2**len(period)-1),Fraction(1,5))

    def test_shifts(self):
        self.assertEqual(int(block('complement'),2),6+(16-3))
        self.assertEqual(int(block('left'),2),0b10110110<<1)
        self.assertEqual(int(block('logical'),2),0b11110011>>2)
        self.assertEqual(int(block('arithmetic'),2)-256,-13>>2)
        for key,x in [('mod',0b110101),('right',0o735)]:
            a,b = BLOCKS['calc_'+key]
            self.assertEqual((int(a[0],2),int(b[0],2)),divmod(x,8))
        shifted = [int(s,2) for _,s,_ in TABLES['calc_shift_add'][1:]]
        self.assertEqual(shifted,[13<<3,13<<1,13*10])

    def test_hexadecimal(self):
        self.assertIn(f'= {0xF8+0x2D:X}₁₆',PAGES['calc_hex_carry'].result)
        self.assertTrue(PAGES['calc_hex_sub'].result.endswith(f'= {0x93-0x4E:X}₁₆'))
        self.assertIn(f'= {0x1C*0x12:X}₁₆',PAGES['calc_hex_mul'].result)
        q,r = divmod(0x2AF,0xC)
        self.assertIn(f'{q:X}₁₆ · C₁₆ + {r}₁₆',PAGES['calc_hex_div'].result)
        self.assertIn(f'{0x400+40*7+12:04X}₁₆',PAGES['calc_hex_offset'].result)
        self.assertIn(f'\u0024{0xD800+40*7+12:X}',PAGES['calc_hex_offset'].explanation)
        result = bytes(int(row[2],16) for row in TABLES['calc_hex_word'][1:])
        self.assertEqual(int.from_bytes(result,'little'),0x12F0+0x031B)


if __name__ == '__main__':
    unittest.main()
