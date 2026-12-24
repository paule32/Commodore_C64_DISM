"""Stage 844: GPU/NPU model-specific mathematical lessons."""
from html import escape
from typing import NamedTuple
from gpu_fact import GPUS, gpu_html
from npu_fact import NPUS, npu_html
from digital_facts import digital_facts_html
from agent_0002_mathjax import mathjax_head

class Page(NamedTuple):
    name: str
    item: object
    rule: str
    example: str
    explanation: str

PAGES = {}
BRANCHES = {}
OVERVIEWS = {'gpu': gpu_html, 'npu': npu_html}

def register(root, models, content):
    assert len(models) == len(content)
    BRANCHES[root] = tuple(f'{root}_lesson_{i}' for i in range(len(models)))
    for key, model, (rule, example, explanation) in zip(BRANCHES[root], models, content):
        PAGES[key] = Page(model.title, model, rule, example, explanation)

register('gpu', GPUS, [
(r'W=E\land M\land\neg K,\quad C_{out}=\begin{cases}C_s&W=1\\C_d&W=0\end{cases}', r'W(1,1,0)=1,\quad W(1,1,1)=0', 'E ist die Freigabe, M die Maske und K der Farbschlüssel. Nur bei W=1 wird die Quellfarbe Cs übernommen, sonst bleibt Cd erhalten.'),
(r'C=S\land H,\quad W=S\land(\neg H\lor P)', r'(S,H,P)=(1,1,0)\Rightarrow(C,W)=(1,0)', 'Eine Kollision C ist unabhängig von der Priorität P. Bei P=1 wird der deckende Sprite trotz belegtem Hintergrund geschrieben.'),
(r'Z=[z_{neu}<z_{alt}],\quad W=D\land(\neg T\lor Z)', r'z_{neu}=6,\ z_{alt}=4,\ D=T=1\Rightarrow Z=W=0', 'D bezeichnet die Dreiecksabdeckung, T die Freigabe des Tiefentests. Kleinere Tiefen liegen in diesem Modell näher; eckige Klammern ergeben 1 bei wahr.'),
(r'N=2A_1+A_0,\quad \alpha=N/3,\quad C=\operatorname{round}(\alpha C_s+(1-\alpha)C_d)', r'\alpha=2/3:\quad (252,153,45)\cdot2/3+(24,72,174)/3=(176,126,88)', 'Die Mischung wird pro RGB-Kanal berechnet. Das Modell benutzt vier diskrete Alpha-Stufen und rundet auf ganze Farbwerte.'),
(r'k=2S_1+S_0,\quad F_1(R,G,B)=(255-R,255-G,255-B),\quad F_2=(m,m,m),\ m=\operatorname{round}((R+G+B)/3)', r'F_1(80,52,210)=(175,203,45)', 'k=0 liefert die Originalfarbe, k=1 das Negativ, k=2 den einfachen Graumittelwert und k=3 nur Rot. E steuert den Schreibzugriff. Der Graumittelwert ist keine wahrnehmungsgewichtete Luminanz.'),
(r'N=\sum_{i=0}^{3}m_i,\quad u=N/4,\quad y_i=\begin{cases}f(x_i)&m_i=1\\d_i&m_i=0\end{cases}', r'm=(1,0,1,0)\Rightarrow N=2,\ u=50\%', 'Vier Spuren führen dieselbe Operation auf verschiedenen Daten aus. Die Maske m steuert die Ausgabe; u ist der Anteil aktiver Spuren, nicht die gesamte GPU-Auslastung.')])
register('npu', NPUS, [
(r'S=A+XW,\quad a_{k+1}=a_k+x_kw_k', r'1+1\cdot1=2', 'MAC akkumuliert Produkte. Wiederholte MAC-Operationen bilden ein Skalarprodukt; im Lernmodell sind die Eingänge Einzelbits.'),
(r'S=\sum_{i=0}^{n-1}x_iw_i,\quad C_{ij}=\sum_k A_{ik}B_{kj}', r'(1,1)\cdot(1,0)=1\cdot1+1\cdot0=1', 'Das Skalarprodukt ist die Grundoperation der Matrixmultiplikation. Das Modell besitzt zwei parallele Multiplikatoren.'),
(r'z=\sum_i w_ix_i+b,\quad y=[z\ge0],\quad b=-(1+T)', r'x_0=1,x_1=0,T=1\Rightarrow z=-1,\ y=0', 'Im Modell sind beide Gewichte 1. Die Schwelle 1+T entspricht einem negativen Bias; die Ausgabe ist binär.'),
(r'X=B-2S,\quad Y=\max(0,X)', r'X=1-2=-1\Rightarrow Y=0', 'ReLU unterdrückt negative Werte und lässt nichtnegative unverändert. S ist das Vorzeichenbit der Zweierkomplementzahl.'),
(r'Y=\max_{0\le i,j<2}X_{ij}', r'\max\begin{pmatrix}0&1\\0&0\end{pmatrix}=1', 'Max-Pooling reduziert ein 2-mal-2-Fenster auf seinen größten Wert. Bei binären Eingängen entspricht das einer ODER-Verknüpfung.'),
(r'X=2H+L,\quad Y=[X\ge1+T]', r'(H,L,T)=(1,0,1)\Rightarrow X=2,\ Y=1', 'Das Modell reduziert zwei Bits auf ein Bit mittels Schwellenwert. Reale affine Quantisierung verwendet zusätzlich Skalierung, Nullpunkt, Rundung und Begrenzung.')])

def lesson_body(key, tex=False):
    p = PAGES[key]
    def eq(s):
        return '<p>' + (r'\['+escape(s)+r'\]' if tex else '<code>'+escape(s)+'</code>') + '</p>'
    return '<h2>Definition</h2><p>'+escape(p.item.meaning)+'</p><h2>Mathematische Formel</h2>'+eq(p.rule)+'<p>'+escape(p.explanation)+'</p><h2>Beispiel</h2><p>'+escape(p.item.example)+'</p>'+eq(p.example)+'<p>Didaktisches Funktionsmodell, keine vollständige Prozessorarchitektur.</p>'

def accelerator_html(key,dark,web=True):
    p=PAGES[key]
    scripts=mathjax_head() if web else ''
    return digital_facts_html(p.name,lambda formula:lesson_body(key,bool(scripts)),[p.item.fact(dark)],dark,web,scripts)

def overview_html(root,dark,web=True):
    catalog='<h2>Unterthemen</h2><ul>'+''.join('<li>'+escape(PAGES[k].name)+'</li>' for k in BRANCHES[root])+'</ul>'
    return OVERVIEWS[root](dark,web).replace('</main>',catalog+'</main>')
