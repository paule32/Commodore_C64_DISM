"""Stage 843: mathematische Vertiefung der vorhandenen Digitaltechnikmodelle."""
from html import escape
from importlib import import_module
from typing import NamedTuple
from digital_facts import digital_facts_html
from agent_0002_mathjax import mathjax_head

class Page(NamedTuple):
    name: str
    item: object
    rule: str
    example: str

PAGES = {}
BRANCHES = {}
OVERVIEWS = {}

def register(root, collection, formulas):
    module = import_module(root + '_fact')
    items = getattr(module, collection)
    assert len(items) == len(formulas)
    OVERVIEWS[root] = getattr(module, root + '_html')
    BRANCHES[root] = tuple(f'{root}_lesson_{i}' for i in range(len(items)))
    for key, item, (rule, example) in zip(BRANCHES[root], items, formulas):
        PAGES[key] = Page(item.title, item, rule, example)

register('subtractors','SUBTRACTORS',[
(r'D=A\oplus B,\quad L=\bar A B',r'0-1=1-2=-1'),
(r'D=A\oplus B\oplus L_i,\quad L_o=\bar A B\lor\overline{(A\oplus B)}L_i',r'0-1-1=0-2=-2'),
(r'A-B=D-2^2L_o',r'10_2-01_2=01_2'),
(r'L_{i+1}=\bar A_iB_i\lor\overline{(A_i\oplus B_i)}L_i',r'1000_2-0001_2=0111_2'),
(r'G_i=\bar A_iB_i,\ P_i=\overline{A_i\oplus B_i},\ L_2=G_1\lor P_1G_0\lor P_1P_0L_0',r'8-1=7'),
(r'D_i=A_i\oplus B_i\oplus L_i,\quad A-B=D-2^nL_n',r'5-7=14-16=-2'),
(r'T=A-B-L_i,\quad D=T+10[T<0]',r'3-7+10=6,\quad23-7=16')])
register('multipliers','MULTIPLIERS',[
(r'P=A\land B',r'1\cdot1=1'),
(r'P=A b_0+2A b_1',r'3\cdot3=3+6=9'),
(r'B=b_0-2b_1,\quad P=A(b_0-2b_1)',r'(-2)(-1)=-2+4=2'),
(r'5A=(A\ll2)+A',r'5\cdot6=24+6=30'),
(r'P=\sum_{i=0}^{3}\sum_{j=0}^{3}a_i b_j2^{i+j}',r'13\cdot11=13+26+104=143'),
(r'S_0=0,\quad S_{i+1}=S_i+2^i A b_i',r'0\to13\to39\to39\to143'),
(r'P=A\sum_{i=0}^{n-1}(b_{i-1}-b_i)2^i,\quad b_{-1}=0',r'5(-3)=-5+10-20=-15')])
register('dividers','DIVIDERS',[
(r'A=BQ+R,\quad B=1',r'1=1\cdot1+0'),
(r'Q=\lfloor A/B\rfloor,\quad R=A-BQ,\ B>0',r'3=2\cdot1+1'),
(r'Q=\lfloor A/4\rfloor,\quad R=A\bmod4',r'13=4\cdot3+1'),
(r'R_0=A,\quad R_{k+1}=R_k-B\ (R_k\ge B)',r'13\to10\to7\to4\to1'),
(r'T=2R+a_i-B,\quad q_i=[T\ge0],\quad R=T+B[ T<0]',r'13=3\cdot4+1'),
(r'R_{i+1}=2R_i+a_i+\begin{cases}-B&R_i\ge0\\B&R_i<0\end{cases}',r'-2\to0\to-3\to-2\to1'),
(r'Q=\operatorname{trunc}(A/B),\quad R=A-BQ',r'-7=3(-2)-1')])
register('comparators','COMPARATORS',[
(r'E=\overline{A\oplus B}',r'E(1,1)=1'),
(r'U=A\oplus B',r'U(1,0)=1'),
(r'L=\bar A B,\ E=\overline{A\oplus B},\ G=A\bar B',r'(L,E,G)(0,1)=(1,0,0)'),
(r'G=g_1\lor e_1g_0,\quad g_i=a_i\bar b_i,\ e_i=\overline{a_i\oplus b_i}',r'11_2>10_2'),
(r'W=[L\le A\le H]',r'[3\le9\le9]=1'),
(r'E=\bigwedge_{i=0}^{3}\overline{a_i\oplus b_i}',r'1011_2\oplus1001_2=0010_2'),
(r'G=\bigvee_{i=0}^{3}(a_i\bar b_i\land\bigwedge_{j=i+1}^{3}e_j),\quad e_j=[a_j=b_j]',r'13>5'),
(r'v(A)=-8a_3+\sum_{i=0}^{2}2^ia_i',r'v(1101_2)=-3<5'),
(r'G=G_H\lor E_HG_L,\quad E=E_HE_L',r'1010_2>1001_2')])
register('alu','ALUS',[
(r'F=A\land B,\quad Z=[F=0]',r'1\land0=0,\ Z=1'),
(r'F=(A-B)\bmod 2^2,\quad C=[A\ge B]',r'(1-3)\bmod4=2'),
(r'F=(A+B)\bmod16,\quad V=\overline{a_3\oplus b_3}(a_3\oplus f_3)',r'0111_2+0001_2=1000_2,\ V=1'),
(r'F=A\oplus B',r'\mathtt{A5}_{16}\oplus\mathtt{0F}_{16}=\mathtt{AA}_{16}'),
(r'F=2A\bmod2^{16},\quad C=a_{15}',r'2\cdot32769\bmod65536=2'),
(r'F=(A+B)\bmod2^{32},\quad C=[A+B\ge2^{32}]',r'(2^{32}-1)+1=2^{32},\ F=0')])
register('fpu','FPUS',[
(r'x=(-1)^s2^{e-15}(1+f/2^{10})\quad(0<e<31)',r'1.5+0.5=2=2^{16-15}'),
(r'x=(-1)^s2^{e-127}(1+f/2^7)\quad(0<e<255)',r'\operatorname{RN}_{even}(257)=256'),
(r'x=(-1)^s2^{e-127}(1+f/2^{23})\quad(0<e<255)',r'\operatorname{RN}_{32}(1/3)=11184811/33554432'),
(r'x=(-1)^s2^{e-1023}(1+f/2^{52})\quad(0<e<2047)',r'\operatorname{RN}_{64}(\sqrt2)\approx1.4142135623730951'),
(r'x=(-1)^s2^{e-16383}(1+f/2^{112})\quad(0<e<32767)',r'1.5-2=-0.5=-2^{-1}')])
register('cpu','CPUS',[
(r'A\gets(A+I)\bmod16,\quad Z=[A=0]',r'(14+2)\bmod16=0'),
(r'A\gets(A+M[40])\bmod256',r'5+12=17'),
(r'(\ldots,a,b)\xrightarrow{SUB}(\ldots,(a-b)\bmod2^{16})',r'(7,3)\to(4)\to(4,4)\to(8)'),
(r'R_0\gets(R_0-R_1)\bmod2^{32}',r'10-6=4'),
(r'R\gets((2R)\bmod2^{64})\lor1',r'((2^{63}+1)\cdot2\bmod2^{64})\lor1=3')])

def lesson_body(key, tex=False):
    p = PAGES[key]
    def eq(s):
        return '<p>'+ (r'\['+escape(s)+r'\]' if tex else '<code>'+escape(s)+'</code>')+'</p>'
    note = 'Eckige Klammern um eine Bedingung stehen für 1 bei wahr und 0 bei falsch.'
    if key.startswith('fpu_'):
        note = 'Die Formel gilt für normalisierte endliche Zahlen; s ist das Vorzeichen, e das Exponentenfeld und f das ganzzahlige Bruchfeld. Null, subnormale Zahlen, Unendlich und NaN haben Sonderkodierungen. RN bezeichnet Rundung zur nächsten darstellbaren Zahl, bei Gleichstand zur geraden Mantisse.'
    elif key.startswith('cpu_'):
        note = 'Die Formel beschreibt das jeweilige didaktische Prozessormodell, keine allgemeingültige Befehlssatzarchitektur. M bezeichnet Speicher, R Register und I einen unmittelbaren Operanden.'
    return '<h2>Definition</h2><p>'+escape(p.item.meaning)+'</p><h2>Mathematische Formel</h2>'+eq(p.rule)+'<p>'+escape(note)+'</p><h2>Beispiel</h2><p>'+escape(p.item.example)+'</p>'+eq(p.example)

def arithmetic_html(key,dark,web=True):
    p=PAGES[key]
    scripts=mathjax_head() if web else ''
    return digital_facts_html(p.name,lambda formula:lesson_body(key,bool(scripts)),[p.item.fact(dark)],dark,web,scripts)

def overview_html(root,dark,web=True):
    catalog='<h2>Unterthemen</h2><ul>'+''.join('<li>'+escape(PAGES[k].name)+'</li>' for k in BRANCHES[root])+'</ul>'
    return OVERVIEWS[root](dark,web).replace('</main>',catalog+'</main>')
