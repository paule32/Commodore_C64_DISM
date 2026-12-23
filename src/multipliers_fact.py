"""Binäre Multiplizierer im Mathematik-Dock."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


def bits(value, width):
    """Bitmuster in der vorgegebenen Breite, auch für negative Werte."""
    return format(value & ((1 << width) - 1), f'0{width}b')


class Multiplier(NamedTuple):
    kind: str
    title: str
    meaning: str
    symbol: str
    width: int
    a: int
    b: int
    example: str

    @property
    def signed(self):
        return self.symbol in ('SIGNED', 'BOOTH')

    @property
    def clocked(self):
        return self.symbol in ('SER', 'BOOTH')

    @property
    def output_width(self):
        return 1 if self.width == 1 else 2 * self.width

    def inputs(self):
        limit = 1 << self.width
        if self.signed:
            return range(-limit // 2, limit // 2)
        return range(limit)

    def truth_table(self):
        values = self.inputs()
        fixed = self.symbol == 'K5'
        headers = ('A', 'P') if fixed else ('A', 'B', 'P')
        rows = []
        for a in values:
            for b in ((5,) if fixed else values):
                prefix = (bits(a, self.width),) if fixed else (bits(a, self.width), bits(b, self.width))
                rows.append(prefix + (bits(a * b, self.output_width),))
        index = values.index(self.a)
        if not fixed:
            index = index * len(values) + values.index(self.b)
        return headers, tuple(rows), index

    def steps(self):
        """Stelle, Auswahlbits, gewichtetes Teilprodukt, Zwischensumme."""
        if self.symbol == 'K5':
            shifted = self.a << 2
            return ((2, '1', shifted, shifted), (0, '1', self.a, shifted + self.a))
        total, previous = 0, 0
        steps = []
        for i in range(self.width):
            bit = (self.b >> i) & 1
            if self.symbol == 'BOOTH':
                # Radix 2 mit angehängter Null rechts von Bit 0.
                selector = f'{bit}{previous}'
                weight = previous - bit
                previous = bit
            else:
                selector = str(bit)
                weight = -bit if self.signed and i == self.width - 1 else bit
            part = (self.a * weight) << i
            total += part
            steps.append((i, selector, part, total))
        return tuple(steps)

    def example_table(self):
        if self.symbol == 'K5':
            first, last = self.steps()
            return ('Rechnung', 'Wert', 'Binär'), (
                (f'{self.a}×4', str(first[-1]), bits(first[-1], self.output_width)),
                (f'{first[-1]}+{self.a}', str(last[-1]), bits(last[-1], self.output_width)))
        headers = ('Takt' if self.clocked else 'Bit', 'Paar' if self.symbol == 'BOOTH' else 'B',
                   'Teil', 'Summe')
        return headers, tuple((str(i + int(self.clocked)), selector, str(part), str(total))
                              for i, selector, part, total in self.steps())

    def equations(self):
        if self.symbol == 'AND':
            return ('P = A ∧ B',)
        if self.symbol == 'K5':
            return ('P = 5 × A', 'P = 4 × A + A')
        left = str(self.a) if self.a >= 0 else f'({self.a})'
        right = str(self.b) if self.b >= 0 else f'({self.b})'
        return ('P = A × B', f'{left} × {right} = {self.a * self.b}')

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace = self.example_table()
        return DigitalFact(self.kind, self.title, self.meaning, multiplier_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected,
                           trace_label='Rechenweg', svg_height=174, equations=self.equations(),
                           group_size=16 if self.width == 4 else 0)


MULTIPLIERS = (
    Multiplier('1 Bit', '1-Bit-Multiplizierer',
               'Ein UND-Gatter multipliziert zwei einzelne Bits. Nur wenn A und B beide 1 sind, '
               'ist auch das Produkt P gleich 1.',
               'AND', 1, 1, 1,
               'Für A = 1 und B = 1 liefert das Gatter 1. Setzt man einen der Eingänge auf 0, '
               'fällt das Produkt auf 0.'),
    Multiplier('2 Bit', '2-Bit-Parallelmultiplizierer',
               'Vier UND-Gatter bilden die Produkte aller Bitpaare. Zwei Halbaddierer addieren '
               'die Beiträge an den Stellen mit gleichem Gewicht. Das Ergebnis hat vier Bits.',
               'PAR', 2, 3, 3,
               'Beide Bits von B sind 1. Bit 0 liefert 3 und Bit 1 liefert die um eine Stelle '
               'nach links verschobene 3, also 6. Zusammen ergeben sie 9, binär 1001.'),
    Multiplier('Zweierkomplement', '2-Bit-Multiplizierer mit Vorzeichen',
               'Im Zweierkomplement hat das linke Eingangsbit das Gewicht −2. Die Eingänge '
               'stellen Werte von −2 bis 1 dar. Das Produkt steht im 4-Bit-Zweierkomplement.',
               'SIGNED', 2, -2, -1,
               'A = 10 bedeutet −2 und B = 11 bedeutet −1. Das rechte Bit von B liefert −2. '
               'Das linke Bit hat das Gewicht −2 und liefert daher +4. Die Summe ist 2, binär 0010.'),
    Multiplier('Faktor 5', 'Konstantenmultiplizierer mit Faktor 5',
               'Der Faktor 5 ist fest verdrahtet. Eine Verschiebung um zwei Stellen nach links '
               'ergibt das Vierfache von A. Ein Addierer zählt A noch einmal dazu.',
               'K5', 3, 6, 5,
               'Die Eingabe 110 entspricht 6. Um zwei Stellen nach links verschoben ergibt sie '
               '11000, also 24. Dazu kommen 6. Das Ergebnis ist 30, als sechs Bits 011110.'),
    Multiplier('Matrix', '4-Bit-Matrixmultiplizierer',
               '16 UND-Gatter bilden die Bitprodukte gleichzeitig. Ein Netz aus Addierern '
               'fasst die vier versetzten Teilprodukte zusammen. Die Tabelle im Beispiel zeigt '
               'die Beiträge nach Stellen geordnet.',
               'ARRAY', 4, 13, 11,
               'B = 1011 wählt die Stellen 0, 1 und 3 aus. Bei A = 13 liefern sie 13, 26 und 104. '
               'Stelle 2 trägt nichts bei. Die Summe ist 143, binär 10001111.'),
    Multiplier('Seriell', 'Serieller 4-Bit-Multiplizierer',
               'Ein Addierer und Register verarbeiten pro Takt ein Bit von B. Ist dieses Bit 1, '
               'addiert die Schaltung den aktuellen Wert von A zur Zwischensumme. Für den nächsten '
               'Takt verschiebt sie A um eine Stelle nach links.',
               'SER', 4, 13, 11,
               'Bei 13 × 11 steigt die Summe erst auf 13 und dann auf 39. Im dritten Takt bleibt '
               'sie bei 39, weil Bit 2 von B null ist. Der vierte Takt addiert 104 und liefert 143.'),
    Multiplier('Booth', '4-Bit-Booth-Multiplizierer',
               'Das Booth-Verfahren multipliziert Zahlen im Zweierkomplement. Es betrachtet das '
               'aktuelle Bit von B zusammen mit dem vorherigen Bit. Bei 01 addiert es den '
               'verschobenen Wert von A, bei 10 zieht es ihn ab. Bei 00 und 11 bleibt die Summe gleich.',
               'BOOTH', 4, 5, -3,
               'Für B = 1101 (−3) startet das vorherige Bit bei 0. Die Paare 10, 01, 10 und 11 '
               'liefern −5, +10, −20 und 0. Das Ergebnis −15 hat das Bitmuster 11110001.'),
)


def multiplier_svg(circuit, dark):
    """Vereinfachte Schaltzeichen mit Busbreiten und den Beispielwerten."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')

    def label(x, y, value, size=13, accent=False):
        color = signal if accent else ink
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'font-weight="{"bold" if accent else "normal"}">{escape(value)}</text>')

    def wire(path, color=ink):
        return f'<path d="{path}" stroke="{color}" stroke-width="1.8" fill="none"/>'

    def bus(x, y, width, accent=False):
        if width == 1:
            return ''
        return (wire(f'M{x-3} {y+5} l6 -10', signal if accent else ink)
                + label(x+5, y-7, str(width), 11, accent))

    fixed = circuit.symbol == 'K5'
    symbol = '&' if circuit.symbol == 'AND' else ('×5' if fixed else '×')
    parts = [f'<rect x="69" y="12" width="72" height="112" stroke="{ink}" fill="none" stroke-width="1.8"/>',
             label(105, 50, symbol, 24), label(105, 75, circuit.symbol, 12),
             label(105, 97, f'{circuit.width} Bit', 12)]
    pins = [('A', circuit.a, 68)] if fixed else [('A', circuit.a, 39), ('B', circuit.b, 94)]
    for name, value, y in pins:
        parts.extend((label(23, y-3, name), label(23, y+12, bits(value, circuit.width)),
                      wire(f'M44 {y} H69'), bus(55, y, circuit.width)))
    word = bits(circuit.a * circuit.b, circuit.output_width)
    parts.extend((wire('M141 68 H178', signal), bus(157, 68, circuit.output_width, True),
                  label(194, 73, 'P', 15, True), label(180, 95, word, 12, True)))
    if circuit.clocked:
        parts.extend((wire('M99 124 l6 -7 6 7 M105 124 V142'), label(105, 157, 'CLK', 12)))
    else:
        parts.append(label(105, 152, 'P = ' + str(circuit.a * circuit.b), 15, True))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="174" viewBox="0 0 220 174">'
            f'<title>{escape(circuit.title)}</title><g font-family="DejaVu Sans, Arial, sans-serif" '
            f'text-anchor="middle">{"".join(parts)}</g></svg>')


def multipliers_html(dark, web=True):
    def notes(formula):
        choice = (' Bei den 4-Bit-Schaltungen lässt sich A in der Wahrheitstabelle auswählen. '
                  'Schaltzeichen und Rechenweg zeigen weiterhin das feste Beispiel.' if web else '')
        return f"""<p class="note">A und B sind die Faktoren, P ist das Produkt. Die Schaltzeichen und
Wahrheitstabellen zeigen Bitmuster. Nur die beiden Varianten mit Zweierkomplement arbeiten mit negativen Zahlen.</p>
<p class="note">Bit 0 steht rechts. Im Rechenweg sind Teilprodukte und Summen dezimal angegeben.{choice}</p>"""

    scripts = mathjax_head() if web else ''
    return digital_facts_html('Multiplizierer', notes, [c.fact(dark) for c in MULTIPLIERS], dark, web, scripts)
