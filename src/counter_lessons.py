"""Stage 841: Zähler-Fachseiten mit lokalen MathJax-Formeln."""
from html import escape
from base64 import b64encode
from typing import NamedTuple
from boolean_lessons import lesson_html
from counters_fact import COUNTERS, counter_svg, counters_html

ROOT = 'counters'
class Page(NamedTuple):
    name: str
    meaning: str
    rule: str
    example: str
    context: str
    counter: object = None

PAGES = {}
BRANCHES = {}
def group(key, name, meaning, rule, example, context):
    key = 'counter_'+key
    PAGES[key] = Page(name, meaning, rule, example, context)
    BRANCHES[key] = []
    return key

def add(parent, key, name, meaning, rule, example, context, counter=None):
    key = 'counter_'+key
    PAGES[key] = Page(name, meaning, rule, example, context, counter)
    BRANCHES[parent].append(key)

def original(parent, key, index, rule, example):
    c = COUNTERS[index]
    add(parent,key,c.title,c.meaning,rule,example,c.example,c)

g = group('basics','Grundlagen und Zählrichtung','Ein digitaler Zähler speichert einen diskreten Zustand und ändert ihn bei einer aktiven Taktflanke.',r'Q_{k+1}=(Q_k+1)\bmod M',r'(7+1)\bmod 8=0','Ein Achterzähler beginnt nach sieben wieder bei null.')
original(g,'up',0,r'Q^+=(Q+1)\bmod 8',r'5\to6\to7\to0')
original(g,'down',1,r'Q^+=(Q-1)\bmod 8',r'2\to1\to0\to7')
original(g,'updown',2,r'Q^+=(Q+1-2D)\bmod 8',r'3\to4\to5\to4\to3')
add(g,'capacity','Bitbreite und Zustandszahl','Mit n Flipflops lassen sich höchstens 2 hoch n verschiedene Zustände speichern.',r'M\leq 2^n,\quad n_{\min}=\lceil\log_2 M\rceil',r'\lceil\log_2 10\rceil=4','Ein Dezimalzähler benötigt mindestens vier Bits.')
g = group('clock','Taktung und Schaltungsaufbau','Synchron bedeutet gemeinsamer Takt; asynchron bedeutet Weitergabe des Taktes von Stufe zu Stufe.',r'T=1/f',r'1/(1\,\mathrm{MHz})=1\,\mu\mathrm{s}','Ein Megahertz entspricht einer Mikrosekunde pro Takt.')
add(g,'sync','Synchroner Binärzähler','Alle Flipflops lesen denselben alten Zustand. Ein Bit kippt, wenn alle niederwertigen Bits eins sind.',r'Q_i^+=Q_i\oplus\bigwedge_{j=0}^{i-1}Q_j',r'011_2\to100_2','Für i=0 ist die leere UND-Verknüpfung gleich eins.',COUNTERS[0])
original(g,'ripple',3,r'Q_{k+1}=(Q_k+1)\bmod 8',r'011_2\to010_2\to000_2\to100_2')
add(g,'delay','Laufzeit beim Ripple-Zähler','Bei gleichen Stufenlaufzeiten addieren sich im ungünstigsten Fall die Verzögerungen.',r't_{\mathrm{max}}\approx n\,t_{pd}',r'4\cdot 12\,\mathrm{ns}=48\,\mathrm{ns}','Vier Stufen benötigen näherungsweise 48 ns zum Einschwingen; zusätzliche Zeitreserven sind erforderlich.')
add(g,'enable','Zählfreigabe','Bei E=0 bleibt der Zustand erhalten, bei E=1 wird aufwärts gezählt.',r'Q^+=(Q+E)\bmod M',r'Q=5,\ E=0\Rightarrow Q^+=5','Bei E=1 würde derselbe Zähler auf sechs wechseln.')
g = group('modulo','Modulo- und Dezimalzähler','Ein Modulo-M-Zähler durchläuft M Zustände.',r'Q^+=(Q+1)\bmod M',r'(5+1)\bmod6=0','Ein Modulo-6-Zähler zählt von null bis fünf.')
original(g,'bcd',4,r'Q^+=(Q+1)\bmod10\quad(0\leq Q\leq9)',r'1001_2\to0000_2')
original(g,'mod6',5,r'Q^+=(Q+1)\bmod6\quad(0\leq Q\leq5)',r'101_2\to000_2')
add(g,'mod12','Modulo-12-Zähler','Zwölf gültige Zustände können mit vier Bits codiert werden.',r'Q^+=(Q+1)\bmod12',r'10\to11\to0','Ein zyklischer Index für zwölf Positionen; ungültige Zustände benötigen eine definierte Rückführung.')
add(g,'cascade','Kaskadierte Dezimalzähler','Ein Übertrag beim Übergang von neun auf null erhöht die nächste Dezimalstelle.',r'N=10Z+E',r'10\cdot2+9+1=30','Die Einerstelle E springt auf null, die Zehnerstelle Z auf drei.')
g = group('codes','Codierte Zähler und Rückkopplung','Die Zustandsfolge muss nicht der natürlichen Binärreihenfolge entsprechen.',r'G=B\oplus(B\gg1)',r'3\oplus1=2','Binär 011 wird als Gray-Wort 010 codiert.')
original(g,'gray',6,r'G(k)=k\oplus\lfloor k/2\rfloor',r'000\to001\to011\to010\to110\to111\to101\to100\to000')
original(g,'ring',7,r'(Q_2^+,Q_1^+,Q_0^+)=(Q_0,Q_2,Q_1)',r'100\to010\to001\to100')
original(g,'johnson',8,r'(Q_2^+,Q_1^+,Q_0^+)=(\overline{Q_0},Q_2,Q_1)',r'000\to100\to110\to111\to011\to001\to000')
add(g,'lfsr','LFSR-Zähler','Ein linear rückgekoppeltes Schieberegister erzeugt mit geeigneten Abgriffen eine maximale Folge ohne Nullzustand.',r'Q^+=(Q_1\oplus Q_0,Q_3,Q_2,Q_1),\quad M=2^4-1',r'0001\to1000\to0100\to0010\to1001','Bei dieser Vier-Bit-Rückkopplung entstehen 15 Zustände; null bleibt null.')
g = group('control','Steuerung und Überlauf','Reset, Laden und Freigabe bestimmen den Folgezustand.',r'Q^+=0\quad(R=1)',r'Q=7\to0','Ein aktiver synchroner Reset wirkt an der nächsten Taktflanke.')
add(g,'reset','Synchroner und asynchroner Reset','Synchroner Reset wirkt an der Taktflanke, asynchroner Reset unabhängig davon.',r'R=1\Rightarrow Q^+=0',r'1011_2\to0000_2','Bei asynchronem Reset sind die Freigabezeiten zum Takt zu beachten.')
add(g,'load','Paralleles Laden','Ein Ladeeingang übernimmt das Datenwort an der aktiven Flanke.',r'L=1\Rightarrow Q^+=P',r'P=0110_2\Rightarrow Q^+=6','Ein programmierbarer Zähler kann bei sechs beginnen.')
add(g,'carry','Übertrag und Unterlauf','Ein freigegebener Aufwärtszähler erzeugt beim Maximalwert einen Übertrag; abwärts entsteht beim Nullwert ein Unterlauf.',r'C=E[Q=M-1],\quad U=E[Q=0]',r'M=8,\ Q=7,\ E=1\Rightarrow C=1','Die Signale gelten jeweils für die zugehörige Zählrichtung.')
add(g,'priority','Priorität der Steuereingänge','In diesem synchronen Modell hat Reset Vorrang vor Laden und Zählen.',r'Q^+=\begin{cases}0&R=1\\P&R=0,L=1\\(Q+1)\bmod M&R=L=0,E=1\\Q&\text{sonst}\end{cases}',r'R=L=E=1\Rightarrow Q^+=0','Auch wenn gleichzeitig geladen werden soll, gewinnt Reset.')
g = group('applications','Anwendungen und Berechnungen','Zähler messen Ereignisse und teilen Frequenzen.',r'f_{out}=f_{in}/M',r'1000\,\mathrm{Hz}/10=100\,\mathrm{Hz}','Ein Impuls pro zehn Eingangstakte ergibt 100 Hz.')
add(g,'divider','Frequenzteiler','Ein Binärzähler teilt am Bit i die Eingangsfrequenz durch zwei hoch i+1.',r'f_{Q_i}=\frac{f_{CLK}}{2^{i+1}}',r'f_{Q_2}=\frac{8\,\mathrm{MHz}}{8}=1\,\mathrm{MHz}','Das dritte Bit eines frei laufenden Binärzählers liefert ein Megahertz.')
add(g,'events','Ereigniszähler','Die Zahl der Impulse in einem Messfenster bestimmt die mittlere Frequenz.',r'f=N/\Delta t',r'250/0.5\,\mathrm{s}=500\,\mathrm{Hz}','250 Impulse in einer halben Sekunde entsprechen 500 Hz.')
add(g,'timer','Timer und Zeitmessung','Bei konstantem Takt ergibt sich die verstrichene Zeit aus der Impulszahl.',r't=N/f_{CLK}',r'2000/(1\,\mathrm{MHz})=2\,\mathrm{ms}','Ein Timer mit einem Megahertz zählt 2000 Takte in zwei Millisekunden.')
add(g,'pwm','PWM mit Zähler','Ein Ausgang ist aktiv, solange der Zählerwert kleiner als der Vergleichswert K ist.',r'D=K/M,\quad f_{PWM}=f_{CLK}/M',r'K=64,\ M=256\Rightarrow D=25\%', 'Bei 256 Zuständen und 64 aktiven Takten beträgt der Tastgrad 25 Prozent.')
BRANCHES = {k:tuple(v) for k,v in BRANCHES.items()}

def counter_body(key, mathjax=False, dark=False):
    p=PAGES[key]
    def eq(s):
        return '<div class="equation">'+(r'\['+escape(s)+r'\]' if mathjax else '<code>'+escape(s)+'</code>')+'</div>'
    out=['<h2>Definition</h2><p>'+escape(p.meaning)+'</p>']
    if key in BRANCHES:
        out.append('<h2>Unterthemen</h2><ul>'+''.join('<li>'+escape(PAGES[k].name)+'</li>' for k in BRANCHES[key])+'</ul>')
    out.extend(['<h2>Mathematische Formel</h2>',eq(p.rule),'<h2>Beispiel</h2><p>'+escape(p.context)+'</p>',eq(p.example)])
    if p.counter:
        c=p.counter
        svg=b64encode(counter_svg(c,dark).encode()).decode()
        out.append('<h2>Schaltzeichen</h2><img alt="Schaltzeichen" src="data:image/svg+xml;base64,'+svg+'">')
        def table(headers, rows):
            return '<div class="scroll"><table><tr>'+''.join('<th>'+escape(str(v))+'</th>' for v in headers)+'</tr>'+''.join('<tr>'+''.join('<td>'+escape(str(v))+'</td>' for v in row)+'</tr>' for row in rows)+'</table></div>'
        out.extend(['<h2>Zustandsübergänge</h2>',table(('Q','DIR=0','DIR=1') if c.kind=='Auf/Ab' else ('Q','Q⁺'),c.rows),'<h2>Taktfolge</h2>',table(('Takt','DIR','Q') if c.kind=='Auf/Ab' else ('Takt','Q') if c.kind in ('Ring','Johnson') else ('Takt','Wert','Q'),tuple(c.trace))])
    if mathjax:
        out.append('<details><summary>TeX für MathJax anzeigen</summary><pre>'+escape(p.rule)+'\n'+escape(p.example)+'</pre></details>')
    return ''.join(out)

def counter_html(key,dark,web=True):
    return lesson_html(PAGES[key].name,False,lambda use_tex:counter_body(key,use_tex,dark),dark,web)

def counter_overview_html(dark,web=True):
    html=counters_html(dark,web)
    catalog='<h2>Unterthemen</h2>'+''.join('<h3>'+escape(PAGES[k].name)+'</h3><ul>'+''.join('<li>'+escape(PAGES[c].name)+'</li>' for c in children)+'</ul>' for k,children in BRANCHES.items())
    return html.replace('</main>',catalog+'</main>')
