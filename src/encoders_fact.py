"""Digitale Encoder mit aktiven High-Eingängen und Gültigkeitsausgang."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


class Encoder(NamedTuple):
    kind: str
    title: str
    meaning: str
    count: int
    example: str
    active: tuple
    mode: str = 'BIN'

    @property
    def width(self):
        return (self.count - 1).bit_length()

    @property
    def height(self):
        return max(156, 56 + 18 * (self.count - 1))

    @property
    def mask(self):
        return sum(1 << i for i in self.active)

    def encode(self, mask):
        """Liefert V und das Codewort Y. Bei V = 0 wird Y nicht ausgewertet."""
        if not mask or (self.mode != 'PRI' and mask & (mask - 1)):
            return '0', '–'
        number = mask.bit_length() - 1
        if self.mode == 'GRAY':
            number ^= number >> 1
        return '1', format(number, f'0{self.width}b')

    def truth_table(self):
        def row(mask):
            pattern = format(mask, f'0{self.count}b')
            if self.mode == 'PRI' and mask:
                # Die Bits rechts vom höchstwertigen gesetzten Bit sind beliebig.
                pattern = pattern[:pattern.index('1') + 1].ljust(self.count, '*')
            return (pattern, *self.encode(mask))

        if self.count == 2:
            return tuple(row(i) for i in range(4))
        rows = [row(0)] + [row(1 << i) for i in range(self.count)]
        if self.mode != 'PRI':
            rows.append(('≥ 2 Einsen', '0', '–'))
        return tuple(rows)

    def examples(self):
        # Nach der gültigen Null folgt ein Vergleich zum markierten Beispiel.
        if self.mode == 'PRI':
            comparison = self.mask ^ (1 << max(self.active))
        elif self.mode == 'GRAY':
            comparison = self.mask >> 1
        else:
            comparison = self.mask | 1
        masks = (0, 1, comparison, self.mask)
        for mask in dict.fromkeys(masks):
            inputs = ','.join(f'D{i}' for i in range(self.count) if mask & (1 << i))
            yield (inputs or '–', *self.encode(mask))

    def fact(self, dark):
        rows = self.truth_table()
        trace = tuple(self.examples())
        index = self.mask.bit_length()
        return DigitalFact(self.kind, self.title, self.meaning, encoder_svg(self, dark),
                           (f'D{self.count - 1}…D0', 'V', 'Y'), rows, self.example,
                           ('Aktiv', 'V', 'Y'), trace, selected=index,
                           trace_selected=len(trace) - 1, trace_label='Eingangsbeispiele',
                           svg_height=self.height)


ENCODERS = (
    Encoder('2:1', '2:1-Binärencoder',
            'Zwei Eingänge liefern ein Codebit. Nur D0 aktiv ergibt 0, nur D1 aktiv ergibt 1. '
            'Bei zwei aktiven Eingängen ist die Auswahl mehrdeutig.',
            2, 'Zwei Endschalter melden die Position eines Schlittens. Nur der rechte '
            'Endschalter D1 ist aktiv. Der gültige Positionscode ist 1.', (1,)),
    Encoder('4:2', '4:2-Binärencoder',
            'Vier Leitungen werden mit zwei Bits codiert. Die Nummer der einzigen aktiven '
            'Leitung bestimmt das Ausgangswort.',
            4, 'Ein Drehschalter hat vier Stellungen. In Stellung 2 ist D2 aktiv. '
            'Aus dem Eingangsmuster 0100 entsteht der Code 10.', (2,)),
    Encoder('8:3', '8:3-Binärencoder',
            'Drei Bits reichen für die acht Eingangsnummern 0 bis 7. '
            'Das linke Ausgangsbit hat das Gewicht 4, das mittlere 2 und das rechte 1.',
            8, 'Eine von acht Tasten ist gedrückt. Die Taste an D5 liefert den '
            'Code 101, denn 5 ist die Summe aus 4 und 1.', (5,)),
    Encoder('16:4', '16:4-Binärencoder',
            'Vier Codebits stellen die Nummer einer von 16 Leitungen dar. '
            'Die Bitgewichte von links nach rechts sind 8, 4, 2 und 1.',
            16, 'Ein Prüfgerät erkennt ein Signal an D13. Die gesetzten Bits für 8, 4 und 1 '
            'ergeben das Ausgangswort 1101.', (13,)),
    Encoder('BCD', '10:4-Dezimal-zu-BCD-Encoder',
            'Die zehn Eingänge stehen für die Dezimalziffern 0 bis 9. Jede Ziffer erhält '
            'ein vierstelliges Binärwort. Die Codes 1010 bis 1111 bleiben unbenutzt.',
            10, 'Auf einer Zehnertastatur wird die 7 gedrückt. D7 ist aktiv. '
            'Der BCD-Code lautet 0111, einschließlich der führenden Null.', (7,), 'BCD'),
    Encoder('Gray', '8:3-Gray-Encoder',
            'Die acht Positionen erhalten Gray-Codes. Von einer Position zur nächsten '
            'ändert sich nur ein Bit, auch beim Übergang von 7 auf 0.',
            8, 'Ein Positionsgeber wechselt von D4 auf D5. Das Codewort wechselt '
            'von 110 auf 111. Nur das rechte Bit ändert sich.', (5,), 'GRAY'),
    Encoder('Priorität 4:2', '4:2-Prioritätsencoder',
            'Bei mehreren aktiven Eingängen gewinnt die höchste Nummer. D3 hat Vorrang '
            'vor D2, D2 vor D1 und D1 vor D0. Ein Stern steht für 0 oder 1.',
            4, 'Zwei Geräte fordern gleichzeitig Zugriff an. D1 und D3 sind aktiv. '
            'D3 hat Vorrang und liefert den Code 11.', (1, 3), 'PRI'),
    Encoder('Priorität 8:3', '8:3-Prioritätsencoder',
            'Der Encoder meldet die höchste aktive Eingangsnummer als Drei-Bit-Code. '
            'Niedrigere Eingänge beeinflussen das Ergebnis nicht. Sie sind mit Sternen markiert.',
            8, 'Drei Interrupt-Anforderungen liegen an D0, D2 und D6 an. Die Steuerung '
            'erhält zuerst die Nummer 6 als Code 110.', (0, 2, 6), 'PRI'),
)


def encoder_svg(encoder, dark):
    """Vereinfachtes Schaltzeichen mit den konkreten Eingangs- und Ausgangswerten."""
    ink, signal, other = (('#f7eedc', '#edcc8f', '#9dc8ee') if dark else
                          ('#292017', '#784b1d', '#155886'))
    height = encoder.height
    mask = encoder.mask
    valid, code = encoder.encode(mask)
    winner = mask.bit_length() - 1

    def label(x, y, text, color=ink, size=13):
        weight = 'bold' if color != ink else 'normal'
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'font-weight="{weight}">{escape(text)}</text>')

    def wire(x1, x2, y, color):
        return (f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{color}" '
                f'stroke-width="{2.5 if color != ink else 1.5}"/>')

    parts = [f'<rect x="76" y="8" width="68" height="{height-16}" stroke="{ink}" '
             'stroke-width="1.8" fill="none"/>',
             label(110, height // 2 - 13, 'ENC', size=15),
             label(110, height // 2 + 5, encoder.mode),
             label(110, height // 2 + 23, f'{encoder.count}:{encoder.width}')]
    for index in reversed(range(encoder.count)):
        y = height - 28 - round(index * (height - 56) / (encoder.count - 1))
        value = (mask >> index) & 1
        color = signal if index == winner else other if value else ink
        parts.extend((label(29, y+4, f'D{index}={value}', color), wire(58, 76, y, color)))
    for offset, bit in enumerate(code):
        y = height // 2 + 26 * offset - 13 * encoder.width
        index = encoder.width - offset - 1
        parts.extend((wire(144, 164, y, signal), label(192, y+4, f'Y{index}={bit}', signal)))
    y = height // 2 + 13 * encoder.width + 5
    parts.extend((wire(144, 164, y, ink), label(192, y+4, 'V=' + valid)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="{height}" '
            f'viewBox="0 0 220 {height}"><title>{escape(encoder.title)}</title>'
            f'<g font-family="DejaVu Sans, Arial, sans-serif" text-anchor="middle">'
            f'{"".join(parts)}</g></svg>')


def encoders_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Ein Encoder bildet aus den aktiven Eingängen D ein Codewort Y.
Eine 1 bedeutet aktiv. In den Bitmustern stehen {formula('D0')} und {formula('Y0')} jeweils rechts.</p>
<p class="note">Die gezeigten Modelle melden mit V = 1 einen gültigen Code. Bei V = 0 wird Y nicht
ausgewertet (–). Nur Prioritätsencoder akzeptieren hier mehrere aktive Eingänge.
Schaltzeichen und markierte Zeilen zeigen dasselbe Beispiel.</p>"""

    scripts = mathjax_head() if web else ''
    facts = [enc.fact(dark) for enc in ENCODERS]
    return digital_facts_html('Encoder', notes, facts, dark, web, scripts)
