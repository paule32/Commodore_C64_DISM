"""Flankengesteuerte Ein-Bit-Speicher im Mathematik-Dock."""
from base64 import b64encode
from html import escape
from itertools import product
from typing import Callable, NamedTuple, Optional

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


class FlipFlop(NamedTuple):
    kind: str
    pins: str
    meaning: str
    equation: str
    transition: Callable[..., Optional[int]]
    inputs: tuple
    before: int
    example: str

    @property
    def after(self):
        return self.transition(*self.inputs, self.before)

    @property
    def rows(self):
        """CLK, Daten, alter und neuer Zustand. None kennzeichnet das RS-Verbot."""
        for data in product((0, 1), repeat=len(self.pins)):
            for q in (0, 1):
                yield ('↑', *data, q, self.transition(*data, q))
        for q in (0, 1):
            yield ('–', *('*' for _ in self.pins), q, q)


FLIPFLOPS = (
    FlipFlop('RS', 'SR',
             'S setzt das Bit auf 1, R löscht es auf 0. Sind beide Eingänge 0, bleibt das Bit erhalten. '
             'S und R dürfen an der steigenden Flanke nicht gleichzeitig 1 sein.',
             'S ∨ (Qₙ ∧ ¬R)', lambda s, r, q: None if s and r else s or (q and 1 - r),
             (1, 0), 0,
             'Eine Störmeldung setzt die Warnlampe. Auch wenn die Meldung danach verschwindet, '
             'bleibt die Lampe bis zum Quittieren an.'),
    FlipFlop('JK', 'JK',
             'J allein setzt, K allein löscht. Zwei Nullen erhalten den Zustand. '
             'Bei zwei Einsen kippt das Bit mit jeder steigenden Flanke.',
             '(J ∧ ¬Qₙ) ∨ (¬K ∧ Qₙ)', lambda j, k, q: 1 - k if q else j,
             (1, 1), 1,
             'Eine LED leuchtet. Bei J = K = 1 schaltet die nächste steigende Flanke sie aus, '
             'die darauffolgende wieder ein.'),
    FlipFlop('D', 'D',
             'Das Flipflop übernimmt den Datenwert D an der steigenden Flanke und speichert ihn '
             'bis zur nächsten steigenden Flanke.',
             'D', lambda d, q: d,
             (1,), 0,
             'Ein Registerbit steht auf 0. Beim nächsten Takt übernimmt es die 1 von der Datenleitung. '
             'Eine Änderung von D zwischen den Flanken lässt das Registerbit unverändert.'),
    FlipFlop('T', 'T',
             'Bei T = 0 bleibt der Zustand erhalten. Bei T = 1 wechselt das Bit mit jeder '
             'steigenden Flanke zwischen 0 und 1.',
             'T ⊕ Qₙ', lambda t, q: t ^ q,
             (1,), 0,
             'Bei dauerhaftem T = 1 schaltet die erste steigende Flanke den Ausgang ein und die '
             'zweite ihn wieder aus. Aus einem Takt von 8 Hz werden am Ausgang 4 Hz.'),
)


def flipflop_svg(ff, dark):
    """Eingangswerte zur Flanke, Ausgänge nach der Flanke."""
    ink, signal = ('#f7eedc', '#edcc8f') if dark else ('#292017', '#784b1d')
    pins = ''.join(
        f'<text x="21" y="{y+5}">{pin}={value}</text>'
        f'<path stroke="{ink}" d="M43 {y} H70"/>'
        f'<text x="89" y="{y+5}">1{pin}</text>'
        for pin, value, y in zip(ff.pins, ff.inputs, (32, 112)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="220" height="144" viewBox="0 0 220 144">
<title>{ff.kind}-Flipflop</title>
<g font-family="DejaVu Sans, Arial, sans-serif" font-size="16" stroke-width="2"
   text-anchor="middle" fill="{ink}">
<g stroke="{ink}" fill="none">
<rect x="70" y="6" width="88" height="132"/>
<path d="M43 72 H70 M70 64 L82 72 L70 80"/>
<circle cx="164" cy="112" r="6"/>
</g>
{pins}
<text x="21" y="77" font-size="14">CLK</text><text x="99" y="77">C1</text>
<text x="141" y="37">Q</text><text x="141" y="117">Q</text>
<path stroke="{signal}" d="M158 32 H194 M170 112 H194"/>
<g fill="{signal}" font-weight="bold">
<text x="207" y="37">{ff.after}</text><text x="207" y="117">{1 - ff.after}</text>
</g></g></svg>"""


_TEX = {'Qₙ₊₁': 'Q_{n+1}', 'Qₙ': 'Q_n', '∧': r'\land ', '∨': r'\lor ', '¬': r'\neg ',
        '⊕': r'\oplus ', '↑': r'\uparrow', '–': r'\text{–}', '*': r'\ast', 'CLK': r'\mathrm{CLK}'}


def flipflops_html(dark, web=True, *, catalog=()):
    scripts = mathjax_head() if web else ''

    def formula(value):
        text = str(value)
        if not scripts:
            return escape(text)
        for symbol, tex in _TEX.items():
            text = text.replace(symbol, tex)
        return r'\(' + escape(text) + r'\)'

    def table(ff):
        head = ''.join(f'<th scope="col">{formula(h)}</th>'
                       for h in ('CLK', *ff.pins, 'Qₙ', 'Qₙ₊₁'))
        rows = []
        for row in ff.rows:
            selected = row[:-1] == ('↑', *ff.inputs, ff.before)
            mark = ' class="selected"' if selected else ''
            cells = ''.join('<td class="invalid">verboten</td>' if value is None
                            else f'<td>{formula(value)}</td>' for value in row)
            rows.append(f'<tr{mark}>{cells}</tr>')
        return (f'<table aria-label="Wahrheitstabelle {ff.kind}" cellspacing="0" cellpadding="4">'
                f'<thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>')

    def entry(ff):
        image = b64encode(flipflop_svg(ff, dark).encode('utf-8')).decode('ascii')
        pins = ', '.join(f'{pin}={bit}' for pin, bit in zip(ff.pins, ff.inputs))
        alt = f'{ff.kind}-Flipflop mit {pins}, danach Q={ff.after} und invertiertem Ausgang {1-ff.after}'
        return (f'<article><div class="explanation"><h2>{ff.kind}-Flipflop</h2>'
                f'<p>{escape(ff.meaning)}</p><div class="rule">{formula("Qₙ₊₁ = " + ff.equation)}</div>'
                f'<p><strong>Beispiel</strong> · {escape(ff.example)}</p>'
                f'<div class="values">{formula(pins)}<br>{formula(f"Qₙ={ff.before}, Qₙ₊₁={ff.after}")}</div></div>'
                f'<div class="symbol"><img alt="{escape(alt)}" width="220" height="144" '
                f'src="data:image/svg+xml;base64,{image}"></div>{table(ff)}</article>')

    guide = ''
    if catalog:
        topics = ''.join('<li><strong>'+escape(title)+'</strong> · '+escape(names)+'</li>'
                         for title, names in catalog)
        guide = '<h2>Unterknoten im Faktenbaum</h2><ul>'+topics+'</ul><h2>Grundtypen im Vergleich</h2>'
    controls, rules = [], []
    if web:
        for i, label in enumerate(['Alle'] + [ff.kind for ff in FLIPFLOPS]):
            checked = ' checked' if i == 0 else ''
            controls.append(f'<input type="radio" name="type" id="type{i}"{checked}>'
                            f'<label for="type{i}">{label}</label>')
            if i:
                rules.append(f'#type{i}:checked ~ section:not(#group{i}) {{ display: none; }}')
    sections = ''.join(f'<section id="group{i}">{entry(ff)}</section>'
                       for i, ff in enumerate(FLIPFLOPS, 1))
    bg, ink, accent, line, panel, selected, warning = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b', '#304968', '#ffb2a1') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0', '#f4dfae', '#932f23')
    )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Flipflops</title>{scripts}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 16px; background: {bg}; color: {ink};
       font: 16px/1.45 "Segoe UI", Arial, sans-serif; overflow-wrap: anywhere; }}
main {{ max-width: 1080px; margin: auto; }}
h1 {{ text-align: center; margin: 0 0 8px; font: bold clamp(22px, 4vw, 36px) Georgia, serif; }}
h2 {{ margin: 0; font-size: 19px; }}
p {{ margin: 8px 0; }}
.note {{ text-align: center; font-size: 14px; margin: 0 auto 10px; max-width: 740px; }}
input {{ position: absolute; width: 1px; height: 1px; opacity: 0; }}
label {{ display: inline-block; cursor: pointer; color: {ink}; padding: 5px 13px;
         font-size: 14px; border-bottom: 2px solid {line}; }}
label:hover, input:checked + label {{ color: {accent}; background: {panel}; border-color: {accent}; }}
input:focus + label {{ outline: 1px dotted {accent}; outline-offset: -2px; }}
{''.join(rules)}
article {{ display: grid; grid-template-columns: minmax(0, 1fr) 220px minmax(258px, 32%);
           gap: 18px; align-items: center; border-bottom: 1px solid {line}; padding: 18px 0; }}
img {{ display: block; max-width: 100%; height: auto; margin: auto; }}
.rule {{ margin: 10px 0; font-size: 17px; }}
.rule, .values, strong, td:last-child, th:last-child {{ color: {accent}; }}
.values {{ line-height: 1.65; }}
table {{ border-collapse: collapse; width: 100%; font-size: 15px; }}
th, td {{ text-align: center; padding: 4px; border-bottom: 1px solid {line}; }}
th {{ background: {panel}; }}
th:last-child, td:last-child {{ border-left: 1px solid {line}; }}
td.invalid {{ color: {warning}; font-size: 13px; }}
.selected {{ background: {selected}; box-shadow: inset 3px 0 {accent}; }}
@media (max-width: 870px) {{
  article {{ grid-template-columns: minmax(0, 1fr) minmax(215px, 43%); gap: 12px; }}
  .explanation {{ grid-column: 1 / -1; }}
}}
@media (max-width: 485px) {{
  body {{ padding: 10px; font-size: 15px; }}
  article {{ grid-template-columns: minmax(0, 1fr); }}
  th, td {{ padding: 4px 2px; }}
  table {{ font-size: clamp(13px, 4vw, 15px); }}
  .rule {{ font-size: clamp(12px, 5vw, 15px); }}
  label {{ padding: 5px 9px; }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>Flipflops</h1>
<p class="note">Ein Flipflop speichert ein Bit. Die vier gezeigten Typen reagieren auf die steigende
Taktflanke (↑ von 0 auf 1). Das Dreieck markiert den Takteingang CLK, der Kreis den invertierten Ausgang.</p>
<p class="note">{formula('Qₙ')} ist der Wert davor, {formula('Qₙ₊₁')} der Wert danach.
Ein Strich (–) bedeutet keine steigende Flanke, ein Stern (*) einen beliebigen Eingangswert.
Die Formeln gelten für zulässige Eingaben bei ↑. Die markierte Zeile gehört zum Beispiel.</p>
{guide}{''.join(controls)}{sections}</main></body></html>"""
