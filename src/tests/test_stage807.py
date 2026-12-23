"""CPU-Befehlsdecoder, Zustandswechsel und Anzeige."""
from base64 import b64decode
from pathlib import Path
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from cpu_fact import CPUS, State, cpu_html


class CPUTests(unittest.TestCase):
    def test_decoders(self):
        self.assertEqual([u.width for u in CPUS], [4, 8, 16, 32, 64])
        for cpu in CPUS:
            headers, rows, selected = cpu.truth_table()
            self.assertEqual(headers, ('S', 'Z', 'OP', 'DRWJH'))
            self.assertEqual(len(rows), 9)
            for s, op in enumerate(cpu.opcodes):
                for z in (0, 1):
                    matches = [r for r in rows if int(r[0], 2) == s and r[1] in ('*', str(z))]
                    self.assertEqual(len(matches), 1)
                    wanted = {'LD': '11000', 'ST': '00100', 'HLT': '00001',
                              'JZ': '00010' if z else '00000'}.get(op, '10000')
                    if op in ('ADDM', 'SUBM', 'ANDM'):
                        wanted = '11000'
                    self.assertEqual(matches[0][2:], (op, wanted))
                    arg = op in ('PUSH', 'LD', 'LDI', 'ST', 'ADDI', 'SUBI', 'XORI',
                                 'ADDM', 'SUBM', 'ANDM', 'ORI', 'JZ')
                    unit = cpu._replace(program=((op, 2) if arg else (op,),))
                    stack = (6, 3) if cpu.register == 'T' else ()
                    step = unit.step(State(a=3, aux=1, stack=stack, zero=z), {2: 2})
                    self.assertEqual(rows[step.row], matches[0])
                    self.assertEqual(step.signals, wanted)
                    self.assertEqual(step.after.stopped, op == 'HLT')
                    self.assertEqual(step.after.pc, 0 if op == 'HLT' else 2 if op == 'JZ' and z else 1)
            self.assertEqual(selected, cpu.run()[cpu.focus].row)

    def test_programs(self):
        traces = ((14, 0, 0, 0, 0), (12, 12, 5, 17, 17, 17, 17),
                  (7, 3, 4, 4, 8, 8, 8), (6, 6, 10, 4, 4, 4),
                  ((1 << 63) | 1, 2, 3, 3, 3))
        for cpu, expected, target in zip(CPUS, traces, (12, 41, 20, 80, 65)):
            memory, state = dict(cpu.initial_memory), State()
            steps = cpu.run()
            self.assertEqual(tuple(s.after.a for s in steps), expected)
            for step in steps:
                self.assertEqual(state, step.before)
                self.assertEqual(cpu.step(state, memory), step)
                state = step.after
                self.assertTrue(0 <= state.a <= cpu.mask)
                self.assertEqual(state.zero, int(state.a == 0))
            self.assertTrue(state.stopped)
            self.assertEqual(memory[target], expected[-1])
            with self.assertRaises(ValueError):
                cpu.step(state, memory)
        self.assertEqual([s.before.pc for s in CPUS[0].run()], [0, 1, 2, 4, 5])
        self.assertEqual(CPUS[1].run()[4].after.pc, 5)
        self.assertEqual(CPUS[2].run()[3].after.stack, (4, 4))
        self.assertEqual(CPUS[3].run()[-1].after.aux, 6)

    def test_datapaths(self):
        for a in range(16):
            for b in range(16):
                for op, value in (('ADDI', a+b), ('SUBI', a-b), ('XORI', a^b)):
                    step = CPUS[0]._replace(program=((op,b),)).step(State(a=a), {})
                    self.assertEqual(step.after.a, value % 16)
                    self.assertEqual(step.after.zero, int(value % 16 == 0))
        for cpu, op, result in ((CPUS[1], 'ADDM', 1), (CPUS[1], 'SUBM', 253), (CPUS[1], 'ANDM', 2)):
            unit = cpu._replace(program=((op, 255),))
            self.assertEqual(unit.step(State(a=255), {255: 2}).after.a, result)
        for cpu, op, expected in ((CPUS[3], 'ADD', 0), (CPUS[4], 'SHR', (1<<63)-1)):
            unit = cpu._replace(program=((op,),))
            self.assertEqual(unit.step(State(a=unit.mask, aux=1), {}).after.a, expected)

    def test_invalid_instructions(self):
        for op in ('ADD', 'SUB', 'DUP', 'ST'):
            instr = (op, 5) if op == 'ST' else (op,)
            with self.assertRaises(ValueError):
                CPUS[2]._replace(program=(instr,)).step(State(), {})
        for instr in (('BAD',), ('LDI', 16), ('LDI',), ('HLT', 1), ('ST', 256), ('JZ', -1)):
            with self.assertRaises(ValueError):
                CPUS[0]._replace(program=(instr,)).step(State(), {})

    def test_display(self):
        for dark in (True, False):
            for unit in CPUS:
                f = unit.fact(dark)
                steps = unit.run()
                self.assertEqual(len(f.trace), len(steps))
                self.assertEqual(f.trace_selected, unit.focus)
                self.assertEqual(f.rows[f.selected][2], f.trace[f.trace_selected][1].split()[0])
                for step, row in zip(steps, f.trace):
                    self.assertEqual(row, (str(step.before.pc), step.command, unit.show(step.after.a),
                                           str(step.after.zero), str(step.after.pc)))
                    self.assertEqual(f.rows[step.row][-1], step.signals)
                    self.assertEqual(unit.detail(step)[0], step.row)

    def test_symbols(self):
        for dark in (True, False):
            articles = cpu_html(dark, web=False).split('<article>')[1:]
            self.assertEqual(len(articles), 5)
            for cpu, article in zip(CPUS, articles):
                for value in (cpu.title, cpu.meaning, cpu.example):
                    self.assertIn(value, article)
                self.assertEqual(article.count('class="selected"'), 2)
                data = re.search(r'data:image/svg\+xml;base64,([^"]+)', article).group(1)
                svg = ElementTree.fromstring(b64decode(data))
                pins = [node.text for node in svg.findall('.//{*}text')]
                for pin in ('CPU', cpu.kind, 'S', 'K', 'CLK', 'RESET', 'PC', 'ADR', 'DATA',
                            'RD', 'WR', str(cpu.width), 'Steuerwerk'):
                    self.assertIn(pin, pins)

    def test_web_and_text(self):
        self.assertTrue((Path(__file__).parent / 'data' / 'cpu.js').is_file())
        page = cpu_html(True)
        self.assertIn("src='config.js'", page)
        self.assertIn("src='tex-svg-full.js'", page)
        self.assertIn('src="../cpu.js"', page)
        self.assertIn(r'\bmod 2^{4}', page)
        self.assertIn(r'\lor', page)
        self.assertEqual(page.count('<label for="type'), 6)
        with patch('cpu_fact.mathjax_head', return_value=''):
            for web in (True, False):
                page = cpu_html(False, web)
                self.assertNotIn(r'\(', page)
                self.assertIn('A = (14 + 2) mod 2^4', page)
                self.assertEqual(page.count('<table '), 10)
                if not web:
                    self.assertNotIn('<script', page)


if __name__ == '__main__':
    unittest.main()
