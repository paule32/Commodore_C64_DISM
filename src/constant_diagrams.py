"""Skizzen zu den Rechnungen im Kapitel Konstanten."""
from html import escape
from math import cos, exp, pi, radians, sin, sqrt

from symbol_diagrams import dot, path, text


def curve(points):
    return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in points)


def circle(key):
    if key in ('tau', 'angles', 'deg', 'rad'):
        angle, label, caption = {
            'tau': (pi/2, '90°', 'Der farbige Bogen ist ein Viertel des Umfangs bei 8 cm Radius.'),
            'angles': (2*pi/3, '120°', 'Der Bogen umfasst ein Drittel des Kreises.'),
            'deg': (2*pi/5, '72°', 'Fünf Sektoren mit diesem Winkel füllen den Kreis.'),
            'rad': (2, '2 rad', 'Der Bogen ist doppelt so lang wie der Radius.'),
        }[key]
        x, y = 240 + 98*cos(angle), 122 - 98*sin(angle)
        return ('<circle cx="240" cy="122" r="98" class="guide"/>'
                + path(f'M240 122 H338 A98 98 0 0 0 {x} {y} Z', 'shape')
                + path(f'M338 122 A98 98 0 0 0 {x} {y}', 'measure')
                + text(240+55*cos(angle/2), 128-55*sin(angle/2), label)
                + text(292, 143, '8 cm' if key == 'tau' else 'r') + dot(240,122), caption)
    body = '<circle cx="240" cy="116" r="93" class="shape"/>'
    if key == 'area':
        body += path('M147 23 H333 V209 H147 Z')
    if key in ('ball','diam'):
        body += path('M147 116 A93 31 0 0 1 333 116','guide')
        body += path('M147 116 A93 31 0 0 0 333 116','curve')
    label, caption = {
        'geometry': ('r = 4 cm','Der Durchmesser ist 8 cm lang.'),
        'pi': ('r = 3 cm','Der Radius ist die Hälfte des Durchmessers von 6 cm.'),
        'area': ('d = 10 cm','Der Durchmesser ist zugleich die Seitenlänge des Quadrats.'),
        'ball': ('r = 3 cm','Der Radius reicht vom Mittelpunkt bis zur Kugeloberfläche.'),
        'diam': ('d = 6 cm','Der Durchmesser verläuft durch den Mittelpunkt der Kugel.'),
    }[key]
    start = 147 if label.startswith('d') else 240
    body += path('M147 116 H333','guide') + path(f'M{start} 116 H333','measure')
    return body + dot(240,116) + text(240 if key == 'ball' else (start+333)/2, 68 if key in ('ball','diam') else 101, label), caption


def right_triangle(key):
    degrees, width, base, height, hyp, caption = {
        's45': (45,166,'x','y','10 cm','Beide Komponenten des Pfeils sind gleich lang.'),
        't30': (30,280,'6 m','h','','Die Höhe liegt dem Winkel von 30° gegenüber.'),
        't22': (22.5,310,'12 cm','a','','Der Tangens ist die Gegenkathete geteilt durch die Ankathete.'),
        'rt2': (45,166,'a','a','10 cm','Die Diagonale teilt das Quadrat in zwei gleiche Dreiecke.'),
        'rt5': (None,300,'6 cm','3 cm','d','Die kurze Rechteckseite ist halb so lang wie die lange.'),
        'rt10': (None,300,'6 m','2 m','d','Die Diagonale verbindet die gegenüberliegenden Ecken.'),
    }[key]
    h = width / (2 if key == 'rt5' else 3) if not degrees else width*sin(radians(degrees))/cos(radians(degrees))
    x, y = 240-width/2, 114+h/2
    body = path(f'M{x} {y} h{width} v{-h} Z','shape')
    if key.startswith('rt'):
        body += path(f'M{x} {y} v{-h} h{width}','curve')
    else:
        body += text(x+80, y-12, str(degrees).replace('.',',')+'°')
    body += path(f'M{x+width-14} {y} v-14 h14')
    body += path(f'M{x} {y} l{width} {-h}','measure')
    return (body + text(240,y+24,base) + text(x+width+28,120,height)
            + text(222,94,hyp),caption)


def bell(key):
    def point(z):
        return 240+55*z,202-152*exp(-z*z/2)
    points = [point(i/25) for i in range(-90,91)]
    body = path('M24 202 H456 M240 202 V20')
    if key == 'density':
        body += path('M240 202 V50','measure') + dot(240,50) + text(312,39,'1 / √(2π)')
        caption = 'Die Höhe bei null ist ungefähr 0,399. Die gesamte Fläche ist 1.'
    else:
        body += path(curve(points[90:])+' V202 H240 Z','shape')
        answer = '1/2' if key == 'stats' else '√(2π) / 2'
        body += text(365,104,answer) + path('M365 111 L279 159','guide')
        caption = 'Die markierte Fläche ist die Hälfte der Gesamtfläche.'
    body += path(curve(points),'curve')
    for i in range(-3,4):
        body += text(240+55*i,226,i)
    return body, caption


def fixed(key):
    f, fixed_x, name, value = {
        'dottie': (cos,0.7390851332,'cos x','0,73909'),
        'omega': (lambda x:exp(-x),0.5671432904,'exp(−x)','0,56714'),
        'roots': (lambda x:(x+6)/3,3,'(x + 6) / 3','3'),
    }[key]
    limit = 5 if key == 'roots' else 1
    scale = 184/limit
    def point(x, y):
        return 95+scale*x,214-scale*y
    graph = [point(i*limit/100, f(i*limit/100)) for i in range(101)]
    x,y = point(fixed_x,fixed_x)
    body = path('M95 18 V214 H296') + path('M95 214 L279 30','measure')
    body += path(curve(graph),'curve') + path(f'M{x} {y} V214','guide') + dot(x,y)
    body += text(81,230,0)+text(279,235,limit)+text(76,36,limit)+text(x,235,value)
    body += text(332,36,'y = x')+text(365,graph[-1][1]+5,'y = '+name)
    return body,'Am markierten Schnittpunkt stimmen Eingabe und Funktionswert überein.'


def drawing(key):
    if key in ('tau','angles','rad','deg','geometry','pi','area','ball','diam'):
        return circle(key)
    if key in ('rt2','rt5','rt10','s45','t30','t22'):
        return right_triangle(key)
    if key in ('gauss','stats','density'):
        return bell(key)
    if key in ('roots','omega','dottie'):
        return fixed(key)
    if key == 'imag':
        body = path('M103 123 H377 M240 14 V232')
        body += '<circle cx="240" cy="123" r="84" class="curve"/>'
        for i in range(4):
            body += dot(round(240+84*cos(i*pi/2)),round(123-84*sin(i*pi/2)))
        body += path('M324 123 A84 84 0 0 0 252 40 M263 34 L252 40 L260 50','measure')
        return (body+text(346,112,'1')+text(256,28,'i')+text(132,112,'−1')+text(260,227,'−i')
                +text(330,57,'× i'), 'Jede Multiplikation mit i führt um ein Viertel des Einheitskreises weiter.')
    if key in ('triangle','s60'):
        a = '6 cm' if key == 'triangle' else '8 cm'
        return (path('M134 207 H346 L240 23.4 Z','shape') + path('M240 23.4 V207','measure')
                +path('M240 193 h14 v14')+text(240,231,a)+text(257,125,'h')+text(172,190,'60°'),
                'Die Höhe halbiert die Grundseite.')
    if key == 'hex':
        pts = [(240+100*cos(i*pi/3),117+100*sin(i*pi/3)) for i in range(6)]
        return (path(curve(pts)+' Z','shape') + ''.join(path(curve([p,(240,117)]),'guide') for p in pts)
                +path('M190 203.6 h100','measure')+text(240,229,'4 cm'),
                'Die sechs Dreiecke haben gleich lange Seiten und gleiche Flächen.')
    if key in ('gold','small'):
        x = 54+372*2/(sqrt(5)+1)
        a,b,total = ('10','6,18','16,18') if key=='gold' else ('6,18','3,82','10')
        return (path(f'M54 94 H{x} V141 H54 Z','shape')+path(f'M{x} 94 H426 V141 H{x} Z','axis')
                +text((54+x)/2,123,a+' cm')+text((426+x)/2,123,b+' cm')
                +path('M54 162 v16 m0 -8 H426 m0 -8 v16','measure')+text(240,203,total+' cm'),
                'Die Strecke im goldenen Schnitt mit auf Hundertstel gerundeten Längen.')
    if key == 'silver':
        return (path('M71 48 H409 V188 H71 Z','shape')+path('M211 48 V188 M351 48 V188')
                +text(141,125,'5 cm')+text(281,125,'5 cm')+text(380,214,'≈ 2,07 cm'),
                'Rechts neben den beiden Quadraten bleibt ein ähnliches Rechteck.')
    if key == 'projection':
        pts = [(50+380*i/100,202-164*sin(pi*i/100)) for i in range(101)]
        y = 202-328/pi
        return (path('M50 20 V202 H441')+path(curve(pts),'curve')
                +path(f'M50 {y} H430','measure')+text(65,87,'2/π')
                +text(50,225,'0')+text(240,225,'π/2')+text(430,225,'π')+text(32,44,'1'),
                'Die waagerechte Linie zeigt die mittlere Höhe der Sinuskurve zwischen 0 und π.')
    if key == 'uniform':
        return (path('M30 200 H450 M50 213 V25')+path('M96 200 V65 H384 V200 Z','shape')
                +path('M240 65 V200','measure')+text(240,51,'Mittelwert')
                +text(72,59,'1/6')+text(96,224,2)+text(240,224,5)+text(384,224,8),
                'Die Wartezeit hat zwischen 2 und 8 Minuten eine konstante Dichte.')


def diagram(key, title):
    sketch = drawing(key.removeprefix('constant_'))
    if not sketch:
        return ''
    body, caption = sketch
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'class="plots" role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">'
            + body + '</g></svg></div>'
            + f'<p class="caption">{escape(caption)}</p>')
