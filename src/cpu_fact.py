"""Kleine Prozessormodelle für den Vergleich von Steuerwerk und Programmablauf."""
from html import escape
import json
from typing import NamedTuple

from agent_0002_mathjax import mathjax_head
from digital_facts import DigitalFact, digital_facts_html


class State(NamedTuple):
    pc: int = 0
    a: int = 0
    aux: int = 0
    stack: tuple = ()
    zero: int = 0
    stopped: bool = False


class Step(NamedTuple):
    before: State
    after: State
    command: str
    signals: str
    row: int
    effect: str


def control(op, zero):
    """Daten schreiben, Speicher lesen, Speicher schreiben, springen, anhalten."""
    return ''.join(str(int(flag)) for flag in (
        op not in ('ST', 'JZ', 'HLT'), op in ('LD', 'ADDM', 'SUBM', 'ANDM'),
        op == 'ST', op == 'JZ' and zero, op == 'HLT'))


class CPU(NamedTuple):
    kind: str
    title: str
    meaning: str
    width: int
    register: str
    operations: tuple
    program: tuple
    focus: int
    example: str
    equation: str
    initial_memory: tuple = ()

    @property
    def opcodes(self):
        return self.operations + ('LD', 'ST', 'JZ', 'HLT')

    @property
    def mask(self):
        return (1 << self.width) - 1

    def show(self, value):
        return f'{value:016X}' if self.width == 64 else str(value)

    def decode_rows(self):
        rows = []
        for i, op in enumerate(self.opcodes):
            for z in ((0, 1) if op == 'JZ' else (0,)):
                rows.append((f'{i:03b}', str(z) if op == 'JZ' else '*', op, control(op, z)))
        return tuple(rows)

    def step(self, state, memory):
        if state.stopped or not 0 <= state.pc < len(self.program):
            raise ValueError('Kein ausführbarer Befehl')
        instruction = self.program[state.pc]
        op = instruction[0]
        arg = instruction[1] if len(instruction) > 1 else None
        code = f'{self.opcodes.index(op):03b}'
        table = self.decode_rows()
        row = next(i for i, entry in enumerate(table)
                   if entry[0] == code and entry[1] in ('*', str(state.zero)))
        lines = table[row][-1]
        pc = (state.pc + 1) % 256
        a, aux, stack, zero = state.a, state.aux, state.stack, state.zero
        top = self.register == 'T'
        if top and op in ('DUP', 'ST') and not stack:
            raise ValueError('Stapel leer')
        address = op == 'JZ' or '1' in lines[1:3]
        needs_arg = address or op in ('LDI', 'ADDI', 'SUBI', 'XORI', 'ORI', 'PUSH')
        if len(instruction) != 1 + int(needs_arg):
            raise ValueError('Falsche Anzahl an Operanden')
        if needs_arg and not 0 <= arg <= (255 if address else self.mask):
            raise ValueError('Operand außerhalb der Wortbreite')
        value = None
        if op == 'HLT':
            pc = state.pc
            effect = 'Der Prozessor hält an. PC bleibt auf dem Haltebefehl.'
        elif op == 'JZ':
            if lines[3] == '1':
                pc = arg
                effect = f'Z = 1. Der Prozessor springt zu Adresse {arg}.'
            else:
                effect = f'Z = 0. Der Prozessor fährt mit Adresse {pc} fort.'
        elif op == 'ST':
            memory[arg] = a
            effect = f'M[{arg}] erhält {self.show(a)} aus {self.register}.'
        elif op == 'MOV':
            aux = a
            zero = int(aux == 0)
            effect = f'R1 übernimmt {a} aus R0. R0 bleibt unverändert.'
        elif op in ('LDI', 'PUSH', 'LD', 'DUP'):
            value = memory.get(arg, 0) if op == 'LD' else (a if op == 'DUP' else arg)
            if op == 'LD':
                effect = f'M[{arg}] liefert {self.show(value)}.'
            elif op == 'DUP':
                effect = 'Eine Kopie des obersten Werts kommt auf den Stapel.'
            else:
                effect = f'Der Befehl enthält den Wert {self.show(value)}.'
        else:
            left, right = a, arg
            if op in ('ADD', 'SUB') and top:
                if len(stack) < 2:
                    raise ValueError('Zwei Stapelwerte erforderlich')
                left, right = stack[-2:]
                stack = stack[:-2]
            elif op in ('ADD', 'SUB'):
                right = aux
            elif lines[1] == '1':
                right = memory.get(arg, 0)
            if op in ('ADD', 'ADDI', 'ADDM'):
                value, symbol = left + right, '+'
            elif op in ('SUB', 'SUBI', 'SUBM'):
                value, symbol = left - right, '−'
            elif op == 'ANDM':
                value, symbol = left & right, 'AND'
            elif op == 'XORI':
                value, symbol = left ^ right, 'XOR'
            elif op == 'ORI':
                value, symbol = left | right, 'OR'
            elif op in ('SHL', 'SHR'):
                value = left << 1 if op == 'SHL' else left >> 1
                right, symbol = 1, op
            else:
                raise ValueError('Unbekannter Befehl')
            if op in ('SHL', 'SHR'):
                direction = 'links' if op == 'SHL' else 'rechts'
                effect = f'Um ein Bit nach {direction} schieben und mit 0 auffüllen.'
            else:
                effect = f'{self.show(left)} {symbol} {self.show(right)} = {self.show(value)}.'
                if value != (value & self.mask):
                    effect += f' Die unteren {self.width} Bits ergeben {self.show(value & self.mask)}.'
        if value is not None:
            a = value & self.mask
            if top:
                stack += (a,)
            zero = int(a == 0)
        after = State(pc, a, aux, stack, zero, op == 'HLT')
        return Step(state, after, ' '.join(map(str, instruction)), lines, row, effect)

    def run(self):
        memory = dict(self.initial_memory)
        state = State()
        steps = []
        # Die Lernprogramme laufen bis HLT, ohne Rücksprünge.
        for _ in range(len(self.program)):
            step = self.step(state, memory)
            steps.append(step)
            state = step.after
            if state.stopped:
                return tuple(steps)
        raise ValueError('Das Beispiel erreicht keinen Haltebefehl')

    def truth_table(self):
        return ('S', 'Z', 'OP', 'DRWJH'), self.decode_rows(), self.run()[self.focus].row

    def detail(self, step):
        state = step.after
        if self.register == 'T':
            extra = 'Stapel [ ' + ', '.join(map(str, state.stack)) + ' ]'
        elif self.register == 'R0':
            extra = f'R0 = {self.show(state.a)}'
            if 'MOV' in self.opcodes:
                extra += f' · R1 = {state.aux}'
        else:
            extra = f'A = {state.a}'
        return [step.row, step.effect, f'{extra} · Z = {state.zero} · PC = {state.pc}']

    def fact(self, dark):
        steps = self.run()
        rows = tuple((str(s.before.pc), s.command, self.show(s.after.a),
                      str(s.after.zero), str(s.after.pc)) for s in steps)
        return DigitalFact(self.kind, self.title, self.meaning, cpu_svg(self, dark),
                           ('S', 'Z', 'OP', 'DRWJH'), self.decode_rows(), self.example,
                           ('PC', 'OP', self.register, 'Z', 'PC+'), rows,
                           steps[self.focus].row, self.focus, 'Programmablauf', 208,
                           (self.equation,), compact_truth=True, compact_trace=True)


CPUS = (
    CPU('4 Bit', '4-Bit-Akkumulatorprozessor',
        'Der Akkumulator A enthält den ersten Operanden und das Ergebnis. LDI lädt einen '
        'direkten Wert. ADDI, SUBI und XORI verarbeiten eine im Befehl angegebene Zahl.',
        4, 'A', ('LDI', 'ADDI', 'SUBI', 'XORI'),
        (('LDI', 14), ('ADDI', 2), ('JZ', 4), ('LDI', 9), ('ST', 12), ('HLT',)), 2,
        '14 plus 2 ergibt 16. In vier Bits bleibt 0, daher wird Z gesetzt. '
        'JZ überspringt an Adresse 2 den Befehl LDI 9 an Adresse 3. ST schreibt 0 nach M[12].',
        'A = (14 + 2) mod 2^4'),
    CPU('8 Bit', '8-Bit-Prozessor mit Speicheroperand',
        'Die Recheneinheit verbindet den Akkumulator A direkt mit einem Speicherwert. '
        'LDI lädt eine Zahl. ADDM, SUBM und ANDM lesen ihren zweiten Operanden aus M.',
        8, 'A', ('LDI', 'ADDM', 'SUBM', 'ANDM'),
        (('LDI', 12), ('ST', 40), ('LDI', 5), ('ADDM', 40), ('JZ', 6), ('ST', 41), ('HLT',)), 3,
        'ST 40 speichert 12. ADDM 40 addiert diesen Wert zu 5. Da 17 ungleich null ist, '
        'springt JZ nicht. ST 41 schreibt 17 nach M[41].', 'A = 5 + 12 = 17'),
    CPU('16 Bit', '16-Bit-Stapelprozessor',
        'T zeigt den obersten Stapelwert. PUSH legt eine Zahl ab, DUP kopiert die Spitze. '
        'ADD und SUB ersetzen die beiden obersten Werte durch ihr Ergebnis. LD legt einen '
        'Speicherwert ab, ST kopiert T in den Speicher und lässt den Stapel unverändert.',
        16, 'T', ('PUSH', 'DUP', 'ADD', 'SUB'),
        (('PUSH', 7), ('PUSH', 3), ('SUB',), ('DUP',), ('ADD',), ('ST', 20), ('HLT',)), 4,
        'Nach PUSH 7 und PUSH 3 steht 3 oben. SUB berechnet 7 − 3. DUP legt eine Kopie der '
        '4 darüber. ADD fasst beide Vieren zu 8 zusammen. ST speichert 8 in M[20].',
        'T = (7 - 3) × 2 = 8'),
    CPU('32 Bit', '32-Bit-Registerprozessor',
        'Die Recheneinheit arbeitet mit R0 und R1. LDI und LD laden R0, MOV kopiert R0 nach R1. '
        'ADD und SUB verknüpfen R0 mit R1 und schreiben das Ergebnis nach R0.',
        32, 'R0', ('LDI', 'MOV', 'ADD', 'SUB'),
        (('LDI', 6), ('MOV',), ('LDI', 10), ('SUB',), ('ST', 80), ('HLT',)), 3,
        'MOV sichert die 6 in R1. Danach lädt LDI die 10 in R0. SUB zieht R1 von R0 ab. '
        'R0 enthält nun 4, R1 bleibt 6. ST schreibt das Ergebnis nach M[80].',
        '10 - 6 = 4'),
    CPU('64 Bit', '64-Bit-Prozessor mit Schiebeeinheit',
        'R0 hält ein 64-Bit-Wort. SHL und SHR verschieben es um ein Bit und füllen mit 0 auf. '
        'ORI setzt die durch eine Maske ausgewählten Bits. LDI lädt einen direkten Wert. '
        'Die Werte von R0 sind hier hexadezimal, Adressen und Befehlsargumente dezimal.',
        64, 'R0', ('LDI', 'SHL', 'SHR', 'ORI'),
        (('LD', 64), ('SHL',), ('ORI', 1), ('ST', 65), ('HLT',)), 1,
        'M[64] enthält anfangs 8000000000000001. Beim Linksschieben fällt die führende 1 heraus. '
        'Aus der unteren 1 wird 2. ORI 1 setzt Bit 0 wieder und ST speichert 3 in M[65].',
        '0010 ∨ 0001 = 0011', ((64, (1 << 63) | 1),)),
)


def cpu_svg(cpu, dark):
    """Vereinfachtes CPU-Schaltzeichen mit getrenntem Programm- und Datenzugriff."""
    ink, signal, fill = (('#f7eedc', '#edcc8f', '#1d293b') if dark else
                         ('#292017', '#784b1d', '#efe4d0'))

    def label(x, y, value, size=11, active=False):
        return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{signal if active else ink}" '
                f'font-weight="{"bold" if active else "normal"}">{escape(value)}</text>')

    def wire(path, active=False):
        return f'<path d="{path}" stroke="{signal if active else ink}" stroke-width="1.5" fill="none"/>'

    parts = [f'<rect x="64" y="12" width="92" height="184" rx="2" fill="{fill}" stroke="{ink}" stroke-width="1.8"/>',
             label(110, 34, 'CPU', 16, True), label(110, 51, cpu.kind, 12),
             wire('M64 63 H156 M64 145 H156'), label(110, 82, 'PC · Decoder'),
             label(110, 103, {'T': 'Stapel', 'A': 'Akku A'}.get(cpu.register, 'R0 · R1' if cpu.width == 32 else 'R0'), 12, True),
             label(110, 128, 'ALU · Z', 12), label(110, 174, 'Steuerwerk'),
             wire('M64 135 l8 6 -8 6')]
    for y, pin, width in ((41, 'S', 3), (87, 'K', max(cpu.width, 8)), (141, 'CLK', 1), (179, 'RESET', 1)):
        parts.extend((label(21, y+4, pin, 10), wire(f'M41 {y} H64')))
        if width > 1:
            parts.extend((wire(f'M50 {y+5} l5 -10'), label(53, y-8, str(width), 10)))
    for y, pin, width in ((35, 'PC', 8), (76, 'ADR', 8), (117, 'DATA', cpu.width),
                          (153, 'RD', 1), (181, 'WR', 1)):
        parts.extend((label(201, y+4, pin, 10, True), wire(f'M156 {y} H181 l-5 -3 m5 3 l-5 3', True)))
        if pin == 'DATA':
            parts.append(wire(f'M156 {y} l5 -3 m-5 3 l5 3', True))
        if width > 1:
            parts.extend((wire(f'M166 {y+5} l5 -10', True), label(169, y-8, str(width), 10, True)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="208" viewBox="0 0 220 208">'
            f'<title>{escape(cpu.title)}</title><g text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" '
            f'>{"".join(parts)}</g></svg>')


def cpu_html(dark, web=True):
    def notes(formula):
        choice = ' Wähle eine Zeile im Beispiel oder gehe schrittweise durch das Programm.' if web else ''
        return f"""<p class="note">Die CPU (Central Processing Unit) liest Befehle, entschlüsselt sie und führt sie aus.
In diesen Lernmodellen zeigt die Wahrheitstabelle, wie das <b>Steuerwerk</b> den Befehlscode S auswertet.
K ist das Befehlsargument. Das Nullflag Z ist 1, wenn der letzte Schreibzugriff auf Register oder Stapel
den Wert null lieferte. * steht für beide Werte von Z.</p>
<p class="note"><b>DRWJH</b> zeigt fünf Steuersignale. D schreibt ein Register oder den Stapel,
R liest den Datenspeicher M, W schreibt in M, J führt einen Sprung aus und H hält die CPU an.
LD lädt aus M, ST speichert, JZ springt bei Z = 1 und HLT hält an.</p>
<p class="note">PC ist die aktuelle Befehlsadresse. Im Beispiel stehen Registerwert, Z und PC+ jeweils
für den Zustand nach dem Befehl. Die Tabelle enthält nur ausgeführte Befehle.{choice}</p>"""

    scripts = mathjax_head() if web else ''
    extra = ''
    if web:
        models = [dict(focus=c.focus, steps=[c.detail(s) for s in c.run()]) for c in CPUS]
        payload = escape(json.dumps(models, ensure_ascii=False), quote=True)
        extra = f"""<script defer src="../cpu.js" data-models='{payload}'></script><style>{STYLE}</style>"""
    return digital_facts_html('CPU', notes, [c.fact(dark) for c in CPUS], dark, web, scripts, extra_head=extra)


STYLE = """
.truth td, .trace td { font: 13px/1.45 monospace; }
.trace td:nth-child(3) { overflow-wrap: anywhere; word-break: break-all; }
.trace .pick { cursor: pointer; }
.trace .pick:hover, .trace .pick:focus { outline: 1px dotted currentColor; outline-offset: -2px; }
.cpu-controls { display: flex; flex-wrap: wrap; align-items: center; gap: 5px; margin: 10px 0 6px; }
.cpu-controls button { border: 1px solid; border-radius: 3px; padding: 4px 7px;
   background: transparent; color: inherit; font: 13px Arial,sans-serif; cursor: pointer; }
.cpu-controls button:disabled { opacity: .48; cursor: default; }
.cpu-controls button:hover:enabled { text-decoration: underline; }
.cpu-controls span { font-size: 13px; margin-left: auto; }
.cpu-info { font-size: 14px; line-height: 1.45; }
.cpu-info code { display: block; font-size: 13px; margin-top: 5px; }
@media (max-width: 490px) { .trace td, .truth td { font-size: 12px; padding: 4px 2px; } }
"""
