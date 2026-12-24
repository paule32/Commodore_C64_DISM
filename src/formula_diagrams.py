"""Lokale SVG-Skizzen zu den Aufgaben der mathematischen Formelsammlung."""
from html import escape
from math import atan2, cos, sin
from constant_diagrams import circle
from symbol_diagrams import dice, dot, path, text


def triangle(key):
    body = (path('M115 201 H347 V27 Z','shape') + path('M332 201 v-15 h15')
            + text(231,226,'b = 4 cm') + text(396,117,'a = 3 cm')
            + text(190,105,'c = 5 cm') + text(191,184,'α')
            + path('M165 201 A50 50 0 0 0 155 171'))
    sides = {'sin': 'M347 201 V27 L115 201', 'cos': 'M347 27 L115 201 H347',
             'tan': 'M115 201 H347 V27', 'pyth': 'M115 201 L347 27'}
    if key in sides:
        body += path(sides[key], 'measure')
    return body, {
        'pyth':'Die Hypotenuse ist die längste Seite.',
        'sin':'Der Sinus vergleicht Gegenkathete und Hypotenuse.',
        'cos':'Der Kosinus vergleicht Ankathete und Hypotenuse.',
        'tan':'Der Tangens vergleicht Gegenkathete und Ankathete.',
        'trig':'Der Winkel α beträgt ungefähr 36,87°.',
    }[key]


def volumes(key):
    body = ('<ellipse cx="240" cy="199" rx="54" ry="17" class="shape"/>'
            + path('M240 199 H294','measure') + text(273,234,'2 cm')
            + path('M240 199 V37','guide'))
    if key == 'cylinder':
        body += ('<ellipse cx="240" cy="37" rx="54" ry="17" class="shape"/>'
                 + path('M186 37 V199 M294 37 V199','curve'))
    else:
        body += path('M186 199 L240 37 L294 199','curve')
    body += path('M315 37 h10 m-5 0 V199 m-5 0 h10') + text(353,122,'6 cm')
    return body, 'Die senkrechte Höhe beträgt das Dreifache des Grundkreisradius.'


def parabola(key):
    # x-Einheit 82, y-Einheit 12. Berührung bei (2,4), Sekante über (1,1) und (3,9).
    body = (path('M38 211 H421 M60 221 V10') + path('M60 211 Q224 211 388 19','curve')
            + text(145,50,'f(x) = x²'))
    for i in (1,2,3,4):
        body += text(60+82*i,234,i)
    if key == 'secant':
        body += path('M121.5 211 L388 55','measure')
        points = (1,3)
        caption = 'Die Sekante verbindet zwei Punkte der Parabel.'
    else:
        body += path('M142 211 L388 67','measure')
        points = (2,)
        caption = 'Die Tangente berührt die Parabel im Punkt (2 | 4).'
    for i in points:
        x,y = 60+82*i,211-12*i*i
        body += path(f'M{x} 211 V{y} H60','guide')+dot(x,y)+text(39,y+4,i*i)
    return body,caption


def linear(key):
    body = path('M123 211 H362 M144 226 V12') + path('M144 187 L312 19','curve')
    for i in (1,2,3):
        body += text(144+48*i,232,i)
    if key=='intersect':
        body += path('M144 43 L360 151','measure') + dot(240,91)
        body += text(318,97,'S (2 | 5)') + text(125,48,7)
        caption = 'Am Schnittpunkt haben beide Geraden den Funktionswert 5.'
    else:
        body += dot(192,139)+dot(288,43)
        body += path('M192 139 H288 V43','measure')+text(240,160,'Δx = 2')+text(325,99,'Δy = 4')
        body += text(128,144,3)+text(128,48,7)
        body += path('M144 139 H192 M144 43 H288','guide')
        caption = 'Das Steigungsdreieck zeigt den Anstieg von 3 auf 7 bei zwei Schritten nach rechts.'
    return body + text(127,192,1),caption


def arrow(x, y, u, v, style):
    angle = atan2(v-y, u-x)
    tip = ''.join(f'M{u} {v} l{-14*cos(angle+t)} {-14*sin(angle+t)}' for t in (-.43,.43))
    return path(f'M{x} {y} L{u} {v} '+tip,style)


def vectors(key):
    if key == 'dot':
        return (arrow(254,207,362,63,'curve') + arrow(254,207,110,99,'measure')
                +path('M266 191 l-16 -12 l-12 16')+text(360,42,'u = (3, 4)')
                +text(105,79,'v = (−4, 3)'), 'Die beiden Pfeile bilden einen rechten Winkel.')
    if key == 'angle':
        return (arrow(149,202,313,202,'curve')+arrow(149,202,313,38,'measure')
                + path('M202 202 A53 53 0 0 0 186.48 164.52')+text(236,178,'45°')
                +text(332,207,'u')+text(334,40,'v'), 'Der Winkel wird vom ersten zum zweiten Vektor gemessen.')
    return (arrow(143,204,323,144,'curve')+arrow(323,144,263,24,'curve')
            + arrow(143,204,263,24,'measure')+text(246,199,'u')+text(321,87,'v')
            +text(158,105,'u + v'), 'Die beiden blauen Pfeile haben zusammen dieselbe Wirkung wie der direkte Weg.')


def drawing(key):
    if key in ('pyth','trig','sin','cos','tan'):
        return triangle(key)
    if key in ('cone','cylinder'):
        return volumes(key)
    if key in ('analysis','tangent','secant'):
        return parabola(key)
    if key in ('functions','slope','line','intersect'):
        return linear(key)
    if key in ('vadd','dot','angle'):
        return vectors(key)
    if key in ('conditional','complement','laplace'):
        return dice('omega' if key=='laplace' else key)
    if key in ('disk','ball','circ','radian'):
        if key == 'radian':
            return circle('tau')[0].replace('8 cm','r'), 'Eine Vierteldrehung entspricht π/2 Radiant.'
        return circle({'disk':'pi','ball':'ball','circ':'geometry'}[key])
    if key == 'sum2':
        return (path('M145 48 h160 v160 H145 Z M305 16 h32 v32 h-32 Z','shape')
                +path('M145 48 V16 H337 V208 H305') +text(225,133,'100')
                +text(225,38,'20')+text(321,132,'20')+text(321,38,'4')
                +text(225,231,'10')+text(321,231,'2'),
                'Zwei Quadrate und zwei gleich große Rechtecke ergeben die Fläche 144.')
    if key == 'triangle':
        return (path('M112 200 H368 L208 40 Z','shape')+path('M208 40 V200','measure')
                +path('M208 185 h15 v15')+text(240,224,'8 cm')+text(244,134,'5 cm'),
                'Die Höhe steht senkrecht auf der Grundseite.')
    if key == 'trapezoid':
        return (path('M75 186 H405 L339 54 H141 Z','shape') + path('M108 120 H372','measure')
                +path('M141 54 V186','guide') + text(240,41,'6 cm')+text(240,211,'10 cm')
                +text(240,108,'8 cm')+text(176,157,'4 cm'),
                'Die Mittellinie ist der Mittelwert der beiden parallelen Seiten.')
    if key == 'integral':
        return (path('M115 207 H365 M150 221 V14')+path('M150 207 H326 V31 Z','shape')
                +path('M150 31 H326','guide')+text(132,36,6)+text(326,230,3)
                +text(134,228,0)+text(191,102,'f(x) = 2x')+text(274,173,'A = 9'),
                'Das Dreieck hat die Grundseite 3 und die Höhe 6.')
    if key in ('distance','midpoint'):
        body = (path('M168 205 H300 V29 Z','shape') + path('M168 205 L300 29','measure')
                +text(122,215,'A (1 | 2)') + text(347,33,'B (4 | 6)')
                +text(234,229,3)+text(317,121,4))
        if key=='midpoint':
            return body+dot(234,117)+text(208,107,'M'), 'Beide Teilstrecken haben die Länge 2,5.'
        return body+text(214,108,5), 'Drei Schritte nach rechts und vier nach oben ergeben den Abstand 5.'
    if key == 'inclusion':
        return ('<circle cx="185" cy="124" r="87" class="shape"/>'
                +'<circle cx="295" cy="124" r="87" class="shape"/>'
                +text(146,24,'Schach')+text(335,24,'Karten')
                +text(149,131,10)+text(240,131,4)+text(329,131,5),
                '10 spielen nur Schach, 4 beides und 5 nur Karten.')
    if key in ('arith','geom','gsum'):
        values = [3,7,11,15,19,23] if key=='arith' else [3,6,12,24,48]
        body = path('M35 204 H445')
        for i,v in enumerate(values):
            x = 70+i*340/(len(values)-1)
            h = 156*v/values[-1]
            body += path(f'M{x-17} 204 v{-h} h34 v{h} Z','shape')
            body += text(x,192-h,v)+text(x,228,i+1)
        return body, 'Unten steht die Position in der Folge, über jedem Balken der Wert des Glieds.'


def diagram(key, title):
    sketch = drawing(key.removeprefix('formula_'))
    if not sketch:
        return ''
    body, caption = sketch
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'class="plots" role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">'
            + body + '</g></svg></div>'
            + f'<p class="caption">{escape(caption)}</p>')
