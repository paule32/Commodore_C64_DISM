"""Steuerlogik und Pixelbeispiele für sechs vereinfachte Grafikprozessoren."""
from html import escape
from itertools import product
import json
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


class Pixel(NamedTuple):
    row: int
    source: tuple
    target: tuple
    result: tuple
    effect: str

    def trace(self):
        return tuple((name, *map(str, rgb)) for name, rgb in (
            ('Ziel', self.target), ('Quelle', self.source), ('Ergebnis', self.result)))


def control(mode, inputs):
    """Alle Eingänge sind Einzelbits. Die Ausgänge hängen nur von diesen Bits ab."""
    if mode == 'BLIT':
        e, m, k = inputs
        return (e & m & (1-k),)
    if mode == 'SPR':
        s, h, p = inputs
        return (s & h, s & ((1-h) | p))
    if mode == 'ZBUF':
        d, t, z = inputs
        return (d & ((1-t) | z),)
    if mode == 'MIX':
        a1, a0 = inputs
        return (2*a1+a0, a1 | a0)
    if mode == 'SHD':
        e, s1, s0 = inputs
        return (('RGB', 'INV', 'GRAU', 'ROT')[2*s1+s0], e)
    if mode == 'SIMD':
        return (sum(inputs),)
    raise ValueError('Unbekanntes GPU-Modell')


def shade(rgb, op):
    r, g, b = rgb
    if op == 'RGB':
        return rgb
    if op == 'INV':
        return (255-r, 255-g, 255-b)
    if op == 'GRAU':
        return ((r+g+b+1)//3,) * 3
    if op == 'ROT':
        return (r, 0, 0)
    raise ValueError('Unbekannte Farboperation')


# Die Masken sind je acht Zeilen mit dem linken Bildpunkt im höchstwertigen Bit.
DIAMOND = (0x18, 0x3C, 0x7E, 0xFF, 0xFF, 0x7E, 0x3C, 0x18)
SHIP = (0x18, 0x18, 0x3C, 0xBD, 0xFF, 0xDB, 0xA5, 0x24)


def mask_bit(mask, x, y):
    return (mask[y] >> (7-x)) & 1


class GPU(NamedTuple):
    kind: str
    title: str
    meaning: str
    mode: str
    inputs: tuple
    outputs: tuple
    equations: tuple
    example: str
    focus: tuple

    def pixel(self, x, y):
        if not (0 <= x < 8 and 0 <= y < 8):
            raise ValueError('Koordinaten außerhalb des Bildes')
        target = (31, 70, 114) if (x+y) % 2 else (44, 94, 143)
        source = (255, 202, 72)
        if self.mode == 'BLIT':
            e = int(y != 2)
            m = mask_bit(DIAMOND, x, y)
            k = int(x in (0, 3))
            inputs = (e, m, k)
            source = (255, 0, 255) if k else (255, 218-14*y, 65)
            effect = ('Kopieren gesperrt.' if not e else 'Außerhalb der Maske.' if not m else
                      'Magenta ist transparent.' if k else 'Die Quelle ersetzt die Zielfarbe.')
        elif self.mode == 'SPR':
            s, h, p = mask_bit(SHIP, x, y), int(y in (2, 5)), int(x >= 4)
            inputs = (s, h, p)
            target = (190, 75, 96) if h else (28, 54, 96)
            source = (255, 196, 60) if y >= 6 else (70, 224, 204)
            collision, write = control(self.mode, inputs)
            effect = ('Transparenter Sprite-Punkt.' if not s else
                      'Kollision. Der Hintergrund bleibt sichtbar.' if not write else
                      'Kollision. Der Sprite hat Vorrang.' if collision else 'Der Sprite ist sichtbar.')
        elif self.mode == 'ZBUF':
            d, t = int(x <= y), int(x >= 4)
            depth = 2 if y % 2 == 0 else 6
            z = int(depth < 4)
            inputs = (d, t, z)
            source = (56, 205, 159) if z else (243, 148, 71)
            effect = f'Tiefe {depth}, gespeichert 4. ' + (
                'Außerhalb des Dreiecks.' if not d else 'Tiefentest aus.' if not t else
                'Der neue Punkt liegt näher.' if z else 'Der neue Punkt liegt dahinter.')
        elif self.mode == 'MIX':
            a = x // 2
            inputs = (a >> 1, a & 1)
            target, source = (24, 72, 174), (252, 153, 45)
            effect = ('Nur die Zielfarbe bleibt erhalten.', 'Ein Drittel Quelle und zwei Drittel Ziel.',
                      'Zwei Drittel Quelle und ein Drittel Ziel.', 'Nur die Quellfarbe bleibt erhalten.')[a]
        elif self.mode == 'SHD':
            inputs = (int(y not in (0, 7)), y // 4, x // 4)
            source = (80 + 54*(x % 4), 52 + 55*(y % 4), 210 - 32*(x % 4))
            op, write = control(self.mode, inputs)
            effect = ('Schreiben gesperrt.' if not write else
                      {'RGB': 'Die Farbe bleibt unverändert.', 'INV': 'Jeder Kanal wird von 255 abgezogen.',
                       'GRAU': 'Der gerundete Mittelwert bestimmt alle drei Kanäle.',
                       'ROT': 'Nur der Rotkanal bleibt erhalten.'}[op])
        else:
            group = 2*y + x//4
            inputs = tuple((group >> shift) & 1 for shift in (3, 2, 1, 0))
            lane = x % 4
            source = (60, 218, 172)
            effect = 'Spur ' + 'ABCD'[lane] + (' schreibt.' if inputs[lane] else ' ist gesperrt.')
            effect += f' Aktiv sind {sum(inputs)} von 4 Spuren.'

        outputs = control(self.mode, inputs)
        if self.mode == 'MIX':
            n = outputs[0]
            result = tuple((n*s + (3-n)*d + 1)//3 for s, d in zip(source, target))
        elif self.mode == 'SHD':
            result = shade(source, outputs[0]) if outputs[1] else target
        elif self.mode == 'SIMD':
            result = source if inputs[x % 4] else target
        else:
            result = source if outputs[-1] else target
        row = sum(bit << i for i, bit in enumerate(reversed(inputs)))
        return Pixel(row, source, target, result, effect)

    def truth_table(self):
        rows = tuple(tuple(map(str, (*inputs, *control(self.mode, inputs))))
                     for inputs in product((0, 1), repeat=len(self.inputs)))
        return self.inputs + self.outputs, rows, self.pixel(*self.focus).row

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        return DigitalFact(self.kind, self.title, self.meaning, gpu_svg(self, dark),
                           headers, rows, self.example, ('RGB', 'R', 'G', 'B'),
                           self.pixel(*self.focus).trace(), selected, trace_label='Farbwerte',
                           svg_height=202, equations=self.equations, compact_trace=True)


GPUS = (
    GPU('Blitter', '2D-Grafikprozessor mit Blitter',
        'Ein Blitter kopiert Bildbereiche. E gibt das Kopieren frei, M markiert die Kopiermaske. '
        'Bei K = 1 hat der Quellpunkt die transparente Schlüsselfarbe Magenta.',
        'BLIT', ('E', 'M', 'K'), ('W',), ('W = E ∧ M ∧ ¬K',),
        'Eine Raute wird auf ein blaues Muster kopiert. In Zeile 2 ist das Kopieren gesperrt. '
        'In Spalte 3 bleibt die Raute wegen der Schlüsselfarbe durchsichtig.', (4, 4)),
    GPU('Sprites', 'Grafikprozessor mit Sprite-Einheit',
        'Ein Sprite ist ein bewegliches Bildobjekt. S steht für einen deckenden Sprite-Punkt, '
        'H für einen belegten Hintergrundpunkt. P gibt dem Sprite Vorrang. C meldet eine Kollision '
        'unabhängig davon, welche Farbe sichtbar wird.',
        'SPR', ('S', 'H', 'P'), ('C', 'W'), ('C = S ∧ H', 'W = S ∧ (¬H ∨ P)'),
        'Ein Raumschiff kreuzt zwei rote Balken. Links gewinnt der Balken, rechts das Schiff. '
        'Vergleiche die Punkte (3, 2) und (4, 2). Beide lösen eine Kollision aus.', (4, 2)),
    GPU('Rasterung', '3D-Grafikprozessor mit Tiefentest',
        'Der Rasterisierer prüft, welche Bildpunkte ein Dreieck bedeckt (D). T aktiviert den '
        'Tiefentest. Z ist 1, wenn die neue Tiefe kleiner als der gespeicherte Wert ist.',
        'ZBUF', ('D', 'T', 'Z'), ('W',), ('W = D ∧ (¬T ∨ Z)',),
        'Die gespeicherte Tiefe beträgt 4. Grüne Punkte liegen bei 2, orange bei 6. '
        'Links ist der Test aus. Rechts bleiben weiter entfernte Punkte verdeckt.', (5, 5)),
    GPU('Farbmischung', 'Grafikprozessor mit Alpha-Blending',
        'Die Mischstufe kombiniert Quell- und Zielfarbe. Die Bits A1 und A0 bilden die Zahl N '
        'von 0 bis 3. Der Anteil der Quelle ist N geteilt durch 3. Bei N = 0 entfällt der Schreibzugriff.',
        'MIX', ('A1', 'A0'), ('N', 'W'), ('N = 2 × A1 + A0', 'W = A1 ∨ A0'),
        'Vier Streifen zeigen die Übergänge von Blau zu Orange. Im dritten Streifen '
        'stammen zwei Drittel jeder Farbkomponente von der Quelle und ein Drittel vom Ziel.', (4, 3)),
    GPU('Shader', 'Programmierbare GPU mit Fragment-Shader',
        'Ein Fragment-Shader berechnet eine Ausgabefarbe. S1 und S0 wählen im Modell die '
        'Funktion. E erlaubt das Schreiben. OP zeigt die gewählte Funktion auch bei gesperrtem Ausgang.',
        'SHD', ('E', 'S1', 'S0'), ('OP', 'W'), ('W = E',),
        'Vier Bereiche zeigen dieselben Quelldaten als Original (RGB), Negativ (INV), '
        'Graustufen (GRAU) und Rotkanal (ROT). Die erste und letzte Zeile sind gesperrt.', (5, 2)),
    GPU('SIMD', 'Parallel arbeitende GPU mit vier SIMD-Spuren',
        'SIMD bedeutet, dass mehrere Rechenwege denselben Befehl für verschiedene Daten ausführen. '
        'Die vier Maskenbits A bis D geben jeweils eine Spur frei. N zählt die aktiven Spuren.',
        'SIMD', ('A', 'B', 'C', 'D'), ('N',), ('N = A + B + C + D',),
        'Je vier benachbarte Pixel bilden eine Gruppe. Von links nach rechts entsprechen sie '
        'A, B, C und D. Bei der Maske 1010 schreiben nur A und C die türkisfarbene Quelle.', (2, 5)),
)


def gpu_svg(gpu, dark):
    """Funktionssymbol der betrachteten Stufe mit den Anschlüssen der Wahrheitstabelle."""
    ink, signal, fill = (('#f7eedc', '#edcc8f', '#1d293b') if dark else
                         ('#292017', '#784b1d', '#efe4d0'))

    def label(x, y, value, size=12, active=False):
        return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{signal if active else ink}" '
                f'font-weight="{"bold" if active else "normal"}">{escape(value)}</text>')

    def wire(path, active=False):
        return f'<path d="{path}" stroke="{signal if active else ink}" stroke-width="1.6" fill="none"/>'

    parts = [f'<rect x="61" y="12" width="98" height="154" rx="2" fill="{fill}" stroke="{ink}" stroke-width="1.8"/>',
             label(110, 39, 'GPU', 17, True), label(110, 60, gpu.mode, 12),
             wire('M61 74 H159 M61 124 H159')]
    if gpu.mode == 'SIMD':
        for i, name in enumerate('ABCD'):
            x = 68 + 22*i
            parts.extend((f'<rect x="{x}" y="84" width="18" height="29" fill="none" stroke="{ink}"/>',
                          label(x+9, 103, name, 11)))
    else:
        step = {'BLIT': 'Maske', 'SPR': 'Priorität', 'ZBUF': 'Tiefentest',
                'MIX': 'Mischer', 'SHD': 'Shader'}[gpu.mode]
        parts.append(label(110, 103, step))
    parts.extend((label(110, 149, 'RGB', 12), wire('M110 166 V195 l-4 -5 m4 5 l4 -5', True),
                  wire('M105 183 l10 -6', True), label(133, 186, '24', 10, True),
                  label(79, 191, 'F', 12, True)))
    for i, name in enumerate(gpu.inputs):
        y = 33 + i*112//(len(gpu.inputs)-1)
        parts.extend((label(24, y+4, name), wire(f'M39 {y} H61 l-5 -3 m5 3 l-5 3')))
    for i, name in enumerate(gpu.outputs):
        y = 89 if len(gpu.outputs) == 1 else 56 + 62*i
        parts.extend((wire(f'M159 {y} H182 l-5 -3 m5 3 l-5 3', True), label(199, y+4, name, 12, True)))
        if name in ('N', 'OP'):
            parts.extend((wire(f'M166 {y+5} l6 -10', True),
                          label(172, y-8, '3' if gpu.mode == 'SIMD' else '2', 10, True)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="202" viewBox="0 0 220 202">'
            f'<title>{escape(gpu.title)}</title><g text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" '
            f'>{"".join(parts)}</g></svg>')


def gpu_html(dark, web=True):
    def notes(formula):
        choice = (' Wähle einen Bildpunkt oder eine Zeile der Wahrheitstabelle. Die Markierung und '
                  'die Farbwerte folgen der Auswahl.' if web else '')
        return f"""<p class="note">Eine GPU (Graphics Processing Unit) berechnet Bildpunkte.
Die Schaltzeichen zeigen vereinfachte Funktionsblöcke. Jede Wahrheitstabelle beschreibt die
Steuerlogik der vorgestellten Stufe. W = 1 erlaubt das Schreiben, F ist die resultierende Farbe.</p>
<p class="note">Rot, Grün und Blau (RGB) haben je 8 Bit und Werte von 0 bis 255. Die Koordinaten
(x, y) beginnen oben links bei (0, 0).{choice}</p>"""

    scripts = mathjax_head() if web else ''
    extra = ''
    if web:
        models = [dict(focus=8*g.focus[1] + g.focus[0],
                       pixels=[g.pixel(i % 8, i // 8) for i in range(64)]) for g in GPUS]
        payload = escape(json.dumps(models, ensure_ascii=False), quote=True)
        extra = f"""<script defer src="../gpu.js" data-models='{payload}'></script><style>{STYLE}</style>"""
    return digital_facts_html('GPU', notes, [g.fact(dark) for g in GPUS], dark, web, scripts, extra_head=extra)


STYLE = """
.gpu-pixels { display: grid; grid-template-columns: repeat(auto-fit, minmax(155px, 1fr));
    align-items: start; gap: 12px; }
.gpu-grid { display: grid; grid-template-columns: repeat(8, 1fr); gap: 1px;
    max-width: 192px; width: 100%; margin: auto; background-color: #111a28; }
.gpu-grid button { display: block; position: relative; border: 0; border-radius: 0;
    padding: 0 0 100%; width: 100%; height: 0; cursor: crosshair; }
.gpu-grid button[aria-pressed=true] { box-shadow: inset 0 0 0 2px white, inset 0 0 0 4px #121822; }
.gpu-grid button:focus, .gpu-grid button:hover { outline: 2px solid #ffec89; outline-offset: -2px; z-index: 1; }
.gpu-detail { display: block; font-size: 14px; margin-top: 9px; }
.gpu-detail strong { display: block; margin-bottom: 4px; font-size: 13px; }
.gpu-pixels td { padding: 5px 2px; font-size: 13px; }
.gpu-pixels td:first-child { text-align: left; padding-left: 6px; }
.gpu-pixels .swatch { display: inline-block; vertical-align: middle; width: 11px; height: 11px;
    margin-right: 4px; border: 1px solid currentColor; }
.gpu-reset { cursor: pointer; color: inherit; background: transparent; padding: 4px 8px;
    font: 13px Arial,sans-serif; margin-top: 10px; border: 1px solid; border-radius: 3px; }
.gpu-reset:hover { text-decoration: underline; }
.truth .pick { cursor: pointer; }
.truth .pick:hover, .truth .pick:focus { outline: 1px dotted currentColor; outline-offset: -2px; }
"""
