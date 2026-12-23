"""Wahrheitstabellen für ein und zwei Eingänge im Mathematik-Dock."""
from html import escape
from itertools import product
from typing import Callable, NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


_TEX = str.maketrans({'∧': r'\land ', '∨': r'\lor ', '¬': r'\neg ',
                      '⊕': r'\oplus ', '↔': r'\leftrightarrow ', '→': r'\to '})


class TruthTable(NamedTuple):
    name: str
    expression: str
    evaluate: Callable[..., int]
    meaning: str
    inputs: tuple
    example: str

    @property
    def rows(self):
        return tuple((*bits, int(self.evaluate(*bits)))
                     for bits in product((0, 1), repeat=len(self.inputs)))

    @property
    def calculation(self):
        args = ', '.join(map(str, self.inputs))
        result = int(self.evaluate(*self.inputs))
        values = self.expression.replace('A', str(self.inputs[0]))
        if len(self.inputs) == 2:
            values = values.replace('B', str(self.inputs[1]))
        step = '' if values == str(result) else f' = {values}'
        return f'Y({args}){step} = {result}'


TABLE_GROUPS = (
    ('Grundverknüpfungen', (
        TruthTable('UND (AND)', 'A ∧ B', lambda a, b: a and b,
                   'Beide Eingänge müssen 1 sein, damit der Ausgang 1 wird.',
                   (1, 0), 'Der Startknopf ist gedrückt (A), aber die Freigabe fehlt (B). Der Motor bleibt aus.'),
        TruthTable('ODER (OR)', 'A ∨ B', lambda a, b: a or b,
                   'Mindestens ein Eingang muss 1 sein. Auch zwei Einsen ergeben 1.',
                   (1, 1), 'Beide Klingeltaster A und B sind gedrückt. Die Klingel läutet.'),
        TruthTable('NICHT (NOT)', '¬A', lambda a: not a,
                   'Kehrt den Wahrheitswert um. Aus 0 wird 1 und aus 1 wird 0.',
                   (0,), 'Der Sensor meldet kein Tageslicht (A). Die Nachtleuchte geht an.'),
        TruthTable('Identität', 'A', lambda a: a,
                   'Der Ausgang übernimmt den Eingang unverändert.',
                   (1,), 'Der Schalter A ist eingeschaltet. Die Kontrollleuchte leuchtet.'),
    )),
    ('Weitere Gatter', (
        TruthTable('Exklusiv-ODER (XOR)', 'A ⊕ B', lambda a, b: a != b,
                   'Genau einer der beiden Eingänge ist 1. Gleiche Werte ergeben 0.',
                   (0, 1), 'Bei einem Bitvergleich unterscheiden sich Original A und Kopie B. Die Fehleranzeige leuchtet.'),
        TruthTable('Äquivalenz (XNOR)', 'A ↔ B', lambda a, b: a == b,
                   'Der Ausgang ist 1, wenn beide Eingänge übereinstimmen.',
                   (0, 0), 'Sollwert A und Istwert B sind beide 0. Der Vergleich meldet Übereinstimmung.'),
        TruthTable('NICHT-UND (NAND)', '¬(A ∧ B)', lambda a, b: not (a and b),
                   'Verneint das UND-Ergebnis. Nur bei zwei Einsen ist der Ausgang 0.',
                   (1, 1), 'Beide Prüfungen A und B sind bestanden. Die Warnlampe erlischt.'),
        TruthTable('NICHT-ODER (NOR)', '¬(A ∨ B)', lambda a, b: not (a or b),
                   'Verneint das ODER-Ergebnis. Der Ausgang ist nur bei zwei Nullen 1.',
                   (0, 0), 'Weder Kanal A noch Kanal B ist belegt. Die Anzeige meldet „frei“.'),
    )),
    ('Implikation und Ausschluss', (
        TruthTable('Implikation', 'A → B', lambda a, b: not a or b,
                   '„Wenn A, dann B“ ist nur falsch, wenn A wahr und B falsch ist.',
                   (1, 0), 'Bei Regen (A) soll der Schirm offen sein (B). Es regnet, aber der Schirm ist zu. Die Regel ist verletzt.'),
        TruthTable('Umgekehrte Implikation', 'B → A', lambda a, b: not b or a,
                   '„Wenn B, dann A“ verlangt A nur dann, wenn B wahr ist.',
                   (1, 0), 'Ein laufender Motor (B) erfordert Strom (A). Strom liegt an, der Motor steht. Die Regel ist erfüllt.'),
        TruthTable('A ohne B', 'A ∧ ¬B', lambda a, b: a and not b,
                   'A muss wahr und B muss falsch sein.',
                   (1, 0), 'Eine Nachricht ist eingetroffen (A) und wurde noch nicht gelesen (B). Sie erscheint als ungelesen.'),
        TruthTable('B ohne A', 'B ∧ ¬A', lambda a, b: b and not a,
                   'B muss wahr und A muss falsch sein.',
                   (1, 1), 'Die Tastensperre ist aktiv (A) und eine Taste ist gedrückt (B). Die Eingabe wird unterdrückt.'),
    )),
    ('Einzeleingänge und Konstanten', (
        TruthTable('Projektion auf A', 'A', lambda a, b: a,
                   'Nur A bestimmt den Ausgang. B hat keinen Einfluss.',
                   (0, 1), 'Die Anzeige liest nur Schalter A. Obwohl B eingeschaltet ist, bleibt sie dunkel.'),
        TruthTable('Projektion auf B', 'B', lambda a, b: b,
                   'Nur B bestimmt den Ausgang. A hat keinen Einfluss.',
                   (0, 1), 'Die Anzeige liest nur Schalter B. Sie leuchtet, obwohl A ausgeschaltet ist.'),
        TruthTable('Negation von A', '¬A', lambda a, b: not a,
                   'Der Ausgang zeigt das Gegenteil von A, unabhängig von B.',
                   (1, 0), 'Die Warnlampe überwacht nur die Stromversorgung A. Sie ist vorhanden, also bleibt die Lampe aus.'),
        TruthTable('Negation von B', '¬B', lambda a, b: not b,
                   'Der Ausgang zeigt das Gegenteil von B, unabhängig von A.',
                   (1, 0), 'Die Anzeige „frei“ überwacht nur die Belegung von Platz B. B ist frei, obwohl A belegt ist.'),
        TruthTable('Konstant falsch', '0', lambda a, b: 0,
                   'Der Ausgang bleibt bei jeder Eingabekombination 0.',
                   (1, 1), 'Ein fest auf 0 gesetzter Ausgang bleibt aus, auch wenn beide Taster gedrückt sind.'),
        TruthTable('Konstant wahr', '1', lambda a, b: 1,
                   'Der Ausgang bleibt bei jeder Eingabekombination 1.',
                   (0, 0), 'Ein fest auf 1 gesetzter Ausgang bleibt an, auch wenn kein Taster gedrückt ist.'),
    )),
)


def logic_formula(text, mathjax):
    if not mathjax:
        return escape(text)
    return r'\(' + escape(text.translate(_TEX)) + r'\)'


def truth_table_markup(table, formula):
    headers = ('A', 'B', 'Y') if len(table.inputs) == 2 else ('A', 'Y')
    head = ''.join(f'<th scope="col">{formula(h)}</th>' for h in headers)
    rows = []
    for row in table.rows:
        mark = ' class="selected"' if row[:-1] == table.inputs else ''
        cells = ''.join(f'<td>{formula(str(value))}</td>' for value in row)
        rows.append(f'<tr{mark}>{cells}</tr>')
    return (f'<table aria-label="{escape(table.name)}" cellspacing="0" cellpadding="5">'
            f'<thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>')


def truth_tables_html(dark, web=True):
    scripts = mathjax_head() if web else ''

    def formula(text):
        return logic_formula(text, scripts)

    def entry(table):
        return (f'<article><div><h3>{escape(table.name)}</h3>'
                f'<div class="rule">{formula("Y = " + table.expression)}</div>'
                f'<p>{escape(table.meaning)}</p><p><strong>Beispiel</strong> · {escape(table.example)}</p>'
                f'<div class="calculation">{formula(table.calculation)}</div></div>'
                f'{truth_table_markup(table, formula)}</article>')

    controls, rules, sections = [], [], []
    if web:
        for i, label in enumerate(['Alle'] + [name for name, _ in TABLE_GROUPS]):
            checked = ' checked' if i == 0 else ''
            controls.append(f'<input type="radio" name="topic" id="topic{i}"{checked}>'
                            f'<label for="topic{i}">{escape(label)}</label>')
            if i:
                rules.append(f'#topic{i}:checked ~ section:not(#group{i}) {{ display: none; }}')
    for i, (name, tables) in enumerate(TABLE_GROUPS, 1):
        content = ''.join(entry(table) for table in tables)
        sections.append(f'<section id="group{i}"><h2>{escape(name)}</h2>{content}</section>')

    bg, ink, accent, line, panel, selected = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b', '#304968') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0', '#f4dfae')
    )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Wahrheitstabellen</title>{scripts}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 16px; background: {bg}; color: {ink};
       font: 16px/1.45 "Segoe UI", Arial, sans-serif; overflow-wrap: anywhere; }}
main {{ max-width: 1000px; margin: auto; }}
h1, h2 {{ font-family: Georgia, "Times New Roman", serif; }}
h1 {{ text-align: center; margin: 0 0 10px; font-size: clamp(22px, 4vw, 36px); }}
h2 {{ color: {accent}; font-size: 24px; margin: 20px 0 0; }}
h3 {{ font-size: 18px; margin: 0; }}
p {{ margin: 7px 0; }}
.note {{ text-align: center; font-size: 14px; margin: 0 0 12px; }}
input {{ position: absolute; width: 1px; height: 1px; opacity: 0; }}
label {{ display: inline-block; max-width: 100%; cursor: pointer; color: {ink}; padding: 5px 9px;
         font-size: 14px; border-bottom: 2px solid {line}; }}
label:hover, input:checked + label {{ color: {accent}; background: {panel}; border-color: {accent}; }}
input:focus + label {{ outline: 1px dotted {accent}; outline-offset: -2px; }}
{''.join(rules)}
article {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(165px, 32%);
           gap: 24px; align-items: center; border-bottom: 1px solid {line}; padding: 16px 0; }}
.rule {{ margin: 4px 0; font-size: 18px; }}
.rule, .calculation, strong, td:last-child, th:last-child {{ color: {accent}; }}
table {{ border-collapse: collapse; table-layout: fixed; width: 100%; }}
th, td {{ text-align: center; padding: 5px; border-bottom: 1px solid {line}; }}
th {{ background: {panel}; }}
th:last-child, td:last-child {{ border-left: 1px solid {line}; }}
.selected {{ background: {selected}; box-shadow: inset 3px 0 {accent}; }}
@media (max-width: 575px) {{
  body {{ padding: 10px; font-size: 15px; }}
  article {{ grid-template-columns: 1fr; gap: 12px; }}
  h2 {{ font-size: 21px; }}
  .calculation {{ font-size: clamp(13px, 4vw, 15px); }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>Wahrheitstabellen</h1>
<p class="note">0 bedeutet falsch, 1 bedeutet wahr. Y ist der Ausgang. Die markierte Zeile zeigt das Beispiel.</p>
{''.join(controls)}{''.join(sections)}</main></body></html>"""
