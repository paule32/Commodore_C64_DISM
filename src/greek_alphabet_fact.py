"""Griechisches Alphabet für Grundwissen im Mathematik-Dock."""
from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


# Griechische Unicode-Zeichen, auch bei optisch gleichen lateinischen Buchstaben.
LETTERS = (
    ('Α', 'α', 'Alpha'),   ('Β', 'β', 'Beta'),    ('Γ', 'γ', 'Gamma'),
    ('Δ', 'δ', 'Delta'),   ('Ε', 'ε', 'Epsilon'), ('Ζ', 'ζ', 'Zeta'),
    ('Η', 'η', 'Eta'),     ('Θ', 'θ', 'Theta'),   ('Ι', 'ι', 'Iota'),
    ('Κ', 'κ', 'Kappa'),   ('Λ', 'λ', 'Lambda'),  ('Μ', 'μ', 'Mu'),
    ('Ν', 'ν', 'Nu'),      ('Ξ', 'ξ', 'Xi'),      ('Ο', 'ο', 'Omicron'),
    ('Π', 'π', 'Pi'),      ('Ρ', 'ρ', 'Rho'),     ('Σ', 'σ', 'Sigma'),
    ('Τ', 'τ', 'Tau'),     ('Υ', 'υ', 'Upsilon'), ('Φ', 'φ', 'Phi'),
    ('Χ', 'χ', 'Chi'),     ('Ψ', 'ψ', 'Psi'),     ('Ω', 'ω', 'Omega'),
)


def greek_alphabet_html(dark, web=True):
    scripts = mathjax_head() if web else ''

    def symbol(char):
        if not scripts:
            return char
        tex = r'\mathrm{' + char + '}' if char.isupper() else char
        return r'\(' + tex + r'\)'

    def column(letters):
        rows = []
        for upper, lower, name in letters:
            small = symbol(lower)
            if lower == 'σ':
                small += ' ' + symbol('ς') + '<sup>*</sup>'
            rows.append(
                f'<tr><td class="capital">{symbol(upper)}</td>'
                f'<td class="small">{small}</td><td class="dash">–</td>'
                f'<td class="name">{name}</td></tr>'
            )
        return '<table cellspacing="0" cellpadding="3">' + ''.join(rows) + '</table>'

    paper, ink, accent, line = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#566071') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498')
    )
    if web:
        left, right = column(LETTERS[:12]), column(LETTERS[12:])
        columns = f'<div class="columns">{left}{right}</div>'
    else:
        # QTextBrowser unterstützt keine CSS-Medienabfragen.
        columns = column(LETTERS)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Griechisches Alphabet</title>
{scripts}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 12px; background: {paper}; color: {ink};
        font: 20px Georgia, "Times New Roman", serif; font-size: clamp(18px, 3.2vw, 29px); }}
main {{ margin: auto; max-width: 34em; min-width: 11em; padding: .65em 1em;
        border: 4px double {accent}; }}
h1 {{ text-align: center; margin: 0; font-size: 1.42em; letter-spacing: .035em;
      text-transform: uppercase; }}
.subtitle {{ margin: .4em auto .75em; text-align: center; color: {accent};
             font-size: .79em; letter-spacing: .045em; }}
.columns {{ display: flex; }}
table {{ width: 50%; border-spacing: 0; table-layout: fixed; font: inherit; }}
table:first-child {{ padding-right: .9em; border-right: 3px double {line}; }}
table:last-child {{ padding-left: .9em; }}
td {{ padding: 0; height: 1.72em; border-bottom: 1px solid {line};
      white-space: nowrap; vertical-align: middle; }}
.capital, .small {{ font-size: 1.12em; height: 1.535em; }}
.capital {{ width: 17%; text-align: center; }}
.small {{ width: 25%; padding-left: .25em; }}
.dash {{ width: 13%; text-align: center; color: {accent}; }}
.name {{ font-size: .96em; }}
sup {{ color: {accent}; font-size: .65em; }}
footer {{ text-align: center; margin-top: 1em; font-size: .76em; }}
@media (max-width: 540px) {{
  body {{ padding: 6px; font-size: 21px; }}
  main {{ max-width: 16em; padding: .65em; }}
  .columns {{ display: block; }}
  table:first-child, table:last-child {{ width: 100%; padding: 0; border: 0; }}
  h1 {{ font-size: 1.18em; }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main>
<h1>Griechisches Alphabet</h1>
<p class="subtitle">Die 24 Buchstaben von Alpha bis Omega</p>
{columns}
<footer>* Am Wortende schreibt man {symbol('ς')} statt {symbol('σ')}.</footer>
</main></body></html>"""
