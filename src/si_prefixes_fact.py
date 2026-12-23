"""Dezimale SI-Vorsätze nach der SI-Broschüre, Tabelle 7."""
from decimal import Decimal
from typing import NamedTuple

from math_constants_fact import reference_table_html


_SUPERSCRIPT = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def _power(exponent):
    return '10' + str(exponent).translate(_SUPERSCRIPT), '10^{' + str(exponent) + '}'


def _symbol_tex(symbol):
    return r'\mu' if symbol == 'µ' else r'\mathrm{' + symbol + '}'


class Prefix(NamedTuple):
    name: str
    symbol: str
    exponent: int
    meaning: str
    context: str
    amount: str
    unit: str

    @property
    def power(self):
        return _power(self.exponent)

    def _example(self, tex):
        # Dieselbe Zehnerpotenz bestimmt die Tabellenangabe und die Umrechnung.
        space = r'\,' if tex else ' '
        number = self.amount.replace('.', '{,}' if tex else ',')
        unit = _symbol_tex(self.unit) if tex else self.unit
        prefix = _symbol_tex(self.symbol) if tex else self.symbol
        if abs(self.exponent) <= 6:
            result = format(Decimal(self.amount).scaleb(self.exponent).normalize(), 'f')
            result = result.replace('.', '{,}' if tex else ',')
        else:
            result = number + (r'\cdot ' if tex else ' · ') + self.power[tex]
        return number + space + prefix + unit + ' = ' + result + space + unit

    @property
    def example(self):
        return self._example(False)

    @property
    def example_tex(self):
        return self._example(True)


PREFIX_GROUPS = (
    ('Vielfache', (
        Prefix('Deka', 'da', 1, 'Das Zehnfache', 'Länge eines Schwimmbeckens', '5', 'm'),
        Prefix('Hekto', 'h', 2, 'Das Hundertfache', 'Luftdruck', '1013', 'Pa'),
        Prefix('Kilo', 'k', 3, 'Das Tausendfache', 'Länge eines Wanderwegs', '3.5', 'm'),
        Prefix('Mega', 'M', 6, 'Eine Million Einheiten', 'Leistung einer Windkraftanlage', '2', 'W'),
        Prefix('Giga', 'G', 9, 'Eine Milliarde Einheiten', 'Taktfrequenz eines Prozessors', '3.2', 'Hz'),
        Prefix('Tera', 'T', 12, 'Eine Billion Einheiten', 'Frequenz von Infrarotstrahlung', '5', 'Hz'),
        Prefix('Peta', 'P', 15, 'Eine Billiarde Einheiten', 'Spitzenleistung eines Laserpulses', '2', 'W'),
        Prefix('Exa', 'E', 18, 'Eine Trillion Einheiten', 'Jährlicher Energiebedarf eines Landes', '4', 'J'),
        Prefix('Zetta', 'Z', 21, 'Eine Trilliarde Einheiten', 'Wärmeaufnahme eines Ozeans', '8', 'J'),
        Prefix('Yotta', 'Y', 24, 'Eine Quadrillion Einheiten', 'Masse des Mondes, gerundet', '73', 'g'),
        Prefix('Ronna', 'R', 27, 'Eine Quadrilliarde Einheiten', 'Masse der Erde, gerundet', '5.97', 'g'),
        Prefix('Quetta', 'Q', 30, 'Eine Quintillion Einheiten', 'Masse des Jupiters, gerundet', '1.898', 'g'),
    )),
    ('Teile', (
        Prefix('Dezi', 'd', -1, 'Ein Zehntel der Einheit', 'Höhe einer Schachtel', '2', 'm'),
        Prefix('Zenti', 'c', -2, 'Ein Hundertstel der Einheit', 'Länge eines Lineals', '30', 'm'),
        Prefix('Milli', 'm', -3, 'Ein Tausendstel der Einheit', 'Dicke einer Glasscheibe', '4', 'm'),
        Prefix('Mikro', 'µ', -6, 'Ein Millionstel der Einheit', 'Durchmesser eines Haars', '80', 'm'),
        Prefix('Nano', 'n', -9, 'Ein Milliardstel der Einheit', 'Wellenlänge von grünem Licht', '550', 'm'),
        Prefix('Piko', 'p', -12, 'Ein Billionstel der Einheit', 'Kapazität eines Kondensators', '22', 'F'),
        Prefix('Femto', 'f', -15, 'Ein Billiardstel der Einheit', 'Dauer eines Laserpulses', '25', 's'),
        Prefix('Atto', 'a', -18, 'Ein Trillionstel der Einheit', 'Dauer eines ultrakurzen Lichtblitzes', '80', 's'),
        Prefix('Zepto', 'z', -21, 'Ein Trilliardstel der Einheit', 'Dauer eines Kernprozesses', '3', 's'),
        Prefix('Yocto', 'y', -24, 'Ein Quadrillionstel der Einheit', 'Masse eines Protons, gerundet', '1.673', 'g'),
        Prefix('Ronto', 'r', -27, 'Ein Quadrilliardstel der Einheit', 'Masse eines Elektrons, gerundet', '0.911', 'g'),
        Prefix('Quecto', 'q', -30, 'Ein Quintillionstel der Einheit', 'Sehr kurze Zeitspanne', '7', 's'),
    )),
)


def si_prefixes_html(dark, web=True):
    return reference_table_html('SI-Präfixe', PREFIX_GROUPS,
                                lambda row: (row.symbol, _symbol_tex(row.symbol)), dark, web,
                                kind='prefixes')
