"""Schriftliche Grundrechenarten für die 13 Stellenwertsysteme im Faktenbaum."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from number_systems_fact import SYSTEM_GROUPS


SYSTEMS = tuple(s for _, group in SYSTEM_GROUPS for s in group)
TITLE = 'Rechnen mit Zahlensystemen'
OPERATIONS = ('Addition', 'Subtraktion', 'Multiplikation', 'Division')
_SUBSCRIPT = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')


def digits(n, base):
    """Ziffern einer nichtnegativen Zahl von links nach rechts."""
    if n < 0 or base < 2:
        raise ValueError('Ungültiger Wert oder ungültige Basis')
    result = []
    while n:
        n, digit = divmod(n, base)
        result.append(digit)
    return tuple(reversed(result)) or (0,)


def symbol(digit, base):
    return str(digit) if base == 60 else '0123456789ABCDEFGHIJ'[digit]


def numeral(n, base):
    text = (':' if base == 60 else '').join(symbol(d, base) for d in digits(n, base))
    tex = text.replace(':', '{:}') if base == 60 else r'\mathrm{' + text + '}'
    return text + str(base).translate(_SUBSCRIPT), tex + '_{' + str(base) + '}'


class Column(NamedTuple):
    calculation: str
    digit: int
    carry: int


def columns(a, b, base, subtract=False):
    """Addition oder Subtraktion ab der Einerstelle, einschließlich letztem Übertrag."""
    if subtract and a < b:
        raise ValueError('Die Beispiele verwenden nichtnegative Differenzen.')
    carry = 0
    while a or b or carry:
        a, x = divmod(a, base)
        b, y = divmod(b, base)
        if subtract:
            value = x - y - carry
            expr = f'{x} − {y}' + (' − 1' if carry else '')
            carry = int(value < 0)
            if carry:
                value += base
                expr = f'{base} + ' + expr
            digit = value
        else:
            value = x + y + carry
            expr = f'{x} + {y}' + (' + 1' if carry else '')
            carry, digit = divmod(value, base)
        yield Column(f'{expr} = {value}', digit, carry)


def products(a, b, base):
    """Teilprodukte mit Überträgen und Stellenverschiebung."""
    for shift, factor in enumerate(reversed(digits(b, base))):
        work = []
        carry = 0
        for d in reversed(digits(a, base)):
            value = d * factor + carry
            expr = f'{d} · {factor}' + (f' + {carry}' if carry else '')
            carry, digit = divmod(value, base)
            work.append(Column(f'{expr} = {value}', digit, carry))
        if carry:
            work.append(Column(f'0 + {carry} = {carry}', carry, 0))
        yield shift, factor, work, a * factor * base ** shift


def division(a, b, base):
    """Für jede heruntergeholte Ziffer eine Quotientenziffer und den neuen Rest."""
    remainder = 0
    for d in digits(a, base):
        current = remainder * base + d
        expr = f'{remainder} · {base} + {d} = {current}' if remainder else str(d)
        quotient, remainder = divmod(current, b)
        yield Column(expr, quotient, remainder)


def _article(base, operation, math):
    def number(n):
        return math(*numeral(n, base))

    def equation(a, op, b, result):
        return f'{number(a)} {op} {number(b)} <span>= {number(result)}</span>'

    def calc(text):
        return math(text, text.replace('·', r'\cdot').replace('−', '-'))

    def column_table(rows, subtract=False):
        head = 'Ausleihe' if subtract else 'Übertrag'
        body = []
        for i, row in enumerate(rows, 1):
            body.append(f'<tr><td>{i}</td><td>{calc(row.calculation)}</td>'
                        f'<td>{symbol(row.digit, base)}</td><td>{row.carry}</td></tr>')
        return ('<table cellpadding="4"><thead><tr><th>Stelle</th><th>Rechnung</th>'
                f'<th>Ziffer</th><th>{head}</th></tr></thead><tbody>{"".join(body)}</tbody></table>')

    if operation in (0, 1):
        subtract = operation == 1
        a, b = 90, 29
        result = a - b if subtract else a + b
        op = '−' if subtract else '+'
        example = equation(a, op, b, result)
        if subtract:
            intro = (f'Beginne rechts. Reicht eine Ziffer nicht aus, addiere {base} und ziehe '
                     'an der nächsten Stelle zusätzlich 1 ab.')
        else:
            intro = (f'Beginne rechts und addiere beide Ziffern mit dem Übertrag. Ab {base} '
                     f'schreibst du den Rest nach Division durch {base} und überträgst 1.')
        work = column_table(columns(a, b, base, subtract), subtract)
        work += '<p>Die Ergebnisziffern von unten nach oben lesen. Führende Nullen entfallen.</p>'
        check = calc(f'{a} {op} {b} = {result}')
    elif operation == 2:
        a, b = 15, 6
        example = equation(a, '·', b, a * b)
        intro = (f'Multipliziere von rechts nach links. Addiere jeweils den Übertrag. '
                 f'Teile das Zwischenergebnis durch {base}. Der Rest ist die Ziffer, der Quotient der neue Übertrag. '
                 'Lies jede Ziffernspalte von unten nach oben.')
        parts = []
        blocks = []
        for shift, factor, rows, partial in products(a, b, base):
            heading = f'Multiplikation mit {symbol(factor, base)}'
            if shift:
                heading += f' · um {shift} ' + ('Stelle' if shift == 1 else 'Stellen') + ' nach links verschieben'
            blocks.append(f'<h3>{heading}</h3>' + column_table(rows)
                          + f'<p>Teilprodukt {number(partial)}</p>')
            parts.append(number(partial))
        work = ''.join(blocks)
        if len(parts) > 1:
            work += '<p>Teilprodukte addieren</p><div class="sum">' + ' + '.join(parts) + ' = ' + number(a*b) + '</div>'
        check = calc(f'{a} · {b} = {a*b}')
    else:
        a, b = 90, 7
        q, r = divmod(a, b)
        example = equation(a, '÷', b, q) + f' <span>Rest {number(r)}</span>'
        intro = (f'Beginne links. Multipliziere den bisherigen Rest mit {base} und addiere '
                 f'die nächste Ziffer. Teile diesen Wert durch {b}.')
        body = []
        for row in division(a, b, base):
            body.append(f'<tr><td>{calc(row.calculation)}</td>'
                        f'<td>{symbol(row.digit, base)}</td><td>{row.carry}</td></tr>')
        work = ('<table cellpadding="4"><thead><tr><th>Teildividend</th><th>Quotient</th>'
                f'<th>Rest</th></tr></thead><tbody>{"".join(body)}</tbody></table>'
                '<p>Lies die Quotientenziffern von oben nach unten ohne führende Nullen. '
                'Der letzte Rest bleibt übrig.</p>')
        check = calc(f'{q} · {b} + {r} = {a}')
    return (f'<article data-operation="{operation}"><h2>{OPERATIONS[operation]}</h2>'
            f'<div class="equation">{example}</div><p>{intro}</p>{work}'
            f'<p class="check">Dezimalprobe &nbsp; {check}</p></article>')


def number_arithmetic_html(dark, web=True):
    scripts = mathjax_head() if web else ''

    def math(plain, tex):
        return r'\(' + escape(tex) + r'\)' if scripts else escape(plain)

    controls = ''
    if web:
        systems = ''.join(f'<option value="{s.base}">{escape(s.name)} ({s.base})</option>' for s in SYSTEMS)
        operations = ''.join(f'<option value="{i}">{op}</option>' for i, op in enumerate(OPERATIONS))
        controls = ('<div id="controls" hidden>'
                    f'<label>Zahlensystem<select id="base">{systems}</select></label>'
                    '<label>Rechenart<select id="operation"><option value="all">Alle vier</option>'
                    f'{operations}</select></label></div>')
    sections = []
    for system in SYSTEMS:
        info = system.digit_range
        if system.base == 60:
            info += '. Der Doppelpunkt innerhalb einer Zahl trennt die Stellen'
        elif system.base > 10:
            info += '. A steht für 10, B für 11 und so weiter'
        examples = ''.join(_article(system.base, op, math) for op in range(4))
        sections.append(f'<section data-base="{system.base}"><h2 class="system">{escape(system.name)}</h2>'
                        f'<p class="note">{escape(info)}. Die Rechnung in jeder Zeile ist dezimal. Die hervorgehobene Ziffer gehört zum gewählten Zahlensystem.</p>'
                        f'{examples}</section>')
    bg, ink, accent, line, panel = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0')
    )
    selector = '<script defer src="../number_arithmetic.js"></script>' if web else ''
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{TITLE}</title>{scripts}{selector}
<style>
* {{ box-sizing: border-box; }}
[hidden], #controls:not([hidden]) ~ section .system {{ display: none !important; }}
body {{ margin: 0; padding: 14px; background: {bg}; color: {ink};
       font: 16px/1.45 "Segoe UI", Arial, sans-serif; }}
main {{ max-width: 930px; margin: auto; }}
h1, h2 {{ font-family: Georgia, "Times New Roman", serif; }}
h1 {{ text-align: center; margin: 0 0 12px; font-size: clamp(23px, 4vw, 36px); }}
h2 {{ color: {accent}; font-size: 23px; margin: 12px 0 5px; }}
h3 {{ font-size: 16px; margin: 12px 0 5px; }}
p {{ margin: 8px 0 12px; }}
.note {{ text-align: center; font-size: 14px; }}
#controls {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
label {{ min-width: 0; font-size: 14px; }}
select {{ display: block; width: 100%; margin-top: 3px; height: 39px; color: {ink};
          background: {panel}; border: 1px solid {line}; font: 16px "Segoe UI", Arial, sans-serif;
          padding: 0 7px; cursor: pointer; }}
select:focus {{ outline: 1px solid {accent}; }}
article {{ padding: 3px 0; border-top: 1px solid {line}; }}
.equation, .sum {{ color: {accent}; text-align: center; padding: 8px 0; font-size: clamp(16px, 3vw, 23px); }}
.equation span {{ white-space: nowrap; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ border-bottom: 1px solid {line}; padding: 6px; text-align: center; }}
th {{ font-size: 14px; background: {panel}; overflow-wrap: anywhere; }}
td:nth-last-child(2) {{ color: {accent}; background: {panel}; font-weight: bold; }}
.check {{ color: {accent}; text-align: center; }}
@media (max-width: 540px) {{
  body {{ padding: 10px; font-size: 15px; }}
  #controls {{ grid-template-columns: 1fr; gap: 5px; }}
  select {{ font-size: 14px; }}
  h2 {{ font-size: 20px; }}
  th, td {{ padding: 5px 2px; font-size: 13px; }}
}}
@media (max-width: 325px) {{
  body {{ padding: 8px; }}
  th {{ font-size: 12px; }}
  h1 {{ font-size: 21px; }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{TITLE}</h1>{controls}{''.join(sections)}</main></body></html>"""
