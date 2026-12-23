"""Einfache Zählerschaltungen mit vollständigen Zustandsübergängen."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


class Counter(NamedTuple):
    kind: str
    title: str
    meaning: str
    symbol: str
    cycle: tuple
    initial: int
    steps: tuple
    example: str

    @property
    def width(self):
        return max(self.cycle).bit_length()

    def bits(self, state):
        return format(state, f'0{self.width}b')

    def advance(self, q, direction=0):
        """Auch für Zustände außerhalb des vorgesehenen Zyklus definiert."""
        if self.kind in ('Ring', 'Johnson'):
            feedback = (q & 1) ^ int(self.kind == 'Johnson')
            return (q >> 1) | (feedback << (self.width - 1))
        if q not in self.cycle:
            # Die hier gezeigten Modulo-6- und BCD-Modelle starten dann bei 0.
            return 0
        delta = -1 if self.kind == 'Auf/Ab' and direction else 1
        return self.cycle[(self.cycle.index(q) + delta) % len(self.cycle)]

    @property
    def rows(self):
        directions = (0, 1) if self.kind == 'Auf/Ab' else (0,)
        order = self.cycle + tuple(q for q in range(1 << self.width) if q not in self.cycle)
        return tuple((self.bits(q), *(self.bits(self.advance(q, d)) for d in directions))
                     for q in order)

    @property
    def trace(self):
        """Takt 0 ist die Ausgangslage des Beispiels."""
        q = self.initial
        for n, direction in enumerate((None,) + self.steps):
            if direction is not None:
                q = self.advance(q, direction)
            if self.kind == 'Auf/Ab':
                yield str(n), '–' if direction is None else str(direction), self.bits(q)
            elif self.kind in ('Ring', 'Johnson'):
                yield str(n), self.bits(q)
            else:
                value = self.cycle.index(q) if self.kind == 'Gray' else q
                yield str(n), str(value), self.bits(q)

    def fact(self, dark):
        headers = ('Q', 'Q⁺')
        trace_headers = ('Takt', 'Wert', 'Q')
        if self.kind == 'Auf/Ab':
            headers = ('Q', 'DIR=0', 'DIR=1')
            trace_headers = ('Takt', 'DIR', 'Q')
        elif self.kind in ('Ring', 'Johnson'):
            trace_headers = ('Takt', 'Q')
        trace = tuple(self.trace)
        rows = self.rows
        selected = next(i for i, row in enumerate(rows) if row[0] == trace[-2][-1])
        return DigitalFact(self.kind, self.title, self.meaning, counter_svg(self, dark),
                           headers, rows, self.example, trace_headers, trace, selected)


COUNTERS = (
    Counter('Vorwärts', 'Synchroner Vorwärtszähler',
            'Alle drei Flipflops erhalten denselben Takt. Jede steigende Flanke erhöht den '
            'Binärwert um eins. Nach 7 folgt wieder 0.',
            '+1', tuple(range(8)), 5, (0,) * 3,
            'Eine Lichtschranke zählt Teile in Achtergruppen. Der Zähler steht auf 5. '
            'Beim dritten weiteren Teil ist die Gruppe voll und die Anzeige springt auf 0.'),
    Counter('Rückwärts', 'Rückwärtszähler',
            'Mit jeder steigenden Flanke sinkt der Wert um eins. Dieser zyklische Zähler '
            'springt von 0 auf 7 zurück.',
            '−1', tuple(reversed(range(8))), 2, (0,) * 3,
            'Ein Speicher mit acht Plätzen wird rückwärts gelesen. Auf die Adressen '
            '2, 1 und 0 folgt wieder Adresse 7.'),
    Counter('Auf/Ab', 'Vorwärts- und Rückwärtszähler',
            'DIR legt die Richtung fest. Bei 0 zählt der Zähler aufwärts, bei 1 abwärts. '
            'Die beiden DIR-Spalten zeigen den jeweiligen Folgezustand.',
            '±1', tuple(range(8)), 3, (0, 0, 1, 1),
            'Ein Drehgeber startet auf Position 3. Zwei Schritte nach rechts und zwei '
            'nach links führen über 4 und 5 wieder zur Position 3.'),
    Counter('Asynchron', 'Asynchroner Binärzähler',
            'Nur die erste Stufe erhält den äußeren Takt. Der invertierte Ausgang jeder '
            'Stufe taktet die nächste. Die Tabelle zeigt den stabilen Zustand nach der Laufzeit.',
            'T=1', tuple(range(8)), 0, (0,) * 4,
            'Beim vierten Impuls wechselt der Zähler von 011 auf 100. Die Stufen schalten '
            'nacheinander, sodass kurz 010 und dann 000 auftreten können.'),
    Counter('BCD', 'BCD-Zähler · Dekadenzähler',
            'Vier Bits stellen eine Dezimalziffer von 0 bis 9 dar. Nach 1001 folgt 0000. '
            'Dieses Modell setzt auch die sechs unbenutzten Bitmuster beim nächsten Takt auf 0000.',
            'BCD', tuple(range(10)), 7, (0,) * 3,
            'Die Einerstelle einer Stoppuhr zählt die Zehntelsekunden. Nach 7, 8 und 9 '
            'beginnt die Ziffer wieder bei 0.'),
    Counter('Modulo 6', 'Modulo-6-Zähler',
            'Der Zähler durchläuft die Werte 0 bis 5. Nach 5 beginnt der Zyklus von vorn. '
            'Auch aus den unbenutzten Zuständen 110 und 111 führt hier die nächste Flanke zu 000.',
            'MOD 6', tuple(range(6)), 3, (0,) * 3,
            'Die Zehnerstelle der Sekunden erhält alle zehn Sekunden einen Impuls. '
            'Bei 30, 40, 50 und 60 Sekunden zeigt sie 3, 4, 5 und 0.'),
    Counter('Gray', 'Gray-Zähler',
            'Zwischen aufeinanderfolgenden Gray-Wörtern ändert sich genau ein Bit, auch beim '
            'Übergang von Position 7 zu 0. Die Tabelle folgt der Reihenfolge der Positionen.',
            'GRAY', tuple(i ^ (i >> 1) for i in range(8)), 0, (0,) * 8,
            'Ein Drehgeber codiert acht Winkelpositionen. Die Spalte „Wert“ nennt die Position, '
            'Q zeigt das zugehörige Gray-Wort. Nach einer Umdrehung ist die Position wieder 0.'),
    Counter('Ring', 'Ringzähler',
            'Das rechte Bit wird links wieder eingeschoben. Mit genau einer 1 entstehen drei '
            'Zustände. Die übrigen fünf Bitmuster gehören zu anderen Zyklen.',
            'SRG 3', (4, 2, 1), 4, (0,) * 3,
            'Eine von drei LEDs leuchtet. Von 100 aus wandert die 1 über 010 und 001 '
            'zurück zur ersten LED.'),
    Counter('Johnson', 'Johnson-Zähler',
            'Vor der Rückführung wird das rechte Bit invertiert. Ab 000 entstehen sechs '
            'Zustände. Die beiden übrigen Muster 010 und 101 wechseln nur miteinander.',
            'SRG 3', (0, 4, 6, 7, 3, 1), 0, (0,) * 6,
            'Eine Anzeige mit drei LEDs füllt sich und leert sich wieder. Nach drei Takten '
            'leuchten alle LEDs, nach sechs ist die Anzeige wieder dunkel.'),
)


def counter_svg(counter, dark):
    """Vereinfachte Schaltzeichen, beim Asynchronzähler mit einzelnen Taktleitungen."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')

    def wire(path, color=ink):
        return f'<path d="{path}" fill="none" stroke="{color}"/>'

    def label(x, y, word, color=ink):
        return f'<text x="{x}" y="{y}" fill="{color}">{escape(word)}</text>'

    parts = []
    if counter.kind == 'Asynchron':
        parts.append(label(20, 25, 'CLK'))
        for bit in range(3):
            y = 20 + bit * 52
            parts.extend((
                f'<rect x="70" y="{y-16}" width="80" height="36" fill="none" stroke="{ink}"/>',
                wire(f'M{39 if not bit else 50} {y} H70 M70 {y-6} l10 6 -10 6'),
                label(113, y + 6, counter.symbol),
                wire(f'M150 {y} H181', signal), label(199, y + 5, f'Q{bit}', signal)))
            if bit < 2:
                parts.append(f'<circle cx="154" cy="{y+13}" r="4" fill="none" stroke="{ink}"/>')
                parts.append(wire(f'M158 {y+13} H168 V{y+28} H50 V{y+52}'))
    else:
        feedback = counter.kind in ('Ring', 'Johnson')
        parts.extend((
            f'<rect x="67" y="9" width="86" height="121" fill="none" stroke="{ink}"/>',
            label(20, 77, 'CLK'), wire('M40 72 H67 M67 65 l11 7 -11 7'),
            label(110, 40, counter.symbol if feedback else 'CTR ' + str(len(counter.cycle))),
            label(113, 78, '→' if feedback else counter.symbol, signal),
            wire('M153 55 H185 M163 60 l6 -10', signal),
            label(176, 49, str(counter.width)), label(202, 60, 'Q', signal)))
        if counter.kind == 'Auf/Ab':
            parts.extend((label(20, 107, 'DIR'), wire('M40 102 H67')))
        if feedback:
            invert = counter.kind == 'Johnson'
            parts.extend((label(135, 110, 'Q0'), label(87, 110, 'SI'),
                          wire(f'M153 105 H179 V145 H43 V105 H{57 if invert else 67}', signal)))
            if invert:
                parts.append(f'<circle cx="62" cy="105" r="5" stroke="{ink}" fill="none"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="156" viewBox="0 0 220 156">'
            f'<title>{escape(counter.title)}</title><g font-family="DejaVu Sans, Arial, sans-serif" '
            f'font-size="15" text-anchor="middle" stroke-width="1.8">{"".join(parts)}</g></svg>')


def counters_html(dark, web=True):
    def notes(formula):
        return f"""<p class="note">Bei jeder steigenden Taktflanke an CLK geht der Zähler vom Zustand
{formula('Q')} zum nächsten Zustand {formula('Q⁺')} über. Dazwischen bleibt der Wert erhalten.
Die Zahl am Schrägstrich gibt die Bitbreite an. Q0 ist das rechte Bit.</p>
<p class="note">Takt 0 zeigt den Anfangszustand. Die Markierung verbindet den letzten Zählschritt
in der Wahrheitstabelle mit seinem Ergebnis im Beispiel.</p>"""

    scripts = mathjax_head() if web else ''
    facts = [counter.fact(dark) for counter in COUNTERS]
    return digital_facts_html('Zähler', notes, facts, dark, web, scripts)
