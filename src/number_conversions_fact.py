"""Rechenwege für alle Basen der Tafel „Zahlensysteme“."""
from html import escape

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from number_systems_fact import SYSTEM_GROUPS


SYSTEMS = tuple(row for _, group in SYSTEM_GROUPS for row in group)
TITLE = 'Umrechnung von Zahlensystemen'
_SUPER = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


def place_rows(system):
    """Ziffer, Exponent und Beitrag zur Summe, auch bei Ziffer 0."""
    digits = system.digits
    for i, digit in enumerate(digits):
        exponent = len(digits) - i - 1
        yield digit, exponent, digit * system.base ** exponent


def division_rows(system):
    """Die Reste entstehen von der niederwertigsten Stelle an."""
    n = sum(value for _, _, value in place_rows(system))
    while n:
        quotient, remainder = divmod(n, system.base)
        yield n, quotient, remainder
        n = quotient


def _panel(system, to_decimal, formula):
    base = system.base
    decimal = next(s for s in SYSTEMS if s.base == 10)
    source, target = (system, decimal) if to_decimal else (decimal, system)
    direction = 'from' if to_decimal else 'to'
    rows = []
    if to_decimal:
        intro = ('Beginne rechts mit dem Exponenten 0. Multipliziere jede Ziffer mit der '
                 'passenden Potenz der Basis und addiere die Beiträge.')
        headers = ('Ziffer', 'Ziffer × Stellenwert', 'Beitrag')
        for digit, exponent, value in place_rows(system):
            power = str(exponent).translate(_SUPER)
            product = formula(f'{digit} · {base}{power}', rf'{digit}\cdot {base}^{{{exponent}}}')
            symbol = formula('A', r'\mathrm{A}') if digit == 10 and base != 60 else formula(str(digit))
            rows.append((symbol, product, formula(str(value))))
        outcome = 'Summe der Beiträge'
        result = formula(system.example, system.example_tex)
    else:
        intro = (f'Teile durch {base} und notiere den Rest. Teile den ganzzahligen Quotienten '
                 'weiter, bis er 0 ist. Lies die Reste von unten nach oben.')
        headers = ('Division', 'Quotient', 'Rest ↑')
        for n, quotient, remainder in division_rows(system):
            division = formula(f'{n} : {base}', rf'{n}\mathbin{{:}}{base}')
            rest = (formula('10 → A', r'10\to\mathrm{A}') if remainder == 10 and base != 60
                    else formula(str(remainder)))
            rows.append((division, formula(str(quotient)), rest))
        outcome = 'Reste von unten nach oben'
        result = formula(*system.numeral)
    if base in (12, 16, 20):
        intro += ' Für die Werte ab 10 stehen Buchstaben. A bedeutet 10.'
    elif base == 60:
        intro += ' Der Doppelpunkt in der Zahl trennt die Sechziger von den Einern.'
    head = ''.join(f'<th scope="col">{h}</th>' for h in headers)
    body = ''.join('<tr>' + ''.join('<td>' + cell + '</td>' for cell in row) + '</tr>'
                   for row in rows)
    return (f'<section data-{direction}="{base}"><h2>{escape(source.name)} → {escape(target.name)}</h2>'
            f'<p class="identity">{source.numeral[0]} = {target.numeral[0]}</p>'
            f'<p>{escape(intro)}</p><table cellpadding="5" cellspacing="0"><thead><tr>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table><p class="result">{outcome}<br>{result}</p></section>')


def _selector(key, label, default):
    options = ''.join(f'<option value="{s.base}"{" selected" if s.base == default else ""}>'
                      f'{escape(s.name)} ({s.base})</option>' for s in SYSTEMS)
    return f'<label>{label}<select id="{key}">{options}</select></label>'


def number_conversions_html(dark, web=True):
    mathjax = mathjax_head() if web else ''
    scripts = mathjax

    def formula(plain, tex=None):
        if not mathjax:
            return escape(plain)
        return r'\(' + escape(tex if tex is not None else plain) + r'\)'

    controls = ''
    if web:
        scripts += '<script defer src="../number_conversions.js"></script>'
        numbers = ''.join(f'<span data-base="{s.base}">{formula(*s.numeral)}</span>' for s in SYSTEMS)
        controls = ('<div id="controls" hidden><div class="picker">'
                    + _selector('source', 'Von', 10)
                    + '<button id="swap" title="Richtung tauschen" aria-label="Richtung tauschen">⇄</button>'
                    + _selector('target', 'Nach', 2)
                    + '</div><div class="equation" aria-live="polite">'
                    + f'<span id="left">{numbers}</span> = <span id="right">{numbers}</span></div></div>')
    # Ohne JavaScript oder in QTextBrowser bleiben alle 24 Teilrechnungen lesbar.
    sections = ''.join(_panel(s, to_decimal, formula)
                       for to_decimal in (True, False) for s in SYSTEMS if s.base != 10)
    bg, ink, accent, line, panel = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0')
    )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{TITLE}</title>{scripts}
<style>
* {{ box-sizing: border-box; }}
[hidden] {{ display: none !important; }}
body {{ margin: 0; padding: 14px; background: {bg}; color: {ink};
        font: 16px/1.45 "Segoe UI", Arial, sans-serif; }}
main {{ max-width: 930px; margin: auto; }}
h1, h2 {{ font-family: Georgia, "Times New Roman", serif; }}
h1 {{ text-align: center; margin: 0; font-size: clamp(23px, 4vw, 36px); }}
h2 {{ color: {accent}; font-size: 23px; margin: 18px 0 6px; }}
p {{ margin: 6px 0 12px; }}
.note {{ text-align: center; font-size: 14px; }}
.picker {{ display: grid; grid-template-columns: 1fr 44px 1fr; gap: 12px; align-items: end; }}
label {{ min-width: 0; font-size: 14px; }}
select, button {{ display: block; width: 100%; height: 39px; color: {ink}; background: {panel};
    border: 1px solid {line}; font: 16px "Segoe UI", Arial, sans-serif; padding: 0 7px; cursor: pointer; }}
button {{ font-size: 24px; color: {accent}; }}
select:focus, button:focus, button:hover {{ outline: 1px solid {accent}; }}
.equation {{ padding: 16px 0 12px; color: {accent}; text-align: center;
             font-size: clamp(17px, 3.6vw, 26px); border-bottom: 1px solid {line}; }}
#controls:not([hidden]) ~ section .identity {{ display: none; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ border-bottom: 1px solid {line}; padding: 6px; text-align: center; }}
th {{ font-size: 14px; background: {panel}; }}
td:last-child {{ color: {accent}; background: {panel}; }}
.result {{ text-align: center; margin: 12px 0 18px; font-size: 15px; line-height: 1.8; }}
.result mjx-container {{ color: {accent}; font-size: 125% !important; }}
@media (max-width: 570px) {{
  body {{ padding: 10px; font-size: 15px; }}
  .picker {{ grid-template-columns: minmax(0, 1fr) 40px; gap: 6px; }}
  button {{ grid-row: 1 / 3; grid-column: 2; align-self: center; transform: rotate(90deg); }}
  select {{ font-size: 14px; }}
  h2 {{ font-size: 20px; }}
  th, td {{ padding: 5px 2px; }}
  th {{ font-size: 13px; }}
  .result mjx-container {{ font-size: 108% !important; }}
}}
@media (max-width: 325px) {{
  .picker {{ display: block; }}
  button {{ width: 36px; height: 36px; margin: 6px auto -13px; }}
  h1 {{ font-size: 21px; }}
  h2 {{ font-size: 19px; }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{TITLE}</h1>
<p class="note">Beispiel mit dem Dezimalwert 90. Die tiefgestellte Zahl gibt die Basis an.</p>
{controls}{sections}</main></body></html>"""
