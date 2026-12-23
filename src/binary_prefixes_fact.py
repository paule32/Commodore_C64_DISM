"""Binärpräfixe nach IEC 80000-13:2025, Abschnitt 4, Tabelle 2."""
from typing import NamedTuple

from math_constants_fact import reference_table_html


_SUPERSCRIPT = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


class BinaryPrefix(NamedTuple):
    name: str
    symbol: str
    exponent: int
    context: str
    amount: int
    target: str

    @property
    def power(self):
        return '2' + str(self.exponent).translate(_SUPERSCRIPT), '2^{' + str(self.exponent) + '}'

    @property
    def meaning(self):
        # Leerzeichen erlauben auf schmalen Flächen Umbrüche zwischen Dreiergruppen.
        count = format(2 ** self.exponent, ',').replace(',', ' ')
        return f'{count} Byte pro {self.name}byte'

    @property
    def example(self):
        return f'{self.amount} {self.symbol}B = {self.amount * 1024:,} {self.target}'.replace(',', ' ')

    @property
    def example_tex(self):
        result = format(self.amount * 1024, ',').replace(',', r'\,')
        return (rf'{self.amount}\,\mathrm{{{self.symbol}B}}'
                rf'={result}\,\mathrm{{{self.target}}}')


# Die Beispielrechnung verwendet jeweils die nächstkleinere Einheit.
BINARY_GROUPS = (
    ('Kibi bis Tebi', (
        BinaryPrefix('Kibi', 'Ki', 10, 'Arbeitsspeicher des C64', 64, 'B'),
        BinaryPrefix('Mebi', 'Mi', 20, 'Größe einer Bilddatei', 3, 'KiB'),
        BinaryPrefix('Gibi', 'Gi', 30, 'Arbeitsspeicher eines PCs', 16, 'MiB'),
        BinaryPrefix('Tebi', 'Ti', 40, 'Speicherplatz eines Laufwerks', 2, 'GiB'),
    )),
    ('Pebi bis Quebi', (
        BinaryPrefix('Pebi', 'Pi', 50, 'Kapazität eines Speicherverbunds', 4, 'TiB'),
        BinaryPrefix('Exbi', 'Ei', 60, 'Datenbestand eines großen Archivs', 2, 'PiB'),
        BinaryPrefix('Zebi', 'Zi', 70, 'Byte-Adressraum mit 70 Adressbits', 1, 'EiB'),
        BinaryPrefix('Yobi', 'Yi', 80, 'Byte-Adressraum mit 80 Adressbits', 1, 'ZiB'),
        BinaryPrefix('Robi', 'Ri', 90, 'Byte-Adressraum mit 90 Adressbits', 1, 'YiB'),
        BinaryPrefix('Quebi', 'Qi', 100, 'Byte-Adressraum mit 100 Adressbits', 1, 'RiB'),
    )),
)


def binary_prefixes_html(dark, web=True):
    return reference_table_html('Binärpräfixe', BINARY_GROUPS,
                                lambda row: (row.symbol, r'\mathrm{' + row.symbol + '}'),
                                dark, web, kind='binary_prefixes')
