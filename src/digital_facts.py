"""Gemeinsame Ausgabe der Schaltzeichen, Wahrheitstabellen und Taktfolgen."""
from base64 import b64encode
from html import escape
from re import fullmatch
from typing import NamedTuple, Optional

from agent_0002_mathjax import WEB_SCROLLBAR_CSS


class DigitalFact(NamedTuple):
    kind: str
    title: str
    meaning: str
    svg: str
    headers: tuple
    rows: tuple
    example: str
    trace_headers: tuple
    trace: tuple
    selected: Optional[int] = None
    trace_selected: Optional[int] = None
    trace_label: str = 'Taktfolge'
    svg_height: int = 156
    equations: tuple = ()
    group_size: int = 0
    compact_truth: bool = False
    compact_trace: bool = False


def arithmetic_svg(title, symbol, width, a, b, incoming, outgoing, result, dark, *, serial=False, subtract=False):
    """Funktionssymbol für Addierer und Subtrahierer mit optionalem Speicher für den Übertrag."""
    operator, result_pin, in_pin, out_pin = ('−', 'D', 'Bin', 'Bout') if subtract else ('Σ', 'S', 'Cin', 'Cout')
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')

    def label(x, y, text, color=ink, size=13):
        return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                f'font-weight="{"bold" if color == signal else "normal"}">{escape(text)}</text>')

    def wire(path, color=ink):
        return f'<path d="{path}" stroke="{color}" stroke-width="1.8" fill="none"/>'

    parts = [f'<rect x="74" y="12" width="72" height="114" fill="none" stroke="{ink}" stroke-width="1.8"/>',
             label(110, 53, operator, size=23), label(110, 78, symbol),
             label(110, 101, f'{width} Bit', size=12)]
    for name, value, y in (('A', a, 34), ('B', b, 75)):
        parts.extend((label(27, y-3, name), label(27, y+12, format(value, f'0{width}b')),
                      wire(f'M51 {y} H74')))
    parts.extend((label(193, 42, result_pin, signal), label(193, 57, format(result, f'0{width}b'), signal),
                  wire('M146 45 H169', signal), label(193, 91, out_pin, signal),
                  label(193, 106, str(outgoing), signal), wire('M146 94 H169', signal)))
    if width > 1:
        for x, y in ((61, 34), (61, 75), (156, 45)):
            parts.extend((wire(f'M{x-3} {y+5} l6 -10'), label(x+6, y-6, str(width), size=11)))
    if serial:
        parts.extend((label(30, 108, f'{in_pin}={incoming}', size=12), wire('M49 113 H74 M49 113 V143 H78'),
                      wire('M158 94 V143 H142', signal),
                      f'<rect x="78" y="131" width="64" height="26" fill="none" stroke="{ink}" stroke-width="1.6"/>',
                      label(90, 148, 'Q'), label(130, 148, 'D'), wire('M104 157 l6 -7 6 7 M110 157 V169'),
                      label(110, 182, 'CLK', size=11)))
    elif incoming is not None:
        parts.extend((label(27, 117, f'{in_pin}={incoming}', size=12), wire('M51 113 H74')))
    if not serial:
        caption = f'{out_pin}={outgoing}, D={result:0{width}b}' if subtract else f'{outgoing} | {result:0{width}b}'
        parts.append(label(110, 155, caption, signal, 14 if subtract else 16))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="184" viewBox="0 0 220 184">'
            f'<title>{escape(title)}</title><g font-family="DejaVu Sans, Arial, sans-serif" '
            f'text-anchor="middle">{"".join(parts)}</g></svg>')


def digital_facts_html(page_title, notes, facts, dark, web, scripts, *, extra_head=''):
    def formula(value):
        if not scripts:
            return escape(value)
        special = {'↑': r'\uparrow', '–': '-', '*': r'\ast', 'P₀': 'P_0',
                   '¬dabc': r'\overline{d}abc', 'Q⁺': 'Q^{+}', 'SO⁺': r'\mathrm{SO}^{+}',
                   '≥ 2 Einsen': r'\geq 2\ \text{Einsen}',
                   'F = √A': r'F = \sqrt{A}', 'F = A ÷ B': r'F = A \div B'}
        if value in special:
            tex = special[value]
        elif ' mod 2^' in value:
            expression, width = value.split(' mod 2^')
            tex = expression.replace('×', r'\times ') + r' \bmod 2^{' + width + '}'
        elif '×' in value:
            tex = value.replace('×', r'\times ')
        elif any(op in value for op in ('Cin', 'Cout', 'Bin', 'Bout', '⊕', '∧', '∨', '¬')):
            tex = (value.replace('Cin', r'C_{\mathrm{in}}').replace('Cout', r'C_{\mathrm{out}}')
                   .replace('Bin', r'B_{\mathrm{in}}').replace('Bout', r'B_{\mathrm{out}}')
                   .replace('¬', r'\neg ')
                   .replace('⊕', r'\oplus ').replace('∧', r'\land ').replace('∨', r'\lor '))
        elif value.startswith(('Y', 'D')) and '…' in value:
            first, last = value.split('…')
            tex = first[0] + '_{' + first[1:] + r'}\ldots ' + last[0] + '_{' + last[1:] + '}'
        elif fullmatch(r'D[0-9]+(?:,D[0-9]+)+', value):
            tex = r',\,'.join('D_{' + pin[1:] + '}' for pin in value.split(','))
        elif '*' in value and set(value) <= set('01*'):
            tex = value.replace('*', r'{\ast}')
        elif value.startswith(('D', 'S', 'Y')) and value[1:].isdigit():
            tex = value[0] + '_{' + value[1:] + '}'
        elif value.isupper() or '=' in value:
            tex = r'\mathrm{' + value.replace(', ', r',\,') + '}'
        else:
            tex = value
        return r'\(' + escape(tex) + r'\)'

    def table(headers, rows, label, selected, compact=False):
        head = ''.join(f'<th scope="col">{formula(h)}</th>' if h not in ('Takt', 'Eingang', 'Wert', 'Aktiv', 'Segmente', 'Bit', 'Rechnung', 'Binär', 'Teil', 'Summe', 'Paar')
                       else f'<th scope="col">{h}</th>' for h in headers)
        body = []
        # Kompakte oder interaktive Werte als Text statt einzelner SVGs ausgeben.
        cell = escape if compact else formula
        for i, row in enumerate(rows):
            cells = ''.join(f'<td>{cell(value)}</td>' for value in row)
            mark = ' class="selected"' if i == selected else ''
            body.append(f'<tr{mark}>{cells}</tr>')
        return (f'<table aria-label="{escape(label)}" cellspacing="0" cellpadding="4">'
                f'<thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table>')

    def truth_table(fact, index):
        label = 'Wahrheitstabelle ' + fact.kind
        size = fact.group_size
        if not size or not web:
            return table(fact.headers, fact.rows, label, fact.selected, compact=fact.compact_truth)
        name = f'factor{index}'
        axis = escape(fact.headers[0])
        selected = fact.selected if fact.selected is not None else 0
        parts = [f'<div class="choices" role="group" aria-label="{axis} auswählen">',
                 f'<span>{axis} wählen · Beispiel {escape(fact.rows[selected][0])}</span>']
        for start in range(0, len(fact.rows), size):
            rows = fact.rows[start:start+size]
            value = escape(rows[0][0])
            key = f'{name}-{start}'
            checked = ' checked' if start <= selected < start + size else ''
            parts.append(f'<input type="radio" name="{name}" id="{key}"{checked}>'
                         f'<label for="{key}">{value}</label>')
            parts.append(table(fact.headers, rows, f'{label} für {axis} = {value}',
                               selected - start, compact=True))
        return ''.join(parts) + '</div>'

    def entry(fact, index):
        image = b64encode(fact.svg.encode('utf-8')).decode('ascii')
        title = fact.title
        truth = truth_table(fact, index)
        selected = len(fact.trace) - 1 if fact.trace_selected is None else fact.trace_selected
        example = table(fact.trace_headers, fact.trace, fact.trace_label + ' ' + fact.kind, selected,
                        compact=fact.compact_trace)
        equations = ''
        if fact.equations:
            lines = '<br>'.join(formula(eq) for eq in fact.equations)
            equations = f'<div class="equation" style="text-align:center;font-size:15px;line-height:1.8">{lines}</div>'
        return (f'<article><h2>{escape(title)}</h2><p>{escape(fact.meaning)}</p>'
                f'<div class="layout"><div class="diagram"><h3>Schaltzeichen</h3>'
                f'<img alt="{escape(title)}" width="220" height="{fact.svg_height}" '
                f'src="data:image/svg+xml;base64,{image}">{equations}</div>'
                f'<div class="truth"><h3>Wahrheitstabelle</h3>{truth}</div>'
                f'<div class="trace"><h3>Beispiel</h3><p>{escape(fact.example)}</p>'
                f'{example}</div></div></article>')

    controls, rules = [], []
    if web:
        for i, label in enumerate(['Alle'] + [fact.kind for fact in facts]):
            checked = ' checked' if i == 0 else ''
            controls.append(f'<input type="radio" name="type" id="type{i}"{checked}>'
                            f'<label for="type{i}">{label}</label>')
            if i:
                rules.append(f'#type{i}:checked ~ section:not(#group{i}) {{ display: none; }}')
    if web and any(fact.group_size for fact in facts):
        rules.append("""
.choices { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); }
.choices span, .choices table { grid-column: 1 / -1; }
.choices span { font-size: 13px; margin-bottom: 5px; }
.choices label { text-align: center; padding: 3px 0; font: 13px/1.4 monospace; }
.choices table { display: none; order: 1; margin-top: 8px; }
.choices input:checked + label + table { display: table; }
.choices td { font-family: monospace; }
""")
    sections = ''.join(f'<section id="group{i}">{entry(fact, i)}</section>'
                       for i, fact in enumerate(facts, 1))
    bg, ink, accent, line, panel, selected = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b', '#304968') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0', '#f4dfae')
    )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{escape(page_title)}</title>{scripts}{extra_head}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 16px; background: {bg}; color: {ink};
       font: 16px/1.45 "Segoe UI", Arial, sans-serif; overflow-wrap: anywhere; }}
main {{ max-width: 1080px; margin: auto; }}
h1 {{ text-align: center; margin: 0 0 8px; font: bold clamp(22px, 4vw, 36px) Georgia, serif; }}
h2 {{ margin: 0; font-size: 19px; }}
h3 {{ color: {accent}; margin: 0 0 7px; font-size: 16px; }}
p {{ margin: 6px 0 12px; }}
.note {{ font-size: 14px; margin: 6px auto 10px; max-width: 900px; }}
input {{ position: absolute; width: 1px; height: 1px; opacity: 0; }}
label {{ display: inline-block; cursor: pointer; color: {ink}; padding: 5px 9px;
         font-size: 14px; border-bottom: 2px solid {line}; }}
label:hover, input:checked + label {{ color: {accent}; background: {panel}; border-color: {accent}; }}
input:focus + label {{ outline: 1px dotted {accent}; outline-offset: -2px; }}
{''.join(rules)}
article {{ padding: 18px 0; border-bottom: 1px solid {line}; }}
.layout {{ display: grid; grid-template-columns: 220px minmax(225px, 30%) minmax(0, 1fr);
           gap: 20px; align-items: start; }}
img {{ display: block; max-width: 100%; height: auto; margin: auto; }}
.trace p {{ font-size: 15px; margin: 0 0 10px; }}
table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ text-align: center; padding: 4px; border-bottom: 1px solid {line}; }}
th {{ background: {panel}; }}
th:last-child, td:last-child {{ border-left: 1px solid {line}; color: {accent}; }}
.selected {{ background: {selected}; box-shadow: inset 3px 0 {accent}; }}
@media (max-width: 820px) {{
  .layout {{ grid-template-columns: minmax(0, 1fr) minmax(215px, 50%); gap: 16px; }}
  .trace {{ grid-column: 1 / -1; }}
}}
@media (max-width: 490px) {{
  body {{ padding: 10px; font-size: 15px; }}
  .layout {{ grid-template-columns: minmax(0, 1fr); }}
  th, td {{ padding: 4px 2px; }}
  table {{ font-size: clamp(12px, 4vw, 14px); }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{escape(page_title)}</h1>
{notes(formula)}
{''.join(controls)}{sections}</main></body></html>"""
