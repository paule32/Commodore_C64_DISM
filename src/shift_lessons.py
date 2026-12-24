"""Stage 840 – Schieberegister mit bitgenauen Taktfolgen und Datenwegen."""
from base64 import b64encode
from html import escape
import json
import re
from typing import NamedTuple, Optional

from boolean_lessons import lesson_html
from shift_registers_fact import REGISTERS, shift_registers_html

ROOT = 'shift_registers'
LABEL = {
    'hold':'Halten', 'load':'Parallel laden', 'clear':'Löschen',
    'left':'Links schieben', 'right':'Rechts schieben',
    'zero':'Rechts mit 0', 'zleft':'Links mit 0', 'sign':'Vorzeichen erhalten',
    'ring':'Rechts rotieren', 'rol':'Links rotieren',
    'johnson':'Invertiert rückführen', 'xor':'XOR rückführen',
}
SUB = str.maketrans('01234567','₀₁₂₃₄₅₆₇')


def sources(mode, width):
    """Quelle jeder neuen Zelle, vom höchstwertigen zum niedrigstwertigen Bit."""
    q = tuple('Q'+str(i) for i in reversed(range(width)))
    if mode=='hold':
        return q
    if mode=='load':
        return tuple('P'+k[1:] for k in q)
    if mode=='clear':
        return ('0',)*width
    if mode in ('left','zleft','rol'):
        return q[1:]+({'left':'SI','zleft':'0','rol':q[0]}[mode],)
    incoming = {'right':'SI','zero':'0','sign':q[0],'ring':q[-1],
                'johnson':'¬Q0','xor':'Q1⊕Q0'}
    return (incoming[mode],)+q[:-1]


def advance(mode, word, data=''):
    """Alle Zellen lesen denselben alten Zustand vor der steigenden Flanke."""
    if not word or set(word)-set('01'):
        raise ValueError(word)
    size = len(word) if mode=='load' else int(mode in ('left','right'))
    if len(data)!=size or set(data)-set('01'):
        raise ValueError((mode,data))
    env = {'0':'0','SI':data,'¬Q0':str(1-int(word[-1])),
           'Q1⊕Q0':str(int(word[-2])^int(word[-1]))}
    env.update(('Q'+str(i),v) for i,v in enumerate(reversed(word)))
    env.update(('P'+str(i),v) for i,v in enumerate(reversed(data)))
    return ''.join(env[src] for src in sources(mode,len(word)))


def expression(mode, width):
    if mode in ('hold','load','clear'):
        return 'Q⁺ = '+{'hold':'Q','load':'P','clear':'0'*width}[mode]
    return 'Q⁺ = ('+', '.join(s.translate(SUB) for s in sources(mode,width))+')'


class Model(NamedTuple):
    initial: str
    modes: tuple
    steps: tuple
    controls: tuple = ()
    output: str = ''

    @property
    def width(self):
        return len(self.initial)

    @property
    def labels(self):
        return tuple((self.controls[i]+' · ' if self.controls else '')+LABEL[m]
                     for i,m in enumerate(self.modes))

    @property
    def trace(self):
        word = self.initial
        records = [(0,'Start',word)]
        for n,(mode,data) in enumerate(self.steps,1):
            label = self.labels[self.modes.index(mode)]
            if data:
                label += ' · '+('P' if mode=='load' else 'SI')+' = '+data
            word = advance(mode,word,data)
            records.append((n,label,word))
        return records


class Page(NamedTuple):
    name: str
    meaning: str
    context: str
    note: str
    model: Optional[Model] = None
    formula: str = ''
    calculation: str = ''

    @property
    def rule(self):
        if self.formula:
            return self.formula
        return expression(self.model.steps[0][0],self.model.width)

    @property
    def example(self):
        if self.calculation:
            return self.calculation
        m = self.model
        mode,data = m.steps[0]
        arg = (', '+('P' if mode=='load' else 'SI')+' = '+data) if data else ''
        return 'Q = '+m.initial+arg+' ⇒ Q⁺ = '+m.trace[1][2]


def original(kind, note):
    r = next(r for r in REGISTERS if r.kind==kind)
    steps = tuple((r.modes[int(control or '0',2)],data) for control,data in r.steps)
    controls = tuple(r.control+' = '+format(i,'02b' if r.control=='M' else 'b')
                     for i in range(len(r.modes))) if r.control else ()
    model = Model(r.initial,r.modes,steps,controls,'Q0' if r.serial_out else '')
    title = r.title if kind in ('Ring','Johnson') else kind+' · '+r.title
    return Page(title,r.meaning,r.example,note,model)


def shifts(initial,mode,data):
    return Model(initial,(mode,),tuple((mode,b) for b in data))


def repeat(initial,mode,n):
    return Model(initial,(mode,),((mode,''),)*n)


BRANCHES, PAGES = {}, {}


def group(slug,title,intro,entries):
    key = 'shift_'+slug
    keys = tuple('shift_'+child for child in entries)
    BRANCHES[key] = keys
    first = next(iter(entries.values()))
    PAGES[key] = first._replace(name=title,meaning=intro)
    PAGES.update(zip(keys,entries.values(),strict=True))


group('interfaces','Serielle und parallele Ein- und Ausgabe',
      'Seriell bedeutet ein Bit pro Takt, parallel ein ganzes Wort auf mehreren Leitungen. S steht für seriell, P für parallel, I für Eingang und O für Ausgang. Die ersten beiden Buchstaben beschreiben den Eingang, die letzten beiden den Ausgang.', {
    'siso':original('SISO','SO zeigt Q₀. Das erste Bit erreicht Q₃ an Flanke 1 und Q₀ an Flanke 4. Die übrigen Zellen sind hier zur Erklärung sichtbar.'),
    'sipo':original('SIPO','Die Folge 1, 1, 0, 1 ist zeitlich geordnet. Das fertige Wort liest man räumlich von links nach rechts als 1011.'),
    'piso':original('PISO','Lies SO direkt nach jeder Flanke ab, einschließlich der Ladeflanke. Ein zusätzlicher Schiebetakt vor dem ersten Lesen würde das erste Bit überspringen.'),
    'pipo':original('PIPO','Ein reines Parallelregister verschiebt keine Bits. Es veranschaulicht den Unterschied zwischen Laden und Schieben.'),
})

group('direction','Schieberichtung und Betriebsarten',
      'Die Richtung bezieht sich auf das geschriebene Wort. Beim Rechtsschieben rückt jedes Bit zur kleineren Stellenzahl, beim Linksschieben zur größeren. SI füllt die freie Stelle.', {
    'right':Page('Rechtsschieben mit SI','Das rechte Bit Q₀ verlässt das Register. Die neue Eingabe SI gelangt nach Q₃.',
        'Aus 0110 und SI = 1 entsteht 1011. Der alte Wert von Q₁ steht danach in Q₀.',
        'Das herausgeschobene Bit ist das alte Q₀. Der Pegel am Ausgang nach dem Takt ist das neue Q₀.',
        shifts('0110','right','1001')),
    'left':Page('Linksschieben mit SI','Das linke Bit Q₃ verlässt das Register. Die Eingabe SI wird ganz rechts in Q₀ aufgenommen.',
        'Aus 1010 wird mit SI = 1 das Wort 0101. Die ursprüngliche linke 1 fällt heraus.',
        'Soll das herausgeschobene Bit weiterverwendet werden, muss sein Wert vor der Flanke berücksichtigt werden.',
        shifts('1010','left','1011')),
    'bidirectional':original('Bidirektional','Ein Richtungswechsel stellt ein verlorenes Randbit nur dann wieder her, wenn es über SI erneut eingespeist wird.'),
    'universal':original('Universal','Pro Flanke ist genau eine Betriebsart aktiv. Die Modusbits M sind Steuersignale und gehören nicht zum Datenwort.'),
})

group('numbers','Logisches und arithmetisches Schieben',
      'Bei logischen Schiebeoperationen rückt eine Null nach. Beim arithmetischen Rechtsschieben wird das Vorzeichenbit kopiert. Für die Beispiele ist die Wortbreite auf vier Bit begrenzt.', {
    'logical_right':Page('Logisch rechts schieben','Für die vorzeichenlose Zahl x entspricht ein Rechtsschritt einer ganzzahligen Division durch zwei. Das niederwertigste Bit entfällt.',
        '1101 stellt 13 dar. Nach einer Rechtsverschiebung steht 0110 im Register. Das ist 6 mit Rest 1.',
        'Der Rest entspricht dem herausgeschobenen Bit.',repeat('1101','zero',4),'x⁺ = ⌊x / 2⌋','⌊13 / 2⌋ = 6'),
    'logical_left':Page('Logisch links schieben','Ein Linksschritt mit nachrückender Null verdoppelt den vorzeichenlosen Wert. Die Wortbreite von vier Bit begrenzt die Darstellung auf 0 bis 15.',
        '1011 steht für 11. Die Verdopplung ergibt 22. Die unteren vier Bits sind 0110.',
        'Das alte höchstwertige Bit geht verloren. Die Rechnung erfolgt modulo 16.',repeat('1011','zleft',4),'x⁺ = (2 · x) mod 16','(2 · 11) mod 16 = 6'),
    'signed_right':Page('Arithmetisch rechts schieben','Im Zweierkomplement bleibt das höchstwertige Bit als Vorzeichen erhalten. Bei ungeraden Werten wird zur kleineren ganzen Zahl abgerundet.',
        '1011 bedeutet −5. Nach dem Schieben steht 1101 für −3. Logisches Rechtsschieben hätte 0101 geliefert.',
        'Das Ergebnis ist bei negativen ungeraden Zahlen um eins kleiner als bei einer Division mit Rundung zur Null.',
        repeat('1011','sign',4),'x⁺ = ⌊x / 2⌋','⌊−5 / 2⌋ = −3'),
    'signed_left':Page('Arithmetisch links und Überlauf','Die Bitbewegung entspricht dem logischen Linksschieben. Im Vier-Bit-Zweierkomplement ist das Ergebnis nur zwischen −8 und 7 darstellbar. V kennzeichnet den Überlauf.',
        '0101 steht für 5. Das Doppelte 10 ist nicht darstellbar. Das Bitmuster 1010 steht als vorzeichenbehafteter Wert für −6.',
        'Bei genau einem Linksschritt zeigt ein Unterschied der beiden alten höchstwertigen Bits den Vorzeichenüberlauf an.',
        repeat('0101','zleft',3),'V = Q₃ ⊕ Q₂','V = 0 ⊕ 1 = 1'),
})

group('controls','Freigabe, Laden und Löschen',
      'Steuerleitungen wählen, ob eine steigende Taktflanke Daten übernimmt, den bisherigen Wert hält oder alle Bits löscht. Jede der folgenden Schaltungen hat eine ausdrücklich festgelegte Priorität.', {
    'enable':Page('Schiebefreigabe','Bei E = 1 wird nach rechts geschoben. E = 0 sperrt das Schieben und der Inhalt bleibt auch bei einer Taktflanke erhalten.',
        'Die Folge enthält eine Pause nach der ersten Flanke. Währenddessen bleibt das Wort 1100 im Speicher.',
        'Ein Takt mit gesperrter Freigabe verbraucht in diesem Modell kein weiteres Datenbit.',
        Model('1000',('hold','right'),(('right','1'),('hold',''),('right','0'),('right','1')),('E = 0','E = 1'))),
    'sync_clear':Page('Synchrones Löschen','Bei R = 1 setzt die nächste steigende Flanke alle vier Ausgänge auf 0. Bei R = 0 wird nach rechts geschoben.',
        'Die Löschflanke verwirft den Startwert 1011. Erst der folgende Takt schiebt eine neue 1 ein.',
        'Zwischen den Taktflanken ändert R allein den Inhalt nicht.',
        Model('1011',('right','clear'),(('clear',''),('right','1'),('right','0'),('clear','')),('R = 0','R = 1'))),
    'load_shift':Page('Parallel laden und weiterschieben','LD = 1 ersetzt alle Zellen gleichzeitig durch P. Bei LD = 0 schiebt das Register SI von links nach.',
        'Das Wort 0110 wird geladen. Beim nächsten Takt ergänzt SI eine 1 und es entsteht 1011.',
        'An der Ladeflanke spielt SI keine Rolle. Beim Schieben ist der Parallelbus P ohne Wirkung.',
        Model('1001',('right','load'),(('load','0110'),('right','1'),('right','0'),('load','0011')),('LD = 0','LD = 1'))),
    'priority':Page('Priorität der Steuereingänge','R hat Vorrang vor LD, LD hat Vorrang vor E. Ohne diese Anforderungen bleibt das Register stehen.',
        'Selbst wenn gleichzeitig ein Ladeauftrag anliegt, setzt R das Register auf 0000. Nach dem Löschen wird 1010 geladen.',
        'Die Reihenfolge der drei Steuerbits ist R, LD, E. Ein Stern bedeutet, dass der betreffende Wert beliebig ist.',
        Model('1110',('clear','load','right','hold'),(('clear',''),('load','1010'),('right','1'),('hold','')),
              ('1**','01*','001','000'))),
})

group('feedback','Rotation und Rückkopplung',
      'Bei einer Rückkopplung bestimmen vorhandene Registerbits den neuen Eingang. Der Startwert und die Rückführungsregel legen gemeinsam die Folge fest.', {
    'ring':original('Ring','Ein Startwort mit genau einer 1 ergibt vier verschiedene Zustände. 0000 würde sich nie ändern.'),
    'rotate_left':Page('Linksrotation','Das höchstwertige Bit kehrt als niederwertigstes Bit zurück. Die Anzahl der Einsen bleibt gleich.',
        '1001 wird zu 0011. Nach vier Linksdrehungen ist der ursprüngliche Zustand wieder erreicht.',
        'Symmetrische Muster können früher zurückkehren. Das Wort 1010 benötigt nur zwei Schritte.',repeat('1001','rol',4)),
    'johnson':original('Johnson','Der Durchlauf ab 0000 besitzt bei vier Zellen acht Zustände. Ein Ring ohne Inversion würde bei 0000 stehen bleiben.'),
    'xor':Page('Linear rückgekoppeltes Schieberegister (LFSR)',
        'Das neue linke Bit ist das XOR der alten Bits Q₁ und Q₀. Die übrigen Bits rücken nach rechts.',
        'Von 0001 aus erzeugt die Rückkopplung eine 1. Nach dem ersten Schritt steht 1000 im Register. Nach 15 Schritten wiederholt sich der Startwert.',
        'Bei dieser Rückführung bleibt 0000 unverändert. Starte für die gezeigte Zustandsfolge mit einem von null verschiedenen Wort.',
        repeat('0001','xor',15)),
})

group('uses','Anwendungen',
      'Schieberegister koppeln Schnittstellen mit unterschiedlichen Datenbreiten. Der Takt legt fest, wann ein Bit weitergereicht wird, und die Schieberichtung bestimmt die Bitreihenfolge.', {
    'cascade':Page('Zwei Vier-Bit-Register in Reihe','Die linke Vierergruppe nimmt SI auf. Das bisherige Q₀ des linken Bausteins wird an derselben Taktflanke in die rechte Gruppe übernommen. Im Gesamtwort ist diese Quelle Q₄.',
        'Das Wort 0001 0000 wird bei SI = 0 zu 0000 1000. Damit überschreitet die 1 die Grenze der beiden Bausteine.',
        'Beide Register erhalten denselben Takt. Das zweite übernimmt das alte Ausgangsbit des ersten.',
        shifts('00010000','right','00001011')),
    'delay':Page('Verzögerungsleitung','Ein Impuls wird mit jeder steigenden Flanke eine Zelle weitergereicht. Das Register wird vor dem Versuch mit Nullen gefüllt.',
        'Ein Impuls erreicht bei vier Stufen die letzte Zelle an der vierten Flanke. Zwischen der Aufnahme an Flanke 1 und der Ausgabe an Flanke 4 liegen drei Perioden.',
        'Hier bezeichnet T den Abstand zweier Flanken und n die Anzahl der Registerstufen. Laufzeiten der Bauteile werden vernachlässigt.',
        shifts('0000','right','100001')._replace(output='Q0'),'Δt = (n − 1) · T','Δt = (4 − 1) · 2 ms = 6 ms'),
    'light':Page('Lauflicht mit Richtungswechsel','Vier Leuchten zeigen die vier gespeicherten Bits. Durch Rotation geht der Lichtpunkt an keinem Rand verloren.',
        'Ausgehend von 0001 wandert das Licht zweimal nach links und danach zweimal nach rechts zum Start zurück.',
        'Eine einzige 1 im Startwort ergibt genau eine leuchtende LED. Teste auch ein Muster mit zwei Einsen.',
        Model('0001',('rol','ring'),(('rol',''),('rol',''),('ring',''),('ring','')),('DIR = 1','DIR = 0'))),
    'msb':Page('Serielle Ausgabe mit höchstem Bit zuerst','Der Ausgang SO ist mit Q₃ verbunden. Nach dem Laden rücken bei jeder Schiebeflanke die Bits nach links. Rechts wird eine 0 ergänzt.',
        'Nach dem Laden von 1011 und drei weiteren Flanken lautet die Folge an SO genau 1, 0, 1, 1.',
        'Vergleiche PISO in der ersten Gruppe. Dort liegt SO an Q₀ und die Reihenfolge ist umgekehrt.',
        Model('0000',('zleft','load'),(('load','1011'),)+(('zleft',''),)*3,('LD = 0','LD = 1'),'Q3')),
})

group('timing','Registerbreite und Übertragungszeit',
      'Für die folgenden Rechnungen liefert jede aktive Flanke genau ein Bit. Die Taktfrequenz f gibt die Zahl dieser Flanken pro Sekunde an. Die Beispiele enthalten keine Steuerpausen.', {
    'capacity':Page('Speicherkapazität','Jede binäre Zelle speichert ein Bit. Bei n unabhängig belegbaren Zellen zählt N alle möglichen Bitmuster.',
        'Ein Acht-Bit-Register speichert ein Byte. Es kann eines von 256 verschiedenen Wörtern enthalten.',
        'Die Zahl der möglichen Bitmuster ist größer als die Anzahl der gleichzeitig gespeicherten Bits.',
        formula='N = 2ⁿ',calculation='N = 2⁸ = 256'),
    'period':Page('Taktperiode','Die Periodendauer T ist der Kehrwert der Taktfrequenz f.',
        'Bei einer Frequenz von 2 MHz liegen zwei aufeinanderfolgende steigende Flanken eine halbe Mikrosekunde auseinander.',
        'Eine Mikrosekunde entspricht 1000 Nanosekunden.',formula='T = 1 / f',calculation='T = 1 / (2 MHz) = 500 ns'),
    'duration':Page('Serielle Übertragungszeit','Für ein Wort mit n Bits werden n Bitzeiten benötigt. Die Dauer t umfasst hier die vollständigen Bitintervalle.',
        'Ein Acht-Bit-Wort benötigt bei 2 MHz acht Perioden zu je 500 ns, also vier Mikrosekunden.',
        'Von der ersten bis zur letzten Abtastflanke liegen nur n − 1 Abstände. Für die Belegung des Kanals zählt die volle Dauer aller n Bits.',
        formula='t = n / f',calculation='t = 8 / (2 MHz) = 4 µs'),
    'rate':Page('Wörter pro Sekunde','Bei kontinuierlicher Übertragung ist die Wortfrequenz die Zahl der Bitintervalle pro Sekunde geteilt durch die Bits pro Wort.',
        'Bei einer Taktrate von 1 MHz lassen sich pro Sekunde 125000 vollständige Acht-Bit-Wörter übertragen.',
        'Zusätzliche Lade- oder Leerzyklen erhöhen den Zeitbedarf und reduzieren die erreichbare Wortfrequenz.',
        formula='f_W = f / n',calculation='f_W = 1000000 Hz / 8 = 125000 Hz'),
})


def shift_overview_html(dark,web=True):
    guide = [(PAGES[g].name, ', '.join(PAGES[k].name for k in children))
             for g,children in BRANCHES.items()]
    return shift_registers_html(dark,web,catalog=guide)


_TOKENS = {
    'Q⁺':'Q^{+}', 'x⁺':'x^{+}', '¬':r'\neg ', '⊕':r'\oplus ', '⇒':r'\Rightarrow ',
    ' mod ':r'\bmod ', '·':r'\cdot ', '−':'-', 'Δ':r'\Delta ', 'ⁿ':'^{n}', '⁸':'^{8}',
    'SI':r'\mathrm{SI}', 'SO':r'\mathrm{SO}', 'f_W':r'f_{\mathrm W}',
    '⌊':r'\left\lfloor ', '⌋':r'\right\rfloor ',
    ' µs':r'\,\mathrm{\mu s}', ' ns':r'\,\mathrm{ns}', ' ms':r'\,\mathrm{ms}',
    ' MHz':r'\,\mathrm{MHz}', ' Hz':r'\,\mathrm{Hz}',
}
_TOKENS.update({str(i).translate(SUB):'_'+str(i) for i in range(8)})
_PATTERN = re.compile('|'.join(map(re.escape,_TOKENS)))


def tex(text):
    text = _PATTERN.sub(lambda m: _TOKENS[m[0]],text)
    text = re.sub(r'\b(?:[01]{4}|[01]{8})\b',lambda m:r'\mathtt{'+m[0]+'}',text)
    if ' / ' in text:
        def fraction(m):
            return r'\frac{'+m[1]+'}{'+m[2].strip('()')+'}'
        text = re.sub(r'(-?\d+(?:\\,\\mathrm\{Hz\})?|[nxf]) / (\([^()]+\)|[nf28])',fraction,text)
    return text


def diagram(model,mode,data,dark):
    """Verbindungen von alten Zellen zu den Quellen der nächsten Belegung."""
    ink,accent,panel,line = (('#f7eedc','#edcc8f','#1d293b','#788aa2') if dark else
                             ('#292017','#784b1d','#efe4d0','#967b60'))
    n = model.width
    word = model.initial
    after = advance(mode,word,data)
    cells = sources(mode,n)
    width = 64*n+66
    parts = [f'<text x="24" y="52">Q</text><text x="24" y="160" fill="{accent}">Q⁺</text>']
    for i,src in enumerate(cells):
        x = 82+i*64
        parts.append(f'<text x="{x}" y="17">Q{n-1-i}</text>')
        for mark,bits,y,color in (('old',word,26,ink),('new',after,134,accent)):
            parts.append(f'<rect x="{x-25}" y="{y}" width="50" height="38" rx="5" '
                         f'fill="{panel}" stroke="{color}" stroke-width="1.5"/>'
                         f'<text x="{x}" y="{y+26}" font-weight="bold" font-size="21" '
                         f'fill="{color}" data-cell="{mark}{i}">{bits[i]}</text>')
        start = 82+64*(n-1-int(src[1])) if re.fullmatch('Q[0-7]',src) else None
        if start is not None and abs(start-x)<=64:
            parts.append(f'<path d="M{start} 65 L{x} 89 V98" fill="none" stroke="{line}" stroke-width="2"/>')
        else:
            parts.append(f'<path d="M{x} 82 V98" stroke="{accent}" stroke-width="2"/>')
        parts.append(f'<path d="M{x-4} 94 L{x} 100 L{x+4} 94" stroke="{accent}" stroke-width="2" fill="none"/>'
                     f'<text x="{x}" y="121" fill="{accent}" font-size="13">{escape(src)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="184" viewBox="0 0 {width} 184">'
            f'<title>{escape(LABEL[mode])}</title><g font-family="DejaVu Sans,Arial,sans-serif" '
            f'font-size="15" text-anchor="middle" fill="{ink}">'+''.join(parts)+'</g></svg>')


def _picture(svg):
    image = b64encode(svg.encode()).decode('ascii')
    return f'<div align="center"><img src="data:image/svg+xml;base64,{image}" alt="Register vor und nach der Flanke"></div>'


def _experiment(model,web,dark):
    mode,data = model.steps[0]
    if not web:
        return '<h2>Erste Taktflanke</h2>'+_picture(diagram(model,mode,data,dark))
    config = dict(initial=model.initial,modes=model.modes,steps=model.steps,output=model.output,
                  routes={m:sources(m,model.width) for m in model.modes})
    params = escape(json.dumps(config, ensure_ascii=False))
    choices = ''.join(f'<option value="{m}">{escape(label)}</option>'
                      for m,label in zip(model.modes,model.labels))
    parts = ['<h2>Schrittweise schieben</h2>',
             f'<section class="mathjax_ignore" id="logic-demo" data-register="{params}" hidden>',
             '<p>„Nächster Takt“ spielt die Beispielfolge ab. Ändere ein Bit oder die Betriebsart, '
             'um mit eigenen Werten weiterzutakten.</p>'
             '<label for="shift-mode">Betriebsart </label>'
             f'<select id="shift-mode" style="font:inherit;max-width:100%">{choices}</select>'
             '<p>Gespeichertes Wort Q</p><div class="switches" id="shift-word"></div>'
             '<div id="shift-input"><p id="shift-label"></p><div class="switches" id="shift-data"></div></div>']
    for m in model.modes:
        default = '0'*model.width if m=='load' else '0' if m in ('left','right') else ''
        parts.append(f'<div class="scroll" data-mode="{m}" align="center" hidden>'+
                     diagram(model,m,default,dark)+'</div>')
    parts.append('<output aria-live="polite"></output><div class="switches">'
                 '<button id="shift-step" type="button">Nächster Takt</button>'
                 '<button id="logic-reset" type="button">Beispiel zurücksetzen</button></div>'
                 '<p id="shift-log"></p></section>')
    return ''.join(parts)


def _trace(model):
    items = ['<h2>Taktfolge des Beispiels</h2><div class="scroll"><table id="truth" cellspacing="0" cellpadding="5">'
             '<thead><tr><th>Takt</th><th>Betriebsart und Eingabe</th><th>Q</th>']
    if model.output:
        items.append('<th>SO</th>')
    items.append('</tr></thead><tbody>')
    for i,label,word in model.trace:
        mark = ' class="selected" aria-current="true"' if i==0 else ''
        so = f'<td>{word[-1-int(model.output[1])]}</td>' if model.output else ''
        items.append(f'<tr data-tick="{i}"{mark}><td>{i}</td><td>{escape(label)}</td><td>{word}</td>{so}</tr>')
    items.append('</tbody></table></div>')
    return ''.join(items)


def shift_body(key,mathjax=False,dark=False):
    p = PAGES[key]
    model = p.model
    items = ['<h2>Definition</h2><p>'+escape(p.meaning)+'</p>']
    formulas = []

    def equation(text):
        source = tex(text)
        formulas.append(source)
        content = r'\['+escape(source)+r'\]' if mathjax else escape(text)
        items.append('<div class="equation" align="center">'+content+'</div>')

    if key in BRANCHES:
        items.append('<h2>Themen der Gruppe</h2><ul>')
        for child in BRANCHES[key]:
            items.append('<li>'+escape(PAGES[child].name)+'</li>')
        first = PAGES[BRANCHES[key][0]]
        items.append('</ul><h2>'+escape(first.name)+'</h2><p>'+escape(first.meaning)+'</p>')
    items.append('<h2>Mathematische Formel</h2>')
    if model:
        items.append(f'<p>Q zeigt die {model.width} Bits vor der steigenden Taktflanke, Q⁺ den neuen Zustand. '
                     f'Links steht Q{model.width-1}, rechts Q0. Ohne steigende Flanke bleibt das Wort erhalten.</p>')
        if any(m in ('left','right') for m in model.modes):
            items.append('<p>SI ist das seriell ankommende Bit.</p>')
        if 'load' in model.modes:
            items.append('<p>P bezeichnet das parallel anliegende Datenwort.</p>')
        for mode,label in zip(model.modes,model.labels):
            items.append('<p><strong>'+escape(label)+'</strong></p>')
            equation(expression(mode,model.width))
        if model.output:
            equation('SO = '+model.output.translate(SUB))
    if p.formula:
        equation(p.formula)
    items.append('<h2>Beispiel</h2><p>'+escape(p.context)+'</p>')
    equation(p.example)
    if model and p.calculation:
        equation('Q = '+model.initial+' ⇒ Q⁺ = '+model.trace[1][2])
    items.append('<p class="note">'+escape(p.note)+'</p>')
    if model:
        items.append(_experiment(model,mathjax,dark))
        items.append(_trace(model))
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        items.extend('<pre><code>'+escape(line)+'</code></pre>' for line in formulas)
        items.append('</details>')
    return ''.join(items)


def shift_html(key,dark,web=True):
    p = PAGES[key]
    return lesson_html(p.name,bool(p.model),lambda use_tex:shift_body(key,use_tex,dark),
                       dark,web,demo='shift_examples.js')
