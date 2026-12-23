"""Vergleich von Stellenwertsystemen im Mathematik-Dock."""
from typing import NamedTuple

from math_constants_fact import reference_table_html


_SUBSCRIPT = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
_DIGITS = '0123456789ABCDEFGHIJ'


class NumberSystem(NamedTuple):
    name: str
    base: int
    meaning: str

    @property
    def digit_range(self):
        if self.base == 60:
            return 'Werte je Stelle von 0 bis 59'
        if self.base > 10:
            return 'Ziffern 0–9 und A–' + _DIGITS[self.base - 1]
        return 'Ziffern 0 und 1' if self.base == 2 else f'Ziffern 0–{self.base - 1}'

    @property
    def digits(self):
        """Stellen der Vergleichszahl, beginnend mit der höchstwertigen."""
        n = 90
        values = []
        while n:
            n, digit = divmod(n, self.base)
            values.append(digit)
        return tuple(reversed(values))

    @property
    def numeral(self):
        if self.base == 60:
            # Jede Stelle wird als eigene Dezimalzahl geschrieben.
            text = ':'.join(map(str, self.digits))
            tex = text.replace(':', '{:}')
        else:
            text = ''.join(_DIGITS[d] for d in self.digits)
            tex = r'\mathrm{' + text + '}'
        return text + str(self.base).translate(_SUBSCRIPT), tex + '_{' + str(self.base) + '}'

    @property
    def example(self):
        # Nur die Stellen mit einem Beitrag zum Gesamtwert aufschlüsseln.
        terms = []
        digits = self.digits
        for position, digit in enumerate(digits):
            if digit == 0:
                continue
            weight = self.base ** (len(digits) - position - 1)
            if weight == 1:
                terms.append(str(digit))
            elif digit == 1:
                terms.append(str(weight))
            else:
                terms.append(f'{digit} · {weight}')
        return ' + '.join(terms) + ' = 90'

    @property
    def example_tex(self):
        return self.example.replace('·', r'\cdot')


SYSTEM_GROUPS = (
    ('Alltag und Informatik', (
        NumberSystem('Binärsystem', 2, 'Auch Dualsystem genannt. Jedes Bit steht für eine der beiden Ziffern 0 und 1.'),
        NumberSystem('Oktalsystem', 8, 'Eine Oktalziffer fasst drei Bits zusammen. So lassen sich etwa Unix-Dateirechte schreiben.'),
        NumberSystem('Dezimalsystem', 10, 'Unser übliches Zehnersystem bündelt zehn Einer zu einem Zehner und zehn Zehner zu einem Hunderter.'),
        NumberSystem('Hexadezimalsystem', 16, 'Eine Ziffer entspricht vier Bits. A bis F stehen für 10 bis 15. Im C64-Assembler schreibt man für 90 auch $5A.'),
    )),
    ('Weitere kleine Basen', (
        NumberSystem('Ternärsystem', 3, 'Drei Einer bilden einen Dreier. Die Stellen von rechts haben die Werte 1, 3, 9, 27 und 81.'),
        NumberSystem('Quaternärsystem', 4, 'Jede Ziffer des Vierersystems entspricht genau zwei Bits.'),
        NumberSystem('Quinärsystem', 5, 'Das Fünfersystem zählt in Gruppen zu 5, 25 und 125.'),
        NumberSystem('Senärsystem', 6, 'Im Sechsersystem haben die ersten drei Stellen von rechts die Werte 1, 6 und 36.'),
        NumberSystem('Septenärsystem', 7, 'Im Siebenersystem steht die dritte Stelle von rechts für Gruppen zu 49.'),
        NumberSystem('Neunersystem', 9, 'Jede Ziffer kann zwei Stellen im Ternärsystem zusammenfassen, weil neun das Quadrat von drei ist.'),
    )),
    ('Größere Basen', (
        NumberSystem('Duodezimalsystem', 12, 'Die zweite Stelle von rechts zählt Dutzende. Hier stehen A und B für 10 und 11.'),
        NumberSystem('Vigesimalsystem', 20, 'Das Zwanzigersystem bündelt jeweils 20 Einheiten. Hier stehen A bis J für 10 bis 19.'),
        NumberSystem('Sexagesimalsystem', 60, 'Der Doppelpunkt trennt die Stellen. Bei Zeitangaben entsprechen 1 Stunde und 30 Minuten insgesamt 90 Minuten.'),
    )),
)


def number_systems_html(dark, web=True):
    return reference_table_html('Zahlensysteme', SYSTEM_GROUPS,
                                lambda row: (f'b = {row.base}', f'b={row.base}'),
                                dark, web, kind='number_systems')
