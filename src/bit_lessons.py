"""Lernseiten für Bitoperationen. A und B sind die Bytes aus der vorhandenen Tafel."""
from html import escape
from typing import NamedTuple, Optional

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from bit_operations_fact import A, B, BIT_GROUPS
from math_constants_fact import reference_table_html

ROOT = 'bit_operations'
PAGES = {}
BRANCHES = {}
_BASE = {row.name: row for _, rows in BIT_GROUPS for row in rows}


class Lesson(NamedTuple):
    name: str
    meaning: str
    expression: str
    tex: str
    context: str
    example: str
    example_tex: str
    note: str
    op: str = ''
    other: Optional[int] = None
    carry: Optional[int] = None
    asm: str = ''


def _group(code, *fields):
    key = 'bits_' + code
    PAGES[key] = Lesson(*fields)
    BRANCHES[key] = []


def _operation(op, name, plain, tex, note, *, meaning='', other=None, carry=None, asm=''):
    """Eine Quelle für Tabelle, Lernseite und Startwerte im interaktiven Beispiel."""
    base = _BASE.get(name)
    if base:
        meaning = base.meaning
        other = base.operand
        carry = base.carry[0] if base.carry else None
    result, output_carry = calculate(op, A, other, carry)
    width = 16 if op in WORD else 8
    context = f'A = {A:02X}₁₆'
    if other is not None:
        context += f', {operand_name(op)} = {other:02X}₁₆'
    if carry is not None:
        context += f', C = {carry}'
    example = f'R = {bits(result, width)}₂ = {result:0{width//4}X}₁₆ = {result}₁₀'
    tex_result = (r'R=(' + bits(result, width).replace(' ', r'\,') + r')_2'
                  + r'=\mathrm{' + f'{result:0{width//4}X}' + r'}_{16}=' + str(result) + '_{10}')
    if output_carry is not None:
        example += f', C′ = {output_carry}'
        tex_result += r",\quad C'=" + str(output_carry)
    key = 'bits_' + op
    PAGES[key] = Lesson(name, meaning, plain, tex, context, example, tex_result, note,
                        op, other, carry, asm)
    BRANCHES[next(reversed(BRANCHES))].append(key)


MASKS = ('set', 'clear', 'toggle', 'test', 'any', 'all')
WORD = ('left16', 'right16')
LOGIC = ('and', 'or', 'xor', 'not', 'nand', 'nor', 'xnor')


def operand_name(op):
    return 'M' if op in MASKS else 'F' if op == 'insert' else 'B'


def bits(n, width=8):
    raw = format(n, f'0{width}b')
    return ' '.join(raw[i:i+4] for i in range(0, width, 4))


def calculate(op, a, b=None, c=None):
    """Ergebnis als vorzeichenloses Bitmuster und gegebenenfalls neues Carry."""
    if op in ('and', 'clear'):
        return a & b, None
    if op in ('or', 'set'):
        return a | b, None
    if op in ('xor', 'toggle'):
        return a ^ b, None
    if op == 'not':
        return 255 ^ a, None
    if op == 'nand':
        return 255 ^ (a & b), None
    if op == 'nor':
        return 255 ^ (a | b), None
    if op == 'xnor':
        return 255 ^ (a ^ b), None
    if op == 'shl':
        return (a << 1) & 255, None
    if op == 'shr':
        return a >> 1, None
    if op == 'sar':
        return (a >> 1) | (a & 128), None
    if op == 'rol8':
        return ((a << 1) & 255) | (a >> 7), None
    if op == 'ror8':
        return (a >> 1) | ((a & 1) << 7), None
    if op in ('test', 'any'):
        return int(bool(a & b)), None
    if op == 'all':
        return int((a & b) == b), None
    if op in ('asl', 'rol'):
        return ((a << 1) & 255) | (c if op == 'rol' else 0), a >> 7
    if op in ('lsr', 'ror'):
        return (a >> 1) | ((c << 7) if op == 'ror' else 0), a & 1
    if op in WORD:
        w = (b << 8) | a
        if op == 'left16':
            return (w << 1) & 65535, w >> 15
        return w >> 1, w & 1
    if op == 'low':
        return a & 15, None
    if op == 'high':
        return a >> 4, None
    if op == 'swap':
        return ((a & 15) << 4) | (a >> 4), None
    if op == 'extract':
        return (a >> 2) & 7, None
    if op == 'insert':
        return (a & 0xE3) | ((b & 7) << 2), None
    if op == 'join':
        return ((a & 15) << 4) | (b & 15), None
    if op == 'popcount':
        return a.bit_count(), None
    if op == 'parity':
        return a.bit_count() % 2, None
    if op == 'clz':
        return 8 - a.bit_length(), None
    if op == 'ctz':
        return (a & -a).bit_length()-1 if a else 8, None
    if op == 'isolate':
        return a & -a, None
    if op == 'remove':
        return a & (a-1), None
    raise KeyError(op)


_group('logic', BIT_GROUPS[0][0],
       'Eine bitweise logische Verknüpfung verarbeitet jede Bitposition getrennt. Das niederwertigste Bit hat die Nummer 0. Die acht Ergebnisbits rᵢ ergeben zusammen das Byte R.',
       'R = ∑ von i = 0 bis 7 rᵢ · 2ⁱ', r'R=\sum_{i=0}^7 r_i\,2^i',
       'Welche Stellen sind in B5₁₆ und 63₁₆ gleichzeitig gesetzt?',
       '1011 0101 ∧ 0110 0011 = 0010 0001₂ = 33₁₀',
       r'(1011\,0101)_2\land(0110\,0011)_2=(0010\,0001)_2=33_{10}',
       'Bit 5 und Bit 0 tragen die Werte 32 und 1 bei. Bei UND gibt es keinen Übertrag zwischen benachbarten Stellen.')

_operation('and', 'UND (AND)', 'rᵢ = aᵢ ∧ bᵢ = aᵢ · bᵢ', r'r_i=a_i\land b_i=a_i b_i',
           'Bit 5 ist in beiden Bytes gesetzt. Bit 7 kommt nur in A vor und verschwindet daher im Ergebnis.')
_operation('or', 'ODER (OR)', 'rᵢ = aᵢ ∨ bᵢ = max(aᵢ, bᵢ)', r'r_i=a_i\lor b_i=\max(a_i,b_i)',
           'Nur Bit 3 ist in beiden Bytes null. Es bleibt als einzige Null im Ergebnis stehen.')
_operation('xor', 'Exklusiv-ODER (XOR)', 'rᵢ = (aᵢ + bᵢ) mod 2', r'r_i=a_i\oplus b_i=(a_i+b_i)\bmod 2',
           'An den Positionen 5 und 0 stehen jeweils zwei Einsen. XOR liefert dort null. Nochmaliges XOR mit B stellt A wieder her.')
_operation('not', 'NICHT (NOT)', 'rᵢ = 1 − aᵢ, R = 255 − A', r'r_i=1-a_i,\qquad R=2^8-1-A',
           'Bei acht Bit ergibt 255 − 181 den Wert 74. In Python begrenzt (~A) & 0xFF das Ergebnis auf genau ein Byte.')
_operation('nand', 'NICHT-UND (NAND)', 'rᵢ = 1 − aᵢ · bᵢ', r'r_i=\neg(a_i\land b_i)=1-a_i b_i',
           'Das UND ergibt 21₁₆. Durch Umkehren aller acht Bits entsteht DE₁₆.')
_operation('nor', 'NICHT-ODER (NOR)', 'rᵢ = (1 − aᵢ)(1 − bᵢ)', r'r_i=\neg(a_i\lor b_i)=(1-a_i)(1-b_i)',
           'Bit 3 ist die einzige Stelle mit zwei Nullen. Das Ergebnis hat den Wert 2³ = 8.')
_operation('xnor', 'Äquivalenz (XNOR)', 'rᵢ = 1 − (aᵢ ⊕ bᵢ)', r'r_i=\neg(a_i\oplus b_i)=1-(a_i\oplus b_i)',
           'Die Positionen 5, 3 und 0 stimmen überein. Das ergibt 32 + 8 + 1 = 41. Zwei identische Bytes liefern FF₁₆.')

_group('shifts', BIT_GROUPS[1][0],
       'Ein Schub verschiebt die Bits und füllt die frei werdende Stelle. Bei einer Rotation erscheint das herausgeschobene Bit am anderen Ende. Hier bleibt das Ergebnis acht Bit breit.',
       'SHL(A) = 2A mod 256, ROL₈(A) = SHL(A) + a₇',
       r'\mathrm{SHL}(A)=2A\bmod256,\quad\mathrm{ROL}_8(A)=\mathrm{SHL}(A)+a_7',
       'Vergleiche Linksschub und Linksrotation für A = B5₁₆.',
       'SHL(181) = 106, ROL₈(181) = 106 + 1 = 107',
       r'\mathrm{SHL}(181)=106,\qquad\mathrm{ROL}_8(181)=106+1=107',
       'Beim Schieben rückt rechts null nach. Beim Rotieren übernimmt Bit 0 die frühere Eins von Bit 7.')

_operation('shl', 'Linksschub (SHL)', 'R = (2A) mod 256', r'R=(2A)\bmod 256',
           '181 · 2 = 362. Da ein Byte nur Werte von 0 bis 255 speichert, verbleibt nach Abzug von 256 der Wert 106.')
_operation('shr', 'Logischer Rechtsschub (SHR)', 'R = ⌊A/2⌋', r'R=\left\lfloor\frac A2\right\rfloor',
           'Der vorzeichenlose Wert 181 ergibt bei Ganzzahldivision durch 2 den Quotienten 90. Der Rest 1 entspricht dem herausgeschobenen Bit 0.')
_operation('sar', 'Arithmetischer Rechtsschub (SAR)', 's = A − 256a₇, R = ⌊s/2⌋ mod 256',
           r's=A-256a_7,\qquad R=\left\lfloor\frac{s}2\right\rfloor\bmod256',
           '181 − 256 = −75. Abrunden von −37,5 ergibt −38. Das Bitmuster DA₁₆ entspricht vorzeichenlos 218 und im Zweierkomplement −38.')
_operation('rol8', 'Linksrotation', 'R = (2A mod 256) + a₇', r'R=(2A\bmod256)+a_7',
           'Die führende Eins von B5₁₆ kehrt rechts zurück. So entsteht 6B₁₆. Acht solche Drehungen ergeben wieder das Ausgangsbyte.')
_operation('ror8', 'Rechtsrotation', 'R = ⌊A/2⌋ + 128a₀', r'R=\left\lfloor\frac A2\right\rfloor+128a_0',
           'Das alte Bit 0 setzt links Bit 7. Deshalb kommen zum logischen Schubergebnis 90 noch 128 hinzu.')

_group('masks', BIT_GROUPS[2][0],
       'Eine Bitmaske legt fest, welche Stellen einer Operation unterliegen. Eine einzelne Eins an Position k hat den Wert 2ᵏ. Das rechte Bit besitzt den Index 0.',
       'M = 2ᵏ, 0 ≤ k ≤ 7', r'M=2^k,\qquad k\in\{0,\ldots,7\}',
       'Welche Maske prüft Bit 4 des Bytes B5₁₆?',
       'M = 2⁴ = 16, B5₁₆ ∧ 10₁₆ = 10₁₆ ≠ 0',
       r'M=2^4=16,\qquad\mathrm{B5}_{16}\land\mathrm{10}_{16}=\mathrm{10}_{16}\ne0',
       'Das maskierte Byte hat den Wert 16. Die Aussage „Bit 4 ist gesetzt“ hat den Wahrheitswert 1. Diese beiden Werte haben verschiedene Bedeutungen.')

_operation('set', 'Bit setzen', 'R = A ∨ M, M = 2ᵏ', r'R=A\lor M,\quad M=2^k',
           'Mit k = 1 ergibt sich die Maske 02₁₆. Das Bit wechselt von 0 auf 1. Erneutes Setzen ändert das Ergebnis nicht.')
_operation('clear', 'Bit löschen', 'R = A ∧ M, M = 255 − 2ᵏ', r'R=A\land M,\quad M=255-2^k',
           'Die Löschmaske FB₁₆ enthält an Position 2 die einzige Null. Sie entfernt den Stellenwert 4.')
_operation('toggle', 'Bit umschalten', 'R = A ⊕ M, M = 2ᵏ', r'R=A\oplus M,\quad M=2^k',
           'Mit 80₁₆ wechselt Bit 7. Zweimaliges Umschalten derselben Position stellt das ursprüngliche Byte wieder her.')
_operation('test', 'Bit prüfen', 'R = [(A ∧ M) ≠ 0], M = 2ᵏ', r'R=[(A\land M)\ne0],\quad M=2^k',
           'Die UND-Verknüpfung ergibt 10₁₆. Weil dieser Wert von null verschieden ist, lautet das Prüfergebnis 1. Bei mehreren Einsen in M genügt ein Treffer.')
_operation('any', 'Mindestens ein Bit gesetzt', 'R = [(A ∧ M) ≠ 0]', r'R=[(A\land M)\ne0]',
           'B5₁₆ UND 0F₁₆ ergibt 05₁₆. Von den vier ausgewählten Stellen sind zwei gesetzt. Eine leere Maske liefert hier 0.',
           meaning='Die Prüfung ergibt 1, wenn mindestens eine durch die Maske ausgewählte Position im Eingabebyte gesetzt ist.', other=15)
_operation('all', 'Alle markierten Bits gesetzt', 'R = [(A ∧ M) = M]', r'R=[(A\land M)=M]',
           '05₁₆ ist ungleich 0F₁₆. Die Bits 1 und 3 fehlen. Bei einer leeren Maske ist die Bedingung immer erfüllt.',
           meaning='Die Prüfung ergibt 1, wenn jede Eins der Maske auch im Eingabebyte vorkommt. Nicht ausgewählte Stellen sind beliebig.', other=15)

_group('carry', BIT_GROUPS[3][0],
       'Das Carry-Flag C des 6510 speichert ein einzelnes Bit. ROL und ROR beziehen es in die Drehung ein. C′ bezeichnet seinen Wert nach dem Befehl.',
       'ROL(A,C) = ((2A mod 256) + C, a₇)', r'(R,C^{\prime})=((2A\bmod256)+C,a_7)',
       'Wie unterscheidet sich ROL für dasselbe Byte B5₁₆ bei gelöschtem und gesetztem Carry?',
       'C = 0 ⇒ R = 6A₁₆, C = 1 ⇒ R = 6B₁₆, jeweils C′ = 1',
       r'C=0\Rightarrow R=\mathrm{6A}_{16},\quad C=1\Rightarrow R=\mathrm{6B}_{16},\quad C^{\prime}=1',
       'Bei beiden Rechnungen verlässt die alte Eins an Position 7 das Byte. Nur die rechts eingeschobene Stelle hängt vom alten Carry ab.')

_operation('rol', 'ROL am C64', 'R = (2A mod 256) + C, C′ = a₇',
           r"R=(2A\bmod256)+C,\quad C'=a_7",
           'Bei C = 0 erhältst du 6A₁₆, bei C = 1 dagegen 6B₁₆. CLC löscht das Carry vor der Drehung, SEC setzt es.',
           asm='LDA #$B5\nCLC\nROL A')
_operation('ror', 'ROR am C64', 'R = ⌊A/2⌋ + 128C, C′ = a₀',
           r"R=\left\lfloor\frac A2\right\rfloor+128C,\quad C'=a_0",
           'Bei C = 0 entsteht 5A₁₆, bei C = 1 entsteht DA₁₆. Das bisherige Bit 0 wird in beiden Fällen zum neuen Carry.',
           asm='LDA #$B5\nCLC\nROR A')
_operation('asl', 'ASL am C64', 'R = 2A mod 256, C′ = a₇', r"R=2A\bmod256,\quad C'=a_7",
           'Der Akkumulator enthält anschließend 6A₁₆. Das herausgeschobene Bit 7 setzt Carry. Der alte Carry-Wert ist für ASL unerheblich.',
           meaning='ASL schiebt das Byte nach links, füllt Bit 0 mit null und übernimmt das alte Bit 7 ins Carry-Flag.',
           asm='LDA #$B5\nASL A')
_operation('lsr', 'LSR am C64', 'R = ⌊A/2⌋, C′ = a₀', r"R=\left\lfloor\frac A2\right\rfloor,\quad C'=a_0",
           '5A₁₆ ist der ganzzahlige Quotient. Das Carry enthält den Rest der Division durch 2 und zeigt damit an, ob der Ausgangswert ungerade war.',
           meaning='LSR schiebt das Byte nach rechts, setzt Bit 7 auf null und übernimmt das alte Bit 0 ins Carry-Flag.',
           asm='LDA #$B5\nLSR A')
_operation('left16', '16 Bit nach links schieben', 'W = 256B + A, R = 2W mod 65 536, C′ = b₇',
           r"W=256B+A,\quad R=2W\bmod65\,536,\quad C'=b_7",
           'Im Beispiel enthält die Speicherzelle lo den Wert B5₁₆, hi enthält 63₁₆. ASL lo liefert 6A₁₆ und Carry 1. ROL hi übernimmt diese Eins und ergibt C7₁₆.',
           meaning='Für einen Linksschub eines 16-Bit-Wortes wird zuerst das niedrige Byte A geschoben. Über Carry gelangt dessen höchstes Bit in das hohe Byte B.',
           other=B, asm='ASL lo\nROL hi')
_operation('right16', '16 Bit nach rechts schieben', 'W = 256B + A, R = ⌊W/2⌋, C′ = a₀',
           r"W=256B+A,\quad R=\left\lfloor\frac W2\right\rfloor,\quad C'=a_0",
           'LSR hi verschiebt 63₁₆ zu 31₁₆ und setzt Carry. ROR lo schiebt diese Eins links in B5₁₆ ein und liefert DA₁₆. Das letzte Carry stammt aus Bit 0 von lo.',
           meaning='Für einen logischen Rechtsschub eines 16-Bit-Wortes beginnt man beim hohen Byte B. Dessen niedrigstes Bit wandert über Carry in das niedrige Byte A.',
           other=B, asm='LSR hi\nROR lo')

_group('fields', 'Bitfelder und Halbbytes',
       'Ein Bitfeld besteht aus zusammenhängenden Bits. Für ein Feld der Breite w ab Position k verschiebt man das erste Feldbit nach rechts auf Position 0 und behält die unteren w Bits.',
       'F = (A ≫ k) ∧ (2ʷ − 1), 0 ≤ k, 1 ≤ w ≤ 8 − k',
       r'F=(A\gg k)\land(2^w-1),\quad 0\le k,\quad 1\le w\le8-k',
       'Lies die vier oberen Bits von B5₁₆ als eigene Zahl.',
       'B5₁₆ ≫ 4 = 0B₁₆ = 11₁₀', r'\mathrm{B5}_{16}\gg4=\mathrm{0B}_{16}=11_{10}',
       'Ein Halbbyte umfasst vier Bits. Eine Hexadezimalziffer steht deshalb genau für ein Halbbyte.')

_operation('low', 'Unteres Halbbyte', 'R = A ∧ 0F₁₆ = A mod 16',
           r'R=A\land\mathrm{0F}_{16}=A\bmod16',
           'Die vier unteren Bits von B5₁₆ sind 0101₂. Der Rest bei Division von 181 durch 16 ist 5.',
           meaning='Mit der Maske 0F₁₆ bleiben die Bits 3 bis 0 erhalten. Die oberen vier Bits werden null.')
_operation('high', 'Oberes Halbbyte', 'R = A ≫ 4 = ⌊A/16⌋',
           r'R=A\gg4=\left\lfloor\frac A{16}\right\rfloor',
           'Die obere Hexadezimalziffer B hat den Wert 11. Die reine Maske F0₁₆ würde B0₁₆ liefern, der Schub bringt den Wert an den rechten Rand.',
           meaning='Ein logischer Rechtsschub um vier Stellen verschiebt die Bits 7 bis 4 auf die Positionen 3 bis 0.')
_operation('swap', 'Halbbytes vertauschen', 'R = 16(A mod 16) + ⌊A/16⌋',
           r'R=16(A\bmod16)+\left\lfloor\frac A{16}\right\rfloor',
           'Die 5 wandert nach links und das B nach rechts. Ein zweiter Tausch stellt B5₁₆ wieder her.',
           meaning='Das obere und das untere Halbbyte wechseln ihre Plätze. Die Reihenfolge der vier Bits innerhalb jeder Hälfte bleibt erhalten.')
_operation('extract', 'Bitfeld auslesen', 'R = (A ≫ 2) ∧ 7',
           r'R=(A\gg2)\land(2^3-1)',
           'Nach dem Schub steht 0010 1101₂ im Byte. Die Maske 0000 0111₂ lässt nur 101₂ stehen.',
           meaning='Die drei Bits an den Positionen 4, 3 und 2 bilden eine Zahl von 0 bis 7. Bit 2 ist die niederwertigste Stelle dieses Feldes.')
_operation('insert', 'Bitfeld ersetzen', 'R = (A ∧ E3₁₆) ∨ ((F ∧ 7) ≪ 2)',
           r'R=(A\land\mathrm{E3}_{16})\lor((F\land7)\ll2)',
           'B5₁₆ UND E3₁₆ ergibt A1₁₆. Aus F = 3 entsteht durch Verschieben 0C₁₆. ODER kombiniert die beiden Teile zu AD₁₆.',
           meaning='Die Löschmaske E3₁₆ räumt die Positionen 4 bis 2 frei. Dort werden die drei unteren Bits von F eingefügt. Alle übrigen Bits von A bleiben erhalten.', other=3)
_operation('join', 'Zwei Halbbytes zusammenfügen', 'R = 16(A mod 16) + (B mod 16)',
           r'R=16(A\bmod16)+(B\bmod16)',
           'A liefert die 5, B die 3. Der Ausdruck 5 · 16 + 3 ergibt 83, also 53₁₆.',
           meaning='Das untere Halbbyte von A wird zur oberen Hälfte des Ergebnisses. Die untere Hälfte stammt aus den vier rechten Bits von B.', other=B)

_group('count', 'Bits zählen und finden',
       'Die Anzahl gesetzter Bits heißt Hamming-Gewicht. Für ein Byte addiert man die acht einzelnen Bitwerte ohne ihre Stellengewichte.',
       'w(A) = ∑ von i = 0 bis 7 aᵢ', r'w(A)=\sum_{i=0}^7 a_i',
       'Wie viele Einsen enthält 1011 0101₂?',
       'w(A) = 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 = 5',
       r'w(A)=1+0+1+1+0+1+0+1=5',
       'Die Positionen 7, 5, 4, 2 und 0 sind gesetzt. Eine Rotation innerhalb des Bytes verändert diese Anzahl nicht.')

_operation('popcount', 'Gesetzte Bits zählen', 'R = ∑ von i = 0 bis 7 ((A ≫ i) ∧ 1)',
           r'R=\sum_{i=0}^7 ((A\gg i)\land1)',
           'B₁₆ enthält drei Einsen und 5₁₆ zwei. Das Hamming-Gewicht ist 3 + 2 = 5.',
           meaning='Population Count zählt, wie viele Bitstellen den Wert 1 haben. Bei einem Byte liegt das Ergebnis zwischen 0 und 8.')
_operation('parity', 'Parität', 'R = w(A) mod 2 = a₇ ⊕ … ⊕ a₀',
           r'R=w(A)\bmod2=a_7\oplus\cdots\oplus a_0',
           'Fünf Einsen ergeben 1. Für gerade Gesamtparität müsste man diesem Byte ein zusätzliches Prüfbit mit dem Wert 1 hinzufügen.',
           meaning='Die Parität ist der Rest der Anzahl gesetzter Bits bei Division durch 2. Der Wert 0 bedeutet gerade und 1 ungerade.')
_operation('clz', 'Führende Nullen zählen', 'R = 7 − ⌊log₂ A⌋ für A > 0, sonst 8',
           r'R=\begin{cases}7-\lfloor\log_2 A\rfloor&A>0\\8&A=0\end{cases}',
           'B5₁₆ beginnt direkt mit einer Eins. Bei 05₁₆ = 0000 0101₂ stehen vor der ersten Eins fünf Nullen.',
           meaning='Count Leading Zeros zählt vom höchsten Bit nach rechts bis zur ersten Eins. Für das Nullbyte ist das Ergebnis hier als 8 definiert.')
_operation('ctz', 'Nachgestellte Nullen zählen', 'R = min({i mit aᵢ = 1} ∪ {8})',
           r'R=\min\bigl(\{i\mid a_i=1\}\cup\{8\}\bigr)',
           'B5₁₆ ist ungerade und endet daher auf 1. Bei 28₁₆ = 0010 1000₂ stehen rechts drei Nullen.',
           meaning='Count Trailing Zeros zählt von Bit 0 nach links bis zur ersten Eins. Für das Nullbyte wird die Wortbreite 8 zurückgegeben.')
_operation('isolate', 'Niedrigstes gesetztes Bit isolieren', 'R = A ∧ ((−A) mod 256)',
           r'R=A\land((-A)\bmod256)',
           'Das Zweierkomplement von B5₁₆ ist 4B₁₆. Das UND ergibt 01₁₆. Bei 28₁₆ würde 08₁₆ übrig bleiben.',
           meaning='Diese Operation liefert eine Maske mit genau der am weitesten rechts stehenden Eins von A. Bei A = 0 ist auch die Maske null.')
_operation('remove', 'Niedrigstes gesetztes Bit löschen', 'R = A ∧ ((A − 1) mod 256)',
           r'R=A\land((A-1)\bmod256)',
           'B5₁₆ verliert das rechte Bit und wird zu B4₁₆. Wiederholtes Anwenden erreicht nach fünf Schritten null.',
           meaning='Beim Abziehen von 1 kippt die rechteste Eins auf null. Das anschließende UND mit A hält die rechts davon liegenden Nullen fest. Das Nullbyte bleibt null.')

BRANCHES = {key: tuple(children) for key, children in BRANCHES.items()}


# Die vorhandenen Spaltenrechnungen bleiben in der Übersicht erhalten.
def _overview_row(lesson):
    original = _BASE.get(lesson.name)
    if original is None:
        return lesson
    context = original.context
    if lesson.op == 'test':
        context += ' · Maskierter Wert, Prüfergebnis 1'
    return lesson._replace(context=context, example=original.example,
                           example_tex=original.example_tex)


CATALOG = tuple((PAGES[k].name, tuple(_overview_row(PAGES[c]) for c in children))
                for k, children in BRANCHES.items())


def bit_overview_html(dark, web=True):
    return reference_table_html('Bitoperationen', CATALOG, lambda p: (p.expression, p.tex),
                                dark, web, kind='bit_operations')


def _table(rows):
    parts = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(rows):
        tag = 'th' if i == 0 else 'td'
        parts.append('<tr>' + ''.join(f'<{tag}>{v}</{tag}>' for v in row) + '</tr>')
    return ''.join(parts) + '</table></div>'


def _truth(op):
    if op == 'not':
        return [('a', '¬a'), (0, 1), (1, 0)]
    return [('a', 'b', op.upper())] + [
        (a, b, calculate(op, a, b)[0] & 1) for a in range(2) for b in range(2)]


def _example_rows(p):
    rows = [('Bit', *range(7, -1, -1), 'Hex', 'Dezimal')]

    def add(label, value):
        rows.append((label, *f'{value:08b}', f'{value:02X}', value))

    add('A', A)
    if p.other is not None:
        add(operand_name(p.op), p.other)
    value, _ = calculate(p.op, A, p.other, p.carry)
    if p.op in ('test', 'any', 'all'):
        add('A ∧ M', A & p.other)
    if p.op in WORD:
        add('R hoch', value >> 8)
        add('R tief', value & 255)
    else:
        add('R', value)
    return rows


def _lab(p):
    attrs = f'data-op="{p.op}" data-a="{A}"'
    if p.other is not None:
        attrs += f' data-b="{p.other}" data-label="{operand_name(p.op)}"'
    if p.carry is not None:
        attrs += f' data-c="{p.carry}"'
    hint = {
        'insert': 'F besitzt hier drei Bits und ersetzt die Positionen 4 bis 2.',
        'left16': 'B ist das hohe Byte und A das niedrige Byte.',
        'right16': 'B ist das hohe Byte und A das niedrige Byte.',
        'clear': 'Jede Null in M löscht die entsprechende Stelle von A.',
        'rol': 'C ist das eingehende Carry. C′ zeigt das herausgeschobene Bit.',
        'ror': 'C ist das eingehende Carry. C′ zeigt das herausgeschobene Bit.',
    }.get(p.op, '')
    return (f'<section id="bit-lab" class="mathjax_ignore" {attrs} hidden>'
            '<h2>Selbst ausprobieren</h2>'
            '<p>Klicke auf eine 0 oder 1, um das Bit umzuschalten. Die Rechnung oben bleibt zum Vergleich stehen.</p>'
            f'<p>{hint}</p>'
            '<div id="bit-inputs"></div><output id="bit-answer" aria-live="polite"></output>'
            '<button type="button" id="bit-reset">Beispiel zurücksetzen</button></section>')


def bit_body(key, mathjax=False):
    p = PAGES[key]
    sources = []
    items = []

    def equation(label, plain, tex):
        sources.append((label, tex))
        value = r'\['+escape(tex)+r'\]' if mathjax else escape(plain)
        items.append('<div class="equation" align="center">'+value+'</div>')

    items.extend(['<h2>Definition</h2>', '<p>'+escape(p.meaning)+'</p>',
                  '<h2>Mathematische Formel</h2>'])
    equation('Formel', p.expression, p.tex)
    if p.op:
        items.append('<p>Bit 7 steht im Byte links, Bit 0 rechts. aᵢ und bᵢ sind die Bits an Stelle i von A und B. '
                     'R ist das Ergebnis. Die Indizes 2, 16 und 10 kennzeichnen die Zahlenbasis.</p>')
    if p.op in ('test', 'any', 'all'):
        items.append('<p>Die eckigen Klammern liefern 1 für eine wahre Aussage und 0 für eine falsche.</p>')
    items.extend(['<h2>Beispiel</h2>', '<p>'+escape(p.context)+'</p>'])
    if p.op:
        items.append(_table(_example_rows(p)))
    equation('Ergebnis', p.example, p.example_tex)
    items.append('<p class="note">'+escape(p.note)+'</p>')
    if p.asm:
        items.append('<h2>6510-Assembler</h2>')
        if p.op in WORD:
            items.append('<p>lo und hi stehen für zwei beschreibbare Speicherzellen. '
                         'Zu Beginn enthält lo den Wert 0xB5 und hi den Wert 0x63.</p>')
        items.append('<pre><code>'+escape(p.asm)+'</code></pre>')
    if p.op in LOGIC:
        items.extend(('<h2>Wahrheitstabelle für ein Bit</h2>', _table(_truth(p.op))))
    if key in BRANCHES:
        rows = [('Operation', 'Formel')]
        for child in BRANCHES[key]:
            entry = PAGES[child]
            formula = r'\('+escape(entry.tex)+r'\)' if mathjax else escape(entry.expression)
            rows.append((escape(entry.name), formula))
        items.extend(('<h2>Operationen dieser Gruppe</h2>', _table(rows)))
    if mathjax:
        if p.op:
            items.append(_lab(p))
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for name, tex in sources:
            items.append('<p>'+escape(name)+'</p><pre><code>'+escape(tex)+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def bit_html(key, dark, web=True):
    title = escape(PAGES[key].name)
    scripts = mathjax_head() if web else ''
    if scripts and PAGES[key].op:
        scripts += "<script defer src='../bit_examples.js'></script>"
    body = bit_body(key, bool(scripts))
    bg, fg, accent, panel, line, blue = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#1d293b', '#516273', '#7dcfff') if dark else
        ('#f8f6f1', '#292017', '#784b1d', '#efe4d0', '#b9aa94', '#155f8b'))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{title}</title>
{scripts}
<style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px/1.5 "Segoe UI",sans-serif; }}
main {{ max-width:860px; margin:auto; }}
h1,h2 {{ font-family:Georgia,"Times New Roman",serif; overflow-wrap:anywhere; }}
h1 {{ text-align:center; font-size:28px; margin:0 0 .45em; }}
h2 {{ color:{accent}; font-size:20px; margin:1.1em 0 .4em; }}
p {{ margin:.45em 0 .8em; }}
.scroll,.equation,pre {{ overflow-x:auto; margin:10px 0; }}
.equation {{ background:{panel}; font-size:clamp(16px,3vw,19px); padding:12px; border-radius:5px; }}
.equation mjx-container[display="true"] {{ margin:.35em 0 !important; min-width:max-content; }}
.note {{ padding:6px 0 6px 12px; border-left:3px solid {accent}; }}
#bit-lab {{ margin:20px 0; padding:2px 14px 14px; border:1px solid {line}; border-radius:6px; }}
#bit-lab[hidden] {{ display:none; }}
#bit-lab button {{ color:{fg}; font:inherit; cursor:pointer; padding:6px 9px;
                   border-radius:4px; background:{panel}; border:1px solid {line}; }}
#bit-lab button:focus, #bit-lab button:hover {{ outline:2px solid {accent}; }}
#bit-lab button[aria-pressed=true] {{ color:{bg}; background:{blue}; font-weight:bold; }}
#bit-lab .bits {{ display:grid; grid-template-columns:26px repeat(8,minmax(23px,42px));
                 gap:4px; margin:9px 0; align-items:center; text-align:center; }}
#bit-lab .bits button {{ padding:6px 0; font-family:Consolas,monospace; }}
#bit-lab output {{ display:block; font-family:Consolas,monospace; color:{accent}; margin:1em 0; white-space:pre-wrap; }}
#bit-inputs {{ overflow-x:auto; padding:3px; }}
table {{ border-collapse:collapse; width:100%; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; white-space:nowrap; }}
th {{ background:{panel}; }}
td:first-child {{ text-align:left; }}
details {{ margin:1em 0; padding:9px; border-top:1px solid {line}; }}
summary {{ cursor:pointer; color:{accent}; }}
pre {{ padding:10px; background:{panel}; white-space:pre-wrap; overflow-wrap:anywhere; user-select:all; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
