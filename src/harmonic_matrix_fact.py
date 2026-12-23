"""Stage 811: harmonische Matrix als reziproke Distanzmatrix eines Pfadgraphen.

Definition nach K. Ch. Das und C. M. da Fonseca (2017), Gleichung (0.1),
DOI: 10.1515/auom-2017-0036. Der Begriff ist nicht einheitlich definiert.
"""
from fractions import Fraction
from html import escape

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


def harmonic_matrix(n):
    """Erzeugt A_n exakt als Tupel aus n Zeilen mit Fraction-Werten."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError('Die Matrixordnung n muss eine positive ganze Zahl sein.')
    return tuple(tuple(Fraction(0) if i == j else Fraction(1, abs(i-j))
                       for j in range(1, n+1)) for i in range(1, n+1))


def fraction_tex(value):
    if value.denominator == 1:
        return str(value.numerator)
    return r'\frac{' + str(value.numerator) + '}{' + str(value.denominator) + '}'


def matrix_tex(rows):
    return (r'\begin{pmatrix}' + r' \\ '.join(
        ' & '.join(fraction_tex(value) for value in row) for row in rows)
        + r'\end{pmatrix}')


def harmonic_matrix_body(use_mathjax):
    """TeX im Browser, lesbare Unicode-/HTML-Formeln ohne JavaScript."""
    def formula(tex, plain):
        if use_mathjax:
            return '<div class="formula">' + r'\[' + escape(tex) + r'\]' + '</div>'
        return '<p class="formula">' + escape(plain) + '</p>'

    example = harmonic_matrix(4)
    if use_mathjax:
        matrix = formula(r'A_4=' + matrix_tex(example), '')
    else:
        matrix = ('<p><b>A<sub>4</sub> =</b></p>'
                  '<table class="matrix" cellspacing="0" cellpadding="8" '
                  'style="border-left:2px solid;border-right:2px solid;">'
                  + ''.join('<tr>' + ''.join(
                      '<td align="center">' + escape(str(value)) + '</td>'
                      for value in row) + '</tr>' for row in example)
                  + '</table>')

    return (
        '<h2>Definition</h2>'
        '<p>Eine harmonische Matrix in der hier verwendeten Bedeutung ist eine '
        'reelle quadratische Matrix, die den Kehrwert des Abstands zweier '
        'Positionen in einer linearen Anordnung enthält. Auf der Hauptdiagonale '
        'stehen Nullen. Sie entspricht der reziproken Distanzmatrix eines '
        'Pfadgraphen mit n Knoten.</p>'
        '<h2>Mathematische Formel</h2>'
        + formula(r'A_n=(a_{ij})_{1\leq i,j\leq n},\qquad n\in\mathbb{N},\ n\geq1',
                  'Aₙ = (aᵢⱼ), 1 ≤ i,j ≤ n; n ∈ ℕ, n ≥ 1')
        + formula(r'a_{ij}=\begin{cases}0,& i=j,\\'
                  r'\dfrac{1}{|i-j|},& i\ne j.\end{cases}',
                  'aᵢⱼ = 0 für i = j; andernfalls aᵢⱼ = 1 / |i − j|.')
        + '<p>i bezeichnet die Zeile, j die Spalte und |i − j| den Abstand '
          'der Positionen. Mit wachsendem Abstand werden die Einträge kleiner.</p>'
        '<h2>Beispiel: Matrix der Ordnung 4</h2>'
        + matrix
        + '<p>Der Eintrag in Zeile 1, Spalte 4 ergibt sich aus:</p>'
        + formula(r'a_{14}=\frac{1}{|1-4|}=\frac13',
                  'a₁₄ = 1 / |1 − 4| = 1/3')
        + '<h2>Eigenschaften</h2>'
        '<ul><li>Symmetrisch: ' + (r'\(A_n^{\mathsf T}=A_n\)' if use_mathjax else 'Aₙᵀ = Aₙ')
        + '.</li><li>Toeplitz-Matrix: Jede Diagonale parallel zur Hauptdiagonale '
          'besitzt konstante Einträge.</li>'
        '<li>Die Hauptdiagonale enthält ausschließlich Nullen.</li></ul>'
        '<p>Der Name verweist auf die Kehrwerte 1, 1/2, 1/3, … der harmonischen Folge.</p>'
        '<h2>Begriffsabgrenzung</h2>'
        '<p>„Harmonische Matrix“ wird in der Literatur nicht einheitlich verwendet. '
        'Hier gilt die Definition nach Das und da Fonseca. Sie ist nicht mit der '
        'hermiteschen Matrix oder der Hilbert-Matrix zu verwechseln.</p>'
        '<p class="source"><b>Quelle:</b> K. Ch. Das und C. M. da Fonseca, '
        '<i>Some spectral bounds for the harmonic matrix</i>, '
        'An. Şt. Univ. Ovidius Constanţa, 25(3), 2017, S. 73–81, '
        'Gleichung (0.1), DOI: 10.1515/auom-2017-0036.</p>'
    )


def harmonic_matrix_html(dark, web=True):
    scripts = mathjax_head() if web else ''
    bg, fg, accent, line = (
        ('#151e2b', '#f0f6fc', '#ff8585', '#516273') if dark else
        ('#f8f6f1', '#181818', '#ad2222', '#b8b2a7'))
    body = harmonic_matrix_body(bool(scripts))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Harmonische Matrix</title>
{scripts}
<style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px sans-serif; line-height:1.55; }}
main {{ max-width:860px; margin:auto; }}
h1 {{ color:{accent}; font-size:26px; }}
h2 {{ color:{accent}; font-size:19px; margin:1.15em 0 .4em; }}
p {{ margin:.45em 0 .8em; }}
.formula {{ font-size:19px; text-align:center; overflow-x:auto; padding:.25em 0; }}
.matrix {{ margin:0 auto 1em; border-left:2px solid {fg}; border-right:2px solid {fg}; }}
.matrix td {{ min-width:40px; padding:6px 12px; font-size:19px; }}
.source {{ font-size:13px; border-top:1px solid {line}; padding-top:.8em; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>Harmonische Matrix</h1>{body}</main></body></html>"""
