"""Bitoperationen im Mathematik-Dock. Alle Ergebnisse sind auf acht Bits begrenzt."""
from typing import NamedTuple

from math_constants_fact import reference_table_html


A, B = 0xB5, 0x63
BYTE = 0xFF


def _bits(value):
    return f'{value >> 4:04b} {value & 15:04b}'


def _hex(value):
    return f'{value:02X}₁₆'


class BitOperation(NamedTuple):
    name: str
    expression: str
    tex: str
    meaning: str
    op: str
    result: int
    operand: int = None
    mask: bool = False
    carry: tuple = None

    def _equation(self, show):
        if self.operand is not None:
            left = f'{show(A)} {self.op} {show(self.operand)}'
        elif self.carry is not None or self.op == 'NOT':
            left = f'{self.op} {show(A)}'
        else:
            left = f'{self.op}({show(A)}, 1)'
        return f'{left} = {show(self.result)}'

    @property
    def context(self):
        if self.carry is not None:
            return f'{self.op} A · Carry {self.carry[0]} → {self.carry[1]}'
        return self._equation(_hex)

    @property
    def example(self):
        return self._equation(_bits)

    @property
    def example_tex(self):
        # Gleiche Bitpositionen stehen direkt untereinander. Die Linie trennt das Ergebnis.
        def line(label, value):
            return label + ' & ' + _bits(value).replace(' ', r'\,')

        source, result = 'A', '='
        if self.carry is not None:
            source = f'C={self.carry[0]}'
            result = f"C'={self.carry[1]}"
        lines = [line(source, A)]
        if self.operand is not None:
            lines.append(line('M' if self.mask else 'B', self.operand))
        lines.append(r'\hline ' + line(result, self.result))
        return r'\begin{array}{rr}' + r'\\'.join(lines) + r'\end{array}'


def _logic(name, expression, tex, meaning, op, result):
    return BitOperation(name, expression, tex, meaning, op, result & BYTE, B)


def _shift(name, expression, tex, meaning, op, result):
    return BitOperation(name, expression, tex, meaning, op, result & BYTE)


def _mask(name, expression, tex, meaning, op, mask, result):
    return BitOperation(name, expression, tex, meaning, op, result, mask, True)


BIT_GROUPS = (
    ('Logische Verknüpfungen', (
        _logic('UND (AND)', 'A ∧ B', r'A\land B',
               'Ein Ergebnisbit ist genau dann 1, wenn beide Eingangsbits an dieser Stelle 1 sind.',
               'AND', A & B),
        _logic('ODER (OR)', 'A ∨ B', r'A\lor B',
               'Mindestens eines der beiden Bits muss 1 sein. Auch zwei Einsen ergeben 1.',
               'OR', A | B),
        _logic('Exklusiv-ODER (XOR)', 'A ⊕ B', r'A\oplus B',
               'Verschiedene Bits ergeben 1. Gleiche Bits ergeben 0.',
               'XOR', A ^ B),
        BitOperation('NICHT (NOT)', '¬A', r'\neg A',
                     'Kehrt jedes der acht Bits um. Aus 0 wird 1 und aus 1 wird 0.',
                     'NOT', (~A) & BYTE),
        _logic('NICHT-UND (NAND)', '¬(A ∧ B)', r'\neg(A\land B)',
               'Kehrt das UND-Ergebnis um. Nur zwei Einsen an derselben Stelle ergeben 0.',
               'NAND', ~(A & B)),
        _logic('NICHT-ODER (NOR)', '¬(A ∨ B)', r'\neg(A\lor B)',
               'Kehrt das ODER-Ergebnis um. Nur zwei Nullen an derselben Stelle ergeben 1.',
               'NOR', ~(A | B)),
        _logic('Äquivalenz (XNOR)', '¬(A ⊕ B)', r'\neg(A\oplus B)',
               'Gleiche Bits ergeben 1. Verschiedene Bits ergeben 0.',
               'XNOR', ~(A ^ B)),
    )),
    ('Schieben und Rotieren', (
        _shift('Linksschub (SHL)', 'A ≪ 1', r'A\ll 1',
               'Schiebt alle Bits um eine Stelle nach links. Bit 7 fällt heraus, rechts rückt eine 0 nach.',
               'SHL', A << 1),
        _shift('Logischer Rechtsschub (SHR)', 'A ≫ 1', r'A\gg 1',
               'Schiebt alle Bits um eine Stelle nach rechts. Bit 0 fällt heraus, links rückt eine 0 nach.',
               'SHR', A >> 1),
        _shift('Arithmetischer Rechtsschub (SAR)', 'SAR(A, 1)', r'\mathrm{SAR}(A,1)',
               'Kopiert das Vorzeichenbit nach links in die frei gewordene Stelle. Im Zweierkomplement wird −75 zu −38.',
               'SAR', (A >> 1) | (A & 0x80)),
        _shift('Linksrotation', 'ROL₈(A, 1)', r'\mathrm{ROL}_{8}(A,1)',
               'Dreht das Byte um eine Stelle nach links. Das alte Bit 7 wird zum neuen Bit 0.',
               'ROL₈', (A << 1) | (A >> 7)),
        _shift('Rechtsrotation', 'ROR₈(A, 1)', r'\mathrm{ROR}_{8}(A,1)',
               'Dreht das Byte um eine Stelle nach rechts. Das alte Bit 0 wird zum neuen Bit 7.',
               'ROR₈', (A >> 1) | ((A & 1) << 7)),
    )),
    ('Bitmasken', (
        _mask('Bit setzen', 'A ∨ M', r'A\lor M',
              'Die Maske hat nur bei Bit 1 eine Eins. ODER setzt dieses Bit auf 1 und lässt alle anderen unverändert.',
              'OR', 0x02, A | 0x02),
        _mask('Bit löschen', 'A ∧ M', r'A\land M',
              'Die Maske hat nur bei Bit 2 eine Null. UND löscht dieses Bit und behält alle anderen bei.',
              'AND', 0xFB, A & 0xFB),
        _mask('Bit umschalten', 'A ⊕ M', r'A\oplus M',
              'XOR kehrt nur die durch Einsen markierten Bits um. Hier wechselt Bit 7 von 1 auf 0.',
              'XOR', 0x80, A ^ 0x80),
        _mask('Bit prüfen', 'A ∧ M ≠ 0', r'(A\land M)\ne 0',
              'UND blendet alle Bits außer Bit 4 aus. Das Ergebnis ist ungleich null, also ist Bit 4 gesetzt.',
              'AND', 0x10, A & 0x10),
    )),
    ('C64 und Carry', (
        BitOperation('ROL am C64', 'ROL A', r'\mathrm{ROL}\ A',
                     'Der 6510 schiebt das bisherige Carry-Bit C rechts in Bit 0. Das alte Bit 7 wird zum neuen Carry-Bit C′.',
                     'ROL', (A << 1) & BYTE, carry=(0, A >> 7)),
        BitOperation('ROR am C64', 'ROR A', r'\mathrm{ROR}\ A',
                     'Der 6510 schiebt das bisherige Carry-Bit C links in Bit 7. Das alte Bit 0 wird zum neuen Carry-Bit C′.',
                     'ROR', A >> 1, carry=(0, A & 1)),
    )),
)


def bit_operations_html(dark, web=True):
    return reference_table_html('Bitoperationen', BIT_GROUPS,
                                lambda row: (row.expression, row.tex), dark, web, kind='bit_operations')
