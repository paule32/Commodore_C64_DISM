"""Lernmodelle arithmetisch-logischer Einheiten mit einheitlichen Steuercodes."""
from html import escape
import json
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


OPS = ('AND', 'OR', 'XOR', 'NOT', 'ADD', 'SUB', 'SHL', 'SHR')
EQUATIONS = ('F = A ∧ B', 'F = A ∨ B', 'F = A ⊕ B', 'F = ¬A',
             'F = (A + B) mod 2^{}', 'F = (A - B) mod 2^{}',
             'F = (2 × A) mod 2^{}', 'F = ⌊A/2⌋')


def word(x, width):
    """Kurze Wörter binär, ab einem Byte hexadezimal, jeweils mit führenden Nullen."""
    return format(x, f'0{width}b') if width <= 4 else format(x, f'0{width // 4}X')


def execute(width, a, b, control):
    """Ergebnis und CZNV. Bei SUB ist C der Übertrag aus A + NOT(B) + 1."""
    limit = 1 << width
    mask, sign = limit - 1, limit >> 1
    if not (0 <= a < limit and 0 <= b < limit and 0 <= control < len(OPS)):
        raise ValueError('Operand oder Steuercode außerhalb des Wertebereichs')
    op = OPS[control]
    carry = overflow = False
    if op in ('ADD', 'SUB'):
        right = b if op == 'ADD' else mask ^ b
        raw = a + right + int(op == 'SUB')
        carry = raw >= limit
        overflow = bool(~(a ^ right) & (a ^ raw) & sign)
    elif op == 'SHL':
        carry, raw = bool(a & sign), a << 1
    elif op == 'SHR':
        carry, raw = bool(a & 1), a >> 1
    else:
        raw = (a & b, a | b, a ^ b, ~a)[control]
    result = raw & mask
    flags = (carry, result == 0, bool(result & sign), overflow)
    return result, ''.join(str(int(bit)) for bit in flags)


class ALU(NamedTuple):
    width: int
    a: int
    b: int
    operation: str
    meaning: str
    example: str

    @property
    def kind(self):
        return f'{self.width} Bit'

    @property
    def title(self):
        return f'{self.width}-Bit-ALU'

    @property
    def control(self):
        return OPS.index(self.operation)

    def truth_table(self):
        rows = []
        for s, name in enumerate(OPS):
            result, flags = execute(self.width, self.a, self.b, s)
            rows.append((f'{s:03b}', name, word(result, self.width), flags))
        return ('S', 'OP', 'F', 'CZNV'), tuple(rows), self.control

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        result, flags = execute(self.width, self.a, self.b, selected)
        trace = tuple((pin, word(value, self.width), str(value))
                      for pin, value in (('A', self.a), ('B', self.b), ('F', result)))
        radix = 'Binär' if self.width <= 4 else 'HEX'
        return DigitalFact(self.kind, self.title, self.meaning, alu_svg(self, dark, result, flags),
                           headers, rows, self.example, ('Wert', radix, 'DEZ'), trace, selected,
                           trace_label='Beispielwerte', svg_height=202, compact_truth=True,
                           equations=(EQUATIONS[selected].format(self.width), 'CZNV = ' + flags))


ALUS = (
    ALU(1, 1, 0, 'AND',
        'Eine 1-Bit-ALU verarbeitet je ein Bit. Die Steuerleitungen wählen zwischen einer '
        'logischen Verknüpfung, einer Rechnung und einer Verschiebung.',
        'Eine Freigabe B steuert, ob A durchgelassen wird. Bei A = 1 und B = 0 liefert AND '
        'eine 0. Das Nullflag Z wird 1. Mit B = 1 würde die 1 am Ausgang erscheinen.'),
    ALU(2, 1, 3, 'SUB',
        'Eine 2-Bit-ALU behält nur die beiden unteren Bits. Bei einer Subtraktion '
        'zeigt C = 0 an, dass ein Leihbit benötigt wird.',
        'Vorzeichenlos ist 1 kleiner als 3. Die Differenz −2 ergibt nach Addition von 4 '
        'das Bitmuster 10 und C = 0. Als Zweierkomplement bedeutet 11 dagegen −1. '
        'Dann wäre 1 − (−1) = 2 außerhalb des Bereichs −2 bis 1. Deshalb ist V = 1.'),
    ALU(4, 7, 1, 'ADD',
        'Eine 4-Bit-ALU verarbeitet ein Halbbyte. Bei ADD und SUB unterscheidet sie den '
        'Übertrag C vom Überlauf V im Zweierkomplement.',
        '0111 plus 0001 ergibt 1000. Vorzeichenlos passt die 8 in vier Bits, daher ist C = 0. '
        'Mit Vorzeichen reicht der Bereich nur bis 7. Das Bitmuster steht dann für −8. '
        'N und V sind beide 1.'),
    ALU(8, 0xA5, 0x0F, 'XOR',
        'Eine 8-Bit-ALU verarbeitet ein Byte. Mit einer XOR-Maske lassen sich einzelne Bits '
        'eines Registers umschalten.',
        'Die Maske 0F kehrt die vier unteren Bits von A5 um. Aus 0101 wird 1010. '
        'Die vier oberen Bits bleiben erhalten. Das Ergebnis AA hat ein gesetztes höchstes Bit.'),
    ALU(16, 0x8001, 0x0001, 'SHL',
        'Eine 16-Bit-ALU kann ein ganzes Wort verschieben. SHL schiebt links ein Bit heraus '
        'und fügt rechts eine 0 ein. Das herausgeschobene Bit landet in C.',
        'Bei 8001 sind das erste und das letzte Bit gesetzt. Nach dem Linksschieben steht '
        '0002 am Ausgang. Die führende 1 wurde in C übernommen. B hat bei SHL keinen Einfluss.'),
    ALU(32, 0xFFFFFFFF, 1, 'ADD',
        'Eine 32-Bit-ALU verarbeitet vier Bytes gleichzeitig. Bei einer Addition kann '
        'ein 33. Bit entstehen. Die ALU meldet es mit C.',
        'FFFFFFFF plus 1 ergibt in den unteren 32 Bits nur Nullen. C und Z sind 1. '
        'Im Zweierkomplement ist dieselbe Rechnung −1 + 1 = 0. Es tritt kein Überlauf auf.'),
)


def alu_svg(unit, dark, result, flags):
    """ALU-Keil mit Operanden, Steuereingang, Ergebnis und Statusleitungen."""
    ink, signal, fill = (('#f7eedc', '#edcc8f', '#1d293b') if dark else
                         ('#292017', '#784b1d', '#efe4d0'))

    def text(x, y, value, size=12, active=False):
        return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{signal if active else ink}" '
                f'font-weight="{"bold" if active else "normal"}">{escape(value)}</text>')

    def wire(path, active=False):
        return f'<path d="{path}" stroke="{signal if active else ink}" stroke-width="1.7" fill="none"/>'

    w = unit.width
    parts = [f'<path d="M66 29 L154 57 V139 L66 167 V117 L89 98 L66 79 Z" '
             f'fill="{fill}" stroke="{ink}" stroke-width="1.8"/>',
             text(119, 89, 'ALU', 15), text(119, 106, unit.kind, 11),
             text(119, 125, unit.operation, 12, True),
             text(111, 14, f'S = {unit.control:03b}'), wire('M111 19 V43 M106 34 l10 -6'),
             text(125, 34, '3', 10)]
    for name, value, y in (('A', unit.a, 58), ('B', unit.b, 138)):
        parts.extend((text(25, y-6, name), text(32, y+15, word(value, w), 11),
                      wire(f'M36 {y} H66 l-5 -3 m5 3 l-5 3')))
    parts.extend((text(196, 91, 'F', 13, True), text(187, 114, word(result, w), 11, True),
                  wire('M154 98 H185 l-5 -3 m5 3 l-5 3', True),
                  wire('M111 153 V176 l-3 -5 m3 5 l3 -5 M106 167 l10 -6', True),
                  text(125, 167, '4', 10, True), text(110, 193, 'CZNV = ' + flags, 13, True)))
    if w > 1:
        for x, y, active in ((48, 58, False), (48, 138, False), (167, 98, True)):
            parts.extend((wire(f'M{x-3} {y+5} l6 -10', active), text(x+4, y-7, str(w), 10, active)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="202" viewBox="0 0 220 202">'
            f'<title>{unit.title}</title><g text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif">'
            f'{"".join(parts)}</g></svg>')


def alu_html(dark, web=True):
    def notes(formula):
        return """<p class="note">Eine arithmetisch-logische Einheit (ALU) verarbeitet A und B.
Die drei Steuerbits S wählen die Operation. F ist das Ergebnis. In diesen Modellen sind A, B und F
bis 4 Bit binär und ab 8 Bit hexadezimal angegeben. DEZ zeigt den vorzeichenlosen Wert.</p>
<p class="note"><b>C</b> zeigt den Übertrag. Bei SUB bedeutet 1 „kein Leihbit“.
<b>Z</b> steht für ein Nullergebnis, <b>N</b> für das höchste Ergebnisbit und <b>V</b> für
einen Überlauf bei Addition oder Subtraktion mit Vorzeichen.</p>
<p class="note">AND, OR und XOR verknüpfen die Bits paarweise. NOT invertiert A. ADD addiert,
SUB zieht B von A ab. SHL und SHR verschieben A um ein Bit nach links bzw. rechts,
füllen mit 0 auf und kopieren das herausgeschobene Bit nach C. Bei NOT, SHL und SHR wird B ignoriert.
„mod“ begrenzt F auf die Wortbreite.</p>"""

    scripts = mathjax_head() if web else ''
    extra = ''
    if web:
        models = [[c.width, c.a, c.b, c.control] for c in ALUS]
        extra = (f"""<script defer src="../alu.js" data-models='{json.dumps(models)}'></script>"""
                 + '<style>' + CONTROL_STYLE + '</style>')
    return digital_facts_html('ALU', notes, [c.fact(dark) for c in ALUS],
                              dark, web, scripts, extra_head=extra)


CONTROL_STYLE = """
.truth table { font: 13px/1.5 monospace; }
.truth td { padding: 4px 2px; }
.truth .operands { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }
.operands label { padding: 0; border: 0; font-size: 13px; font-weight: bold; }
.operands input, .operands button { color: inherit; background: transparent; border: 1px solid;
    padding: 4px; font: 13px monospace; border-radius: 3px; }
.operands input { position: static; width: 100%; height: auto; opacity: 1; margin-top: 3px; }
.operands button { cursor: pointer; font: 13px Arial, sans-serif; }
.operands button:hover { text-decoration: underline; }
.operands small { font-size: 12px; align-self: center; }
.operands output { font-size: 12px; grid-column: 1 / -1; margin: 0 0 3px; }
.operands input:invalid { outline: 1px dashed currentColor; }
@media (max-width: 490px) { .truth table { font-size: 12px; } .truth th { padding: 3px 1px; } }
"""
