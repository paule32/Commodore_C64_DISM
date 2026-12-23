"""Demultiplexer mit Auswahladresse und aktiv hohen Ausgängen."""
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html
from routing_symbols import routing_svg, symbol_height


class Demultiplexer(NamedTuple):
    kind: str
    title: str
    meaning: str
    count: int
    address: int
    example: str
    data: str = '1'
    enable: bool = False

    def bits(self, address):
        return format(address, f'0{(self.count - 1).bit_length()}b')

    def outputs(self, address, data, enabled=True):
        """Reihenfolge der Anschlüsse am Symbol von Y0 bis zum letzten Ausgang."""
        zero = '0' * len(self.data)
        return tuple(data if i == address and (enabled or not self.enable) else zero
                     for i in range(self.count))

    def truth_table(self):
        # Im Tabellenwort steht Y0 wie das niederwertigste Bit ganz rechts.
        pins = tuple(f'Y{i}' for i in reversed(range(self.count)))
        if self.count >= 8:
            # Bei D=0 liefern sämtliche Ausgänge 0, unabhängig von der Adresse.
            rows = (('*', '0', '–'),) + tuple(
                (self.bits(i), '1', f'Y{i}') for i in range(self.count))
            return ('S', 'D', 'Aktiv'), rows, self.address + 1
        if self.enable:
            rows = (('0', '*', *('0' for _ in pins)),) + tuple(
                ('1', self.bits(i), *reversed(self.outputs(i, 'D'))) for i in range(self.count))
            return ('EN', 'S', *pins), rows, self.address + 1
        if len(self.data) > 1:
            rows = tuple((self.bits(i), *reversed(self.outputs(i, 'D'))) for i in range(self.count))
            return ('S', *pins), rows, self.address
        rows = tuple((self.bits(i), d, *reversed(self.outputs(i, d)))
                     for i in range(self.count) for d in ('0', '1'))
        return ('S', 'D', *pins), rows, 2 * self.address + int(self.data)

    def example_table(self):
        if len(self.data) > 1:
            rows = tuple((self.bits(i), *reversed(self.outputs(i, self.data))) for i in range(self.count))
            return ('S', 'Y1', 'Y0'), rows, self.address

        def row(i, enabled=True):
            word = ''.join(reversed(self.outputs(i, self.data, enabled)))
            prefix = (str(int(enabled)),) if self.enable else ()
            return (*prefix, self.bits(i), self.data, *(word[j:j+8] for j in range(0, len(word), 8)))

        groups = ('Y15…Y8', 'Y7…Y0') if self.count == 16 else (f'Y{self.count-1}…Y0',)
        headers = ('S', 'D', *groups)
        rows = tuple(row(i) for i in range(self.count))
        if self.enable:
            return ('EN', *headers), (row(self.address, False), *rows), self.address + 1
        return headers, rows, self.address

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace, trace_selected = self.example_table()
        symbol = routing_svg(self.title, self.outputs(self.address, self.data), self.address,
                             self.enable, dark, demux=True)
        return DigitalFact(self.kind, self.title, self.meaning, symbol, headers, rows, self.example,
                           trace_headers, trace, selected, trace_selected=trace_selected,
                           trace_label='Ausgangsauswahl', svg_height=symbol_height(self.count))


DEMULTIPLEXERS = (
    Demultiplexer('1:2', '1:2-Demultiplexer',
                  'Ein Auswahlbit bestimmt, welcher der beiden Ausgänge den Eingangswert D übernimmt. '
                  'Bei S = 0 ist es Y0, bei S = 1 ist es Y1.',
                  2, 1, 'Ein Taster steuert wahlweise zwei Lampen. Bei gedrücktem Taster '
                  '(D = 1) und S = 1 leuchtet nur die Lampe an Y1.'),
    Demultiplexer('1:4', '1:4-Demultiplexer',
                  'Zwei Auswahlbits verteilen D auf einen von vier Ausgängen. '
                  'Die Tabelle zeigt alle acht Kombinationen aus Adresse und Datenbit.',
                  4, 2, 'Eine Steuerung sendet einen Impuls an eine von vier Anzeigen. '
                  'Die Adresse 10 entspricht der Nummer 2. Nur Y2 erhält den Impuls.'),
    Demultiplexer('1:8', '1:8-Demultiplexer',
                  'Drei Auswahlbits adressieren acht Ausgänge. Die Spalte „Aktiv“ nennt '
                  'den Ausgang mit dem Wert 1. Bei D = 0 bleiben alle acht Ausgänge auf 0.',
                  8, 5, 'Ein Lauflicht schaltet jeweils eine LED ein. Mit D = 1 und S = 101 '
                  'leuchtet die LED an Y5. Das Ausgangswort lautet 00100000.'),
    Demultiplexer('1:16', '1:16-Demultiplexer',
                  'Vier Auswahlbits adressieren 16 Ausgänge. „Aktiv“ bezeichnet den Ausgang '
                  'mit dem Wert 1. Das Beispiel teilt das Ausgangswort in zwei Gruppen zu je acht Bits.',
                  16, 13, 'Ein Prüfgerät sendet eine 1 an eine von 16 Leitungen. '
                  'Die Adresse 1101 ergibt 8 + 4 + 1 = 13. Y13 liegt in der oberen Gruppe.'),
    Demultiplexer('Freigabe', '1:4-Demultiplexer mit Freigabe',
                  'Bei EN = 1 erhält der ausgewählte Ausgang den Wert D. Bei EN = 0 sperrt '
                  'dieses Modell die Weiterleitung und setzt alle vier Ausgänge auf 0.',
                  4, 3, 'Eine Meldeanlage wählt mit S = 11 die Lampe an Y3. Bei D = 1 '
                  'bleibt sie zunächst aus, solange EN = 0 ist. Erst EN = 1 schaltet sie ein.',
                  enable=True),
    Demultiplexer('4-Bit-Bus', '1:2-Demultiplexer für einen 4-Bit-Bus',
                  'Vier Demultiplexer verwenden dasselbe Auswahlbit. Gemeinsam leiten sie '
                  'das Datenwort D an einen von zwei Bussen weiter. Der andere Bus führt 0000.',
                  2, 0, 'Ein Prozessor sendet das Wort 1010 an eine von zwei Anzeigen. '
                  'Bei S = 0 empfängt Y0 das Wort 1010 und Y1 erhält 0000.', data='1010'),
)


def demultiplexers_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Ein Demultiplexer (DEMUX) leitet den Eingang D an den Ausgang
weiter, dessen Nummer die Binärzahl S angibt. Alle anderen Ausgänge bleiben auf 0.
Im Ausgangswort steht {formula('Y0')} ganz rechts.</p>
<p class="note">Der farbige Signalweg und die markierten Zeilen zeigen dieselbe Auswahl.
Ein Stern (*) bedeutet „beliebig“, ein Strich (–) „kein aktiver Ausgang“.
Die Zahl am Schrägstrich gibt die Anzahl der Leitungen an.</p>"""

    scripts = mathjax_head() if web else ''
    facts = [demux.fact(dark) for demux in DEMULTIPLEXERS]
    return digital_facts_html('Demultiplexer', notes, facts, dark, web, scripts)
