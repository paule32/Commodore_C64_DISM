"""Decoder im Mathematik-Dock mit aktiven Ausgängen und Beispielwerten."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


SEGMENTS = ('abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg',
            'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg')


class Decoder(NamedTuple):
    kind: str
    title: str
    meaning: str
    width: int
    count: int
    value: int
    example: str
    mode: str = 'BIN'

    @property
    def body_height(self):
        return max(156, 56 + 18 * (self.count - 1))

    @property
    def height(self):
        return self.body_height + (128 if self.mode == '7SEG' else 0)

    def bits(self, value):
        return format(value, f'0{self.width}b')

    def decode(self, value, enabled=True):
        """Bitfolge in Tabellenreihenfolge, bei der Anzeige von a bis g."""
        if not 0 <= value < (1 << self.width):
            raise ValueError(f'Eingangswort außerhalb des {self.width}-Bit-Bereichs')
        if self.mode == '7SEG':
            lit = SEGMENTS[value] if value < 10 else ''
            return ''.join('1' if name in lit else '0' for name in 'abcdefg')
        if self.mode == 'GRAY':
            binary = 0
            while value:
                binary ^= value
                value >>= 1
            return format(binary, f'0{self.count}b')
        if self.mode == 'EN' and not enabled:
            return '0' * self.count
        active, inactive = ('0', '1') if self.mode == 'LOW' else ('1', '0')
        return ''.join(active if i == value else inactive for i in reversed(range(self.count)))

    def truth_table(self):
        inputs = 'D0' if self.width == 1 else f'D{self.width-1}…D0'
        outputs = (f'Y{self.count-1}…Y0',)
        if self.mode == '7SEG':
            outputs = ('abcdefg',)
        elif self.count == 16:
            outputs = ('Y15…Y8', 'Y7…Y0')
        headers = (inputs, *outputs)
        rows = []
        for value in range(1 << self.width):
            word = self.decode(value)
            parts = (word[:8], word[8:]) if self.count == 16 else (word,)
            rows.append((self.bits(value), *parts))
        if self.mode == 'EN':
            return (('EN', *headers), (('0', '*', self.decode(0, False)),)
                    + tuple(('1', *row) for row in rows), self.value + 1)
        return headers, tuple(rows), self.value

    def example_table(self):
        if self.mode == 'EN':
            rows = tuple((str(en), self.bits(self.value), self.decode(self.value, bool(en)))
                         for en in (0, 1))
            return ('EN', 'D', 'Y3…Y0'), rows, 1

        # Nachbarwerte machen den Wechsel zum ausgewählten Code sichtbar.
        size = 1 << self.width
        values = {0, self.value, (self.value - 1) % size, (self.value + 1) % size}
        if self.mode in ('BCD', '7SEG'):
            values.update((9, 10))
        if self.mode == 'GRAY':
            position = int(self.decode(self.value), 2)
            neighbors = (0, (position - 1) % size, position, (position + 1) % size)
            values = {i ^ (i >> 1) for i in neighbors}
        ordered = sorted(values, key=self.decode) if self.mode == 'GRAY' else sorted(values)
        headers = ('D', 'Aktiv')
        rows = []
        for value in ordered:
            word = self.decode(value)
            if self.mode == '7SEG':
                headers = ('D', 'Wert', 'Segmente')
                names = ''.join(s for s, bit in zip('abcdefg', word) if bit == '1')
                rows.append((self.bits(value), str(value) if value < 10 else '–', names or '–'))
            elif self.mode == 'GRAY':
                headers = ('D', 'Y', 'Wert')
                rows.append((self.bits(value), word, str(int(word, 2))))
            else:
                bit = '0' if self.mode == 'LOW' else '1'
                index = word[::-1].find(bit)
                rows.append((self.bits(value), '–' if index < 0 else f'Y{index}'))
        return headers, tuple(rows), ordered.index(self.value)

    def fact(self, dark):
        headers, rows, selected = self.truth_table()
        trace_headers, trace, trace_selected = self.example_table()
        return DigitalFact(self.kind, self.title, self.meaning, decoder_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected,
                           trace_selected=trace_selected, trace_label='Decodierung',
                           svg_height=self.height)


DECODERS = (
    Decoder('1:2', '1:2-Binärdecoder',
            'Ein Eingangsbit wählt eine von zwei Leitungen. Bei 0 wird Y0 aktiv, bei 1 wird Y1 aktiv.',
            1, 2, 1, 'Ein Schalter wählt zwischen zwei Kontrolllampen. In Stellung 1 '
            'leuchtet die Lampe an Y1. Die Lampe an Y0 bleibt aus.'),
    Decoder('2:4', '2:4-Binärdecoder',
            'Zwei Bits wählen eine von vier Leitungen. D1 hat das Gewicht 2 und D0 das Gewicht 1.',
            2, 4, 2, 'Eine Steuerung wählt eine von vier Speicherbänken. Der Code 10 '
            'aktiviert Bank 2. Das Ausgangswort ist 0100.'),
    Decoder('3:8', '3:8-Binärdecoder',
            'Drei Adressbits wählen genau einen von acht Ausgängen. Nur dieser Ausgang führt eine 1.',
            3, 8, 5, 'Eine LED-Zeile zeigt die gewählte Position an. Die Adresse 101 ergibt '
            '4 + 1 = 5. Die LED an Y5 leuchtet.'),
    Decoder('4:16', '4:16-Binärdecoder',
            'Vier Bits adressieren 16 Ausgänge. Die Tabelle teilt das Ausgangswort in '
            'die obere und die untere Gruppe mit je acht Bits.',
            4, 16, 13, 'Ein Prüfgerät wählt mit 1101 die Leitung 13. In der oberen Gruppe '
            'steht 00100000, in der unteren 00000000.'),
    Decoder('BCD', 'BCD-zu-Dezimal-Decoder',
            'Die BCD-Codes 0000 bis 1001 wählen eine von zehn Ziffernleitungen. Bei den sechs '
            'ungültigen Codes ab 1010 bleiben in diesem Modell alle Ausgänge auf 0.',
            4, 10, 7, 'Eine Ziffernanzeige besitzt zehn einzelne Leuchtfelder. Das Wort 0111 '
            'aktiviert nur das Feld für die Ziffer 7.', 'BCD'),
    Decoder('7-Segment', 'BCD-zu-7-Segment-Decoder',
            'Der Decoder schaltet für jede Dezimalziffer die passenden Segmente a bis g ein. '
            'Eine 1 bedeutet „leuchtet“. Die Tabelle liest sich von a links bis g rechts. '
            'Ungültige BCD-Codes schalten die Anzeige aus.',
            4, 7, 5, 'Bei 0101 leuchten a, c, d, f und g. Die Anzeige zeigt die Ziffer 5. '
            'Die Segmente b und e bleiben dunkel.', '7SEG'),
    Decoder('Gray', 'Gray-zu-Binär-Decoder',
            'Der Decoder übersetzt ein dreistelliges Gray-Wort in eine Binärzahl. Das höchste '
            'Bit bleibt gleich. Jedes weitere Binärbit entsteht durch XOR des vorigen Binärbits '
            'mit dem nächsten Gray-Bit.',
            3, 3, 7, 'Ein Drehgeber liefert 111. Daraus entstehen nacheinander die Binärbits '
            '1, 0 und 1. Das Wort 101 bezeichnet Position 5.', 'GRAY'),
    Decoder('Freigabe', '2:4-Decoder mit Freigabe',
            'Bei EN = 1 wählt die Adresse den aktiven Ausgang. Bei EN = 0 bleiben alle '
            'Ausgänge auf 0. Der Stern in der Tabelle steht für eine beliebige Adresse.',
            2, 4, 3, 'Eine Anzeige erhält die Adresse 11. Solange EN = 0 ist, bleibt sie '
            'dunkel. Erst EN = 1 schaltet Y3 ein.', 'EN'),
    Decoder('Aktiv-Low', '3:8-Decoder mit aktiven Low-Ausgängen',
            'Der ausgewählte Ausgang führt 0, die übrigen Ausgänge führen 1. '
            'Die kleinen Kreise kennzeichnen die invertierten Ausgänge.',
            3, 8, 5, 'Acht Speicherbausteine haben einen bei 0 aktiven Auswahleingang. '
            'Bei der Adresse 101 fällt nur Y5 auf 0. Das Ausgangswort ist 11011111.', 'LOW'),
)


def decoder_svg(decoder, dark):
    """Schaltzeichen mit Eingangsbelegung, Ausgangspegeln und optionaler Anzeige."""
    ink, signal, dim = (('#f7eedc', '#edcc8f', '#405068') if dark else
                        ('#292017', '#784b1d', '#d2c8b7'))
    height = decoder.body_height
    result = decoder.decode(decoder.value)

    def label(x, y, text, color=ink, size=13):
        weight = 'bold' if color == signal else 'normal'
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'font-weight="{weight}">{escape(text)}</text>')

    def wire(x1, x2, y, color):
        return (f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{color}" '
                f'stroke-width="{2.5 if color == signal else 1.5}"/>')

    parts = [f'<rect x="76" y="8" width="68" height="{height-16}" fill="none" '
             f'stroke="{ink}" stroke-width="1.8"/>',
             label(110, height//2 - 13, 'DEC', size=15),
             label(110, height//2 + 5, decoder.mode),
             label(110, height//2 + 23, f'{decoder.width}:{decoder.count}')]
    inputs = [(f'D{decoder.width-1-i}', bit) for i, bit in enumerate(decoder.bits(decoder.value))]
    if decoder.mode == 'EN':
        inputs.append(('EN', '1'))
    for i, (name, bit) in enumerate(inputs):
        y = height//2 + 26*i - 13*(len(inputs)-1)
        color = signal if bit == '1' else ink
        parts.extend((label(30, y+4, name + '=' + bit, color), wire(56, 76, y, color)))
    for i, bit in enumerate(result):
        y = 28 + round(i * (height-56) / (decoder.count-1))
        name = 'abcdefg'[i] if decoder.mode == '7SEG' else f'Y{decoder.count-1-i}'
        low = decoder.mode == 'LOW'
        color = signal if bit == ('0' if low else '1') else ink
        if low:
            parts.append(f'<circle cx="148" cy="{y}" r="4" stroke="{color}" stroke-width="1.6" fill="none"/>')
        parts.extend((wire(152 if low else 144, 164, y, color), label(192, y+4, name + '=' + bit, color)))

    if decoder.mode == '7SEG':
        parts.append(f'<g transform="translate(0 {height+14})">')
        segments = (('M88 0 H132', 110, -5), ('M138 6 V42', 153, 28),
                    ('M138 54 V90', 153, 76), ('M88 96 H132', 110, 111),
                    ('M82 54 V90', 67, 76), ('M82 6 V42', 67, 28), ('M88 48 H132', 110, 40))
        for name, bit, (path, x, y) in zip('abcdefg', result, segments):
            color = signal if bit == '1' else dim
            parts.append(f'<path id="segment-{name}" d="{path}" stroke="{color}" stroke-width="8" '
                         'stroke-linecap="round" fill="none"/>')
            parts.append(label(x, y, name, signal if bit == '1' else ink, 12))
        parts.append('</g>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="{decoder.height}" '
            f'viewBox="0 0 220 {decoder.height}"><title>{escape(decoder.title)}</title>'
            f'<g font-family="DejaVu Sans, Arial, sans-serif" text-anchor="middle">'
            f'{"".join(parts)}</g></svg>')


def decoders_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Ein Decoder übersetzt das Eingangswort D in Ausgangssignale.
Bei den nummerierten Anschlüssen stehen {formula('D0')} und {formula('Y0')} im Bitmuster jeweils rechts.
Die Schaltung benötigt keinen Takt.</p>
<p class="note">Das Schaltzeichen und die markierten Zeilen zeigen dasselbe Beispiel.
Ein Strich (–) bedeutet, dass kein Ausgang aktiv ist oder keine Ziffer angezeigt wird.</p>"""

    scripts = mathjax_head() if web else ''
    facts = [decoder.fact(dark) for decoder in DECODERS]
    return digital_facts_html('Decoder', notes, facts, dark, web, scripts)
