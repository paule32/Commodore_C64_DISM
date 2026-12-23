"""Ganzzahlige Dividierer mit Quotient, Rest und Fehlerausgang."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


def word(value, width):
    return format(value & ((1 << width) - 1), f'0{width}b')


def divide(a, b, width, signed=False):
    """Ergebnis (Q, R, E). Division mit Vorzeichen rundet in Richtung null."""
    if b == 0:
        return None, None, '01'
    if signed and a == -(1 << (width - 1)) and b == -1:
        return None, None, '10'
    q, r = divmod(abs(a), abs(b))
    return (-q if (a < 0) != (b < 0) else q), (-r if a < 0 else r), '00'


def digit_steps(a, b, width, nonrestoring=False):
    """Verarbeitet den Betrag vom höchstwertigen Bit aus. Q wächst pro Schritt um ein Bit."""
    q = r = 0
    for bit in reversed(range(width)):
        partial = (r << 1) + ((a >> bit) & 1)
        add = nonrestoring and r < 0
        trial = partial + b if add else partial - b
        q = (q << 1) | int(trial >= 0)
        r = trial if nonrestoring or trial >= 0 else partial
        op = '+' if add else '-'
        yield f'{partial}{op}{b}={trial}', q, r
    if r < 0:
        yield f'{r}+{b}={r+b}', q, r+b


class Divider(NamedTuple):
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
        return self.symbol == 'SIGNED'

    @property
    def fixed(self):
        return self.symbol == 'DIV4'

    @property
    def clocked(self):
        return self.symbol in ('SUB', 'REST', 'NREST', 'SIGNED')

    def truth_table(self):
        size = 1 << self.width
        values = range(-size // 2, size // 2) if self.signed else range(size)
        rows = []
        for a in values:
            for b in ((4,) if self.fixed else values):
                q, r, error = divide(a, b, self.width, self.signed)
                outputs = ('–', '–') if error != '00' else (word(q, self.width), word(r, self.width))
                if self.fixed:
                    rows.append((word(a, self.width), *outputs))
                else:
                    rows.append((word(a, self.width), word(b, self.width), *outputs, error))
        if self.fixed:
            return ('A', 'Q', 'R'), tuple(rows), self.a
        selected = values.index(self.a) * size + values.index(self.b)
        return ('A', 'B', 'Q', 'R', 'E'), tuple(rows), selected

    def steps(self):
        """Rechnung, laufender Quotient und Rest für jede gültige Eingabe."""
        a, b = self.a, self.b
        if not self.signed and (a < 0 or b < 0):
            raise ValueError('Vorzeichenlose Eingänge erwartet')
        if self.fixed and b != 4:
            raise ValueError('Der feste Divisor ist 4')
        if not b or (self.signed and a == -(1 << (self.width - 1)) and b == -1):
            raise ValueError('Kein darstellbares Divisionsergebnis')
        if self.fixed:
            return ((f'{a}-4×{a >> 2}={a & 3}', a >> 2, a & 3),)
        if self.symbol == 'SUB':
            steps = []
            q, r = 0, a
            while r >= b:
                q += 1
                steps.append((f'{r}-{b}={r-b}', q, r-b))
                r -= b
            return tuple(steps) or ((f'{a}-{b}={a-b}', 0, a),)
        steps = list(digit_steps(abs(a), abs(b), self.width, self.symbol == 'NREST'))
        if self.signed and (a < 0 or b < 0):
            _, q, r = steps[-1]
            q = -q if (a < 0) != (b < 0) else q
            r = -r if a < 0 else r
            divisor = f'({b})' if b < 0 else str(b)
            steps.append((f'{a}÷{divisor}', q, r))
        return tuple(steps)

    def example_table(self):
        steps = self.steps()
        if self.fixed:
            return ('Rechnung', 'Q', 'R'), tuple(tuple(map(str, row)) for row in steps)
        label = 'Takt' if self.clocked else 'Bit'
        rows = []
        for i, (formula, q, r) in enumerate(steps):
            index = i + 1 if self.clocked else self.width - 1 - i
            rows.append((str(index), formula, str(q), str(r)))
        return (label, 'Rechnung', 'Q', 'R'), tuple(rows)

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace = self.example_table()
        q, r, _ = divide(self.a, self.b, self.width, self.signed)
        factor = str(q) if q >= 0 else f'({q})'
        sign = '-' if r < 0 else '+'
        equations = ('A = 4 × Q + R' if self.fixed else 'A = B × Q + R',
                     f'{self.a} = {self.b} × {factor} {sign} {abs(r)}')
        return DigitalFact(self.kind, self.title, self.meaning, divider_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected,
                           trace_label='Rechenweg', svg_height=184, equations=equations,
                           group_size=16 if self.width == 4 and not self.fixed else 0)


DIVIDERS = (
    Divider('1 Bit', '1-Bit-Dividierer',
            'Der einzige zulässige Divisor ist 1. In diesem Fall ist Q gleich A und der Rest ist 0. '
            'Bei B = 0 meldet der Fehlerausgang eine Division durch null.',
            'DIV', 1, 1, 1,
            'Die 1 passt genau einmal in die 1. Nach 1 − 1 bleibt kein Rest. '
            'Auch 0 geteilt durch 0 wäre ungültig.'),
    Divider('2 Bit', '2-Bit-Paralleldividierer',
            'Zwei fest verbundene Stufen bilden die Quotientenbits ohne Taktsignal. Jede Stufe '
            'prüft, ob sich B vom aktuellen Teildividenden abziehen lässt. Bei einem negativen '
            'Versuch übernimmt sie den Wert vor der Subtraktion.',
            'PAR', 2, 3, 2,
            'Bei 3 geteilt durch 2 beginnt die Schaltung links mit der 1. Die 2 passt noch '
            'nicht hinein. Mit der nächsten 1 entsteht binär 11, also 3. Die 2 passt einmal, Rest 1.'),
    Divider('Durch 4', 'Konstantendividierer durch 4',
            'Die Schaltung verschiebt die vorzeichenlose Eingabe um zwei Stellen nach rechts. '
            'Die beiden oberen Bits liefern Q und die beiden unteren Bits R. Beide Ausgänge '
            'werden links mit Nullen auf vier Bits ergänzt.',
            'DIV4', 4, 13, 4,
            'Der Eingang 1101 zerfällt in 11 und 01. Damit ergibt 13 geteilt durch 4 den '
            'Quotienten 3 und den Rest 1.'),
    Divider('Subtraktion', 'Dividierer mit wiederholter Subtraktion',
            'Solange der verbleibende Wert mindestens so groß wie B ist, zieht die Schaltung '
            'pro Takt B ab und erhöht Q um 1. Sobald der Rest kleiner als B ist, hält sie an.',
            'SUB', 4, 13, 3,
            'Von 13 lässt sich die 3 viermal abziehen. Die Restwerte sind 10, 7, 4 und 1. '
            'Die 3 passt jetzt nicht mehr hinein. Q ist 4 und R ist 1.'),
    Divider('Rückstellend', 'Rückstellender Dividierer',
            'Jeder Takt holt das nächste Bit von A in den Rest und zieht B probeweise ab. '
            'Bei negativem Ergebnis stellt die Schaltung den Wert vor der Subtraktion wieder her '
            'und hängt eine 0 an Q an. Sonst übernimmt sie das Ergebnis und hängt eine 1 an.',
            'REST', 4, 13, 3,
            'Bei 1101 geteilt durch 0011 scheitert der erste Versuch 1 − 3. Der Rest bleibt 1. '
            'Im zweiten Takt gelingt 3 − 3. Die Quotientenbits sind 0, 1, 0, 0. Der Rest ist 1.'),
    Divider('Nicht rückstellend', 'Nicht rückstellender Dividierer',
            'Die Schaltung behält auch negative Zwischenreste. Nach dem Einschieben des nächsten '
            'Bits addiert sie B bei zuvor negativem Rest, sonst subtrahiert sie B. '
            'Ein nichtnegatives Ergebnis liefert das Quotientenbit 1. Ein negativer Endrest '
            'wird einmal durch Addition von B korrigiert.',
            'NREST', 4, 13, 3,
            'Bei 13 geteilt durch 3 sind die Zwischenreste −2, 0, −3 und −2. '
            'Der fünfte Takt korrigiert −2 durch Addition von 3 auf 1. Q bleibt 4.'),
    Divider('Mit Vorzeichen', '4-Bit-Dividierer im Zweierkomplement',
            'Die Schaltung dividiert zunächst die Beträge und setzt anschließend die Vorzeichen. '
            'Q wird in Richtung null gerundet. Ein Rest ungleich null hat das Vorzeichen von A. '
            'Der Wertebereich reicht von −8 bis 7.',
            'SIGNED', 4, -7, 3,
            '1001 steht für −7. Aus 7 geteilt durch 3 ergeben sich zunächst 2 und Rest 1. '
            'Nach der Vorzeichenkorrektur stehen an den Ausgängen 1110 für −2 und 1111 für −1. '
            'Der Sonderfall −8 geteilt durch −1 würde 8 ergeben und löst einen Überlauf aus.'),
)


def divider_svg(circuit, dark):
    """Funktionssymbol mit Busbreiten und Belegung des Beispiels."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')

    def label(x, y, value, size=13, accent=False):
        color = signal if accent else ink
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'font-weight="{"bold" if accent else "normal"}">{escape(value)}</text>')

    def wire(path, color=ink):
        return f'<path d="{path}" stroke="{color}" stroke-width="1.8" fill="none"/>'

    def pin(name, value, y, width, output=False):
        center, bus = (195, 159) if output else (25, 61)
        color = signal if output else ink
        parts.extend((wire(f'M{bus-12} {y} h24', color), label(center, y-3, name, 12, output),
                      label(center, y+12, value, 12, output)))
        if width > 1:
            parts.extend((wire(f'M{bus-3} {y+5} l6 -10', color), label(bus+5, y-6, str(width), 11, output)))

    w = circuit.width
    q, r, error = divide(circuit.a, circuit.b, w, circuit.signed)
    parts = [f'<rect x="73" y="12" width="74" height="128" stroke="{ink}" fill="none" stroke-width="1.8"/>',
             label(110, 54, '÷4' if circuit.fixed else '÷', 24), label(110, 80, circuit.symbol, 12),
             label(110, 105, f'{w} Bit', 12)]
    pin('A', word(circuit.a, w), 76 if circuit.fixed else 45, w)
    if not circuit.fixed:
        pin('B', word(circuit.b, w), 106, w)
        pin('E', error, 118, 2, True)
    pin('Q', word(q, w), 45 if circuit.fixed else 34, w, True)
    pin('R', word(r, w), 106 if circuit.fixed else 76, w, True)
    if circuit.clocked:
        parts.extend((wire('M104 140 l6 -7 6 7 M110 140 V155'), label(110, 170, 'CLK', 12)))
    else:
        parts.append(label(110, 166, f'Q = {q}, R = {r}', 14, True))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="184" viewBox="0 0 220 184">'
            f'<title>{escape(circuit.title)}</title><g font-family="DejaVu Sans, Arial, sans-serif" '
            f'text-anchor="middle">{"".join(parts)}</g></svg>')


def dividers_html(dark, web=True):
    def notes(formula):
        choice = (' Bei 4-Bit-Schaltungen mit zwei Eingängen lässt sich A über der Tabelle auswählen. '
                  'Schaltzeichen und Beispiel bleiben gleich.' if web else '')
        return f"""<p class="note">A ist der Dividend, B der Divisor. Q gibt den ganzzahligen Quotienten an,
R den Rest. Schaltzeichen und Wahrheitstabellen zeigen Bitmuster, die Rechenwege Dezimalzahlen.</p>
<p class="note">Der Fehlerausgang E meldet 00 für ein gültiges Ergebnis, 01 für Division durch null
und 10 für Überlauf. Ein Strich kennzeichnet ungültige Ausgänge.{choice}</p>"""

    scripts = mathjax_head() if web else ''
    return digital_facts_html('Dividierer', notes, [d.fact(dark) for d in DIVIDERS], dark, web, scripts)
