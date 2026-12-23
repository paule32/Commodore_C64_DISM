"""Binäre Gleitkomma-Lernmodelle. Alle wählbaren Operanden sind endlich und exakt darstellbar."""
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from html import escape
import json
from math import isqrt
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


OPS = ('ADD', 'SUB', 'MUL', 'DIV', 'SQRT', 'ABS', 'MIN', 'MAX')
EQUATIONS = ('F = A + B', 'F = A - B', 'F = A × B', 'F = A ÷ B',
             'F = √A', 'F = |A|', 'F = min(A,B)', 'F = max(A,B)')


def power(n):
    return Fraction(1 << n) if n >= 0 else Fraction(1, 1 << -n)


class Result(NamedTuple):
    raw: int
    status: str


class Format(NamedTuple):
    exponent: int
    fraction: int

    @property
    def width(self):
        return 1 + self.exponent + self.fraction

    @property
    def bias(self):
        return (1 << (self.exponent - 1)) - 1

    @property
    def infinity(self):
        return ((1 << self.exponent) - 1) << self.fraction

    @property
    def smallest(self):
        return power(1 - self.bias - self.fraction)

    @property
    def largest(self):
        return (2 - power(-self.fraction)) * power(self.bias)

    def fields(self, raw):
        sign = raw >> (self.width - 1)
        exp = (raw >> self.fraction) & ((1 << self.exponent) - 1)
        return sign, exp, raw & ((1 << self.fraction) - 1)

    def value(self, raw):
        sign, exp, tail = self.fields(raw)
        if exp == (1 << self.exponent) - 1:
            raise ValueError('Kein endlicher Wert')
        mantissa = tail + ((1 << self.fraction) if exp else 0)
        return (-mantissa if sign else mantissa) * power(max(exp, 1) - self.bias - self.fraction)

    def rounded(self, x, root=False, negative_zero=False):
        """Exakte Rundung zum nächsten Wert. Bei Gleichstand wird das letzte Bit gerade."""
        x = Fraction(x)
        if root and x < 0:
            return Result(self.infinity | (1 << (self.fraction - 1)), 'NV')
        sign = int(x < 0 or (not x and negative_zero)) << (self.width - 1)
        if not x:
            return Result(sign, '–')
        x = abs(x)
        exponent = x.numerator.bit_length() - x.denominator.bit_length()
        if x < power(exponent):
            exponent -= 1
        if root:
            exponent //= 2
        exponent = max(exponent, 1 - self.bias)
        step = exponent - self.fraction
        # Auch für FP128 keine Zwischenrundung auf das Python-float-Format.
        scaled = x / power(2 * step if root else step)
        n, d = scaled.numerator, scaled.denominator
        if root:
            q = isqrt(n // d)
            exact = q*q*d == n
            delta = 4*n - (2*q + 1)**2 * d
        else:
            q, rem = divmod(n, d)
            exact = rem == 0
            delta = 2*rem - d
        if delta > 0 or (delta == 0 and q % 2):
            q += 1
        if q == (2 << self.fraction):
            q >>= 1
            exponent += 1
        if exponent > self.bias:
            return Result(sign | self.infinity, 'OF+NX')
        normal = q >= (1 << self.fraction)
        magnitude = ((exponent + self.bias - 1) << self.fraction) + q if normal else q
        return Result(sign | magnitude, '–' if exact else ('NX' if normal else 'UF+NX'))

    def execute(self, a, b, op):
        a, b = Fraction(a), Fraction(b)
        if op == 'DIV' and not b:
            if not a:
                return Result(self.infinity | (1 << (self.fraction - 1)), 'NV')
            return Result(self.infinity | (int(a < 0) << (self.width - 1)), 'DZ')
        if op == 'SQRT':
            return self.rounded(a, root=True)
        operations = {'ADD': lambda: a+b, 'SUB': lambda: a-b, 'MUL': lambda: a*b,
                      'DIV': lambda: a/b, 'ABS': lambda: abs(a),
                      'MIN': lambda: min(a, b), 'MAX': lambda: max(a, b)}
        value = operations[op]()
        return self.rounded(value, negative_zero=op in ('MUL', 'DIV') and (a < 0 or b < 0))

    @lru_cache(maxsize=2048)
    def display(self, raw):
        """Dezimalausgabe mit genügend Stellen zur Unterscheidung benachbarter Werte."""
        sign, exp, tail = self.fields(raw)
        if exp == (1 << self.exponent) - 1:
            return 'NaN' if tail else ('−∞' if sign else '∞')
        x = self.value(raw)
        if not x:
            return '−0' if sign else '0'
        with localcontext() as ctx:
            ctx.prec = 2 + (self.fraction + 1) * 30103 // 100000
            value = (Decimal(x.numerator) / Decimal(x.denominator)).normalize()
            return format(value, 'f' if -4 <= value.adjusted() <= 7 else 'E').replace('.', ',').replace('E', 'e')


class FPU(NamedTuple):
    kind: str
    fmt: Format
    a: Fraction
    b: Fraction
    operation: str
    meaning: str
    example: str

    @property
    def title(self):
        return f'{self.kind} · {self.fmt.width}-Bit-FPU'

    @property
    def control(self):
        return OPS.index(self.operation)

    def operands(self):
        return tuple(dict.fromkeys((self.a, self.b, 0, 1, -1, 2, 3, 4, 256, Fraction(1, 2), Fraction(3, 2),
                                    self.fmt.smallest, self.fmt.largest)))

    def calculate(self, a, b):
        return tuple(self.fmt.execute(a, b, op) for op in OPS)

    def truth_table(self):
        rows = tuple((f'{s:03b}', OPS[s], self.fmt.display(r.raw), r.status)
                     for s, r in enumerate(self.calculate(self.a, self.b)))
        return ('S', 'OP', 'F', 'ST'), rows, self.control

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        fmt = self.fmt
        result = fmt.execute(self.a, self.b, self.operation)
        fields = []
        for name, raw in (('A', fmt.rounded(self.a).raw), ('B', fmt.rounded(self.b).raw), ('F', result.raw)):
            sign, exponent, fraction = fmt.fields(raw)
            fields.append((name, str(sign), str(exponent), format(fraction, f'0{(fmt.fraction+3)//4}X')))
        return DigitalFact(self.kind, self.title, self.meaning, fpu_svg(self, dark, result),
                           headers, rows, self.example, ('Wert', 'V', 'E', 'M'), tuple(fields),
                           selected, trace_label='Bitfelder', svg_height=202, compact_truth=True,
                           compact_trace=True, equations=(EQUATIONS[selected],))


FPUS = (
    FPU('FP16', Format(5, 10), Fraction(3, 2), Fraction(1, 2), 'ADD',
        'Bei halber Genauigkeit stehen fünf Bits für den Exponenten und zehn für den Bruchteil '
        'zur Verfügung. Zwei FP16-Werte belegen zusammen 32 Bit.',
        '1,5 + 0,5 ergibt exakt 2. Beim Normalisieren verschiebt sich der Exponent um eine Stelle. '
        'Im Ergebnis steht deshalb 16 im Exponentenfeld. Nach Abzug von 15 bleibt der Exponent 1.'),
    FPU('BFloat16', Format(8, 7), 256, 1, 'ADD',
        'BFloat16 hat wie FP32 acht Exponentenbits, aber nur sieben Bruchbits. '
        'Es deckt damit einen großen Wertebereich ab, unterscheidet jedoch weniger Zwischenwerte.',
        '256 + 1 liegt genau zwischen 256 und 258. Bei 256 ist das letzte Bruchbit 0, '
        'daher wird auf 256 gerundet. NX meldet die Rundung. Mit FP16 ist 257 exakt darstellbar.'),
    FPU('FP32', Format(8, 23), 1, 3, 'DIV',
        'Bei einfacher Genauigkeit enthalten die 32 Bits ein Vorzeichenbit, acht Exponentenbits '
        'und 23 Bruchbits. Die Division kann ein unendlich langes Binärergebnis erzeugen.',
        '1 geteilt durch 3 ergibt einen periodischen Binärbruch. FP32 rundet auf '
        '0,3333333432674407958984375. Die Tabelle zeigt den gerundeten Wert als kurze Dezimalzahl.'),
    FPU('FP64', Format(11, 52), 2, 4, 'SQRT',
        'Doppelte Genauigkeit verwendet elf Exponentenbits und 52 Bruchbits. '
        'Die Wurzeleinheit berechnet die nichtnegative Quadratwurzel von A.',
        'Die Wurzel aus 2 liegt zwischen zwei darstellbaren Werten. FP64 liefert ungefähr '
        '1,4142135623730951. Der zweite Eingang B bleibt bei SQRT unberücksichtigt.'),
    FPU('FP128', Format(15, 112), Fraction(3, 2), 2, 'SUB',
        'Vierfache Genauigkeit nutzt 15 Exponentenbits und 112 Bruchbits. Zusammen mit dem '
        'führenden Bit einer normalen Zahl ergibt das 113 signifikante Binärstellen.',
        '1,5 − 2 ergibt exakt −0,5. Das Vorzeichenbit wechselt auf 1. Das Exponentenfeld '
        'enthält 16382. Nach Abzug von 16383 bleibt der Exponent −1.'),
)


def fpu_svg(unit, dark, result):
    ink, signal, fill = (('#f7eedc', '#edcc8f', '#1d293b') if dark else
                         ('#292017', '#784b1d', '#efe4d0'))

    def label(x, y, value, size=12, active=False):
        return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{signal if active else ink}" '
                f'font-weight="{"bold" if active else "normal"}">{escape(value)}</text>')

    def wire(path, active=False):
        return f'<path d="{path}" stroke="{signal if active else ink}" stroke-width="1.7" fill="none"/>'

    fmt = unit.fmt
    parts = [f'<path d="M58 31 L152 58 V137 L58 164 V116 L79 98 L58 80 Z" '
             f'fill="{fill}" stroke="{ink}" stroke-width="1.8"/>',
             label(114, 86, 'FPU', 16), label(114, 104, unit.kind, 11),
             label(114, 123, unit.operation, 12, True),
             label(106, 14, f'S = {unit.control:03b}'), wire('M106 19 V45 M101 34 l10 -6'),
             label(120, 34, '3', 10)]
    for name, value, y in (('A', unit.a, 58), ('B', unit.b, 136)):
        parts.extend((label(15, y-4, name), label(19, y+13, fmt.display(fmt.rounded(value).raw)),
                      wire(f'M24 {y} H58 l-5 -3 m5 3 l-5 3 M37 {y+5} l6 -10'),
                      label(41, y-8, str(fmt.width), 10)))
    shown = fmt.display(result.raw)
    if len(shown) > 8:
        shown = shown[:6] + '…'
    parts.extend((label(201, 93, 'F', 13, True), label(186, 116, shown, 11, True),
                  wire('M152 98 H190 l-5 -3 m5 3 l-5 3 M164 103 l6 -10', True),
                  label(169, 90, str(fmt.width), 10, True),
                  wire('M106 150 V176 l-3 -5 m3 5 l3 -5 M101 167 l10 -6', True),
                  label(120, 167, '5', 10, True), label(106, 193, 'ST = ' + result.status, 13, True)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="202" viewBox="0 0 220 202">'
            f'<title>{unit.title}</title><g text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" '
            f'>{"".join(parts)}</g></svg>')


@lru_cache(maxsize=1)
def model_data():
    """Eine Ergebnisliste je Eingabepaar. Gleiche Bitmuster werden nur einmal gespeichert."""
    models = []
    for unit in FPUS:
        fmt = unit.fmt
        values = unit.operands()
        labels = ['Min+' if x == fmt.smallest else 'Max' if x == fmt.largest
                  else fmt.display(fmt.rounded(x).raw) for x in values]
        results, indices, pairs = [], {}, []
        for a in values:
            for b in values:
                group = []
                for item in unit.calculate(a, b):
                    if item not in indices:
                        indices[item] = len(results)
                        results.append((fmt.display(item.raw), item.status, format(item.raw, f'0{fmt.width//4}X')))
                    group.append(indices[item])
                pairs.append(group)
        models.append(dict(labels=labels, results=results, pairs=pairs, selected=unit.control))
    return json.dumps(models, ensure_ascii=False, separators=(',', ':'))


STYLE = """
.truth table { table-layout: fixed; font: 12px/1.5 monospace; }
.truth td, .truth th { padding: 4px 1px; }
.truth th:first-child { width: 15%; }
.truth th:nth-child(2) { width: 20%; }
.truth th:last-child { width: 23%; }
.truth td:nth-child(3) { overflow-wrap: anywhere; }
.trace td { font: 13px/1.5 monospace; }
.trace td:last-child { word-break: break-all; }
.fpu-controls { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 5px; margin-bottom: 8px; }
.fpu-controls label { border: 0; font-size: 13px; font-weight: bold; padding: 0; }
.fpu-controls select, .fpu-controls button { font: 13px Arial,sans-serif; cursor: pointer;
    padding: 4px; background: transparent; color: inherit; border: 1px solid; border-radius: 3px; }
.fpu-controls select { margin-left: 5px; width: calc(100% - 17px); }
.fpu-controls option { background: white; color: black; }
.fpu-controls button { grid-column: 1 / -1; }
.fpu-result { font-size: 13px; margin-top: 8px; }
.fpu-result code { display: block; word-break: break-all; }
.truth .pick { cursor: pointer; }
.truth .pick:hover, .truth .pick:focus { outline: 1px dotted currentColor; outline-offset: -2px; }
.truth .pick td:nth-child(3) { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
@media (max-width: 490px) { .trace td { font-size: 12px; } }
"""


def fpu_html(dark, web=True):
    def notes(formula):
        choice = (' Wähle A und B und klicke für Details auf eine Zeile. Min+ ist die kleinste '
                  'positive Zahl, Max die größte endliche Zahl. Das Beispiel bleibt unverändert.' if web else '')
        return f"""<p class="note">Eine Gleitkommaeinheit (FPU) verarbeitet Zahlen mit Vorzeichen, Exponent und Bruchteil.
Die Steuerbits S wählen die Operation. F ist das Ergebnis. Gerundet wird zum nächsten Wert,
bei Gleichstand zum Wert mit einer 0 im letzten Bit.{choice}</p>
<p class="note">ADD, SUB, MUL und DIV sind die Grundrechenarten. SQRT und ABS liefern Wurzel und Betrag von A.
MIN und MAX wählen den kleineren oder größeren Wert.</p>
<p class="note"><b>ST</b> zeigt aktive Statusbits. NV bedeutet ungültige Operation, DZ Division durch null,
OF Überlauf, UF Unterlauf, NX ungenaues Ergebnis. Ein Strich bedeutet, dass kein Statusbit gesetzt ist.</p>
<p class="note">Im Beispiel steht V für das Vorzeichenbit, E für das gespeicherte Exponentenfeld (dezimal)
und M für das Bruchfeld (hexadezimal).</p>"""

    scripts = mathjax_head() if web else ''
    extra = ''
    if web:
        extra = (f"""<script defer src="../fpu.js" data-models='{escape(model_data(), quote=True)}'></script>"""
                 + '<style>' + STYLE + '</style>')
    return digital_facts_html('FPU', notes, [u.fact(dark) for u in FPUS],
                              dark, web, scripts, extra_head=extra)
