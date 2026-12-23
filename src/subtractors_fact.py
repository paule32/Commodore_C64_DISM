"""Subtrahierer mit vorzeichenlosen Eingängen und aktiv hohem Leihbit."""
from itertools import product
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, arithmetic_svg, digital_facts_html


def borrow_signals(a, b):
    """Weitergabe P und Erzeugung G für ein Bitpaar."""
    return 1 ^ a ^ b, (1 ^ a) & b


def full_subtractor(a, b, borrow):
    p, g = borrow_signals(a, b)
    return g | (p & borrow), a ^ b ^ borrow


def lookahead_borrow(a, b, incoming, bit):
    """B(i+1) = G(i) oder P(i)G(i-1) oder ... oder P(i)...P(0)B(0)."""
    outgoing, propagate = 0, 1
    for i in range(bit, -1, -1):
        p, g = borrow_signals((a >> i) & 1, (b >> i) & 1)
        outgoing |= propagate & g
        propagate &= p
    return outgoing | (propagate & incoming)


def bcd_difference(t):
    """Für zwei Dezimalziffern mit Leihbit liegt T zwischen -10 und 9."""
    return (1, t + 10) if t < 0 else (0, t)


def strings(*values):
    return tuple(map(str, values))


class Subtractor(NamedTuple):
    kind: str
    title: str
    meaning: str
    symbol: str
    width: int
    a: int
    b: int
    incoming: int
    example: str

    def steps(self):
        rows = []
        borrow = self.incoming
        for bit in range(self.width):
            a, b = (self.a >> bit) & 1, (self.b >> bit) & 1
            if self.symbol == 'BLA':
                outgoing = lookahead_borrow(self.a, self.b, self.incoming, bit)
                d = a ^ b ^ borrow
            else:
                outgoing, d = full_subtractor(a, b, borrow)
            rows.append((bit, a, b, borrow, outgoing, d))
            borrow = outgoing
        return tuple(rows)

    def result(self):
        if self.symbol == 'BCD':
            return bcd_difference(self.a - self.b - self.incoming)
        rows = self.steps()
        return rows[-1][4], sum(row[5] << row[0] for row in rows)

    def truth_table(self):
        rows = []
        if self.symbol == 'BCD':
            for t in range(-10, 10):
                outgoing, d = bcd_difference(t)
                rows.append(strings(t, outgoing, f'{d:04b}'))
            return ('T', 'Bout', 'D'), tuple(rows), self.a - self.b - self.incoming + 10
        if self.symbol in ('HS', 'SUB'):
            base = 1 << self.width
            for a, b in product(range(base), repeat=2):
                out, d = self._replace(a=a, b=b).result()
                rows.append(strings(f'{a:0{self.width}b}', f'{b:0{self.width}b}', out, f'{d:0{self.width}b}'))
            return ('A', 'B', 'Bout', 'D'), tuple(rows), self.a * base + self.b
        lookahead = self.symbol == 'BLA'
        headers = ('A', 'B', 'Bin') + (('P', 'G') if lookahead else ()) + ('Bout', 'D')
        for a, b, borrow in product(range(2), repeat=3):
            signals = borrow_signals(a, b) if lookahead else ()
            rows.append(strings(a, b, borrow, *signals, *full_subtractor(a, b, borrow)))
        _, a, b, borrow, _, _ = self.steps()[-1]
        return headers, tuple(rows), 4*a + 2*b + borrow

    def example_table(self):
        if self.width == 1:
            rows = []
            for borrow in range(self.incoming + 1):
                args = (self.a, self.b) if self.symbol == 'HS' else (self.a, self.b, borrow)
                rows.append(strings('-'.join(map(str, args)), self.a - self.b - borrow,
                                    *full_subtractor(self.a, self.b, borrow)))
            return ('Rechnung', 'Wert', 'Bout', 'D'), tuple(rows)
        if self.symbol == 'BCD':
            t = self.a - self.b - self.incoming
            outgoing, d = self.result()
            return ('Rechnung', 'Wert'), (
                strings(f'{self.a}-{self.b}-{self.incoming}', t),
                strings(f'{t}+{10*outgoing}', d))
        serial = self.symbol == 'SER'
        headers = ('Takt' if serial else 'Bit', 'A', 'B', 'Bin', 'Bout', 'D')
        return headers, tuple(strings(i + int(serial), *row) for i, *row in self.steps())

    def equations(self):
        if self.symbol == 'HS':
            return ('D = A ⊕ B', 'Bout = ¬A ∧ B')
        if self.symbol == 'BCD':
            return ('T = A - B - Bin', 'D = T + 10 Bout')
        if self.symbol == 'SUB':
            return ('A - B = D - 4 Bout',)
        return ('P = ¬(A ⊕ B)', 'G = ¬A ∧ B', 'D = A ⊕ B ⊕ Bin', 'Bout = G ∨ (P ∧ Bin)')

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace = self.example_table()
        if self.symbol == 'SER':
            _, a, b, borrow, out, d = self.steps()[-1]
            svg = arithmetic_svg(self.title, 'FS', 1, a, b, borrow, out, d, dark, serial=True, subtract=True)
        else:
            borrow = None if self.symbol in ('HS', 'SUB') else self.incoming
            svg = arithmetic_svg(self.title, self.symbol, self.width, self.a, self.b,
                                 borrow, *self.result(), dark, subtract=True)
        return DigitalFact(self.kind, self.title, self.meaning, svg, headers, rows,
                           self.example, trace_headers, trace, selected, trace_label='Rechenweg',
                           svg_height=184, equations=self.equations())


SUBTRACTORS = (
    Subtractor('Halbsubtrahierer', 'Halbsubtrahierer',
               'Die Schaltung zieht ein Bit B von einem Bit A ab. XOR liefert das Differenzbit D. '
               'Nur bei 0 − 1 muss die Schaltung eine Einheit von der nächsthöheren Stelle ausleihen.',
               'HS', 1, 0, 1, 0,
               'Eine Einheit von links ist rechts zwei Einheiten wert. Nach 2 − 1 bleibt die 1 als '
               'Differenzbit. Das Leihbit 1 zeigt an, dass links noch eine Einheit abzuziehen ist.'),
    Subtractor('Vollsubtrahierer', 'Vollsubtrahierer',
               'Der Vollsubtrahierer zieht zusätzlich das Leihbit der rechten Nachbarstelle ab. '
               'Reicht A dafür nicht aus, fordert er eine Einheit von links an.',
               'FS', 1, 0, 1, 1,
               'Ohne eingehendes Leihbit ergibt 0 − 1 den Wert −1. Mit Leihbit ergibt '
               '0 − 1 − 1 den Wert −2. Die ausgeliehene 2 wird vollständig verbraucht. D ist deshalb 0.'),
    Subtractor('2 Bit', '2-Bit-Parallelsubtrahierer',
               'Rechts arbeitet ein Halbsubtrahierer, links ein Vollsubtrahierer. Die Tabelle zeigt '
               'alle 16 Eingangspaare. Bei einem negativen Ergebnis zieht man vom Wert der zwei '
               'Differenzbits 4 ab.',
               'SUB', 2, 2, 1, 0,
               'Binär ergibt 10 − 01 die Differenz 01. Rechts setzt 0 − 1 das Leihbit. '
               'Links wird aus 1 − 0 mit dem Leihbit die Rechnung 1 − 0 − 1 = 0.'),
    Subtractor('Ripple-Borrow', '4-Bit-Subtrahierer mit durchlaufendem Leihbit',
               'Vier Vollsubtrahierer bilden eine Kette. Jede Stufe wartet auf das Leihbit '
               'der vorherigen Stufe. Die Wahrheitstabelle gilt für eine Stelle.',
               'RBS', 4, 8, 1, 0,
               'Bei 1000 − 0001 setzt Bit 0 das Leihbit. Bit 1 und Bit 2 geben es '
               'weiter. Bit 3 gibt eine Einheit ab. Das Ergebnis ist 0111, also 7.'),
    Subtractor('Borrow-Lookahead', '4-Bit-Subtrahierer mit vorausberechneten Leihbits',
               'Eine Stelle erzeugt bei A = 0 und B = 1 ein Leihbit (G). Bei gleichen Bits gibt sie '
               'das eingehende Leihbit weiter (P). Aus diesen Signalen und dem ersten Leihbit '
               'berechnet die Schaltung alle Leihbits parallel. Die Tabelle zeigt eine Stelle.',
               'BLA', 4, 8, 1, 0,
               'Bei 1000 − 0001 gilt G = 1 für Bit 0 und P = 1 für Bit 1 und Bit 2. '
               'Damit steht direkt fest, dass Bit 3 eine Einheit abgeben muss. Es bleibt 0111.'),
    Subtractor('Seriell', 'Serieller Subtrahierer',
               'Ein Vollsubtrahierer verarbeitet pro Takt ein Bitpaar. Ein Flipflop speichert das '
               'Leihbit für den nächsten Takt. Die Wahrheitstabelle gilt für einen Takt.',
               'SER', 4, 5, 7, 0,
               'Bei 0101 − 0111 entstehen rechts beginnend die Bits 0, 1, 1 und 1. '
               'Von unten nach oben gelesen ergibt das 1110, also 14. Das letzte Leihbit ist 1. '
               'Deshalb ergibt sich 14 − 16 = −2.'),
    Subtractor('BCD', 'BCD-Subtrahierer für eine Dezimalstelle',
               'A und B sind binär codierte Dezimalziffern von 0 bis 9. Die Tabelle gruppiert die '
               'Eingaben nach der dezimalen Differenz T. Bei negativem T leiht sich die Stelle '
               'einen Zehner und addiert 10. D zeigt die korrigierte Ziffer im BCD-Code.',
               'BCD', 4, 3, 7, 0,
               'Bei 23 − 7 rechnet die Einerstelle zunächst 3 − 7 = −4. Mit dem geliehenen '
               'Zehner ergibt das 6, in BCD 0110. Die Zehnerstelle sinkt von 2 auf 1. '
               'Das Ergebnis ist 16, in BCD 0001 0110.'),
)


def subtractors_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Ein Subtrahierer zieht B und gegebenenfalls das Leihbit {formula('Bin')}
von A ab. D ist die Differenz an den Ausgängen. Ist {formula('Bout')} gleich 1, muss die
nächsthöhere Stelle eine Einheit abgeben.</p>
<p class="note">Bit 0 steht rechts. G steht für Erzeugung, P für Weitergabe eines Leihbits. Die Schaltzeichen zeigen die Beispielwerte.
Die Markierung zeigt das Ergebnis, bei mehreren Schritten die letzte Stelle oder den letzten Takt.</p>"""

    scripts = mathjax_head() if web else ''
    return digital_facts_html('Subtrahierer', notes, [s.fact(dark) for s in SUBTRACTORS], dark, web, scripts)
