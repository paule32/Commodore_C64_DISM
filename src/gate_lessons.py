"""Stage 838 – Schaltzeichen, boolesche Funktionen und interaktive Signalwege."""
from base64 import b64encode
from html import escape
from itertools import product
from typing import NamedTuple

from boolean_lessons import interactive_table, lesson_html, tex
from logic_gates_fact import GATE_PAIRS, logic_gates_html
from truth_lessons import PAGES as TRUTH_PAGES

ROOT = 'logic_gates'
# Symbol, Negationskreis am Ausgang, Schaltfunktion
OPS = {
    'buf': ('1', False, lambda a: a),
    'not': ('1', True, lambda a: 1-a),
    'and': ('&', False, lambda *x: min(x)),
    'nand': ('&', True, lambda *x: 1-min(x)),
    'or': ('≥1', False, lambda *x: max(x)),
    'nor': ('≥1', True, lambda *x: 1-max(x)),
    'xor': ('=1', False, lambda a,b: a ^ b),
    'xnor': ('=1', True, lambda a,b: 1-(a ^ b)),
    'majority': ('≥2', False, lambda *x: int(sum(x) >= 2)),
    'one': ('=1', False, lambda *x: int(sum(x) == 1)),
    'odd': ('2k+1', False, lambda *x: sum(x) % 2),
    'even': ('2k+1', True, lambda *x: 1-sum(x) % 2),
}


class Page(NamedTuple):
    name: str
    meaning: str
    expression: str
    bits: str
    context: str
    note: str
    # Jede Stufe enthält Ausgangsname, Gattertyp und angeschlossene Signale.
    stages: tuple
    enable: str = ''

    @property
    def names(self):
        return 'AE' if self.enable else 'ABC'[:len(self.bits)]

    @property
    def columns(self):
        return tuple(self.names) + tuple(out for out, _, _ in self.stages)

    def signals(self, bits):
        env = dict(zip(self.names, map(int, bits), strict=True))
        for out, op, args in self.stages:
            env[out] = OPS[op][2](*(env[k] for k in args))
        if self.enable and env['E'] != int(self.enable):
            env['Y'] = 'Z'
        return tuple(env[k] for k in self.columns)

    @property
    def rows(self):
        return tuple((bits, self.signals(bits)) for bits in product((0,1), repeat=len(self.names)))

    @property
    def rule(self):
        if self.enable:
            return f'Y = {self.expression} für E = {self.enable}, sonst Z'
        return 'Y = ' + self.expression

    @property
    def example(self):
        result = self.signals(self.bits)[-1]
        args = ', '.join(self.bits)
        replaced = self.expression.translate(str.maketrans(self.names, self.bits))
        step = '' if str(result) == replaced or result == 'Z' else ' = '+replaced
        return f'Y({args}){step} = {result}'

    @property
    def steps(self):
        if len(self.stages) == 1:
            return ()
        signals = dict(zip(self.columns, self.signals(self.bits)))
        signs = {'and':'∧', 'or':'∨', 'nand':'↑', 'nor':'↓'}
        lines = []
        for out, op, args in self.stages:
            joiner = ' ' + signs[op] + ' '
            substituted = joiner.join(str(signals[k]) for k in args)
            lines.append(f'{out} = {joiner.join(args)} = {substituted} = {signals[out]}')
        return tuple(lines)

    @property
    def rule_tex(self):
        if self.enable:
            return (r'Y=\begin{cases}' + tex(self.expression) + r' & E=' + self.enable
                    + r'\\ \mathrm{Z} & E=' + str(1-int(self.enable)) + r'\end{cases}')
        return tex(self.rule)


PAGES, BRANCHES = {}, {}


def _group(slug, title, intro, pages):
    group = 'gate_' + slug
    keys = tuple('gate_' + key for key in pages)
    BRANCHES[group] = keys
    first = next(iter(pages.values()))
    PAGES[group] = first._replace(name=title, meaning=intro)
    PAGES.update(zip(keys, pages.values(), strict=True))


# Die Beispiele und Belegungen der acht bisherigen Gatter bleiben erhalten.
for (title, pair), (slug, pos, neg, intro, tip) in zip(GATE_PAIRS, (
    ('conjunction', 'and', 'nand',
     'UND prüft, ob alle Eingänge aktiv sind. NAND liefert zu jeder Belegung den entgegengesetzten Wert.',
     'Setze B auf 0 und schalte A um. Das UND bleibt 0, das NAND bleibt 1.'),
    ('disjunction', 'or', 'nor',
     'ODER erkennt mindestens eine Eins. NOR meldet, dass kein Eingang aktiv ist.',
     'Setze B auf 1. Dann ändert A weder den ODER-Ausgang noch den NOR-Ausgang.'),
    ('comparison', 'xor', 'xnor',
     'XOR prüft zwei Bits auf Unterschied, XNOR auf Gleichheit. Für jede Belegung ist genau einer der Ausgänge 1.',
     'Schalte beide Eingänge nacheinander um. Nach dem zweiten Wechsel ist das ursprüngliche Ergebnis wieder erreicht.'),
    ('single', 'buf', 'not',
     'Ein Puffer gibt einen einzelnen Logikpegel weiter. Der Inverter vertauscht die Pegel 0 und 1.',
     'Der kleine Kreis am Ausgang kennzeichnet die Inversion. Zwei Inverter hintereinander wirken logisch wie ein Puffer.'),
), strict=True):
    entries = {}
    for op, gate in zip((pos,neg), pair):
        t = gate.table
        entries[op] = Page(t.name, t.meaning, t.expression, ''.join(map(str,t.inputs)),
                           t.example, tip, (('Y',op,'AB'[:len(t.inputs)]),))
    _group(slug, title, intro, entries)


BASIC_GROUPS = frozenset(BRANCHES)

def _three(key, op, tip):
    t = TRUTH_PAGES['truth_'+key].table
    return Page(t.name, t.meaning, t.expression, ''.join(map(str,t.inputs)),
                t.example, tip, (('Y',op,'ABC'),))


_group('three', 'Gatter mit drei Eingängen',
       'Jeder weitere Eingang verdoppelt die Zahl der Belegungen. Drei Eingänge ergeben acht Zeilen. Der Ausgangskreis kehrt das Gesamtergebnis um.', {
    'and3': _three('and3','and','Eine einzige Null sperrt das UND. Bei A = B = 1 folgt der Ausgang dem Eingang C.'),
    'nand3': _three('nand3','nand','Zwei hintereinandergeschaltete NAND-Gatter bilden kein einfaches Dreifach-NAND. Schon nach der ersten Stufe wäre das Zwischenergebnis invertiert.'),
    'or3': _three('or3','or','Bei A = B = 0 entscheidet allein C. Sobald einer der anderen Eingänge 1 ist, bleibt Y auf 1.'),
    'nor3': _three('nor3','nor','Die Funktion ist gleichwertig mit einem UND der drei einzeln invertierten Eingänge.'),
})

_group('threshold', 'Schwelle und Parität',
       'Diese Gatter werten die Anzahl der Einsen aus. Die Reihenfolge der Eingänge spielt dabei keine Rolle.', {
    'majority': _three('majority','majority','Die Schwelle ≥2 umfasst auch drei Einsen. Dieses Gatter berechnet das Übertragsbit eines Volladdierers.'),
    'one': _three('one','one','Das Zeichen =1 verlangt genau eine Eins. Bei 111 liefert dieses Gatter 0, das verkettete XOR dagegen 1.'),
    'odd': _three('odd','odd','2k+1 steht für eine ungerade Anzahl von Einsen. Bei drei Eingängen kommt dafür 1 oder 3 infrage.'),
    'even': _three('even','even','Der Kreis kehrt die Prüfung auf ungerade Parität um. Auch null Einsen zählen als gerade Anzahl.'),
})

_group('compound', 'Zusammengesetzte Gatter',
       'Die erste Stufe verknüpft A und B zum Zwischensignal X. Die zweite kombiniert X mit C. Die Bezeichnung 21 steht für eine Zweiergruppe und einen einzelnen Eingang.', {
    'ao21': Page('UND-ODER (AO21)', 'Ein aktives C genügt. Ohne C müssen A und B gemeinsam aktiv sein.',
        '(A ∧ B) ∨ C', '101', 'A ist eine gültige Karte, B die PIN und C der manuelle Türöffner. Der Türöffner gibt den Zugang frei.',
        'Schalte C auf 0. Jetzt bestimmt X allein den Ausgang.', (('X','and','AB'),('Y','or','XC'))),
    'aoi21': Page('UND-ODER-Invertierer (AOI21)', 'Das ODER aus dem UND-Ergebnis X und C wird am Ausgang invertiert.',
        '¬((A ∧ B) ∨ C)', '100', 'Für eine Freigabe fehlen die PIN B und die manuelle Bestätigung C. Das Sperrsignal Y ist aktiv.',
        'Bei C = 1 ist der Ausgang immer 0. Der Negationskreis sitzt an der letzten Stufe.', (('X','and','AB'),('Y','nor','XC'))),
    'oa21': Page('ODER-UND (OA21)', 'C gibt das Ergebnis der ODER-Stufe frei. Ohne C bleibt der Ausgang 0.',
        '(A ∨ B) ∧ C', '011', 'Taster B fordert Licht an. Die Zeitschaltuhr C erlaubt den Betrieb. Die Lampe leuchtet.',
        'Bei C = 1 entspricht der Ausgang dem Zwischensignal X.', (('X','or','AB'),('Y','and','XC'))),
    'oai21': Page('ODER-UND-Invertierer (OAI21)', 'Das UND aus dem ODER-Ergebnis X und C wird am Ausgang invertiert.',
        '¬((A ∨ B) ∧ C)', '110', 'Beide Pumpen melden Bereitschaft, aber die Freigabe C fehlt. Die Warnanzeige bleibt an.',
        'Selbst wenn X = 1 ist, schaltet sich die Warnung erst bei C = 1 aus.', (('X','or','AB'),('Y','nand','XC'))),
})

for op, symbol, direct, dual in (('nand','↑','∧','∨'),('nor','↓','∨','∧')):
    gate = op.upper()
    first, second = ('UND','ODER') if op == 'nand' else ('ODER','UND')
    _group(op+'_only', 'Nur mit '+gate,
           f'{gate} ist ein universelles Gatter. Aus diesem Typ allein entstehen NICHT, UND und ODER. Das Zeichen {symbol} steht hier für {gate}.', {
        op+'_not': Page('NICHT aus '+gate, f'Beide Eingänge eines {gate}-Gatters erhalten dasselbe Signal A. Dadurch entsteht ein Inverter.',
            f'A {symbol} A', '0', 'Der Eingang der Ruheleuchte liegt auf 0. Mit beiden Anschlüssen auf 0 wird der Ausgang 1.',
            'Der Punkt markiert die Verzweigung eines Signals auf zwei Pins.', (('Y',op,'AA'),)),
        op+'_direct': Page(first+' aus '+gate, f'Ein zweites {gate} mit verbundenen Eingängen invertiert das Ergebnis X der ersten Stufe.',
            f'(A {symbol} B) {symbol} (A {symbol} B)', '10',
            'Nur Taster A ist gedrückt. '+('Die Anzeige für zwei gedrückte Taster bleibt aus.' if first=='UND' else 'Die Anzeige für mindestens einen gedrückten Taster leuchtet.'),
            f'Die zweite Inversion hebt die erste auf. Damit gilt Y = A {direct} B.', (('X',op,'AB'),('Y',op,'XX'))),
        op+'_dual': Page(second+' aus '+gate, f'Zwei {gate}-Gatter invertieren A und B getrennt. Das dritte verknüpft die Zwischensignale X und W.',
            f'(A {symbol} A) {symbol} (B {symbol} B)', '01',
            'Nur Sensor B ist aktiv. '+('Das Sammelsignal ist aktiv.' if second=='ODER' else 'Die Bedingung für beide Sensoren bleibt unerfüllt.'),
            f'Nach dem Gesetz von De Morgan gilt Y = A {dual} B.', (('X',op,'AA'),('W',op,'BB'),('Y',op,'XW'))),
    })

drivers = {}
for active, label in (('1','High'),('0','Low')):
    for op, title, expr in (('buf','Puffer','A'),('not','Inverter','¬A')):
        opposite = str(1-int(active))
        data = 'unverändert' if op == 'buf' else 'invertiert'
        example = ('Der Treiber ist freigegeben. Das Datenbit 1 erscheint als 1 auf der Leitung.'
                   if op == 'buf' else 'Der Treiber ist abgeschaltet. Trotz A = 1 treibt er die Leitung weder auf 0 noch auf 1.')
        drivers[op+'_en'+active] = Page(f'Tri-State-{title} · aktiv {label}',
            f'Bei E = {active} gibt der Treiber A {data} aus. Bei E = {opposite} wird der Ausgang hochohmig (Z).',
            expr, '1'+(active if op == 'buf' else opposite), example,
            'Z ist kein dritter Wahrheitswert. Bei Z kann ein anderer Treiber die Leitung bestimmen. Ein Kreis am Freigabeeingang bedeutet Freigabe bei 0, ohne Kreis gilt Freigabe bei 1.',
            (('Y',op,'A'),), active)
_group('drivers','Tri-State-Treiber',
       'Der Freigabeeingang E schaltet zwischen aktivem Treiben und dem hochohmigen Zustand Z um. Bei „aktiv High“ gibt E = 1 den Ausgang frei, bei „aktiv Low“ gilt E = 0.', drivers)


def circuit_svg(p, dark):
    """Einstufige Symbole oder zwei Spalten mit einer bzw. zwei Vorstufen."""
    ink, high = ('#f7eedc','#edcc8f') if dark else ('#292017','#784b1d')
    values = p.signals(p.bits)
    wide = len(p.stages) > 1
    width, height = (388,196) if wide else (246,142)
    elements = []

    def path(d):
        elements.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="2"/>')

    def label(x,y,name):
        col = p.columns.index(name)
        color = high if name == 'Y' else ink
        elements.append(f'<text x="{x}" y="{y}" data-wire="{col}" fill="{color}">{name}={values[col]}</text>')

    def ring(x,y,r=5,filled=False):
        fill = ink if filled else 'none'
        elements.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="2"/>')

    def block(stage, x, y, h, first=True):
        out, op, args = stage
        symbol, invert, _ = OPS[op]
        elements.append(f'<rect x="{x}" y="{y-h//2}" width="78" height="{h}" stroke="{ink}" stroke-width="2" fill="none"/>')
        elements.append(f'<text x="{x+39}" y="{y+7}" font-size="21">{escape(symbol)}</text>')
        if invert:
            ring(x+83,y)
        start = x+88 if invert else x+78
        if out == 'Y':
            path(f'M{start} {y} H{width-53}')
            label(width-28,y+6,out)
        else:
            path(f'M{start} {y} H{215 if len(p.stages)==2 and p.stages[-1][2]=="XX" else 238}')
            label(186,y-8,out)
        if p.enable:
            path(f'M{x+39} 26 V{y-h//2-(10 if p.enable=="0" else 0)}')
            if p.enable == '0':
                ring(x+39,y-h//2-5)
            label(x+39,19,'E')
        if len(args)==2 and args[0]==args[1]:
            branch = x-23
            path(f'M{x} {y-16} H{branch} V{y+16} H{x}')
            ring(branch,y,2,True)
            if first:
                path(f'M49 {y} H{branch}')
                label(24,y+6,args[0])
        elif first:
            ys = {1:(y,),2:(y-17,y+17),3:(y-32,y,y+32)}[len(args)]
            for name,pin in zip(args,ys):
                path(f'M49 {pin} H{x}')
                label(24,pin+6,name)

    if not wide:
        block(p.stages[0],83,88 if p.enable else 71,72 if p.enable else 106)
    else:
        tied = p.stages[-1][2] == 'XX'
        block(p.stages[0],77,98 if tied else 53,74)
        if len(p.stages)==3:
            block(p.stages[1],77,143,74)
        elif not tied:
            path('M49 143 H238')
            label(24,149,'C')
        block(p.stages[-1],238,98,80 if tied else 132,False)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
            f'<title>{escape(p.name)}</title><g font-family="DejaVu Sans,Arial,sans-serif" font-size="16" '
            f'text-anchor="middle" fill="{ink}">'+''.join(elements)+'</g></svg>')


def _picture(p, dark, live=False, compact=False):
    svg = circuit_svg(p, dark)
    if live:
        return '<div class="mathjax_ignore" id="gate-diagram" align="center" style="overflow-x:auto">'+svg+'</div>'
    data = b64encode(svg.encode('utf-8')).decode('ascii')
    width = 220 if compact else (388 if len(p.stages)>1 else 246)
    return f'<img alt="{escape(p.name)}" width="{width}" src="data:image/svg+xml;base64,{data}">'


def _formula(plain, source, use_tex):
    return r'\['+escape(source)+r'\]' if use_tex else escape(plain)


def gate_overview_html(dark, web=True):
    def sections(use_tex):
        for group, children in BRANCHES.items():
            if group in BASIC_GROUPS:
                continue
            articles = []
            for child in children:
                p = PAGES[child]
                header = ''.join(f'<th>{k}</th>' for k in (*p.names,'Y'))
                rows = []
                for bits, values in p.rows:
                    mark = ' class="selected"' if ''.join(map(str,bits)) == p.bits else ''
                    cells = ''.join(f'<td>{x}</td>' for x in (*bits, values[-1]))
                    rows.append(f'<tr{mark}>{cells}</tr>')
                articles.append(f'<article><div class="explanation"><h2>{escape(p.name)}</h2>'
                                f'<p>{escape(p.meaning)}</p><p><strong>Beispiel</strong> · {escape(p.context)}</p>'
                                f'<div class="calculation">{_formula(p.example,tex(p.example),use_tex)}</div></div>'
                                f'<div class="diagram">{_picture(p,dark,compact=True)}'
                                f'<div class="rule">{_formula(p.rule,p.rule_tex,use_tex)}</div></div>'
                                f'<table cellspacing="0" cellpadding="5"><thead><tr>{header}</tr></thead>'
                                f'<tbody>{"".join(rows)}</tbody></table></article>')
            yield PAGES[group].name, ''.join(articles)
    return logic_gates_html(dark, web, extra_sections=sections)


def gate_body(key, mathjax=False, dark=False):
    p = PAGES[key]
    items = ['<h2>Definition</h2><p>'+escape(p.meaning)+'</p>']
    if key in BRANCHES:
        items.append('<h2>Gatter im Vergleich</h2><div class="scroll"><table cellspacing="0" cellpadding="6">'
                     '<tr><th>Aufbau</th><th>Funktion</th></tr>')
        for child in BRANCHES[key]:
            q = PAGES[child]
            items.append('<tr><td>'+escape(q.name)+'</td><td>'+_formula(q.rule,q.rule_tex,mathjax)+'</td></tr>')
        first = PAGES[BRANCHES[key][0]]
        items.append('</table></div><h2>'+escape(first.name)+'</h2><p>'+escape(first.meaning)+'</p>')
    items.append('<h2>Mathematische Formel</h2><div class="equation" align="center">'+
                 _formula(p.rule,p.rule_tex,mathjax)+'</div>')
    items.append('<h2>Beispiel</h2><p>'+escape(p.context)+'</p><div class="equation" align="center">'+
                 _formula(p.example,tex(p.example),mathjax)+'</div>')
    if p.steps:
        items.append('<h2>Rechenweg im Schaltbild</h2>')
        if any(op in ('nand','nor') for _,op,_ in p.stages):
            items.append('<p>↑ steht für NAND und ↓ für NOR.</p>')
        for step in p.steps:
            items.append('<div class="equation" align="center">'+_formula(step,tex(step),mathjax)+'</div>')
    items.append('<p class="note">'+escape(p.note)+'</p><h2>Schaltbild</h2><div align="center">'+
                 _picture(p,dark,live=mathjax)+'</div>')
    items.append(interactive_table(p.columns,p.rows,p.names,p.bits,1,mathjax))
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary><p>Formel</p><pre><code>'+
                     escape(p.rule_tex)+'</code></pre><p>Beispiel</p><pre><code>'+
                     escape(tex(p.example))+'</code></pre>')
        for step in p.steps:
            items.append('<pre><code>'+escape(tex(step))+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def gate_html(key, dark, web=True):
    return lesson_html(PAGES[key].name, True, lambda use_tex: gate_body(key, use_tex, dark), dark, web)
