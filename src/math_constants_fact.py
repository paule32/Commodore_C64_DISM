"""Mathematische Konstanten im Faktenbaum des Mathematik-Docks."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


class Constant(NamedTuple):
    name: str
    symbol: str
    tex: str
    decimal: str  # Auf acht Stellen gerundet. Die imaginäre Einheit ist nicht reell.
    meaning: str
    context: str
    example: str
    example_tex: str


CONSTANT_GROUPS = (
    ('Geometrie', (
        Constant('Kreiszahl Pi', 'π', r'\pi', '3,14159265',
                 'Verhältnis von Umfang zu Durchmesser eines Kreises.',
                 'Umfang bei 6 cm Durchmesser', 'U = 6π cm ≈ 18,85 cm',
                 r'U=6\pi\,\mathrm{cm}\approx18{,}85\,\mathrm{cm}'),
        Constant('Kreiszahl Tau', 'τ', r'\tau', '6,28318531',
                 'Verhältnis von Umfang zu Radius. Tau ist das Doppelte von Pi.',
                 'Eine Vierteldrehung im Bogenmaß', 'τ/4 = π/2',
                 r'\frac{\tau}{4}=\frac{\pi}{2}'),
        Constant('Wurzel aus zwei', '√2', r'\sqrt{2}', '1,41421356',
                 'Länge der Diagonale eines Quadrats mit Seitenlänge 1.',
                 'Diagonale bei 5 cm Seitenlänge', 'd = 5√2 cm ≈ 7,07 cm',
                 r'd=5\sqrt{2}\,\mathrm{cm}\approx7{,}07\,\mathrm{cm}'),
        Constant('Wurzel aus drei', '√3', r'\sqrt{3}', '1,73205081',
                 'Länge der Raumdiagonale eines Würfels mit Kantenlänge 1.',
                 'Raumdiagonale bei 4 cm Kantenlänge', 'd = 4√3 cm ≈ 6,93 cm',
                 r'd=4\sqrt{3}\,\mathrm{cm}\approx6{,}93\,\mathrm{cm}'),
    )),
    ('Algebra', (
        Constant('Goldener Schnitt', 'φ', r'\varphi', '1,61803399',
                 'Die ganze Strecke verhält sich zum längeren Teil wie der längere zum kürzeren.',
                 'Der längere Abschnitt misst 10 cm', 'L = 10φ cm ≈ 16,18 cm',
                 r'L=10\varphi\,\mathrm{cm}\approx16{,}18\,\mathrm{cm}'),
        Constant('Silberner Schnitt', 'δₛ', r'\delta_s', '2,41421356',
                 'Summe aus 1 und der Quadratwurzel aus 2.',
                 'Kehrwert des silbernen Schnitts', '1/δₛ = √2 − 1 ≈ 0,4142',
                 r'\frac{1}{\delta_s}=\sqrt{2}-1\approx0{,}4142'),
        Constant('Kubikwurzel aus zwei', '∛2', r'\sqrt[3]{2}', '1,25992105',
                 'Mit diesem Faktor wächst die Kantenlänge, wenn sich das Volumen eines Würfels verdoppelt.',
                 'Die ursprüngliche Kantenlänge beträgt 3 cm', 'a = 3∛2 cm ≈ 3,78 cm',
                 r'a=3\sqrt[3]{2}\,\mathrm{cm}\approx3{,}78\,\mathrm{cm}'),
        Constant('Imaginäre Einheit', 'i', 'i', '',
                 'Hauptwert der komplexen Quadratwurzel aus −1. Das Quadrat von i ist −1.',
                 'Quadrat einer rein imaginären Zahl', '(3i)² = 9i² = −9',
                 r'(3i)^2=9i^2=-9'),
    )),
    ('Logarithmen und Wachstum', (
        Constant('Eulersche Zahl', 'e', 'e', '2,71828183',
                 'Basis des natürlichen Logarithmus. Die Funktion e hoch x ist ihre eigene Ableitung.',
                 'Wachstum von 100 auf das e-Fache',
                 '100e ≈ 271,83', r'100e\approx271{,}83'),
        Constant('Natürlicher Logarithmus von 2', 'ln 2', r'\ln 2', '0,69314718',
                 'Exponent, mit dem man e potenziert, um 2 zu erhalten.',
                 'Verdopplungszeit bei der stetigen Wachstumsrate 0,1 pro Jahr',
                 'T = (ln 2)/0,1 ≈ 6,93 Jahre',
                 r'T=\frac{\ln 2}{0{,}1}\approx6{,}93\,\mathrm{Jahre}'),
        Constant('Natürlicher Logarithmus von 10', 'ln 10', r'\ln 10', '2,30258509',
                 'Faktor zur Umrechnung eines Zehnerlogarithmus in den natürlichen Logarithmus.',
                 'Logarithmus von 1000', 'ln 1000 = 3 ln 10 ≈ 6,9078',
                 r'\ln 1000=3\ln 10\approx6{,}9078'),
        Constant('Zehnerlogarithmus von e', 'log₁₀ e', r'\log_{10}e', '0,43429448',
                 'Kehrwert von ln 10. Er wandelt natürliche Logarithmen in Zehnerlogarithmen um.',
                 'Zehnerlogarithmus von e zum Quadrat', 'log₁₀(e²) = 2 log₁₀ e ≈ 0,8686',
                 r'\log_{10}(e^2)=2\log_{10}e\approx0{,}8686'),
    )),
    ('Reihen und Grenzwerte', (
        Constant('Basler Summe', 'ζ(2)', r'\zeta(2)', '1,64493407',
                 'Summe der Kehrwerte aller positiven Quadratzahlen. Sie ist gleich π²/6.',
                 'Kehrwerte der Quadrate gerader Zahlen addieren', '1/2² + 1/4² + … = ζ(2)/4 ≈ 0,4112',
                 r'\frac{1}{2^2}+\frac{1}{4^2}+\cdots=\frac{\zeta(2)}4\approx0{,}4112'),
        Constant('Apéry-Konstante', 'ζ(3)', r'\zeta(3)', '1,20205690',
                 'Summe der Kehrwerte aller positiven Kubikzahlen.',
                 'Summe der Kehrwerte ungerader Kubikzahlen', '1 + 1/3³ + … = 7ζ(3)/8 ≈ 1,0518',
                 r'1+\frac{1}{3^3}+\cdots=\frac78\zeta(3)\approx1{,}0518'),
        Constant('Catalan-Konstante', 'G', 'G', '0,91596559',
                 'Die Kehrwerte der ungeraden Quadratzahlen werden ab 1 abwechselnd addiert und subtrahiert.',
                 'Reihe ab dem zweiten Glied mit umgekehrten Vorzeichen',
                 '1/3² − 1/5² + … = 1 − G ≈ 0,0840',
                 r'\frac{1}{3^2}-\frac{1}{5^2}+\cdots=1-G\approx0{,}0840'),
        Constant('Euler-Mascheroni-Konstante', 'γ', r'\gamma', '0,57721566',
                 'Grenzwert der Differenz zwischen der Summe 1 + 1/2 + … + 1/n und ln n für wachsendes n.',
                 'Näherung für die Summe der ersten 100 Kehrwerte',
                 'H₁₀₀ ≈ ln 100 + γ + 1/200 ≈ 5,1874',
                 r'H_{100}\approx\ln 100+\gamma+\frac1{200}\approx5{,}1874'),
    )),
)


def constant_value(c):
    if not c.decimal:
        return 'i = √(−1)', r'i=\sqrt{-1}'
    return c.symbol + ' ≈ ' + c.decimal, c.tex + r'\approx ' + c.decimal.replace(',', '{,}')


def math_constants_html(dark, web=True, *, groups=CONSTANT_GROUPS):
    return constants_table_html('Mathematische Konstanten', groups, constant_value, dark, web)


def constants_table_html(title, groups, value, dark, web, *, with_units=False):
    return reference_table_html(title, groups, value, dark, web,
                                kind='physics' if with_units else 'math')


def reference_table_html(title, groups, value, dark, web, *, kind, scroll_formulas=False):
    """Gemeinsame Ansicht für Konstanten, Größen und Formelsammlungen."""
    # Lange Ausdrücke wie Matrizen sollen nur innerhalb ihrer Spalte scrollen.
    formula_css = """
.formulas table { table-layout: fixed; }
.formulas th:first-child { width: 31%; }
.formulas th:last-child { width: 39%; }
.formulas .value, .formulas .calculation { overflow-x: auto; overflow-y: hidden; }
.formulas td { min-width: 0; }
""" if scroll_formulas else ''
    with_units = kind in ('physics', 'quantities')
    scripts = mathjax_head() if web else ''
    heading = 'Konstante, Wert und Einheit' if with_units else 'Konstante und Wert'
    note = ('<p class="source">CODATA 2022 · NIST &nbsp; · &nbsp; = exakte Angabe &nbsp; · &nbsp; '
            '≈ Näherungswert</p>' if with_units else '')

    if kind == 'quantities':
        heading = 'Größe, Formelzeichen und Einheit'
        note = ('<p class="source">Ein Formelzeichen kann je nach Thema verschiedene Größen bezeichnen.</p>')

    if kind == 'formulas':
        heading = 'Formel'

    example_heading = 'Beispiel'
    if kind == 'units':
        heading = 'Einheit und Zeichen'
        example_heading = 'Umrechnung und Beispiel'
        note = '<p class="source">Das Zeichen ≈ kennzeichnet gerundete Werte.</p>'

    meaning_heading = 'Bedeutung'
    is_prefix = kind in ('prefixes', 'binary_prefixes')
    if is_prefix:
        heading = 'Präfix und Zeichen'
    if kind == 'binary_prefixes':
        meaning_heading = 'Zweierpotenz und Bedeutung'
        note = ('<p class="source">Jede Stufe entspricht dem 1 024-Fachen der vorherigen. '
                'Ein Kibibyte (KiB) umfasst 1 024 Byte, ein Kilobyte (kB) 1 000 Byte.</p>')
    elif kind == 'prefixes':
        meaning_heading = 'Zehnerpotenz und Bedeutung'
        note = ('<p class="source">Das Präfix steht direkt vor dem Einheitenzeichen. '
                'Groß- und Kleinschreibung unterscheiden etwa m (Milli) und M (Mega).</p>')

    if kind == 'number_systems':
        heading = 'Zahlensystem und Basis'
        example_heading = 'Beispiel und Stellenwerte'
        note = ('<p class="source">Alle Beispiele zeigen die Dezimalzahl 90. Die tiefgestellte Zahl '
                'gibt die Basis an. Von rechts nach links wird jeder Stellenwert mit der Basis multipliziert.</p>')

    if kind == 'bit_operations':
        heading = 'Bitoperation'
        example_heading = 'Beispiel'
        note = ('<p class="source">Im Byte steht Bit 7 links und Bit 0 rechts. A und B sind Bytes, M ist eine Maske. Bei 16 Bit ist B das hohe und A das niedrige Byte. '
                'Die tiefgestellte 16 kennzeichnet Hexadezimalzahlen.</p>')

    if kind == 'boolean_algebra':
        heading = 'Thema und Formel'
        note = ('<p class="source">0 bedeutet falsch, 1 bedeutet wahr. '
                '∧ UND · ∨ ODER · ¬ NICHT · ⊕ XOR · ↔ Äquivalenz · → Implikation · ↑ NAND · ↓ NOR</p>')

    def formula(plain, tex):
        return r'\(\displaystyle ' + escape(tex) + r'\)' if scripts else escape(plain)

    background, ink, accent, line, panel = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0')
    )
    controls, rules, sections = [], [], []
    if web:
        for i, label in enumerate(['Alle'] + [name for name, _ in groups]):
            checked = ' checked' if i == 0 else ''
            controls.append(f'<input type="radio" name="topic" id="topic{i}"{checked}>'
                            f'<label for="topic{i}">{escape(label)}</label>')
            if i:
                rules.append(f'#topic{i}:checked ~ section:not(#group{i}) {{ display: none; }}')
    for i, (topic, entries) in enumerate(groups, 1):
        rows = []
        for c in entries:
            unit = ''
            if kind == 'quantities':
                unit = (' <span class="unit">in ' + formula(c.unit, c.unit_tex) + '</span>'
                        '<div class="status">' + escape(c.unit_name) + '</div>')
            elif with_units:
                unit = (' <span class="unit">' + formula(c.unit, c.unit_tex) + '</span>'
                        '<div class="status">' + escape(c.status) + '</div>')
            meaning = escape(c.meaning)
            if is_prefix:
                meaning = '<div class="power">' + formula(*c.power) + '</div>' + meaning
            conversion = ''
            if kind == 'units':
                conversion = ('<div class="conversion">' + formula(*c.conversion)
                              + '</div><span class="caption">Beispiel · </span>')
            if kind == 'number_systems':
                unit = '<div class="status">' + escape(c.digit_range) + '</div>'
                context = '<span class="numeral">' + formula(*c.numeral) + '</span>'
            else:
                context = escape(c.context)
            rows.append(
                '<tr><td class="constant"><strong>' + escape(c.name) + '</strong>'
                '<div class="value">' + formula(*value(c)) + '</div>' + unit + '</td>'
                '<td class="meaning">' + meaning + '</td>'
                '<td class="example">' + conversion + context +
                '<div class="calculation">' + formula(c.example, c.example_tex) + '</div></td></tr>'
            )
        sections.append(
            f'<section id="group{i}"><h2>{escape(topic)}</h2>'
            '<table cellpadding="6" cellspacing="0"><thead><tr>'
            f'<th scope="col">{heading}</th><th scope="col">{meaning_heading}</th>'
            f'<th scope="col">{example_heading}</th></tr></thead><tbody>'
            + ''.join(rows) + '</tbody></table></section>'
        )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{escape(title)}</title>
{scripts}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 16px; background: {background}; color: {ink};
        font: 16px/1.45 "Segoe UI", Arial, sans-serif; }}
main {{ max-width: 1150px; margin: auto; }}
h1, h2 {{ font-family: Georgia, "Times New Roman", serif; }}
h1 {{ text-align: center; margin: 0 0 .45em; font-size: 30px;
      font-size: clamp(24px, 4vw, 36px); }}
h2 {{ color: {accent}; margin: .95em 0 .4em; font-size: 24px; }}
input {{ position: absolute; width: 1px; height: 1px; opacity: 0; }}
label {{ display: inline-block; cursor: pointer; color: {ink}; padding: 5px 9px;
         font-size: 14px; border-bottom: 2px solid {line}; }}
label:hover, input:checked + label {{ color: {accent}; background: {panel}; border-color: {accent}; }}
input:focus + label {{ outline: 1px dotted {accent}; outline-offset: -2px; }}
{''.join(rules)}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ text-align: left; padding: 12px 10px; border-bottom: 1px solid {line};
          overflow-wrap: anywhere; vertical-align: top; }}
.math th:first-child {{ width: 28%; }}
.math th:last-child {{ width: 40%; }}
th {{ font-size: 14px; padding: 8px 10px; background: {panel}; }}
.constant {{ width: 29%; }}
.value, .calculation {{ margin-top: 8px; padding: 2px 0; white-space: nowrap; }}
.value {{ color: {accent}; font-size: 17px; }}
.example {{ width: 39%; }}
.math table {{ table-layout: fixed; }}
.math .value, .math .calculation {{ overflow-x: auto; overflow-y: hidden; }}
.source {{ font-size: 14px; text-align: center; margin: 0 0 14px; }}
.status {{ font-size: 13px; margin-top: 5px; }}
.unit {{ display: inline-block; color: {accent}; padding: 2px 0; }}
.prefixes .power, .binary_prefixes .power {{ color: {accent}; font-size: 17px; margin-bottom: 6px; }}
.prefixes .value, .binary_prefixes .value {{ font-size: 19px; }}
.bit_operations table {{ table-layout: fixed; }}
.bit_operations td {{ min-width: 0; }}
.bit_operations .value, .bit_operations .calculation {{ overflow-x: auto; overflow-y: hidden; }}
.bit_operations .calculation {{ font-size: 15px; line-height: 1.6; white-space: normal; }}
.bit_operations .example {{ font-variant-numeric: tabular-nums; }}
@media (min-width: 811px) {{
  .bit_operations th:first-child, .bit_operations .constant {{ width: 29%; }}
  .bit_operations th:last-child, .bit_operations .example {{ width: 37%; }}
}}
.boolean_algebra table {{ table-layout: fixed; }}
.boolean_algebra td {{ min-width: 0; }}
.boolean_algebra .value, .boolean_algebra .calculation {{
  font-size: clamp(13px, 4vw, 15px); line-height: 1.65; white-space: normal;
  overflow-x:auto; overflow-y:hidden;
}}
.boolean_algebra .example {{ font-variant-numeric: tabular-nums; }}
@media (min-width: 931px) {{
  .boolean_algebra th:first-child, .boolean_algebra .constant {{ width: 32%; }}
  .boolean_algebra th:last-child, .boolean_algebra .example {{ width: 34%; }}
}}
@media (min-width: 586px) and (max-width: 930px) {{
  .boolean_algebra tbody tr {{ grid-template-columns: 44% 56%; }}
}}
.number_systems .numeral {{ color: {accent}; font-size: 18px; }}
.number_systems .status {{ font-size: 14px; }}
.binary_prefixes .meaning {{ font-variant-numeric: tabular-nums; }}
@media (min-width: 811px) {{
  .binary_prefixes .constant {{ width: 21%; }}
  .binary_prefixes .example {{ width: 35%; }}
}}
.units .conversion {{ color: {accent}; padding: 3px 0 7px; }}
.units .caption {{ font-weight: bold; }}
.units .calculation, .units .conversion {{ font-size: 15px; white-space: nowrap; overflow-x: auto; overflow-y: hidden; }}
.units .example::before {{ content: none; }}
.physics strong, .quantities strong {{ display: block; }}
.quantities .value {{ display: inline-block; vertical-align: middle; }}
.quantities .unit {{ vertical-align: middle; margin-top: 8px; }}
.quantities .status {{ font-size: 14px; }}
.quantities .calculation {{ font-size: 15px; }}
.formulas .value, .formulas .calculation {{ font-size: 16px; }}
.formulas .constant {{ width: 31%; }}{formula_css}
@media (max-width: 930px) {{
  .formulas .constant {{ width: auto; }}
  .formulas .value, .formulas .calculation {{ font-size: clamp(14px, 2.25vw, 16px); }}
}}
.physics .value, .physics .unit {{ display: inline-block; font-size: 16px; vertical-align: baseline; }}
.physics .value {{ max-width: 100%; overflow: visible; }}
.physics .constant {{ width: 33%; }}
.physics .calculation {{ font-size: 15px; }}
@media (max-width: 930px) {{
  .physics .constant {{ width: auto; }}
  .physics .value, .physics .unit {{ font-size: 15px; }}
}}
@media (max-width: {930 if with_units or kind in ('formulas', 'units', 'boolean_algebra') else 810}px) {{
  body {{ padding: 12px; }}
  table, tbody {{ display: block; }}
  thead {{ position: absolute; clip: rect(0,0,0,0); }}
  tbody tr {{ display: grid; grid-template-columns: 39% 61%;
              border-bottom: 1px solid {line}; padding: 10px 0; }}
  td {{ display: block; border: 0; padding: 5px; }}
  .constant {{ grid-row: 1 / 3; width: auto; }}
  .example {{ width: auto; }}
  .example::before {{ content: "Beispiel · "; color: {accent}; font-weight: bold; }}
  .bit_operations .example::before {{ display: block; content: "Beispiel"; }}
  .value, .calculation {{ overflow-x: auto; overflow-y: hidden; }}
}}
@media (max-width: 585px) {{
  tbody tr {{ display: block; }}
  .value, .calculation {{ font-size: 15px; }}
  .calculation, .units .calculation, .units .conversion, .formulas .value, .formulas .calculation, .quantities .calculation, .physics .calculation, .physics .value, .physics .unit {{ font-size: clamp(13px, 4.4vw, 15px); }}
  .constant {{ font-size: 18px; }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main class="{escape(kind)}"><h1>{escape(title)}</h1>
{note}
{''.join(controls)}
{''.join(sections)}
</main></body></html>"""
