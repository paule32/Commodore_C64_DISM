"""Multiplexer mit Auswahladresse, Datenweg und kombinatorischer Wahrheitstabelle."""
from itertools import product
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html
from routing_symbols import routing_svg, symbol_height


class Multiplexer(NamedTuple):
    kind: str
    title: str
    meaning: str
    data: tuple
    address: int
    example: str
    enable: bool = False

    @property
    def select_width(self):
        return (len(self.data) - 1).bit_length()

    @property
    def word_width(self):
        return len(self.data[0])

    @property
    def height(self):
        return symbol_height(len(self.data))

    def bits(self, index):
        return format(index, f'0{self.select_width}b')

    def output(self, index, enabled=True):
        if self.enable and not enabled:
            return '0' * self.word_width
        return self.data[index]

    def fact(self, dark):
        # Beim einzelnen 2:1-Gatter alle Belegungen, sonst symbolisch nach Adresse.
        if len(self.data) == 2 and self.word_width == 1:
            headers = ('S0', 'D0', 'D1', 'Y')
            rows = tuple((s, d0, d1, (d0, d1)[int(s)])
                         for s, d0, d1 in product('01', repeat=3))
            selected = rows.index((self.bits(self.address), *self.data, self.output(self.address)))
        else:
            selects = tuple(f'S{i}' for i in reversed(range(self.select_width)))
            headers = (('EN',) if self.enable else ()) + selects + ('Y',)
            prefix = ('1',) if self.enable else ()
            rows = tuple((*prefix, *self.bits(i), f'D{i}') for i in range(len(self.data)))
            if self.enable:
                rows = (('0', *('*' for _ in selects), '0'),) + rows
            selected = self.address + int(self.enable)

        trace = tuple((self.bits(i), f'D{i}', self.output(i)) for i in range(len(self.data)))
        trace_headers = ('S', 'Eingang', 'Y')
        if self.enable:
            trace_headers = ('EN', *trace_headers)
            trace = (('0', self.bits(self.address), '–', self.output(self.address, False)),) + tuple(
                ('1', *row) for row in trace)
        return DigitalFact(self.kind, self.title, self.meaning, mux_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected,
                           trace_selected=self.address + int(self.enable),
                           trace_label='Eingangsauswahl', svg_height=self.height)


MULTIPLEXERS = (
    Multiplexer('2:1', '2:1-Multiplexer',
                'Ein Auswahlbit schaltet zwischen zwei Datenleitungen um. Bei S = 0 folgt Y dem '
                'Eingang D0, bei S = 1 dem Eingang D1. Die Tabelle zeigt alle acht Kombinationen.',
                ('0', '1'), 1,
                'Eine Lampe kann von zwei Schaltern gesteuert werden. D0 ist aus, D1 ist ein. '
                'S = 1 wählt D1 und die Lampe leuchtet.'),
    Multiplexer('4:1', '4:1-Multiplexer',
                'Zwei Auswahlbits wählen eine von vier Leitungen. Das linke Bit hat den Wert 2, '
                'das rechte den Wert 1.',
                ('0', '0', '1', '0'), 2,
                'Vier Türkontakte melden eine offene Tür mit 1. Die Adresse 10 entspricht der '
                'Nummer 2. Der Kontakt an D2 meldet „offen“.'),
    Multiplexer('8:1', '8:1-Multiplexer',
                'Drei Auswahlbits adressieren acht Eingänge. Alle anderen Eingänge können ihren '
                'Wert ändern, ohne den gewählten Ausgangswert zu beeinflussen.',
                ('1', '0', '1', '1', '0', '0', '1', '0'), 5,
                'Eine Steuerung fragt acht Taster ab. 101 ergibt 4 + 1 = 5. Der Taster an '
                'D5 ist nicht gedrückt, deshalb ist Y = 0.'),
    Multiplexer('16:1', '16:1-Multiplexer',
                'Vier Auswahlbits bestimmen, welche der 16 Datenleitungen D0 bis D15 der '
                'Ausgang übernimmt.',
                ('0', '1', '1', '0', '0', '1', '0', '0', '1', '1', '0', '1', '0', '1', '0', '0'), 13,
                'Ein Prüfgerät liest eine von 16 Statusleitungen. Die Adresse 1101 ergibt '
                '8 + 4 + 1 = 13. Auf D13 liegt eine 1 an.'),
    Multiplexer('Freigabe', '4:1-Multiplexer mit Freigabe',
                'Bei EN = 1 ist die Auswahl aktiv. Bei EN = 0 erzwingt dieses Modell Y = 0. '
                'Der Stern in der Tabelle steht für einen beliebigen Bitwert.',
                ('0', '1', '0', '1'), 3,
                'Eine Meldeleuchte überwacht D3 mit S = 11. Obwohl D3 eine 1 liefert, bleibt '
                'sie bei EN = 0 aus. Erst mit EN = 1 leuchtet sie.', enable=True),
    Multiplexer('4-Bit-Bus', '2:1-Multiplexer für einen 4-Bit-Bus',
                'Vier parallel geschaltete 2:1-Multiplexer nutzen dasselbe Auswahlbit. '
                'Dadurch übernimmt Y alle vier Bits eines Datenworts gleichzeitig.',
                ('1010', '0011'), 0,
                'Zwei Register liefern 1010 und 0011. S = 0 legt das erste Wort 1010 auf den '
                'Bus. Bei S = 1 wechselt der Bus auf 0011.'),
)


def mux_svg(mux, dark):
    return routing_svg(mux.title, mux.data, mux.address, mux.enable, dark)


def multiplexers_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Ein Multiplexer (MUX) leitet einen ausgewählten Eingang D an den
Ausgang Y weiter. Die Binärzahl S gibt die Nummer des Eingangs an. Das niedrigste Bit {formula('S0')}
steht rechts. Die Auswahl erfolgt ohne Takt.</p>
<p class="note">Der farbige Signalweg und die markierten Tabellenzeilen gehören zusammen.
Ein Schrägstrich mit Zahl kennzeichnet mehrere Leitungen. Steht in der Spalte Y etwa
{formula('D2')}, übernimmt Y den aktuellen Wert von {formula('D2')}.</p>"""

    scripts = mathjax_head() if web else ''
    facts = [mux.fact(dark) for mux in MULTIPLEXERS]
    return digital_facts_html('Multiplexer', notes, facts, dark, web, scripts)
