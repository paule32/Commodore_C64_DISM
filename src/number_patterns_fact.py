"""Neun exakte Gleichungen je Blatt unter Zahlen → Lustiges zu Mathe."""
from html import escape

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


NUMBER_PATTERNS = {
    'math_roots_ones': 'Wurzel und Eins',
    'math_powers_ones': 'Potenzen und Eins',
    'math_times_nine': 'Alles mal Neun',
    'math_nines': 'Neuner-Reihe',
}


def pattern_rows(key):
    """Getrennte Spalten halten die Rechenzeichen aller Zeilen untereinander."""
    for n in range(1, 10):
        ones = int('1' * n)
        if key == 'math_roots_ones':
            yield (f'√{ones ** 2}', '=', str(ones))
        elif key == 'math_powers_ones':
            yield (str(ones), '×', str(ones), '=', str(ones ** 2))
        elif key == 'math_times_nine':
            digits = int('123456789'[:n])
            yield (str(digits), '×', '9', '+', str(n + 1), '=', str(digits * 9 + n + 1))
        elif key == 'math_nines':
            yield ('12345679', '×', str(9 * n), '=', str(12345679 * 9 * n))
        else:
            raise KeyError(key)


def _tex(cell):
    if cell.startswith('√'):
        return r'\sqrt{' + cell[1:] + '}'
    return r'\times' if cell == '×' else cell


def pattern_html(key, dark, web=True):
    title = escape(NUMBER_PATTERNS[key])
    background, foreground, accent = (
        ('#151e2b', '#f0f6fc', '#ff8585') if dark else ('#f8f6f1', '#181818', '#ad2222')
    )
    scripts = mathjax_head() if web else ''
    rows = []
    for row in pattern_rows(key):
        cells = []
        for i, cell in enumerate(row):
            align = 'center' if i % 2 else 'right'
            if i == len(row) - 1 or (i == 2 and key == 'math_powers_ones'):
                align = 'left'
            content = r'\(' + _tex(cell) + r'\)' if scripts else escape(cell)
            cells.append(f'<td align="{align}">{content}</td>')
        rows.append('<tr>' + ''.join(cells) + '</tr>')
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{title}</title>
{scripts}
<style>
html, body {{ background: {background}; color: {foreground}; }}
body {{ margin: 0; padding: 16px; width: max-content; min-width: 100%; box-sizing: border-box; }}
h1 {{ text-align: center; font: bold 24px "Times New Roman",serif;
      font-size: clamp(24px, 5vw, 38px); margin: 0.3em 0 0.6em; color: {accent}; }}
table {{ border-collapse: collapse; margin: auto; font-size: 20px;
         font-size: clamp(15px, 3.55vw, 32px); white-space: nowrap; }}
td {{ padding: 0.28em 0.17em; vertical-align: middle; }}
td:last-child {{ color: {accent}; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><h1>{title}</h1><table align="center" cellpadding="4">{''.join(rows)}</table></body></html>"""
