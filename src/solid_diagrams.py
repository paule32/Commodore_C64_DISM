"""Beschriftete Schrägbilder und Schnitte für die Beispiele unter Volumen."""
from html import escape


def path(d, style='shape'):
    return f'<path class="{style}" fill-rule="evenodd" d="{d}"/>'


def text(x, y, label):
    return f'<text x="{x}" y="{y}">{escape(str(label))}</text>'


def ellipse(x, y, a, b, style='shape'):
    return f'<ellipse class="{style}" cx="{x}" cy="{y}" rx="{a}" ry="{b}"/>'


def box(name):
    # Vorderfläche mit schräg nach hinten projizierten Tiefenkanten.
    w, h, dx, dy, length, depth, height = {
        'grid': (184, 92, 81, 60, '4', '3', '2'),
        'cube': (140, 140, 68, 46, '4', '4', '4'),
        'box': (300, 75, 58, 38, '12', '4', '3'),
        'bore': (240, 120, 84, 63, '8', '6', '4'),
        'tank': (240, 150, 56, 38, '80', '40', '50'),
        'units': (140, 140, 68, 46, '1 m', '1 m', '1 m'),
    }[name.removesuffix('_d')]
    x, y = (480-w-dx)//2, (244+h+dy)//2
    parts = [path(f'M{x} {y} h{w} v-{h} h-{w} Z'),
             path(f'M{x} {y-h} l{dx} -{dy} h{w} l-{dx} {dy} Z'),
             path(f'M{x+w} {y} l{dx} -{dy} v-{h} l-{dx} {dy} Z'),
             path(f'M{x} {y} l{dx} -{dy} h{w} M{x+dx} {y-dy} v-{h}', 'guide'),
             text(x+w/2, y+21, length), text(x-25, y-h/2, height),
             text(x+w+dx/2+14, y-dy/2+14, depth)]
    if name in ('grid', 'units'):
        a, b, c = (4, 3, 2) if name == 'grid' else (10, 10, 10)
        for i in range(1, a):
            parts.append(path(f'M{x+w*i/a} {y} v-{h} l{dx} -{dy}', 'axis'))
        for i in range(1, b):
            parts.append(path(f'M{x+dx*i/b} {y-h-dy*i/b} h{w} v{h}', 'axis'))
        for i in range(1, c):
            parts.append(path(f'M{x} {y-h*i/c} h{w} l{dx} -{dy}', 'axis'))
    if name.endswith('_d'):
        parts += [path(f'M{x} {y} L{x+w+dx} {y-dy-h}', 'measure'),
                  text(200 if name == 'box_d' else 222, 125 if name == 'box_d' else 112, 'd')]
        if name == 'cube_d':
            parts += [path(f'M{x} {y} l{w+dx} -{dy}', 'axis'), text(241, 209, 'f')]
    if name == 'tank':
        parts += [path(f'M{x} {y} h{w} l{dx} -{dy} v-90 h-{w} l-{dx} {dy} Z', 'water'),
                  path(f'M{x} {y-90} h{w} l{dx} -{dy} h-{w} Z'),
                  path(f'M{x+32} {y} v-90', 'measure'), text(x+102, y-55, 'h = 30')]
    if name == 'bore':
        parts += [ellipse(240, 61, 33, 11), ellipse(240, 181, 33, 11, 'guide'),
                  path('M207 61 v120 M273 61 v120', 'guide'),
                  path('M240 61 h33', 'measure'), text(303, 52, 'r = 1')]
    return ''.join(parts)


def circular(name):
    # Gemeinsame Mittelachse für die parallelen Kreise.
    r, top, y, z, radius, height = {
        'cyl': (60, 60, 200, 40, 'r = 3', 'h = 8'),
        'disk': (96, 96, 184, 56, 'r = 3', 'h = 4'),
        'cone': (120, 0, 186, 26, 'r = 3', 'h = 4'),
        'frustum': (150, 60, 180, 60, 'R = 5', 'h = 4'),
    }[name]
    d = f'M{240-r} {y} L{240-top} {z} H{240+top} L{240+r} {y} A{r} {r/4} 0 0 1 {240-r} {y} Z'
    result = [path(d), path(f'M{240-r} {y} A{r} {r/4} 0 0 1 {240+r} {y}', 'guide'),
              path(f'M240 {z} V{y} h{r}', 'measure'),
              text(209, (y+z)/2+18, height),
              text(240+r/2, y-r/4-10, radius)]
    if top:
        result.append(ellipse(240, z, top, top/4))
    if name == 'frustum':
        result += [path('M240 60 h60', 'measure'), text(273, 35, 'r = 2')]
    if name in ('cone', 'frustum'):
        result.append(text(355 if name == 'cone' else 387, 106, 's = 5'))
    return ''.join(result)


def drawing(name):
    t = text
    if name in ('grid', 'cube', 'cube_d', 'box', 'box_d', 'bore', 'tank', 'units'):
        return box(name)
    if name in ('cyl', 'disk', 'cone', 'frustum'):
        return circular(name)
    if name == 'cyl_net':
        return (path('M146 83 h188 v80 H146 Z') + ellipse(240, 53, 30, 30)
                + ellipse(240, 193, 30, 30) + t(240, 128, '2πr = 6π') + t(375, 128, 'h = 8'))
    if name == 'tube':
        return (path('M44 120 a92 92 0 1 0 184 0 a92 92 0 1 0 -184 0 Z '
                     'M67 120 a69 69 0 1 0 138 0 a69 69 0 1 0 -138 0 Z')
                + path('M136 51 V120 H228', 'measure') + t(105, 86, 'r = 3') + t(169, 141, 'R = 4')
                + path('M268 28 h184 v23 H268 Z M268 189 h184 v23 H268 Z')
                + path('M268 51 V189 M452 51 V189', 'guide') + t(360, 126, 'Hohlraum') + t(360, 235, 'h = 8'))
    if name in ('sphere', 'half'):
        body = (ellipse(240, 122, 96, 96) if name == 'sphere' else
                path('M144 122 A96 96 0 0 1 336 122 A96 24 0 0 1 144 122 Z'))
        return (body + ellipse(240, 122, 96, 24, 'guide') + path('M240 122 H336', 'measure')
                + t(278, 89, 'r = 3') + t(240, 239 if name == 'sphere' else 176, 'd = 6'))
    if name == 'shell':
        return (path('M140 123 a100 100 0 1 0 200 0 a100 100 0 1 0 -200 0 Z '
                     'M160 123 a80 80 0 1 0 160 0 a80 80 0 1 0 -160 0 Z')
                + path('M240 43 V123 H340', 'measure') + t(211, 89, 'r = 4') + t(274, 145, 'R = 5'))
    if name in ('cap', 'zone'):
        cap = name == 'cap'
        return (ellipse(240, 123, 100, 100, 'guide')
                + path('M160 63 A100 100 0 0 1 320 63 Z' if cap else
                       'M160 63 H320 A100 100 0 0 1 320 183 H160 A100 100 0 0 1 160 63 Z')
                + path('M240 123 L160 63 M240 63 H320', 'measure')
                + t(182, 119, 'R = 5') + t(283, 84, 'a = 4') + t(225, 144, 'M')
                + path('M240 123 V23 H365 M320 63 H365' if cap else
                       'M240 63 V183 M320 63 H365 M320 183 H365', 'guide')
                + path('M365 23 V63' if cap else 'M365 63 V183', 'measure')
                + t(403, 48 if cap else 129, 'h = 2' if cap else 'h = 6')
                + ('' if cap else t(280, 173, 'b = 4')))
    if name in ('ellipsoid', 'spheroid'):
        a, c = (150, 90) if name == 'ellipsoid' else (144, 96)
        return (ellipse(240, 123, a, c) + ellipse(240, 123, a, 34, 'guide')
                + path(f'M240 {123-c} V123 h{a} M240 123 l-92 26', 'measure')
                + t(274, 80, 'c = 3' if c == 90 else 'c = 2')
                + t(311, 114, 'a = 5' if a == 150 else 'a = 3')
                + t(185, 176, 'b = 4' if a == 150 else 'b = 3'))
    if name in ('cone_cut', 'sq_cut', 'tri_cut'):
        return (path('M120 196 L240 36 L360 196 Z') + path('M240 36 V196 h120 M240 184 h12 v12', 'measure')
                + t(202, 156, 'h = 4') + t(338, 106, 's = 5')
                + t(300, 220, {'cone_cut':'r = 3', 'sq_cut':'a/2 = 3', 'tri_cut':'b/2 = 3'}[name]))
    if name == 'fr_cut':
        return (path('M65 193 L170 53 H310 L415 193 Z') + path('M310 53 V193 h105 M310 181 h12 v12', 'measure')
                + t(265, 132, 'h = 4') + t(391, 108, 's = 5') + t(363, 218, 'R − r = 3') + t(240, 42, '2r = 4'))
    if name in ('square', 'rect', 'stump'):
        # Die Spitze trifft senkrecht über dem Mittelpunkt der Grundfläche ein.
        a, b = ('6', '6') if name != 'rect' else ('18', '10')
        result = (path('M100 210 H310 L380 152 H170 Z') + t(202, 234, 'a = 6' if a == '6' else 'l = 18')
                  + t(377, 205, 'b = 10' if b == '10' else '6'))
        if name == 'stump':
            return (result + path('M100 210 L170 81 H275 L310 210 Z M275 81 L310 52 L380 152 L310 210 Z')
                    + path('M170 81 L205 52 H310 L275 81 Z') + path('M170 152 L205 52', 'guide')
                    + path('M240 66 V181', 'measure') + t(211, 130, 'H = 6') + t(254, 42, '3'))
        return (result + path('M100 210 L240 23 L310 210 Z M310 210 L240 23 L380 152 Z')
                + path('M170 152 L240 23 M170 152 L310 210 M100 210 L380 152', 'guide')
                + path('M240 23 V181', 'measure') + t(211, 144, 'h = 4' if a == '6' else 'h = 12'))
    if name == 'rect_cut':
        return (path('M74 194 H139 V38 Z M270 194 H387 V38 Z')
                + path('M139 38 V194 M387 38 V194', 'measure')
                + t(65, 110, '13') + t(306, 110, '15') + t(161, 130, '12') + t(410, 130, '12')
                + t(106, 218, 'b/2 = 5') + t(329, 218, 'l/2 = 9'))
    if name in ('tri', 'roof'):
        roof = name == 'roof'
        top = 140 if roof else 210
        ridge = 88 if roof else 82
        parts = [path(f'M72 {top} L168 {ridge} L264 {top} Z'),
                 path(f'M168 {ridge} l130 -50 l96 {top-ridge} l-130 50 Z'),
                 path(f'M72 {top} l130 -50 h192 M202 {top-50} L298 {ridge-50}', 'guide'),
                 path(f'M168 {ridge} V{top}', 'measure'), t(168, 232, 'b = 6'),
                 t(385, 82 if not roof else 50, 'l = 10' if roof else 'l = 8')]
        if roof:
            parts.extend([path('M72 140 H264 V210 H72 Z M264 140 l130 -50 v70 l-130 50 Z'),
                          t(43, 178, '4'), t(201, 130, '2')])
        else:
            parts.append(t(136, 167, 'h = 4'))
        return ''.join(parts)
    if name in ('tetra', 'regular'):
        return (path('M94 180 L218 220 L378 148 Z M94 180 L240 25 L218 220 Z M218 220 L240 25 L378 148 Z')
                + path('M240 25 V182', 'measure') + t(270, 129, 'H' if name == 'regular' else 'H = 6')
                + t(141, 225, 'a = 6' if name == 'regular' else 'b = 6'))
    if name == 'slant':
        return (path('M64 206 H268 L388 46 H184 Z') + path('M268 46 V206 M268 58 h12 v-12', 'measure')
                + t(235, 137, 'H = 4') + t(370, 130, 's = 5') + t(328, 34, 'x = 3'))
    if name == 'hex':
        return (path('M136 123 l52 -90 h104 l52 90 l-52 90 H188 Z')
                + path('M136 123 H344 M188 33 L292 213 M188 213 L292 33', 'guide')
                + t(240, 235, 'a = 2') + t(398, 128, 'H = 6'))
    if name == 'trap':
        return (path('M60 63 H420 L360 183 H120 Z') + path('M240 63 V183', 'measure')
                + t(240, 50, '6') + t(240, 208, '4') + t(284, 130, 't = 2'))
    if name == 'parabola':
        return (path('M168 27 Q240 411 312 27 Z') + path('M240 219 V27 H312', 'measure')
                + t(274, 19, 'R = 3') + t(130, 115, 'H = 8'))
    if name == 'torus':
        return (ellipse(135, 125, 42, 42) + ellipse(345, 125, 42, 42)
                + path('M240 24 V220', 'guide') + path('M240 125 H345 V83', 'measure')
                + t(274, 114, 'R = 5') + t(297, 69, 'r = 2') + t(240, 238, 'Drehachse'))
    if name == 'step':
        return (path('M96 212 V62 H246 V122 H336 V212 Z')
                + path('M96 62 l48 -32 h150 l-48 32 Z M246 62 l48 -32 v60 l-48 32 Z')
                + path('M246 122 l48 -32 h90 l-48 32 Z M336 122 l48 -32 v90 l-48 32 Z')
                + path('M96 122 H246 M246 62 H336 V122', 'guide')
                + t(213, 235, '8') + t(75, 175, '3') + t(75, 99, '2') + t(167, 87, '5')
                + t(313, 54, '3') + t(380, 218, '4'))
    if name == 'capsule':
        return (path('M150 33 H330 A90 90 0 0 1 330 213 H150 A90 90 0 0 1 150 33 Z')
                + path('M150 33 V213 M330 33 V213', 'guide') + path('M330 123 h90', 'measure')
                + t(371, 112, 'r = 3') + t(240, 130, 'h = 6') + t(240, 235, 'L = 12'))
    if name in ('liter', 'displace'):
        items = []
        for x, amount, h in ([(190, 750, 135)] if name == 'liter' else [(87, 120, 108), (293, 165, 148.5)]):
            items.extend([path(f'M{x} 210 h100 v-{h} h-100 Z', 'water'),
                          path(f'M{x} 30 V210 h100 V30', 'axis'), t(x+50, 201-h, f'{amount} ml')])
            for i in range(11):
                items.append(path(f'M{x} {210-18*i} h10', 'axis'))
            if amount == 165:
                items.append(path('M321 208 L313 174 L339 141 L373 161 L370 197 L355 208 Z'))
        return ''.join(items)
    if name == 'scale':
        return (path('M42 200 h24 v-12 h-24 Z M168 200 h240 v-120 H168 Z')
                + path('M42 188 l6 -4 h24 l-6 4 M66 200 l6 -4 v-12 M168 80 l60 -40 h240 l-60 40 M408 200 l60 -40 V40', 'axis')
                + t(57, 224, '4 cm') + t(288, 224, '40 cm') + t(285, 146, '24 l') + t(56, 162, '24 cm³'))
    raise KeyError(name)


def diagram(name, title):
    special = {
        'units': 'Ein Würfel mit 10 × 10 × 10 Teilwürfeln zu je 1 dm³.',
        'displace': 'Messstand vor und nach dem Eintauchen',
        'liter': 'Ein Teilstrich entspricht 100 ml.',
        'scale': 'Modell und Original im Längenverhältnis 1 zu 10',
        'slant': 'Seitenschnitt in cm · Grundfläche G = 24 cm²',
        'tube': 'Quer- und Längsschnitt in cm',
        'torus': 'Achsenschnitt in cm · zwei kreisförmige Querschnitte',
        'cyl_net': 'Abwicklung des Zylinders in cm',
        'hex': 'Grundfläche in cm · sechs gleichseitige Dreiecke',
        'rect_cut': 'Zwei rechtwinklige Teildreiecke in cm',
        'trap': 'Kanalquerschnitt in m',
    }
    unit = 'm' if name in ('tri', 'tri_cut', 'roof') else 'cm'
    section = name.endswith('_cut') or name in ('shell', 'zone', 'cap', 'parabola', 'capsule')
    caption = special.get(name, ('Schnitt in ' if section else 'Schrägbild in ') + unit)
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'class="plots" role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">'
            + drawing(name) + '</g></svg></div>'
            + f'<p class="caption">{caption}</p>')
