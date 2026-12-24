"""Logikgatter mit rechteckigen IEC-Schaltzeichen im Mathematik-Dock."""
from base64 import b64encode
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from truth_tables_fact import TABLE_GROUPS, TruthTable, logic_formula, truth_table_markup


class Gate(NamedTuple):
    symbol: str
    inverted: bool
    table: TruthTable


_FUNCTIONS = {(len(t.inputs), t.expression): t for _, group in TABLE_GROUPS for t in group}


def _pair(symbol, inputs, positive, negative):
    """Beide Gatter eines Paares erhalten dieselben Eingangssignale."""
    gates = []
    for inverted, (expression, name, example) in ((False, positive), (True, negative)):
        table = _FUNCTIONS[len(inputs), expression]
        gates.append(Gate(symbol, inverted, table._replace(
            name=name, inputs=inputs, example=example)))
    return tuple(gates)


GATE_PAIRS = (
    ('UND / NAND', _pair('&', (1, 0),
        ('A ∧ B', 'UND (AND)',
         'Taster A ist gedrückt, Taster B ist frei. Die Lampe für „beide gedrückt“ bleibt aus.'),
        ('¬(A ∧ B)', 'NICHT-UND (NAND)',
         'Taster A ist gedrückt, Taster B ist frei. Die Lampe für „mindestens ein Taster frei“ leuchtet.'))),
    ('ODER / NOR', _pair('≥1', (0, 1),
        ('A ∨ B', 'ODER (OR)',
         'Die Tür ist zu (A = 0), das Fenster ist offen (B = 1). Die Anzeige „offen“ leuchtet.'),
        ('¬(A ∨ B)', 'NICHT-ODER (NOR)',
         'Die Tür ist zu (A = 0), das Fenster ist offen (B = 1). Die Anzeige „alles geschlossen“ bleibt aus.'))),
    ('XOR / XNOR', _pair('=1', (1, 1),
        ('A ⊕ B', 'Exklusiv-ODER (XOR)',
         'Gesendetes Bit A und empfangenes Bit B sind beide 1. Der Vergleich meldet keinen Unterschied.'),
        ('A ↔ B', 'Äquivalenz (XNOR)',
         'Gesendetes Bit A und empfangenes Bit B sind beide 1. Die Anzeige „gleich“ leuchtet.'))),
    ('Puffer / NICHT', _pair('1', (0,),
        ('A', 'Puffer (BUF)',
         'Der Sensor meldet keine Bewegung. Der Puffer gibt die 0 an den nächsten Eingang weiter.'),
        ('¬A', 'NICHT (NOT) · Inverter',
         'Der Sensor meldet keine Bewegung. Der Inverter schaltet die Anzeige „Ruhe“ ein.'))),
)


def gate_svg(gate, dark):
    """Zeichnet die Signalwerte der jeweils hervorgehobenen Tabellenzeile."""
    ink, accent = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')
    table = gate.table
    ys = (54,) if len(table.inputs) == 1 else (34, 74)
    y_out = int(table.evaluate(*table.inputs))
    inputs = ''.join(
        f'<text x="21" y="{y + 5}">{name}={bit}</text>'
        f'<path stroke="{ink}" d="M43 {y} H73"/>'
        for name, bit, y in zip('AB', table.inputs, ys))
    bubble = '<circle cx="153" cy="54" r="6"/>' if gate.inverted else ''
    start = 159 if gate.inverted else 147
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="108" viewBox="0 0 220 108">'
            f'<title>{escape(table.name)}</title>'
            f'<g font-family="DejaVu Sans, Arial, sans-serif" font-size="16" text-anchor="middle" '
            f'fill="{ink}" stroke-width="2">{inputs}'
            f'<g stroke="{ink}" fill="none"><rect x="73" y="12" width="74" height="84"/>{bubble}</g>'
            f'<text x="110" y="62" font-size="24">{escape(gate.symbol)}</text>'
            f'<path stroke="{accent}" d="M{start} 54 H177"/>'
            f'<text x="199" y="59" fill="{accent}">Y={y_out}</text></g></svg>')


def logic_gates_html(dark, web=True, *, extra_sections=None):
    scripts = mathjax_head() if web else ''

    def formula(text):
        return logic_formula(text, scripts)

    def entry(gate):
        t = gate.table
        image = b64encode(gate_svg(gate, dark).encode('utf-8')).decode('ascii')
        alt = 'Schaltzeichen ' + gate.symbol + (' mit Negationskreis' if gate.inverted else '')
        return (f'<article><div class="explanation"><h2>{escape(t.name)}</h2>'
                f'<p>{escape(t.meaning)}</p><p><strong>Beispiel</strong> · {escape(t.example)}</p>'
                f'<div class="calculation">{formula(t.calculation)}</div></div>'
                f'<div class="diagram"><img alt="{escape(alt)}" width="220" height="108" '
                f'src="data:image/svg+xml;base64,{image}">'
                f'<div class="rule">{formula("Y = " + t.expression)}</div></div>'
                f'{truth_table_markup(t, formula)}</article>')

    groups = [(name, ''.join(map(entry, pair))) for name, pair in GATE_PAIRS]
    if extra_sections:
        groups.extend(extra_sections(bool(scripts)))
    controls, rules, sections = [], [], []
    if web:
        for i, label in enumerate(['Alle'] + [name for name, _ in groups]):
            checked = ' checked' if i == 0 else ''
            controls.append(f'<input type="radio" name="pair" id="pair{i}"{checked}>'
                            f'<label for="pair{i}">{escape(label)}</label>')
            if i:
                rules.append(f'#pair{i}:checked ~ section:not(#group{i}) {{ display: none; }}')
    for i, (_, articles) in enumerate(groups, 1):
        sections.append(f'<section id="group{i}">' + articles + '</section>')

    legend = ('A, B und C sind Eingänge, E ist die Freigabe. Y ist der Ausgang. Z steht für hochohmig.'
              if extra_sections else 'A und B sind Eingänge, Y ist der Ausgang.')
    bg, ink, accent, line, panel, selected = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b', '#304968') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0', '#f4dfae')
    )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Logikgatter</title>{scripts}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 16px; background: {bg}; color: {ink};
       font: 16px/1.45 "Segoe UI", Arial, sans-serif; overflow-wrap: anywhere; }}
main {{ max-width: 1030px; margin: auto; }}
h1 {{ text-align: center; margin: 0 0 8px; font: bold clamp(22px, 4vw, 36px) Georgia, serif; }}
h2 {{ margin: 0; font-size: 19px; }}
p {{ margin: 7px 0; }}
.note {{ text-align: center; font-size: 14px; margin: 0 auto 12px; max-width: 650px; }}
input {{ position: absolute; width: 1px; height: 1px; opacity: 0; }}
label {{ display: inline-block; cursor: pointer; color: {ink}; padding: 5px 9px;
         font-size: 14px; border-bottom: 2px solid {line}; }}
label:hover, input:checked + label {{ color: {accent}; background: {panel}; border-color: {accent}; }}
input:focus + label {{ outline: 1px dotted {accent}; outline-offset: -2px; }}
{''.join(rules)}
article {{ display: grid; grid-template-columns: minmax(0, 1fr) 220px minmax(140px, 23%);
           gap: 20px; align-items: center; border-bottom: 1px solid {line}; padding: 18px 0; }}
.diagram {{ text-align: center; }}
.rule, .calculation {{ overflow-x: auto; }}
.rule mjx-container[display="true"], .calculation mjx-container[display="true"] {{ min-width: max-content; }}
img {{ display: block; max-width: 100%; height: auto; margin: auto; }}
.rule {{ margin-top: 6px; font-size: 18px; }}
.rule, .calculation, strong, td:last-child, th:last-child {{ color: {accent}; }}
table {{ border-collapse: collapse; table-layout: fixed; width: 100%; }}
th, td {{ text-align: center; padding: 5px; border-bottom: 1px solid {line}; }}
th {{ background: {panel}; }}
th:last-child, td:last-child {{ border-left: 1px solid {line}; }}
.selected {{ background: {selected}; box-shadow: inset 3px 0 {accent}; }}
@media (max-width: 735px) {{
  body {{ padding: 10px; font-size: 15px; }}
  article {{ grid-template-columns: minmax(0, 1fr) 42%; gap: 12px; }}
  .explanation {{ grid-column: 1 / -1; }}
}}
@media (max-width: 415px) {{
  article {{ grid-template-columns: minmax(0, 1fr); }}
  .calculation {{ font-size: clamp(13px, 4vw, 15px); }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>Logikgatter</h1>
<p class="note">{legend} 0 bedeutet falsch, 1 bedeutet wahr.
Der kleine Kreis am Ausgang eines IEC-Schaltzeichens kehrt den Wert um.
Die markierte Zeile zeigt die Werte aus dem Beispiel.</p>
{''.join(controls)}{''.join(sections)}</main></body></html>"""
