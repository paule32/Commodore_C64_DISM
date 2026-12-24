"""Maßstäbliche SVG-Skizzen für die Flächenbeispiele aus Stage 828."""
from html import escape
from math import cos, sin, pi


def _polygon(points):
    coords = ' '.join(f'{x:.3f},{y:.3f}' for x, y in points)
    return f'<polygon class="shape" points="{coords}"/>'


def _path(d, style='guide'):
    return f'<path class="{style}" fill-rule="evenodd" d="{d}"/>'


def _label(x, y, text):
    return f'<text x="{x}" y="{y}">{escape(text)}</text>'


def _regular(n):
    # Die untere Kante ist waagerecht. Der Inkreisradius ist ihr Abstand
    # vom Zentrum, die Strahlen zu den Ecken sind die Umkreisradien.
    points = [(240+96*cos(pi/2+(2*i-1)*pi/n), 120+96*sin(pi/2+(2*i-1)*pi/n))
              for i in range(n)]
    result = [_polygon(points)]
    for x, y in points:
        result.append(_path(f'M240 120 L{x:.3f} {y:.3f}'))
    y = points[0][1]
    result += [_path(f'M240 120 V{y:.3f} h9 v-9 h-9', 'measure'),
               _label(252, 183, 'ρ'), _label(240, y+21, 'a')]
    if n == 6:
        result.append(_label(302, 111, 'R'))
    return ''.join(result)


def _coordinates(name):
    points = {
        'coords': [(1,1),(7,1),(7,5),(1,5)],
        'coords_tri': [(1,1),(7,1),(4,5)],
        'coords_para': [(0,0),(4,1),(6,4),(2,3)],
        'coords_poly': [(1,1),(7,1),(5,4),(1,4)],
    }[name]
    def screen(x, y):
        return 112+32*x, 210-32*y
    items = []
    for i in range(9):
        x, y = screen(i,0)
        items.extend((_path(f'M{x} 18 V210','grid'), _label(x,231,str(i))))
    for j in range(1,7):
        x, y = screen(0,j)
        items.extend((_path(f'M112 {y} H368','grid'), _label(94,y+5,str(j))))
    items += [_path('M112 12 V210 H385 M106 20 L112 12 L118 20 M377 204 L385 210 L377 216','axis'),
              _label(402,215,'x'), _label(68,23,'y'),
              _polygon([screen(*pt) for pt in points])]
    for i,(u,v) in enumerate(points):
        x,y = screen(u,v)
        tx = x + (-14 if i in (0,3) else 14)
        ty = y + (16 if i < 2 else -8)
        if name == 'coords_para' and i == 0:
            tx,ty = 94,202
        items += [f'<circle class="point" cx="{x}" cy="{y}" r="3.5"/>',
                  _label(tx,ty,'PQRS'[i])]
    return ''.join(items)


def _drawing(name):
    if name.startswith('coords'):
        return _coordinates(name)
    if name in ('pent','hex','oct'):
        return _regular({'pent':5, 'hex':6, 'oct':8}[name])
    if name in ('grid','rect','square'):
        a,b = {'grid':(6,4),'rect':(8,6),'square':(5,5)}[name]
        scale = 180/b
        x = 240-a*scale/2
        items = [_polygon([(x,30),(480-x,30),(480-x,210),(x,210)]),
                 _label(240,233,f'a = {a}'), _label(520-x,125,f'a = {b}' if name == 'square' else f'b = {b}')]
        if name == 'grid':
            items += [_path(f'M{x+i*scale} 30 V210','grid') for i in range(1,a)]
            items += [_path(f'M{x} {30+j*scale} H{480-x}','grid') for j in range(1,b)]
        else:
            items.extend((_path(f'M{x} 210 L{480-x} 30'), _label(226,104,'d')))
        return ''.join(items)
    if name in ('tri','equilateral','right'):
        x,y,z = {'tri':(108,210,240),'equilateral':(136,210,240),'right':(172,210,172)}[name]
        end = {'tri':372,'equilateral':344,'right':307}[name]
        top = {'tri':34,'equilateral':210-104*3**0.5,'right':30}[name]
        items = [_polygon([(x,y),(end,y),(z,top)]),
                 _path(f'M{z} 210 h12 v-12 h-12','measure')]
        if name == 'right':
            items += [_label(240,233,'a = 3'), _label(133,125,'b = 4'), _label(270,110,'c = 5')]
        else:
            side = '5' if name == 'tri' else '6'
            items += [_path(f'M240 {top} V210'), _label(240,233,'g = 6'),
                      _label(267,149,'h = 4' if name == 'tri' else 'h'),
                      _label((x+240)/2-18,118,side),_label((end+240)/2+18,118,side)]
        return ''.join(items)
    if name == 'circle':
        return ('<circle class="shape" cx="240" cy="120" r="96"/>'
                + _path('M144 120 H240') + _path('M240 120 H336','measure')
                + _label(285,108,'r = 4') + _label(240,237,'d = 8'))
    if name == 'half':
        return (_path('M88 188 A152 152 0 0 1 392 188 Z','shape')
                + _path('M240 188 V36','measure') + _label(277,126,'r = 4')
                + _label(240,215,'d = 8'))
    if name in ('ellipse','focus'):
        items = ['<ellipse class="shape" cx="240" cy="120" rx="160" ry="96"/>',
                 _path('M80 120 H400 M240 24 V216')]
        if name == 'ellipse':
            items += [_path('M240 24 V120 H400','measure'),
                      _label(320,108,'a = 5'),_label(274,71,'b = 3')]
        else:
            for x,label in ((112,'F₁'),(368,'F₂')):
                items += [f'<circle class="point" cx="{x}" cy="120" r="4"/>',
                          _label(x,141,label)]
            items += [_path('M112 120 L240 24 L368 120','measure'),
                      _label(304,142,'c = 4'),_label(186,102,'5'),_label(294,102,'5')]
        return ''.join(items)
    if name in ('sector','quarter','segment'):
        # Radius 180, Mittelpunktswinkel 60° bzw. 90°.
        if name == 'sector':
            return (_path('M128 203 H308 A180 180 0 0 0 218 47.115 Z','shape')
                    + _path('M164 203 A36 36 0 0 0 146 171.823','measure')
                    + _label(191,176,'60°') + _label(218,226,'r = 6'))
        shape = _path('M150 210 H330 A180 180 0 0 0 150 30 Z','shape')
        if name == 'segment':
            shape = (_path('M330 210 A180 180 0 0 0 150 30 Z','shape')
                     + _path('M150 30 V210 H330') + _label(267,111,'A'))
        return (shape + _path('M150 195 h15 v15','measure')
                + _label(240,232,'r = 4') + _label(112,127,'r = 4'))
    if name == 'ring':
        return (_path('M140 120 a100 100 0 1 0 200 0 a100 100 0 1 0 -200 0 Z '
                      'M180 120 a60 60 0 1 0 120 0 a60 60 0 1 0 -120 0 Z','shape')
                + _path('M240 60 V120 H340','measure') + _label(214,107,'r = 3')
                + _label(267,143,'R = 5'))
    if name in ('rhombus','kite'):
        y = 120 if name == 'rhombus' else 88
        dx = 128 if name == 'rhombus' else 88
        top,bottom = (24,216) if name=='rhombus' else (22,220)
        items = [_polygon([(240,top),(240+dx,y),(240,bottom),(240-dx,y)]),
                 _path(f'M240 {top} V{bottom} M{240-dx} {y} H{240+dx}'),
                 _path(f'M240 {y-10} h10 v10','measure')]
        if name == 'rhombus':
            items += [_label(302,109,'e = 8'),_label(270,157,'f = 6'),_label(325,62,'a = 5')]
        else:
            items += [_label(194,109,'f = 8'),_label(272,76,'p = 3'),_label(267,136,'q = 6')]
        return ''.join(items)
    if name == 'trap':
        return (_polygon([(50,196),(430,196),(316,44),(164,44)])
                + _path('M164 44 V196 M316 44 V196 M107 120 H373')
                + _path('M164 184 h12 v12','measure')
                + _label(240,32,'c = 4') + _label(240,220,'a = 10')
                + _label(240,109,'m = 7') + _label(200,158,'h = 4'))
    if name == 'para':
        return (_polygon([(50,196),(316,196),(430,44),(164,44)])
                + _path('M164 44 V196 M316 44 V196')
                + _path('M164 184 h12 v12','measure')
                + _label(185,221,'a = 7') + _label(202,127,'h = 4') + _label(411,131,'b = 5'))
    if name == 'lshape':
        return (_path('M120 210 V30 H270 V90 H360 V210 Z','shape')
                + _path('M270 30 H360 V90 M120 90 H270')
                + _label(240,232,'8') + _label(100,125,'6')
                + _label(315,22,'3') + _label(378,65,'2'))
    if name == 'hole':
        return (_path('M90 30 H390 V210 H90 Z M180 120 a60 60 0 1 0 120 0 a60 60 0 1 0 -120 0 Z','shape')
                + _path('M240 120 H300','measure') + _label(263,109,'r = 2')
                + _label(240,232,'10') + _label(410,125,'6'))
    if name == 'frame':
        return (_path('M96 24 H384 V216 H96 Z M120 48 H360 V192 H120 Z','shape')
                + _label(240,237,'12') + _label(406,125,'8') + _label(240,127,'10 × 6'))
    if name == 'stadium':
        return (_path('M100 50 H380 A70 70 0 0 1 380 190 H100 A70 70 0 0 1 100 50 Z','shape')
                + _path('M100 50 V190 M380 50 V190') + _path('M380 120 H450','measure')
                + _label(240,37,'l = 8') + _label(410,109,'r = 2') + _label(240,128,'8 × 4'))
    if name == 'overlap':
        return (_path('M60 30 H276 V174 H60 Z','shape') + _path('M204 66 H420 V210 H204 Z','shape')
                + _label(130,100,'6 × 4') + _label(240,125,'2 × 3') + _label(345,146,'6 × 4'))
    if name == 'angle':
        from math import sqrt
        shift = 90*sqrt(3)
        return (_polygon([(38,172),(278,172),(278+shift,82),(38+shift,82)])
                + _path(f'M{38+shift} 82 V172 h12 v-12 h-12')
                + _path('M84 172 A46 46 0 0 0 77.837 149','measure')
                + _label(111,160,'30°') + _label(157,198,'a = 8')
                + _label(104,109,'b = 6') + _label(230,131,'h = 3'))
    if name == 'units':
        return (_path('M40 43 H440 V203 H40 Z','shape')
                + _path('M200 43 V203 M360 43 V203')
                + _label(120,128,'1 m²') + _label(280,128,'1 m²') + _label(400,128,'0,5 m²')
                + _label(240,27,'2,5 m') + _label(240,226,'2,5 m²'))
    if name in ('mixed','field','scale'):
        width, a, b = {'mixed': (288,'1,2 m','75 cm'), 'field':(375,'250 m','120 m'),
                       'scale': (270,'6 cm','4 cm')}[name]
        left = (480-width)/2
        return (_polygon([(left,30),(480-left,30),(480-left,210),(left,210)])
                + _label(240,232,a) + _label(240,124,b)
                + _path('M240 30 V100 M240 137 V210'))
    if name == 'similar':
        return (_polygon([(108,32),(372,32),(372,208),(108,208)])
                + _path('M240 32 V208 M108 120 H372')
                + ''.join(_label(x,y,'24 cm²') for x in (174,306) for y in (81,169))
                + _label(240,232,'12') + _label(390,125,'8'))
    raise KeyError(name)


def diagram(name, title):
    unit = 'dm' if name == 'half' else 'm' if name == 'stadium' else 'cm'
    caption = ('Eine Rasterweite entspricht einer Längeneinheit.' if name.startswith('coords')
               else 'Längen in ' + unit)
    caption = {'units':'Höhe der drei Teilflächen jeweils 1 m', 'mixed':'Maße der Tischplatte',
               'field':'Maße des Feldes', 'scale':'Zeichnung im Maßstab 1 zu 100'}.get(name,caption)
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'class="plots" role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">'
            + _drawing(name) + '</g></svg></div>'
            + f'<p class="caption">{caption}</p>')
