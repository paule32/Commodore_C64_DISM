"""Skizzen, Schnittpunkte und Funktionsgraphen für das Mathematik-Dock."""
from html import escape
from math import asin, acos, atan, cos, sin, radians, pi, sqrt


def path(d, style='axis'):
    return f'<path class="{style}" d="{d}"/>'


def text(x, y, label):
    return f'<text x="{x:.2f}" y="{y:.2f}">{escape(str(label))}</text>'


def dot(x, y):
    return f'<circle class="point" cx="{x:.2f}" cy="{y:.2f}" r="4.3"/>'


def segment(x, y, u, v, style='measure'):
    return path(f'M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}', style)


def arc(x, y, r, start, end):
    a, b = radians(start), radians(end)
    return path(f'M{x+r*cos(a):.2f} {y-r*sin(a):.2f} A{r} {r} 0 '
                f'{int(abs(end-start)>180)} {int(end<start)} '
                f'{x+r*cos(b):.2f} {y-r*sin(b):.2f}', 'measure')


def right(name):
    width, height, a, b, c, angle, alpha = {
        'thirty': (270, 90*sqrt(3), '5', '5√3', '10', 30, '30°'),
        'fortyfive': (174, 174, '1', '1', '√2', 45, '45°'),
    }.get(name, (232, 174, '3', '4', '5', 36.86989765, 'α'))
    x, y = 228-width/2, 206
    end, top = x+width, y-height
    items = [path(f'M{x} {y} H{end} V{top} Z', 'shape'),
             path(f'M{end-13} {y} v-13 h13', 'axis'), arc(x, y, 42, 0, angle),
             text(x+69, 193, alpha), text(228, 230, 'b = '+b),
             text(end+42, (y+top)/2+4, 'a = '+a), text(200, (y+top)/2-12, 'c = '+c)]
    if name not in ('thirty','fortyfive'):
        items.append(text(end-16, top+44, 'β'))
    if name in ('side_a','legs'):
        items.append(segment(end, top, end, y))
    if name in ('side_b','legs'):
        items.append(segment(x, y, end, y))
    if name in ('side_a','side_b'):
        items.append(segment(x, y, end, top))
    return ''.join(items), 'Rechtwinkliges Dreieck · Längen in cm' if name != 'fortyfive' else 'Gleich lange Katheten'


def unit(deg):
    a = radians(deg)
    x, y = 156+96*cos(a), 123-96*sin(a)
    label = f'{deg:g}°'.replace('.', ',').replace('-', '−')
    def decimal(v):
        if abs(2*v - round(2*v)) < 1e-12:
            return f'= {round(2*v)/2:g}'.replace('.', ',').replace('-', '−')
        return f'≈ {v:.3f}'.replace('.', ',').replace('-', '−')
    parts = [path('M42 123 H275 M270 118 L275 123 L270 128 M156 237 V10 M151 15 L156 10 L161 15'),
             text(289, 128, 'x'), text(140, 16, 'y'), text(45, 144, '−1'), text(260, 145, '1'),
             '<circle class="curve" cx="156" cy="123" r="96"/>',
             path(f'M156 {y} H{x} V123', 'guide'),
             segment(156, 123, x, y), arc(156, 123, 32, 0, deg), dot(x,y),
             text(383, 71, 'α = '+label), text(383, 117, 'cos α '+decimal(cos(a))),
             text(383, 150, 'sin α '+decimal(sin(a)))]
    return ''.join(parts), 'Einheitskreis · Punkt P = (cos α, sin α)'


def _sample(fn, start, end, low, high, n=320):
    """Trenne Kurven an Definitionslücken und außerhalb des sichtbaren Bereichs."""
    run = []
    for i in range(n+1):
        x = start + i*(end-start)/n
        y = fn(x)
        if y is not None and low <= y <= high:
            run.append((x, y))
        elif run:
            yield run
            run = []
    if run:
        yield run


def _tan(x):
    return sin(x)/cos(x) if abs(cos(x)) > 1e-12 else None


def _cot(x):
    return cos(x)/sin(x) if abs(sin(x)) > 1e-12 else None


# Funktion und Bildunterschrift. Die x-Achse trägt im Standardfall das Bogenmaß.
GRAPHS = {
    'both': (sin, 'Blau zeigt den Sinus, Rot den Kosinus.'),
    'sin': (sin, 'Sinus von 0 bis 2π'),
    'cos': (cos, 'Kosinus von 0 bis 2π'),
    'tan': (_tan, 'Tangens · gestrichelte Linien markieren Polstellen.'),
    'cot': (_cot, 'Kotangens · gestrichelte Linien markieren Polstellen.'),
    'symmetry': (sin, 'Sinus und Kosinus zwischen −π und π'),
    'extrema': (sin, 'Nullstellen und Extrempunkte des Sinus'),
    'asin': (asin, 'Arkussinus · y im Bogenmaß'),
    'acos': (acos, 'Arkuskosinus · y im Bogenmaß'),
    'atan': (atan, 'Arkustangens · Grenzwerte bei ±π/2'),
    'eqsin': (sin, 'sin x = 1/2 · Lösungen bei π/6 und 5π/6'),
    'eqcos': (cos, 'cos x = −1/2 · Lösungen bei 2π/3 und 4π/3'),
    'eqtan': (_tan, 'tan x = 1 · Lösungen bei π/4 und 5π/4'),
    'eqshift': (lambda x: sin(2*x-pi/2), 'Nullstellen von sin(2x − π/2)'),
    'eqfactor': (lambda x: sin(x)*(2*cos(x)-1), 'Nullstellen von sin x · (2 cos x − 1) für 0 ≤ x < 2π'),
    'wave': (lambda t: 1+2*sin(pi*t), 'Höhe in cm · Mittellage 1 cm, Amplitude 2 cm'),
    'fast': (lambda t: sin(8*pi*t), 'Zwei Perioden in einer halben Sekunde'),
    'phase': (lambda t: sin(pi*t-pi/2), 'Blau ist gegenüber Rot um 0,5 s nach rechts verschoben.'),
    'wavelength': (lambda x: sin(pi*x/2), 'Die Wellenberge liegen bei 1 m und 5 m.'),
    'super': (lambda x: 3*sin(x)+4*cos(x), '3 sin x + 4 cos x · Amplitude 5'),
}


def graph(name):
    fn, caption = GRAPHS[name]
    start, end, maximum = 0, 2*pi, 1
    labels = ('0', 'π/2', 'π', '3π/2', '2π')
    axis = 'x'
    if name in ('tan', 'cot', 'eqtan'):
        maximum = 3
    elif name == 'symmetry':
        start, end, labels = -pi, pi, ('−π','−π/2','0','π/2','π')
    elif name in ('asin', 'acos', 'atan'):
        start, end = -1, 1
        labels = ('−1','−0,5','0','0,5','1')
        maximum = pi if name == 'acos' else pi/2
        if name == 'atan':
            start, end, labels = -5, 5, ('−5','−2,5','0','2,5','5')
    elif name in ('wave', 'phase', 'fast'):
        axis, end, labels = 't (s)', 2, ('0','0,5','1','1,5','2')
        if name == 'fast':
            end, labels = .5, ('0','0,125','0,25','0,375','0,5')
        if name == 'wave':
            maximum = 3
    elif name == 'wavelength':
        axis, end, labels = 'x (m)', 8, ('0','2','4','6','8')
    elif name == 'super':
        maximum = 5
    elif name == 'eqfactor':
        maximum = 2
    low = {'acos': 0, 'wave': -1}.get(name, -maximum)
    def sx(x):
        return 56+366*(x-start)/(end-start)
    def sy(y):
        return 197-164*(y-low)/(maximum-low)
    origin = sx(0)
    parts = []
    for i, label in enumerate(labels):
        x = 56+366*i/4
        parts += [segment(x, 22, x, 207, 'grid'), text(x, 229, label)]
    ticks = [(low, str(low).replace('-', '−')), (maximum, str(maximum))]
    if name in ('asin','atan'):
        ticks = [(-pi/2,'−π/2'),(pi/2,'π/2')]
    if name == 'acos':
        ticks = [(0,'0'), (pi/2,'π/2'), (pi,'π')]
    if name == 'wave':
        ticks.append((1,'1'))
    for level, label in ticks:
        parts += [segment(56, sy(level), 422, sy(level), 'grid'), text(26, sy(level)+5, label)]
    parts += [segment(56, sy(0), 431, sy(0), 'axis'), segment(origin, 15, origin, 207, 'axis'),
              text(454, sy(0)+5, axis), text(origin-15, 17, 'y')]
    if name in ('tan','cot','eqtan'):
        for pole in ((0,pi,2*pi) if name=='cot' else (pi/2,3*pi/2)):
            parts.append(segment(sx(pole), 19, sx(pole), 207, 'guide'))
    if name in ('wave','atan'):
        for level in ((1,) if name == 'wave' else (-pi/2,pi/2)):
            parts.append(segment(56,sy(level),422,sy(level),'guide'))
    def curve(func, style):
        for run in _sample(func,start,end,low,maximum):
            coords = ' '.join(f'{sx(x):.2f},{sy(y):.2f}' for x,y in run)
            parts.append(path('M'+coords, style))
    if name in ('both','symmetry'):
        curve(cos,'measure')
    if name == 'phase':
        curve(lambda t: sin(pi*t),'measure')
    curve(fn,'curve')
    for key, level, points in (
        ('eqsin', .5, [pi/6,5*pi/6]), ('eqcos', -.5, [2*pi/3,4*pi/3]),
        ('eqtan', 1, [pi/4,5*pi/4]), ('eqshift', 0, [(2*i+1)*pi/4 for i in range(4)]),
        ('eqfactor', 0, [0,pi/3,pi,5*pi/3]), ('extrema', None, [i*pi/2 for i in range(5)]),
        ('asin', None, [-.5,.5]), ('acos', None, [-.5]), ('atan', None, [1]),
        ('wave', None, [.5,1.5]), ('wavelength', None, [1,5]),
    ):
        if name == key:
            if level:
                parts.append(segment(56,sy(level),422,sy(level),'measure'))
            for x in points:
                parts.append(dot(sx(x),sy(fn(x))))
    return ''.join(parts), caption


def triangle(name):
    if name == 'ssa':
        # Zwei Schnittpunkte des Kreises um C mit dem von A ausgehenden Strahl.
        x = 60 + 8*cos(pi/6)*32
        u, v = x-96, x+96
        return (path(f'M60 194 H{v} L{x} 66 Z', 'shape')
                + segment(x,66,u,194) + segment(x,66,x,194,'guide')
                + path(f'M{u} 194 A160 160 0 0 0 {v} 194','guide')
                + text(49,214,'A') + text(u-13,216,'B₂') + text(v+13,216,'B₁') + text(x,50,'C')
                + text(148,119,'b = 8') + text(x-76,144,'5') + text(x+79,137,'5')
                + text(140,184,'30°') + arc(60,194,44,0,30),
                'Zwei mögliche Grundseiten · rot markiert ist die Strecke CB₂.')
    if name == 'equi':
        return ('<circle class="curve" cx="240" cy="124" r="100"/>'
                + path('M240 24 L153.397 174 H326.603 Z','shape')
                + segment(240,124,326.603,174) + dot(240,124)
                + text(277,136,'R') + text(240,197,'a = 6') + text(213,127,'M'),
                'Gleichseitiges Dreieck mit Umkreis · Maße in cm')
    if name == 'general':
        # Die Basis AB ist horizontal. AC steigt unter 45°, BC unter 60°.
        x, y = 81 + 175*(1+1/sqrt(3)), 210
        return (path(f'M81 210 H{x} L256 35 Z','shape')
                + arc(81,y,40,0,45) + arc(x,y,36,120,180) + arc(256,35,34,225,300)
                + text(145,198,'45°') + text(x-53,196,'60°') + text(249,94,'75°')
                + text(137,117,'b') + text(339,113,'a = 6') + text(220,232,'c'),
                'Gegenüber den Winkeln 45°, 60° und 75° liegen a, b und c.')
    # C links, B rechts und A oben. Der eingeschlossene Winkel bei C ist γ.
    parts = [path('M133 210 H263 L237 29.867 Z','shape'),
             arc(133,210,41,0,60), text(189,192,'60°'),
             text(117,220,'C'), text(278,222,'B'), text(237,20,'A'),
             text(148,111,'b = 8'), text(291,119,'c = 7'), text(195,232,'a = 5')]
    if name == 'height':
        parts += [segment(237,30,237,210), path('M237 198 h-12 v12'), text(220,143,'h')]
    return ''.join(parts), 'Zwei Seiten und ihr eingeschlossener Winkel · Maße in cm'


def vector(name):
    parts = [path('M70 172 H410 M240 224 V12 M234 19 L240 12 L246 19 M403 166 L410 172 L403 178'),
             text(424,178,'x'), text(224,17,'y'), text(228,194,'0')]
    x = 120 if name == 'q2' else 360
    parts += [path(f'M{x} 172 V82 H240','guide'), segment(240,172,x,82,'curve'),
              dot(x,82), text(x,65,'(−4, 3)' if name=='q2' else '(4, 3)')]
    if name == 'rotate':
        parts += [segment(240,172,150,52), dot(150,52), text(137,35,'(−3, 4)'),
                  arc(240,172,40,36.869898,126.869898), text(265,110,'90°')]
    elif name == 'dot':
        parts += [segment(240,172,360,172), dot(360,172), text(321,197,'u = (4, 0)'),
                  text(291,110,'v'), arc(240,172,38,0,36.869898)]
    else:
        parts += [arc(240,172,40,0,143.130102 if name=='q2' else 36.869898),
                  text(287 if name=='q2' else 307,128 if name=='q2' else 163,'φ'),
                  text(x,195,'−4' if name=='q2' else '4'), text(219 if name!='q2' else 259,87,'3')]
    return ''.join(parts), 'Koordinatensystem · eine Einheit entspricht einem Fünftel der blauen Strecke.'


def practice(name):
    t = text
    if name == 'sector':
        return (path('M120 210 H330 A210 210 0 0 0 225 28.135 Z','shape')
                + arc(120,210,210,0,60) + arc(120,210,46,0,60) + t(188,183,'60°')
                + t(222,232,'r = 6') + t(325,99,'s = 2π'), 'Kreissektor · Längen in cm')
    if name == 'bearing':
        return (path('M180 217 V20 M173 29 L180 20 L187 29 M180 217 H391 M382 210 L391 217 L382 224')
                + path('M180 217 L280 43.795 V217 Z','shape') + segment(180,217,280,43.795)
                + arc(180,217,56,60,90) + t(201,129,'30°')
                + t(149,29,'Nord') + t(418,222,'Ost') + t(309,113,'10 km')
                + t(230,237,'5 km') + t(324,161,'8,66 km'), 'Kurswinkel von Norden im Uhrzeigersinn')
    if name == 'depression':
        return (path('M84 56 V206 H343.81 Z','shape') + path('M84 56 H383','guide')
                + arc(84,56,60,-30,0) + t(174,87,'30°') + t(49,136,'30 m')
                + t(214,231,'51,96 m') + t(369,190,'Boot')
                + segment(84,56,343.81,206), 'Tiefenwinkel zwischen Waagerechter und Sichtlinie')
    if name == 'tower':
        return (path('M80 212 H340 V17 H330 V212 M80 212 V192')
                + segment(80,192,330,17) + path('M80 192 H330','guide')
                + arc(80,192,52,0,35) + t(164,176,'35°') + t(205,235,'20 m')
                + t(383,111,'H') + t(43,208,'1,60 m') + dot(80,192),
                'Sichtlinie zur Turmspitze · Boden und Blickhöhe sind parallel.')
    if name == 'slope':
        return (path('M40 150 H440 V102 Z','shape') + segment(40,150,440,102)
                + t(240,178,'100 m') + t(438,87,'12 m') + t(222,104,'12 %'),
                'Steigungsdreieck mit gleichem Maßstab auf beiden Achsen')
    if name == 'shadow':
        return (path('M140 205 H320 V25 Z','shape') + segment(140,205,320,205)
                + arc(140,205,41,0,45) + t(206,187,'45°') + t(360,124,'6 m') + t(230,230,'6 m'),
                'Mast rechts · Schatten auf dem Boden')
    if name == 'ladder':
        return (path('M87 214 H308 V24 M316 24 V214') + segment(204,214,308,34)
                + arc(204,214,40,0,60) + t(260,188,'60°') + t(214,116,'4 m')
                + t(256,236,'2 m') + t(363,123,'3,46 m'), 'Leiter an einer senkrechten Wand')
    raise KeyError(name)


def drawing(name):
    if name in GRAPHS:
        return graph(name)
    if name.startswith('u'):
        return unit(float(name[1:]))
    if name in ('right','side_a','side_b','legs','thirty','fortyfive'):
        return right(name)
    if name in ('general','sas','height','ssa','equi'):
        return triangle(name)
    if name in ('q2','vector','dot','rotate'):
        return vector(name)
    return practice(name)


def diagram(name, title):
    body, caption = drawing(name)
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'class="plots" role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">'
            + body + '</g></svg></div>'
            + f'<p class="caption">{escape(caption)}</p>')
