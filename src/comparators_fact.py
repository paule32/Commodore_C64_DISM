"""Digitale Komparatoren für die Faktenansicht im Mathematik-Dock."""
from html import escape
from typing import NamedTuple, Optional

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


def bits(value, width):
    return format(value, f'0{width}b')


def relation(a, b):
    """Genau ein Ausgang ist aktiv. L = kleiner, E = gleich, G = größer."""
    return tuple(str(int(flag)) for flag in (a < b, a == b, a > b))


def compare_groups(a, b, width, group=1, signed=False):
    """Von links nach rechts vergleichen und die erste Abweichung beibehalten."""
    mask = (1 << group) - 1
    state = ('0', '1', '0')
    for pos in reversed(range(0, width, group)):
        x, y = (a >> pos) & mask, (b >> pos) & mask
        if state[1] == '1':
            # Ein gesetztes Vorzeichenbit hat im Zweierkomplement negatives Gewicht.
            state = relation(y, x) if signed and pos == width - 1 else relation(x, y)
        yield pos, bits(x, group), bits(y, group), state


class Comparator(NamedTuple):
    kind: str
    title: str
    meaning: str
    symbol: str
    width: int
    a: int
    b: Optional[int]
    example: str

    @property
    def pins(self):
        if self.symbol == 'WIN':
            return ('W',)
        if self.symbol in ('XNOR', 'EQ'):
            return ('E',)
        if self.symbol == 'XOR':
            return ('U',)
        return ('L', 'E', 'G')

    def number(self, word):
        if self.symbol == 'SIGNED' and word & (1 << (self.width - 1)):
            return word - (1 << self.width)
        return word

    def outputs(self, a, b):
        if self.symbol == 'WIN':
            return (str(int(4 <= a <= 9)),)
        if self.symbol in ('XNOR', 'EQ'):
            return (str(int(a == b)),)
        if self.symbol == 'XOR':
            return (str(int(a != b)),)
        return relation(self.number(a), self.number(b))

    def truth_table(self):
        w = self.width
        size = 1 << w
        if self.symbol == 'WIN':
            rows = tuple((bits(a, w), *self.outputs(a, None)) for a in range(size))
            return ('A', 'W'), rows, self.a
        rows = tuple((bits(a, w), bits(b, w), *self.outputs(a, b))
                     for a in range(size) for b in range(size))
        return ('A', 'B', *self.pins), rows, self.a * size + self.b

    def example_table(self):
        if self.symbol == 'WIN':
            rows = tuple((str(a), str(int(a >= 4)), str(int(a <= 9)), *self.outputs(a, None))
                         for a in (3, 4, 9, 10))
            return ('Wert', 'A ≥ 4', 'A ≤ 9', 'W'), rows, 2
        if self.symbol in ('XNOR', 'XOR'):
            rows = tuple((str(self.a), str(b), *self.outputs(self.a, b)) for b in (0, 1))
            return ('A', 'B', *self.pins), rows, self.b
        if self.symbol == 'EQ':
            rows = []
            equal = 1
            for i in reversed(range(self.width)):
                x, y = (self.a >> i) & 1, (self.b >> i) & 1
                equal &= int(x == y)
                rows.append((str(i), str(x), str(y), str(x ^ y), str(equal)))
            return ('Bit', 'A', 'B', 'XOR', 'E'), tuple(rows), None
        group = 2 if self.symbol == 'CAS' else 1
        rows = []
        for pos, x, y, state in compare_groups(self.a, self.b, self.width, group, self.symbol == 'SIGNED'):
            index = str(pos) if group == 1 else f'{pos+1},{pos}'
            rows.append((index, x, y, *state))
        return ('Bit', 'A', 'B', *self.pins), tuple(rows), None

    def equations(self):
        if self.symbol == 'XNOR':
            return ('E = ¬(A ⊕ B)',)
        if self.symbol == 'XOR':
            return ('U = A ⊕ B',)
        if self.symbol == 'WIN':
            return ('4 ≤ A ≤ 9', f'4 ≤ {self.a} ≤ 9')
        if self.symbol == 'EQ':
            return (f'{bits(self.a, 4)} ⊕ {bits(self.b, 4)} = {bits(self.a ^ self.b, 4)}',
                    'E = ' + self.outputs(self.a, self.b)[0])
        if self.width == 1:
            return ('L = ¬A ∧ B', 'E = ¬(A ⊕ B)', 'G = A ∧ ¬B')
        index = self.outputs(self.a, self.b).index('1')
        op = ('<', '=', '>')[index]
        return (f'{self.number(self.a)} {op} {self.number(self.b)}', f'{self.pins[index]} = 1')

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace, step = self.example_table()
        return DigitalFact(self.kind, self.title, self.meaning, comparator_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected,
                           trace_selected=step, trace_label='Vergleich', svg_height=178,
                           equations=self.equations(), group_size=16 if len(rows) == 256 else 0)


COMPARATORS = (
    Comparator('XNOR', 'Gleichheitskomparator für ein Bit',
               'Ein XNOR-Gatter setzt E auf 1, wenn beide Eingänge übereinstimmen. '
               'Der kleine Kreis am Ausgang kehrt das Ergebnis des XOR-Gatters um.',
               'XNOR', 1, 1, 1,
               'A bleibt auf 1. Wechselt B von 0 auf 1, stimmen die beiden Bits überein. '
               'Der Ausgang E wechselt von 0 auf 1.'),
    Comparator('XOR', 'Ungleichheitskomparator für ein Bit',
               'Das XOR-Gatter meldet mit U = 1, dass die beiden Bits verschieden sind. '
               'Bei zwei gleichen Bits ist U gleich 0.',
               'XOR', 1, 1, 0,
               'Ein Sensor liefert A = 1, der gespeicherte Sollwert ist B = 0. '
               'U = 1 zeigt die Abweichung an. Bei B = 1 verschwindet sie.'),
    Comparator('1 Bit', '1-Bit-Größenkomparator',
               'Drei Ausgänge unterscheiden kleiner, gleich und größer. Genau einer der '
               'Ausgänge L, E und G ist aktiv.',
               'CMP', 1, 0, 1,
               'A ist 0 und B ist 1. Damit ist A kleiner als B. Nur L liefert 1.'),
    Comparator('2 Bit', '2-Bit-Größenkomparator',
               'Der Vergleich beginnt mit dem höherwertigen Bit. Nur wenn beide oberen Bits '
               'gleich sind, entscheidet das untere Bit.',
               'CMP', 2, 3, 2,
               'Die Zahlen 11 und 10 beginnen beide mit 1. An Bit 0 steht links eine 1 '
               'und rechts eine 0. Damit ist 3 größer als 2 und G wird 1.'),
    Comparator('Fenster', 'Digitaler Fensterkomparator',
               'Zwei Vergleiche prüfen einen 4-Bit-Wert gegen feste Grenzen. W ist 1, wenn A '
               'mindestens 4 und höchstens 9 ist. Beide Grenzen gehören zum Fenster.',
               'WIN', 4, 9, None,
               'Der Messwert 1001 entspricht 9. Er liegt genau auf der oberen Grenze und '
               'wird noch akzeptiert. Bei 10 wechselt W auf 0.'),
    Comparator('Wortgleichheit', '4-Bit-Gleichheitskomparator',
               'Vier XOR-Gatter markieren die unterschiedlichen Stellen. Ein NOR-Gatter '
               'setzt E nur dann auf 1, wenn alle vier XOR-Ergebnisse 0 sind.',
               'EQ', 4, 11, 9,
               'Die Wörter 1011 und 1001 unterscheiden sich an Bit 1. Die XOR-Maske 0010 '
               'zeigt diese Stelle. Ab dort bleibt E beim schrittweisen Vergleich auf 0.'),
    Comparator('4 Bit', '4-Bit-Größenkomparator ohne Vorzeichen',
               'Die vier Bits stehen für Werte von 0 bis 15. Das erste unterschiedliche '
               'Bit von links entscheidet den gesamten Vergleich.',
               'CMP', 4, 13, 5,
               '1101 ist 13, 0101 ist 5. Bereits Bit 3 entscheidet für A. '
               'Die drei gleichen unteren Bits ändern nichts mehr an G = 1.'),
    Comparator('Mit Vorzeichen', '4-Bit-Größenkomparator im Zweierkomplement',
               'Die Werte reichen von −8 bis 7. Bei unterschiedlichen Vorzeichen ist der Wert '
               'mit gesetztem Vorzeichenbit kleiner. Bei gleichem Vorzeichen entscheiden die '
               'übrigen Bits wie beim vorzeichenlosen Vergleich.',
               'SIGNED', 4, 13, 5,
               'Dasselbe Bitmuster 1101 bedeutet hier −3, während 0101 weiterhin 5 bedeutet. '
               'Jetzt ist A kleiner als B. Statt G ist L aktiv.'),
    Comparator('Kaskade', 'Kaskadierter Komparator aus zwei 2-Bit-Stufen',
               'Die Stufe für Bit 1 und 0 übergibt ihre drei Ausgänge an die Stufe für Bit 3 und 2. '
               'Diese übernimmt das Ergebnis nur, wenn die höherwertigen Bitpaare gleich sind.',
               'CAS', 4, 10, 9,
               'Bei 1010 und 1001 sind die oberen Paare 10 und 10 gleich. '
               'Die unteren Paare 10 und 01 entscheiden den Vergleich. Dezimal ist 10 größer als 9.'),
)


def comparator_svg(c, dark):
    """Vereinfachte Funktionssymbole mit aktiven Ausgängen in der Akzentfarbe."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')

    def label(x, y, value, size=13, active=False):
        color = signal if active else ink
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'font-weight="{"bold" if active else "normal"}">{escape(value)}</text>')

    def wire(path, active=False):
        return f'<path d="{path}" stroke="{signal if active else ink}" stroke-width="1.8" fill="none"/>'

    def box(y, height):
        return f'<rect x="73" y="{y}" width="74" height="{height}" stroke="{ink}" fill="none" stroke-width="1.8"/>'

    def input_pin(y, name, value, width):
        parts.extend((label(25, y-2, name, 12), label(25, y+11, bits(value, width), 12),
                      wire(f'M49 {y} H73')))
        if width > 1:
            parts.extend((wire(f'M58 {y+5} l6 -10'), label(65, y-6, str(width), 11)))

    parts = []
    if c.symbol == 'CAS':
        parts.extend((box(6, 54), box(89, 54), label(110, 30, 'CMP'), label(110, 46, 'Bit 1,0', 11),
                      label(110, 113, 'CMP'), label(110, 129, 'Bit 3,2', 11),
                      wire('M110 60 V89 M105 78 l10 -6'), label(131, 79, '3', 11)))
        for y, shift in ((20, 0), (103, 2)):
            input_pin(y, 'A', (c.a >> shift) & 3, 2)
            input_pin(y+27, 'B', (c.b >> shift) & 3, 2)
        levels = (96, 116, 136)
    else:
        parts.append(box(12, 124))
        if c.symbol in ('XNOR', 'XOR'):
            parts.append(label(110, 78, '=1', 17))
        elif c.symbol == 'WIN':
            parts.extend((label(110, 57, '≥ 4', 15), label(110, 79, 'UND', 11), label(110, 101, '≤ 9', 15)))
        else:
            parts.extend((label(110, 58, '=' if c.symbol == 'EQ' else 'CMP', 17),
                          label(110, 82, f'{c.width} Bit', 12)))
            if c.symbol == 'SIGNED':
                parts.append(label(110, 104, '±', 17))
        input_pin(74 if c.b is None else 44, 'A', c.a, c.width)
        if c.b is not None:
            input_pin(104, 'B', c.b, c.width)
        levels = (74,) if len(c.pins) == 1 else (35, 74, 113)
    outputs = c.outputs(c.a, c.b)
    for y, pin, value in zip(levels, c.pins, outputs):
        active = value == '1'
        start = 147
        if c.symbol == 'XNOR':
            parts.append(f'<circle cx="151" cy="{y}" r="4" fill="none" stroke="{ink}" stroke-width="1.6"/>')
            start = 155
        parts.extend((wire(f'M{start} {y} H171', active), label(195, y+4, f'{pin}={value}', 12, active)))
    if c.symbol == 'WIN':
        result = 'Im Fenster' if outputs[0] == '1' else 'Außerhalb'
    elif len(outputs) == 1:
        result = 'A = B' if c.a == c.b else 'A ≠ B'
    else:
        result = ('A < B', 'A = B', 'A > B')[outputs.index('1')]
    parts.append(label(110, 165, result, 14, True))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="178" viewBox="0 0 220 178">'
            f'<title>{escape(c.title)}</title><g font-family="DejaVu Sans, Arial, sans-serif" '
            f'text-anchor="middle">{"".join(parts)}</g></svg>')


def comparators_html(dark, web=True):
    def notes(formula):
        choice = (' Bei zwei 4-Bit-Eingängen lässt sich A über der Wahrheitstabelle auswählen. '
                  'Schaltzeichen und Beispiel bleiben gleich.' if web else '')
        return f"""<p class="note">Ein Komparator vergleicht zwei Werte. Beim Größenvergleich steht
L für {formula('A < B')}, E für {formula('A = B')} und G für {formula('A > B')}. Der zutreffende Ausgang liefert 1.</p>
<p class="note">Bit 0 steht rechts. Im Beispiel zeigen die Ausgänge nach jeder Zeile das bisherige
Vergleichsergebnis.{choice}</p>"""

    scripts = mathjax_head() if web else ''
    return digital_facts_html('Komparatoren', notes, [c.fact(dark) for c in COMPARATORS], dark, web, scripts)
