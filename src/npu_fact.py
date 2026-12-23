"""Didaktische NPU-Funktionsblöcke mit vollständigen binären Steuertabellen."""
from html import escape
from itertools import product
from typing import NamedTuple
from digital_facts import DigitalFact, digital_facts_html
from agent_0002_mathjax import mathjax_head


class NPU(NamedTuple):
    kind: str
    title: str
    meaning: str
    inputs: tuple
    outputs: tuple
    operation: object
    example: str
    focus: tuple
    trace: tuple

    def rows(self):
        return tuple(tuple(map(str, bits + self.operation(*bits)))
                     for bits in product((0, 1), repeat=len(self.inputs)))

    def fact(self, dark):
        return DigitalFact(self.kind, self.title, self.meaning, npu_svg(self, dark),
                           self.inputs + self.outputs, self.rows(), self.example,
                           ('Schritt', 'Wert'), self.trace,
                           selected=int(''.join(map(str, self.focus)), 2),
                           trace_label='Rechenbeispiel', svg_height=184,
                           compact_truth=True, compact_trace=True)


NPUS = (
    NPU('MAC', 'Multiply-Accumulate (MAC)',
        'Multipliziert Eingabe X und Gewicht W und addiert den bisherigen Akkumulator A. Im Modell sind alle drei Eingänge Einzelbits; S ist eine 2-Bit-Summe.',
        ('X','W','A'), ('S',), lambda x,w,a: (x*w+a,),
        'Ein Neuron sammelt gewichtete Eingaben: 1 × 1 + 1 = 2.', (1,1,1),
        (('Produkt','1 × 1 = 1'), ('Akkumulator','1'), ('Summe','2'))),
    NPU('Tensor', 'Tensor-Recheneinheit (Skalarprodukt)',
        'Zwei parallele Multiplikatoren und ein Addierer bilden ein Skalarprodukt. X0 und X1 sind Eingaben, W0 und W1 die Gewichte. S reicht von 0 bis 2.',
        ('X0','X1','W0','W1'), ('S',), lambda x,y,w,v: (x*w+y*v,),
        'Die Vektoren (1, 1) und (1, 0) ergeben das Skalarprodukt 1.', (1,1,1,0),
        (('Produkt 0','1 × 1 = 1'), ('Produkt 1','1 × 0 = 0'), ('Summe','1'))),
    NPU('Neuron', 'Perzeptron (Schwellwert-Neuron)',
        'Zwei binäre Eingaben X0 und X1 haben feste Gewichte 1. T wählt den Schwellwert 1 oder 2. Y wird 1, wenn die Summe mindestens 1 + T beträgt.',
        ('X0','X1','T'), ('Y',), lambda x,y,t: (int(x+y>=1+t),),
        'Bei X0 = 1, X1 = 0 und T = 1 bleibt das Neuron inaktiv.', (1,0,1),
        (('Summe','1'), ('Schwellwert','2'), ('Aktivierung','0'))),
    NPU('ReLU', 'Aktivierungseinheit (ReLU)',
        'ReLU gibt max(0, X) aus. S ist das Vorzeichenbit und B das niederwertige Bit einer 2-Bit-Zweierkomplementzahl X = B − 2 × S.',
        ('S','B'), ('Y',), lambda s,b: (max(0,b-2*s),),
        'Die Bitfolge 11 stellt −1 dar. ReLU begrenzt das Ergebnis auf 0.', (1,1),
        (('Eingabe','−1'), ('Maximum','max(0, −1)'), ('Ausgabe','0'))),
    NPU('Pooling', 'Max-Pooling-Einheit',
        'Max-Pooling verdichtet einen Ausschnitt einer Merkmalskarte. Im binären Modell wird das Maximum aus vier Eingaben gebildet.',
        ('A','B','C','D'), ('Y',), lambda a,b,c,d: (max(a,b,c,d),),
        'Ein 2 × 2-Fenster mit den Werten 0, 1, 0, 0 wird auf 1 reduziert.', (0,1,0,0),
        (('Fenster','0, 1, 0, 0'), ('Maximum','1'), ('Ausgabe','1'))),
    NPU('Quantisierung', 'Quantisierungseinheit',
        'Eine vorzeichenlose 2-Bit-Zahl X = 2 × H + L wird auf ein Bit reduziert. T wählt die Schwelle 1 oder 2. Y ist 1, wenn X mindestens 1 + T beträgt.',
        ('H','L','T'), ('Y',), lambda h,l,t: (int(2*h+l>=1+t),),
        'Der Wert 2 (10) erreicht die Schwelle 2 und wird als 1 gespeichert.', (1,0,1),
        (('Eingabe','2'), ('Schwelle','2'), ('Quantisiert','1'))),
)


def npu_svg(model, dark):
    ink, accent, fill = ('#f7eedc','#edcc8f','#1d293b') if dark else ('#292017','#784b1d','#efe4d0')
    def text(x,y,value,size=12,color=ink):
        return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{escape(value)}</text>'
    def wire(d,color=ink):
        return f'<path d="{d}" stroke="{color}" stroke-width="1.6" fill="none"/>'
    parts = [f'<rect x="55" y="12" width="110" height="150" rx="2" fill="{fill}" stroke="{ink}" stroke-width="1.8"/>',
             text(110,43,'NPU',18,accent), wire('M55 57 H165'), text(110,88,model.kind,12),
             text(110,118, {'MAC':'× + Σ','Tensor':'Σ (X × W)','Neuron':'Σ ≥ 1 + T','ReLU':'max(0, X)','Pooling':'max(A…D)','Quantisierung':'X ≥ 1 + T'}[model.kind],13)]
    for i,pin in enumerate(model.inputs):
        y=30+i*112//(len(model.inputs)-1)
        parts.extend((text(22,y+4,pin),wire(f'M39 {y} H55 l-5 -3 m5 3 l-5 3')))
    parts.extend((wire('M165 87 H190 l-5 -3 m5 3 l-5 3',accent),text(205,91,model.outputs[0],12,accent)))
    if model.outputs == ('S',):
        parts.extend((wire('M174 92 l6 -10',accent),text(178,76,'2',10,accent)))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="220" height="184" viewBox="0 0 220 184"><title>'+escape(model.title)+'</title><g text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif">'+''.join(parts)+'</g></svg>'


def npu_html(dark, web=True):
    def notes(formula):
        return ('<p class="note">NPU (Neural Processing Unit): spezialisierter Beschleuniger für neuronale Netze. '
                'Die folgenden Schaltzeichen sind vereinfachte Funktionssymbole, keine genormten IC-Symbole. '
                'Eine vollständige NPU besitzt keine einzelne allgemeingültige Wahrheitstabelle. '
                'Die Tabellen zeigen sämtliche Eingabekombinationen der bewusst kleinen binären Lernmodelle. '
                'Reale NPUs verarbeiten größere Tensoren und mehrbitige Zahlen. Die markierte Zeile gehört zum Beispiel.</p>')
    return digital_facts_html('NPU', notes, [m.fact(dark) for m in NPUS], dark, web, mathjax_head() if web else '')
