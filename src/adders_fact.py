"""Addierer im Mathematik-Dock. Alle Beispiele verwenden vorzeichenlose Zahlen."""
from itertools import product
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, arithmetic_svg, digital_facts_html


def full_adder(a, b, cin):
    """Ergebnis in der Reihenfolge Übertrag, Summenbit."""
    p = a ^ b
    return (a & b) | (p & cin), p ^ cin


def bit_steps(a, b, cin, width, lookahead=False):
    """Je eine Zeile pro Stelle, beginnend beim niedrigsten Bit."""
    carry = cin
    for bit in range(width):
        x, y = (a >> bit) & 1, (b >> bit) & 1
        if lookahead:
            # C(i+1) = G(i) oder P(i)G(i-1) oder ... oder P(i)...P(0)C(0).
            # Jeder Übertrag wird direkt aus den Operanden bestimmt.
            cout, propagate = 0, 1
            for j in range(bit, -1, -1):
                u, v = (a >> j) & 1, (b >> j) & 1
                cout |= propagate & u & v
                propagate &= u ^ v
            cout |= propagate & cin
            s = (x ^ y) ^ carry
        else:
            cout, s = full_adder(x, y, carry)
        yield bit, x, y, carry, cout, s
        carry = cout


def bcd_result(total):
    """Korrektur für zwei gültige BCD-Ziffern und einen möglichen Eingangsübertrag."""
    corrected = total + 6 if total > 9 else total
    return corrected >> 4, corrected & 15


def strings(*values):
    return tuple(map(str, values))


class Adder(NamedTuple):
    kind: str
    title: str
    meaning: str
    symbol: str
    width: int
    a: int
    b: int
    cin: int
    example: str

    def steps(self):
        return tuple(bit_steps(self.a, self.b, self.cin, self.width, self.symbol == 'CLA'))

    def result(self):
        if self.symbol == 'BCD':
            return bcd_result(self.a + self.b + self.cin)
        steps = self.steps()
        return steps[-1][4], sum(row[5] << row[0] for row in steps)

    def truth_table(self):
        if self.symbol == 'HA':
            rows = tuple(strings(a, b, a & b, a ^ b) for a, b in product(range(2), repeat=2))
            return ('A', 'B', 'Cout', 'S'), rows, self.a * 2 + self.b
        if self.symbol == 'ADD':
            rows = []
            for a, b in product(range(4), repeat=2):
                carry, low = full_adder(a & 1, b & 1, 0)
                cout, high = full_adder(a >> 1, b >> 1, carry)
                rows.append((f'{a:02b}', f'{b:02b}', str(cout), f'{high}{low}'))
            return ('A', 'B', 'Cout', 'S'), tuple(rows), self.a * 4 + self.b
        if self.symbol == 'BCD':
            rows = []
            for total in range(20):
                cout, digit = bcd_result(total)
                rows.append((str(total), str(cout), f'{digit:04b}'))
            return ('T', 'Cout', 'S'), tuple(rows), self.a + self.b + self.cin

        # Für die Mehrbit-Varianten gilt die Tabelle für jede einzelne Stelle.
        cla = self.symbol == 'CLA'
        headers = ('A', 'B', 'Cin') + (('P', 'G') if cla else ()) + ('Cout', 'S')
        rows = []
        for a, b, cin in product(range(2), repeat=3):
            signals = (a ^ b, a & b) if cla else ()
            rows.append(strings(a, b, cin, *signals, *full_adder(a, b, cin)))
        _, a, b, cin, _, _ = self.steps()[-1]
        return headers, tuple(rows), (a << 2) | (b << 1) | cin

    def example_table(self):
        if self.width == 1:
            rows = []
            for cin in range(self.cin + 1):
                args = (self.a, self.b) if self.symbol == 'HA' else (self.a, self.b, cin)
                total = sum(args)
                rows.append(('+'.join(map(str, args)), f'{total:02b}', str(total)))
            return ('Rechnung', 'Binär', 'Wert'), tuple(rows)
        if self.symbol == 'BCD':
            total = self.a + self.b + self.cin
            correction = 6 if total > 9 else 0
            return ('Rechnung', 'Binär'), (
                (f'{self.a}+{self.b}+{self.cin}', f'{total:05b}'),
                (f'{total}+{correction}', f'{total + correction:05b}'))
        serial = self.symbol == 'SER'
        headers = ('Takt' if serial else 'Bit', 'A', 'B', 'Cin', 'Cout', 'S')
        rows = tuple(strings(i + int(serial), *values) for i, *values in self.steps())
        return headers, rows

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace = self.example_table()
        if self.symbol == 'HA':
            equations = ('S = A ⊕ B', 'Cout = A ∧ B')
        elif self.symbol == 'BCD':
            total = self.a + self.b + self.cin
            correction = 6 if total > 9 else 0
            operands = f'{self.a:04b} + {self.b:04b}' + (' + 1' if self.cin else '')
            equations = ('T = A + B + Cin', f'{operands} = {total:04b}',
                         f'{total:04b} + {correction:04b} = {total + correction:05b}')
        elif self.symbol == 'ADD':
            equations = (f'{self.a:02b} + {self.b:02b} = {self.a + self.b:03b}',)
        else:
            equations = ('P = A ⊕ B', 'G = A ∧ B', 'S = P ⊕ Cin', 'Cout = G ∨ (P ∧ Cin)')
        return DigitalFact(self.kind, self.title, self.meaning, adder_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected,
                           trace_label='Rechenweg', svg_height=184, equations=equations)


ADDERS = (
    Adder('Halbaddierer', 'Halbaddierer',
          'Ein Halbaddierer addiert zwei Bits. XOR bildet das Summenbit S. '
          'Nur wenn beide Eingänge 1 sind, entsteht ein Übertrag.',
          'HA', 1, 1, 1, 0,
          'Zwei Einsen ergeben binär 10. Die 0 bleibt an dieser Stelle stehen, '
          'die 1 geht als Übertrag an die nächste Stelle.'),
    Adder('Volladdierer', 'Volladdierer',
          'Der Volladdierer berücksichtigt zusätzlich den Eingangsübertrag. '
          'Wenn mindestens zwei der drei Eingänge 1 sind, entsteht ein Ausgangsübertrag.',
          'FA', 1, 1, 1, 1,
          'Zu zwei Einsen kommt der Übertrag 1 aus der vorherigen Stelle. '
          'Die Summe ist dezimal 3 und binär 11.'),
    Adder('2 Bit', '2-Bit-Paralleladdierer',
          'Ein Halbaddierer verarbeitet die rechte Stelle. Ein Volladdierer übernimmt links '
          'den Übertrag. Die Tabelle zeigt alle 16 Paare zweistelliger Binärzahlen.',
          'ADD', 2, 3, 2, 0,
          '3 + 2 ergibt 5. Rechts ergibt 1 + 0 das Bit 1. Links erzeugt 1 + 1 eine 0 '
          'mit Übertrag 1. Zusammen ergibt das 101.'),
    Adder('Ripple-Carry', '4-Bit-Addierer mit durchlaufendem Übertrag',
          'Vier Volladdierer sind hintereinandergeschaltet. Jede Stufe wartet auf den '
          'Übertrag der vorherigen. Die Wahrheitstabelle gilt für jede Stufe.',
          'RCA', 4, 15, 1, 0,
          '1111 + 0001 ergibt 10000. Bit 0 erzeugt den Übertrag. Die folgenden drei Stellen '
          'reichen ihn bis zum Ausgang weiter. Die Markierung zeigt Bit 3.'),
    Adder('Carry-Lookahead', '4-Bit-Addierer mit vorausberechnetem Übertrag',
          'G zeigt, ob eine Stelle einen Übertrag erzeugt. P zeigt, ob sie einen ankommenden '
          'Übertrag weitergibt. Die Schaltung berechnet die Überträge aus diesen Signalen '
          'und dem ersten Eingangsübertrag. Die Tabelle zeigt die Logik einer Stelle.',
          'CLA', 4, 15, 1, 0,
          'Bei 1111 + 0001 erzeugt Bit 0 einen Übertrag. Für die Bits 1 bis 3 gilt P = 1. '
          'Damit steht der letzte Übertrag schon aus den Eingangssignalen fest. Das Ergebnis ist 10000.'),
    Adder('Seriell', 'Serieller Addierer',
          'Ein Volladdierer verarbeitet je Takt ein Bitpaar, beginnend rechts. '
          'Ein Flipflop speichert den Übertrag für den nächsten Takt. '
          'Die Wahrheitstabelle beschreibt einen Takt.',
          'SER', 4, 11, 6, 0,
          'Bei 1011 + 0110 entstehen nacheinander die Summenbits 1, 0, 0 und 0. '
          'Von unten nach oben gelesen ergeben sie 0001. Mit dem letzten Übertrag ergibt sich 10001, also 17.'),
    Adder('BCD', 'BCD-Addierer für eine Dezimalstelle',
          'A und B sind Dezimalziffern von 0 bis 9. Die Tabelle fasst alle Eingaben mit derselben '
          'dezimalen Summe T zusammen. Ist T größer als 9, addiert die Schaltung binär 0110. '
          'Der Übertrag zählt dann als ein Zehner.',
          'BCD', 4, 7, 5, 0,
          '7 + 5 ergibt 12. Das Bitmuster 1100 ist keine gültige BCD-Ziffer. '
          'Nach der Korrektur ergeben sich ein Zehner und die Einerziffer 0010. '
          'In BCD lautet die Zahl 0001 0010.'),
)


def adder_svg(adder, dark):
    if adder.symbol == 'SER':
        _, a, b, cin, cout, s = adder.steps()[-1]
        return arithmetic_svg(adder.title, 'FA', 1, a, b, cin, cout, s, dark, serial=True)
    cin = None if adder.symbol in ('HA', 'ADD') else adder.cin
    return arithmetic_svg(adder.title, adder.symbol, adder.width, adder.a, adder.b,
                          cin, *adder.result(), dark)


def adders_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Ein Addierer bildet die Summe aus A und B. {formula('Cin')} ist der
eingehende Übertrag, {formula('Cout')} der ausgehende. Bei Binärzahlen steht der letzte
Übertrag links vor der Summe S. Bit 0 ist die rechte Stelle.</p>
<p class="note">Die Schaltzeichen zeigen die Beispielwerte. Die Markierung gehört zum Ergebnis
oder zur letzten berechneten Stelle. P bedeutet Weitergabe, G Erzeugung eines Übertrags.</p>"""

    scripts = mathjax_head() if web else ''
    facts = [adder.fact(dark) for adder in ADDERS]
    return digital_facts_html('Addierer', notes, facts, dark, web, scripts)
