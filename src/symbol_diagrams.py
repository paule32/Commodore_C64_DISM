"""Erläuternde Zeichnungen zu ausgewählten Symbolen, ohne externe Dateien."""
from html import escape
from math import cos, sin, radians, sqrt

INTERVALS = {
    # Untere/obere Grenze, geschlossen links/rechts, Beschriftung.
    'closed': (-1, 2, True, True, 'Beide Randpunkte gehören dazu.'),
    'open': (-1, 2, False, False, 'Beide Randpunkte sind ausgeschlossen.'),
    'halfopen': (0, 4, True, False, 'Null gehört dazu, vier ist ausgeschlossen.'),
    'le': (None, 4, False, True, 'Alle reellen Zahlen bis einschließlich 4'),
    'ge': (3, None, True, False, 'Alle reellen Zahlen ab 3'),
}
SETS = {'union': 'A ∪ B', 'intersect': 'A ∩ B', 'difference': 'A ∖ B', 'size': 'A ∪ B'}
DICE = {'omega': (2,4,6), 'prob': (5,6), 'complement': (1,2,3,4,5), 'conditional': (4,6)}


def path(d, style='axis'):
    return f'<path class="{style}" d="{d}"/>'


def text(x, y, label):
    return f'<text x="{x}" y="{y}">{escape(str(label))}</text>'


def dot(x, y, closed=True, r=5):
    style = 'point' if closed else 'hollow'
    return f'<circle class="{style}" cx="{x}" cy="{y}" r="{r}"/>'


def number_line(key):
    start = {'add':-3, 'subtract':2, 'abs':-4, 'less':-5, 'floor':-6,
             'ceil':0, 'delta':5}.get(key,-2)
    def x(v):
        return 48 + (v-start)*48
    items = [path('M18 127 H462 M452 120 L462 127 L452 134')]
    for v in range(start, start+9):
        items += [path(f'M{x(v)} 120 v14'), text(x(v),158,str(v).replace('-', '−'))]
    if key in INTERVALS:
        left, right, lc, rc, desc = INTERVALS[key]
        a = 19 if left is None else x(left)
        b = 461 if right is None else x(right)
        items += [path(f'M{a} 127 H{b}', 'measure'), text(240,81,desc)]
        if left is not None:
            items.append(dot(a,127,lc,7))
        else:
            items.append(path('M29 119 L19 127 L29 135','measure'))
        if right is not None:
            items.append(dot(b,127,rc,7))
        else:
            items.append(path('M451 119 L461 127 L451 135','measure'))
        return ''.join(items), 'Gefüllter Punkt bedeutet eingeschlossen, leerer Punkt ausgeschlossen.'
    a, b, label = {
        'add':(-2,3,'+5'), 'subtract':(7,10,'+3'), 'delta':(12,7,'−5'),
        'less':(-4,-1,'Abstand 3'), 'abs':(-3,4,'Abstand 7'),
        'floor':(-2.3,-3,'−2,3 auf −3 abrunden'), 'ceil':(4.6,5,'4,6 auf 5 aufrunden')
    }[key]
    line = f'M{x(a)} 127 V83 H{x(b)} V127'
    items += [path(line, 'guide'), dot(x(a),127), dot(x(b),127), text(240,55,label)]
    if key not in ('less','abs'):
        tip = x(b) - (9 if b>a else -9)
        items.append(path(f'M{x(a)} 83 H{x(b)} M{tip} 76 L{x(b)} 83 L{tip} 90','measure'))
    return ''.join(items), 'Zahlengerade mit Einerschritten'


def venn(key):
    # Die Schnittpunkte beider Kreise liegen auf der Mittelsenkrechten.
    top, bottom = 124-sqrt(90**2-52**2), 124+sqrt(90**2-52**2)
    left = f'M240 {top} A90 90 0 1 0 240 {bottom} A90 90 0 0 1 240 {top} Z'
    mid = f'M240 {top} A90 90 0 0 0 240 {bottom} A90 90 0 0 0 240 {top} Z'
    both = f'M240 {top} A90 90 0 1 0 240 {bottom} A90 90 0 1 0 240 {top} Z'
    region = {'difference':left, 'intersect':mid}.get(key,both)
    return (path(region,'shape') +
            '<circle class="axis" cx="188" cy="124" r="90"/>'
            '<circle class="axis" cx="292" cy="124" r="90"/>'
            + text(135,31,'A') + text(345,31,'B')
            + text(146,102,1) + text(173,164,2) + text(240,129,3)
            + text(307,104,4) + text(335,159,5),
            'Die blaue Fläche markiert ' + SETS[key] + '.')


def dice(key):
    parts = []
    for value in range(1,7):
        x = 60 + (value-1)*72
        style = 'shape' if value in DICE[key] else 'axis'
        parts.append(f'<rect x="{x-29}" y="82" width="58" height="58" rx="8" class="{style}"/>')
        points = [(0,0)] if value%2 else []
        if value >= 2:
            points += [(-16,-16),(16,16)]
        if value >= 4:
            points += [(16,-16),(-16,16)]
        if value == 6:
            points += [(-16,0),(16,0)]
        for dx,dy in points:
            parts.append(f'<circle cx="{x+dx}" cy="{111+dy}" r="4"/>')
        if key == 'conditional' and value%2:
            parts.append(path(f'M{x-31} 142 l62 -62','measure'))
        parts.append(text(x,172,value))
    parts.append(text(240,51,{'omega':'Gerade Augenzahlen','prob':'Größer als 4',
                              'conditional':'Gerade und größer als 3','complement':'Keine Sechs'}[key]))
    return ''.join(parts), ('Von drei geraden Augenzahlen sind zwei größer als 3.'
                            if key == 'conditional' else 'Die blauen Felder markieren die günstigen Ergebnisse.')


def geometry(key):
    if key in ('triangle','congruent','similar'):
        def triangle(x, y, labels):
            w,h = 168,126
            return (path(f'M{x} {y} h{w} v-{h} Z','shape')
                    + path(f'M{x+w-10} {y} v-10 h10')
                    + text(x-12,y+4,labels[0]) + text(x+w+15,y+4,labels[1])
                    + text(x+w,y-h-10,labels[2])
                    + text(x+w/2,y+22,4) + text(x+w+17,y-h/2,3)
                    + text(x+w/2-14,y-h/2-9,5))
        if key == 'similar':
            return (path('M40 204 h128 v-96 Z M211 204 h256 v-192 Z','shape')
                    + text(104,225,4) + text(339,225,8) + text(183,162,3)
                    + text(452,122,6) + text(83,141,5) + text(319,96,10),
                    'Seiten im Verhältnis 1 zu 2')
        if key == 'congruent':
            return triangle(32,190,'ABC')+triangle(274,190,'DEF'), 'Gleiche Seitenlängen in cm'
        return triangle(150,185,'ABC'), 'Rechtwinkliges Dreieck mit den Seiten 3, 4 und 5 cm'
    if key == 'angle':
        def tip(a,r):
            return 102+r*cos(radians(a)),208-r*sin(radians(a))
        s,t = tip(60,200)
        u,v = tip(25,240)
        return (path(f'M{s} {t} L102 208 H380') + path(f'M102 208 L{u} {v}','curve')
                + path('M159 208 A57 57 0 0 0 130.5 158.637','measure')
                + text(87,224,'B') + text(394,213,'A') + text(s,t-11,'C') + text(u+14,v,'D')
                + text(202,193,'25°') + text(176,133,'35°'), 'Der Strahl BD teilt den Winkel ABC.')
    if key in ('parallel','perp'):
        g = path('M189 225 L290 23','curve')
        if key == 'parallel':
            return (g + path('M249 225 L350 23','measure') + text(234,81,'g') + text(348,75,'h'),
                    'Beide Geraden haben die Steigung 2.')
        return (g + path('M60 33 L420 213','measure') + path('M224 115 l8 -16 l16 8')
                + text(297,45,'g') + text(413,188,'h'), 'Die Geraden schneiden sich im rechten Winkel.')
    if key in ('degree','pi'):
        base = '<circle class="curve" cx="240" cy="123" r="96"/>'
        if key == 'degree':
            return (base + path('M336 123 H240 L307.88 55.12')
                    + path('M280 123 A40 40 0 0 0 268.28 94.72','measure')
                    + text(300,106,'45°'), 'Ein Achtel einer vollen Drehung')
        return (base + path('M144 123 H240','guide') + path('M240 123 H336','measure')
                + dot(240,123) + text(285,110,'r = 4') + text(240,168,'d = 8'), 'Radius und Durchmesser in cm')
    if key in ('vector','norm','inner'):
        if key == 'inner':
            return (path('M220 141 l60 -80','curve') + path('M220 141 l80 60','measure')
                    + path('M229 129 l12 9 l-9 12') + text(283,43,'u = (3, 4)')
                    + text(348,203,'v = (4, −3)') + dot(220,141), 'Zwei senkrechte Vektoren')
        return (path('M164 213 h138 V29 Z','shape') + path('M164 213 L302 29 l-3 15 M302 29 l-14 7','measure')
                + text(234,236,3) + text(319,125,4) + text(208,116,5)
                + text(137,224,'A') + text(319,22,'B'), 'Verschiebung um 3 nach rechts und 4 nach oben')
    if key == 'integral':
        return (path('M112 202 H384 M136 219 V16') + path('M136 202 H304 V34 Z','shape')
                + text(116,225,0) + text(304,225,2) + text(210,85,'f(x) = x') + text(120,34,2)
                + text(253,172,'A = 2'), 'Fläche zwischen Graph und x-Achse von 0 bis 2')
    if key in ('calculus','derivative'):
        curve = 'M70 208 Q230 208 390 16'
        items = [path('M45 208 H432 M70 226 V12'), path(curve,'curve'),
                 text(150,230,1), text(310,230,3), text(198,60,'f(x) = x²')]
        if key == 'calculus':
            items += [path('M110 220 L390 52','measure'), dot(150,196)]
        else:
            items.append(path('M190 208 L399 19.9','measure'))
        items += [dot(310,100), path('M310 100 V208','guide')]
        return ''.join(items), ('Sekante durch (1, 1) und (3, 9)' if key=='calculus'
                                 else 'Tangente an den Graphen bei x = 3')
    if key in ('times','percent'):
        cols,rows,scale = (3,4,48) if key == 'times' else (10,8,25)
        items = []
        for j in range(rows):
            for i in range(cols):
                x,y = 240+(i-cols/2)*scale,123+(j-rows/2)*scale
                style = 'shape' if j*cols+i<20 else 'grid'
                items.append(f'<rect class="{style}" x="{x+2}" y="{y+2}" width="{scale-4}" height="{scale-4}" rx="3"/>')
        return ''.join(items), ('Vier Reihen mit je drei Feldern' if key=='times' else '20 von 80 Feldern sind markiert.')
    return None


def diagram(key, title):
    name = key.removeprefix('symbol_')
    if name in SETS:
        drawing = venn(name)
    elif name in INTERVALS or name in ('add','subtract','abs','less','floor','ceil','delta'):
        drawing = number_line(name)
    elif name in DICE:
        drawing = dice(name)
    else:
        drawing = geometry(name)
    if not drawing:
        return ''
    body, caption = drawing
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'class="plots" role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">'
            + body + '</g></svg></div>'
            + f'<p class="caption">{escape(caption)}</p>')
