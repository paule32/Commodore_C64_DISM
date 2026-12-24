"""Vier-Bit-Register im Mathematik-Dock. Bitreihenfolge Q3 bis Q0."""
from typing import NamedTuple
from html import escape

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


class Register(NamedTuple):
    kind: str
    title: str
    meaning: str
    control: str
    modes: tuple
    initial: str
    example: str
    steps: tuple

    @property
    def serial_in(self):
        return 'right' in self.modes

    @property
    def serial_out(self):
        return self.kind in ('SISO', 'PISO')

    @property
    def headers(self):
        return ('CLK',) + ((self.control,) if self.control else ()) + (
            ('SI',) if self.serial_in else ()) + ('Q⁺',) + (('SO⁺',) if self.serial_out else ())

    @property
    def rows(self):
        """Symbolische Wahrheitstabelle für alle 16 möglichen Ausgangszustände."""
        def row(clk, control, si, word):
            data = [clk]
            if self.control:
                data.append(control)
            if self.serial_in:
                data.append(si)
            data.append(word)
            if self.serial_out:
                data.append('P₀' if word == 'P' else word[-1])
            return tuple(data)

        yield row('–', '*', '*', 'abcd')
        for index, mode in enumerate(self.modes):
            control = format(index, '02b' if self.control == 'M' else 'b')
            for si in ('0', '1') if mode in ('right', 'left') else ('*',):
                yield row('↑', control, si, next_word(mode, 'abcd', si, 'P'))

    @property
    def trace(self):
        """Die Beispielwerte entstehen aus denselben Regeln wie die Tabelle."""
        word = self.initial
        yield '0', '–', word
        for n, (control, value) in enumerate(self.steps, 1):
            mode = self.modes[int(control or '0', 2)]
            signals = [self.control + '=' + control] if self.control else []
            if mode == 'load':
                signals.append('P=' + value)
            elif mode in ('right', 'left'):
                signals.append('SI=' + value)
            word = next_word(mode, word, value, value)
            yield str(n), ', '.join(signals), word


def next_word(mode, word, si, parallel):
    if mode == 'hold':
        return word
    if mode == 'load':
        return parallel
    if mode == 'left':
        return word[1:] + si
    if mode == 'right':
        return si + word[:3]
    if mode == 'zero':
        return '0' + word[:3]
    if mode == 'ring':
        return word[-1] + word[:3]
    if mode == 'johnson':
        return {'0': '1', '1': '0', 'd': '¬d'}[word[-1]] + word[:3]
    raise ValueError(mode)


REGISTERS = (
    Register('SISO', 'Seriell ein, seriell aus',
             'Mit jedem Takt gelangt ein Bit von SI an die linke Stelle. Die gespeicherten Bits '
             'rücken nach rechts. Nur das letzte Bit ist am Ausgang SO sichtbar.',
             '', ('right',), '0000',
             'Eine Verzögerungsleitung nimmt eine 1 und danach Nullen auf. Nach der vierten '
             'Flanke erscheint die 1 am Ausgang SO.',
             tuple(('', bit) for bit in '1000')),
    Register('SIPO', 'Seriell ein, parallel aus',
             'SI liefert ein Bit pro Takt. Alle vier Ausgänge sind gleichzeitig ablesbar. '
             'Das zuletzt eingelesene Bit steht links.',
             '', ('right',), '0000',
             'Vier LEDs sollen das Muster 1011 anzeigen. Dazu sendet die Steuerung zuerst '
             'das rechte Bit und danach die übrigen Bits von rechts nach links.',
             tuple(('', bit) for bit in '1101')),
    Register('PISO', 'Parallel ein, seriell aus',
             'LD = 1 lädt alle vier Eingänge P gleichzeitig. Bei LD = 0 rücken die Bits nach '
             'rechts, links wird eine 0 ergänzt. SO zeigt das rechte Bit.',
             'LD', ('zero', 'load'), '0000',
             'Vier Schalter liefern 1011. Gleich nach dem Laden liegt das erste Bit an SO. '
             'Mit drei weiteren Takten liest die Steuerung insgesamt 1, 1, 0, 1.',
             (('1', '1011'),) + (('0', ''),) * 3),
    Register('PIPO', 'Parallel ein, parallel aus',
             'Dieses Parallelregister dient zum Vergleich. Bei LD = 1 übernimmt es das gesamte '
             'Wort P, bei LD = 0 hält es den Wert. Die Bits wechseln ihre Position nicht.',
             'LD', ('hold', 'load'), '0000',
             'Eine Anzeige übernimmt 1010. Bei gesperrtem Laden bleibt das Muster stehen. '
             'Erst die nächste Freigabe überträgt 0101.',
             (('1', '1010'), ('0', ''), ('1', '0101'))),
    Register('Bidirektional', 'In beide Richtungen schieben',
             'DIR = 0 verschiebt nach rechts, DIR = 1 nach links. Das neue Bit SI kommt '
             'jeweils an der frei werdenden Seite hinzu.',
             'DIR', ('right', 'left'), '0100',
             'Der Lichtpunkt eines Lauflichts bewegt sich erst zweimal nach rechts und '
             'dann zweimal zurück. SI bleibt dabei 0.',
             tuple((direction, '0') for direction in '0011')),
    Register('Universal', 'Halten, schieben und laden',
             'Die beiden Steuerbits M wählen die Funktion. 00 hält den Wert, 01 schiebt nach '
             'rechts, 10 nach links und 11 lädt P parallel. SI füllt die freie Stelle.',
             'M', ('hold', 'right', 'left', 'load'), '0000',
             'Das Register lädt 1010, hält es einen Takt und schiebt dann eine 1 von links '
             'und eine 0 von rechts ein.',
             (('11', '1010'), ('00', ''), ('01', '1'), ('10', '0'))),
    Register('Ring', 'Ringzähler',
             'LD = 1 lädt P. Bei LD = 0 wandert das rechte Bit zurück an den linken Eingang. '
             'Eine einzelne 1 durchläuft so vier Positionen.',
             'LD', ('ring', 'load'), '1000',
             'Für ein umlaufendes Licht wurde 1000 geladen. Nach vier Schritten leuchtet '
             'wieder die erste LED.',
             (('0', ''),) * 4),
    Register('Johnson', 'Johnson-Zähler',
             'LD = 1 lädt P. Bei LD = 0 wird das rechte Bit vor der Rückführung invertiert. '
             'Der kleine Kreis im Schaltzeichen kennzeichnet die Negation.',
             'LD', ('johnson', 'load'), '0000',
             'Ein Taktgeber startet bei 0000. In vier Schritten füllt sich das Register mit '
             'Einsen, in vier weiteren mit Nullen. Der Zyklus hat acht Zustände.',
             (('0', ''),) * 8),
)


def register_svg(reg, dark):
    """Vereinfachtes Schaltzeichen mit Busbreiten und ggf. Rückführung von Q0."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')
    feedback = reg.kind in ('Ring', 'Johnson')
    pins = []
    if reg.control:
        pins.append((reg.control, 2 if reg.control == 'M' else 1))
    if reg.serial_in:
        pins.append(('SI', 1))
    if 'load' in reg.modes:
        pins.append(('P', 4))
    pins.append(('CLK', 1))

    def bus(x, y, width):
        return (f'<path d="M{x-3} {y+5} l6 -10" stroke="{ink}"/>'
                f'<text x="{x+7}" y="{y-4}" font-size="11">{width}</text>')

    parts = []
    for (name, width), y in zip(pins, range(32, 132, 26)):
        parts.append(f'<text x="20" y="{y+5}">{name}</text>'
                     f'<path stroke="{ink}" d="M39 {y} H70"/>')
        if width > 1:
            parts.append(bus(51, y, width))
        if name == 'CLK':
            parts.append(f'<path fill="none" stroke="{ink}" d="M70 {y-6} l10 6 -10 6"/>')
    out = 'SO' if reg.serial_out else 'Q'
    if not reg.serial_out:
        parts.append(bus(165, 48, 4))
    if feedback:
        inv = reg.kind == 'Johnson'
        parts.append(f'<text x="136" y="106" font-size="13">Q0</text>'
                     f'<path fill="none" stroke="{signal}" d="M150 102 H180 V146 H46 V116 H{60 if inv else 70}"/>'
                     '<text x="92" y="120" font-size="13">SI</text>')
        if inv:
            parts.append(f'<circle cx="65" cy="116" r="5" stroke="{ink}" fill="none"/>')
    direction = '↔' if 'left' in reg.modes else ('=' if reg.kind == 'PIPO' else '→')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="220" height="156" viewBox="0 0 220 156">
<title>{reg.title}</title>
<g fill="{ink}" stroke-width="1.8" font-family="DejaVu Sans, Arial, sans-serif"
   font-size="15" text-anchor="middle">
<rect x="70" y="8" width="80" height="126" fill="none" stroke="{ink}"/>
<text x="110" y="42" font-size="14" font-weight="bold">{'REG' if reg.kind == 'PIPO' else 'SRG'} 4</text>
<text x="110" y="79" font-size="26" fill="{signal}">{direction}</text>
<path stroke="{signal}" d="M150 48 H186"/><text x="202" y="53" fill="{signal}">{out}</text>
{''.join(parts)}</g></svg>"""


def shift_registers_html(dark, web=True, *, catalog=()):
    scripts = mathjax_head() if web else ''

    def notes(formula):
        guide = ''
        if catalog:
            topics = ''.join('<li><strong>'+escape(title)+'</strong> · '+escape(names)+'</li>'
                             for title,names in catalog)
            guide = '<h2>Unterknoten im Faktenbaum</h2><ul>'+topics+'</ul><h2>Vier-Bit-Register im Vergleich</h2>'
        return f"""{guide}<p class="note">Jedes hier verglichene Register speichert vier Bits. Vor der Taktflanke gilt {formula('Q')} = {formula('abcd')},
mit a links und d rechts. {formula('Q⁺')} und SO⁺ zeigen die Werte nach der Flanke. Takt 0 zeigt den Anfangszustand.</p>
<p class="note">Bei CLK steht ↑ für eine steigende Flanke und – für alle anderen Fälle. * bedeutet „beliebig“.
SI und SO sind serieller Eingang und Ausgang. P ist das parallele Datenwort mit P₀ ganz rechts.
Ein Schrägstrich mit Zahl gibt die Leitungsanzahl an.</p>"""

    facts = []
    for reg in REGISTERS:
        trace = tuple((n, pins, q, q[-1]) if reg.serial_out else (n, pins, q)
                      for n, pins, q in reg.trace)
        heads = ('Takt', 'Eingang', 'Q', 'SO') if reg.serial_out else ('Takt', 'Eingang', 'Q')
        title = reg.title if reg.kind in ('Ring', 'Johnson') else f'{reg.kind} · {reg.title}'
        facts.append(DigitalFact(reg.kind, title, reg.meaning, register_svg(reg, dark),
                                 reg.headers, tuple(reg.rows), reg.example, heads, trace))
    return digital_facts_html('Schieberegister', notes, facts, dark, web, scripts)
