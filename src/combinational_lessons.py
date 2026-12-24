"""Stage 842: Fachseiten für kombinatorische Schaltungen."""
from html import escape
from typing import NamedTuple
from digital_facts import digital_facts_html
from agent_0002_mathjax import mathjax_head
from multiplexers_fact import MULTIPLEXERS, multiplexers_html
from demultiplexers_fact import DEMULTIPLEXERS, demultiplexers_html
from encoders_fact import ENCODERS, encoders_html
from decoders_fact import DECODERS, decoders_html
from adders_fact import ADDERS, adders_html

class Page(NamedTuple):
    name: str
    item: object
    rule: str
    example: str

PAGES = {}
BRANCHES = {}
OVERVIEWS = {}
def register(root, items, overview, formulas):
    assert len(items) == len(formulas)
    OVERVIEWS[root] = overview
    BRANCHES[root] = tuple(f'{root}_lesson_{i}' for i in range(len(items)))
    for key, item, (rule, example) in zip(BRANCHES[root], items, formulas):
        PAGES[key] = Page(item.title, item, rule, example)

register('multiplexers', MULTIPLEXERS, multiplexers_html, [
(r'Y=\overline S D_0\lor SD_1',r'S=1,D_0=0,D_1=1\Rightarrow Y=1'),
(r'Y=\bar S_1\bar S_0D_0\lor\bar S_1S_0D_1\lor S_1\bar S_0D_2\lor S_1S_0D_3',r'S=10_2\Rightarrow Y=D_2=1'),
(r'Y=D_{4S_2+2S_1+S_0}',r'S=101_2\Rightarrow Y=D_5=0'),
(r'Y=D_{8S_3+4S_2+2S_1+S_0}',r'S=1101_2\Rightarrow Y=D_{13}=1'),
(r'Y=E\land D_{2S_1+S_0}',r'E=0,S=11_2\Rightarrow Y=0'),
(r'Y_j=\bar S D_{0,j}\lor SD_{1,j},\quad j=0,\ldots,3',r'S=0\Rightarrow Y=1010_2')])
register('demultiplexers', DEMULTIPLEXERS, demultiplexers_html, [
(r'Y_0=D\bar S,\quad Y_1=DS',r'D=1,S=1\Rightarrow(Y_1,Y_0)=(1,0)'),
(r'Y_i=D\land[i=2S_1+S_0]',r'D=1,S=10_2\Rightarrow Y=0100_2'),
(r'Y_i=D\land[i=4S_2+2S_1+S_0]',r'D=1,S=101_2\Rightarrow Y=00100000_2'),
(r'Y_i=D\land[i=8S_3+4S_2+2S_1+S_0]',r'D=1,S=1101_2\Rightarrow Y=2^{13}=8192'),
(r'Y_i=E\land D\land[i=S]',r'E=0,D=1,S=3\Rightarrow Y=0000_2'),
(r'Y_{i,j}=D_j\land[i=S]',r'D=1010_2,S=0\Rightarrow(Y_0,Y_1)=(1010_2,0000_2)')])
register('encoders', ENCODERS, encoders_html, [
(r'Y=D_1,\quad D_0+D_1=1',r'D_1=1,D_0=0\Rightarrow Y=1'),
(r'Y_1=D_2\lor D_3,\quad Y_0=D_1\lor D_3',r'D_2=1\Rightarrow Y=10_2'),
(r'Y_j=\bigvee_{i:\,\operatorname{bit}_j(i)=1}D_i',r'D_5=1\Rightarrow Y=101_2'),
(r'Y=\sum_{i=0}^{15}iD_i,\quad\sum_iD_i=1',r'D_{13}=1\Rightarrow Y=1101_2'),
(r'Y=\sum_{i=0}^{9}iD_i,\quad\sum_iD_i=1',r'D_7=1\Rightarrow Y=0111_2'),
(r'G=i\oplus\lfloor i/2\rfloor',r'5\oplus2=7=111_2'),
(r'Y=\max\{i:D_i=1\},\quad V=\bigvee_iD_i',r'D_1=D_3=1\Rightarrow Y=11_2'),
(r'Y=\max\{i:D_i=1\},\quad V=\bigvee_iD_i',r'D_0=D_2=D_6=1\Rightarrow Y=110_2')])
register('decoders', DECODERS, decoders_html, [
(r'Y_0=\bar D,\quad Y_1=D',r'D=1\Rightarrow Y=10_2'),
(r'Y_i=[i=2D_1+D_0]',r'D=10_2\Rightarrow Y=0100_2'),
(r'Y_i=[i=4D_2+2D_1+D_0]',r'D=101_2\Rightarrow Y=00100000_2'),
(r'Y_i=[i=D]',r'D=13\Rightarrow Y=2^{13}=8192'),
(r'Y_i=[D=i],\quad 0\leq i\leq9',r'D=7\Rightarrow Y_7=1'),
(r'Y_j=[j\in L(D)],\quad L(5)=\{a,c,d,f,g\}',r'D=0101_2\Rightarrow abcdefg=1011011_2'),
(r'B_2=G_2,\quad B_i=B_{i+1}\oplus G_i',r'G=111_2\Rightarrow B=101_2'),
(r'Y_i=E\land[i=D]',r'E=0,D=3\Rightarrow Y=0000_2'),
(r'Y_i=\neg[i=D]',r'D=5\Rightarrow Y=11011111_2')])
register('adders', ADDERS, adders_html, [
(r'S=A\oplus B,\quad C=AB',r'1+1=10_2'),
(r'S=A\oplus B\oplus C_{in},\quad C_{out}=AB\lor C_{in}(A\oplus B)',r'1+1+1=11_2'),
(r'A+B=2^2C_{out}+S',r'11_2+10_2=101_2'),
(r'C_{i+1}=A_iB_i\lor(A_i\oplus B_i)C_i',r'1111_2+0001_2=10000_2'),
(r'P_i=A_i\oplus B_i,\ G_i=A_iB_i,\quad C_2=G_1\lor P_1G_0\lor P_1P_0C_0',r'1111_2+0001_2=10000_2'),
(r'S_i=A_i\oplus B_i\oplus C_i,\quad C_{i+1}=A_iB_i\lor(A_i\oplus B_i)C_i',r'1011_2+0110_2=10001_2'),
(r'T=A+B+C_{in},\quad U=T+6[T>9]',r'7+5=12,\quad 12+6=18=10010_2')])

def lesson_body(key, tex=False):
    p=PAGES[key]
    def eq(s):
        return '<p>'+ (r'\['+escape(s)+r'\]' if tex else '<code>'+escape(s)+'</code>')+'</p>'
    return ('<h2>Definition</h2><p>'+escape(p.item.meaning)+'</p><h2>Mathematische Formel</h2>'+eq(p.rule)+
            '<p>Eine Bedingung in eckigen Klammern ergibt 1, wenn sie wahr ist, sonst 0. Bei Encodern ohne Priorität gilt genau ein aktiver Eingang; bei Prioritätsencodern ist der Code nur bei V=1 gültig.</p>'+
            '<h2>Beispiel</h2><p>'+escape(p.item.example)+'</p>'+eq(p.example))

def combinational_html(key,dark,web=True):
    p=PAGES[key]
    scripts=mathjax_head() if web else ''
    return digital_facts_html(p.name,lambda formula:lesson_body(key,bool(scripts)),[p.item.fact(dark)],dark,web,scripts)

def overview_html(root,dark,web=True):
    catalog='<h2>Unterthemen</h2><ul>'+''.join('<li>'+escape(PAGES[k].name)+'</li>' for k in BRANCHES[root])+'</ul>'
    return OVERVIEWS[root](dark,web).replace('</main>',catalog+'</main>')
