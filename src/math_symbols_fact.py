"""Nachschlagetafel für Grundwissen im Mathematik-Dock."""
from html import escape

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


# Symbol, Bedeutung und Beispiel. Für abweichende Schreibweisen enthält
# ein Paar jeweils die Textfassung und den TeX-Ausdruck für MathJax.
SYMBOL_GROUPS = (
    ('Rechnen', (
        ('+', 'Addition', '7+3=10'),
        ('−', 'Subtraktion', '7-3=4'),
        ('×', 'Multiplikation mit dem Malkreuz', ('4 × 3 = 12', r'4\times 3=12')),
        ('⋅', 'Multiplikation mit dem Malpunkt', ('4 ⋅ 3 = 12', r'4\cdot 3=12')),
        ((':', r'\mathbin{:}'), 'Division mit dem Doppelpunkt', ('12 : 3 = 4', r'12\mathbin{:}3=4')),
        ('÷', 'Division mit dem Geteiltzeichen', ('12 ÷ 3 = 4', r'12\div 3=4')),
        (('a/b', r'\frac{a}{b}'), 'Bruch mit Zähler a und Nenner b ≠ 0', ('3/4 = 0,75', r'\frac{3}{4}=0{,}75')),
        (('%', r'\%'), 'Prozent bedeutet Hundertstel', ('25 % = 1/4', r'25\,\%=\frac{1}{4}')),
    )),
    ('Vergleiche', (
        ('=', 'ist gleich', '3+2=5'),
        ('≠', 'ist ungleich', '3≠5'),
        ('<', 'ist kleiner als', '2<5'),
        ('>', 'ist größer als', '9>4'),
        ('≤', 'ist kleiner oder gleich', '4≤4'),
        ('≥', 'ist größer oder gleich', '7≥6'),
        ('≈', 'ist ungefähr gleich', ('π ≈ 3,14', r'\pi\approx 3{,}14')),
        ('∝', 'ist proportional zu', ('y = 3x ⇒ y ∝ x', r'y=3x\Rightarrow y\propto x')),
    )),
    ('Algebra', (
        ('±', 'Plus oder minus fasst zwei Möglichkeiten zusammen', ('x² = 9 ⇒ x = ±3', r'x^2=9\Rightarrow x=\pm 3')),
        (('aⁿ', 'a^n'), 'Potenz mit Basis a und Exponent n', ('2³ = 8', '2^3=8')),
        (('√x', r'\sqrt{x}'), 'Nichtnegative Quadratwurzel', ('√49 = 7', r'\sqrt{49}=7')),
        (('ⁿ√x', r'\sqrt[n]{x}'), 'n-te Wurzel', ('³√27 = 3', r'\sqrt[3]{27}=3')),
        (('|x|', r'\lvert x\rvert'), 'Betrag einer Zahl, ihr Abstand zur Null', ('|−5| = 5', r'\lvert -5\rvert=5')),
        ('!', 'Fakultät, das Produkt der Zahlen von 1 bis n für n ≥ 1', ('4! = 4⋅3⋅2⋅1 = 24', r'4!=4\cdot3\cdot2\cdot1=24')),
        (('logₐ', r'\log_a'), 'Logarithmus zur Basis a', ('log₂ 8 = 3', r'\log_2 8=3')),
        (('mod', r'\mathrm{mod}'), 'Rest bei ganzzahliger Division', ('17 mod 5 = 2', r'17\bmod 5=2')),
    )),
    ('Zahlbereiche', (
        (('ℕ', r'\mathbb{N}'), 'Natürliche Zahlen', ('5 ∈ ℕ', r'5\in\mathbb{N}')),
        (('ℤ', r'\mathbb{Z}'), 'Ganze Zahlen', ('−3 ∈ ℤ', r'-3\in\mathbb{Z}')),
        (('ℚ', r'\mathbb{Q}'), 'Rationale Zahlen', ('2/3 ∈ ℚ', r'\frac{2}{3}\in\mathbb{Q}')),
        (('ℝ', r'\mathbb{R}'), 'Reelle Zahlen', ('√2 ∈ ℝ', r'\sqrt{2}\in\mathbb{R}')),
        (('ℂ', r'\mathbb{C}'), 'Komplexe Zahlen', ('2 + 3i ∈ ℂ', r'2+3i\in\mathbb{C}')),
        ('i', 'Imaginäre Einheit', ('i² = −1', 'i^2=-1')),
        ('∈', 'ist Element von', ('3 ∈ {1, 3, 5}', r'3\in\{1,3,5\}')),
        ('∉', 'ist kein Element von', ('−1 ∉ ℕ', r'-1\notin\mathbb{N}')),
    )),
    ('Mengen', (
        ('∅', 'Leere Menge', ('{1} ∩ {2} = ∅', r'\{1\}\cap\{2\}=\emptyset')),
        ('⊆', 'ist Teilmenge von, Gleichheit ist möglich', ('{1} ⊆ {1}', r'\{1\}\subseteq\{1\}')),
        (('⊊', r'\subsetneq'), 'ist echte Teilmenge von', ('{1} ⊊ {1, 2}', r'\{1\}\subsetneq\{1,2\}')),
        ('∪', 'Vereinigung zweier Mengen', ('{1} ∪ {2} = {1, 2}', r'\{1\}\cup\{2\}=\{1,2\}')),
        ('∩', 'Schnittmenge, die gemeinsamen Elemente', ('{1, 2} ∩ {2, 3} = {2}', r'\{1,2\}\cap\{2,3\}=\{2\}')),
        (('∖', r'\setminus'), 'Mengendifferenz', ('{1, 2} ∖ {2} = {1}', r'\{1,2\}\setminus\{2\}=\{1\}')),
        (('|A|', r'\lvert A\rvert'), 'Anzahl der Elemente einer endlichen Menge', ('|{2, 4, 6}| = 3', r'\lvert\{2,4,6\}\rvert=3')),
        (('𝒫', r'\mathcal{P}'), 'Potenzmenge, die Menge aller Teilmengen', ('𝒫({1}) = {∅, {1}}', r'\mathcal{P}(\{1\})=\{\emptyset,\{1\}\}')),
    )),
    ('Logik', (
        ('¬', 'Verneinung einer Aussage', '¬(2>3)'),
        ('∧', 'Logisches Und, beide Aussagen gelten', '(2<3)∧(3<4)'),
        ('∨', 'Logisches Oder, mindestens eine Aussage gilt', '(2>3)∨(2<3)'),
        ('⇒', 'Aus der ersten Aussage folgt die zweite', ('x = 2 ⇒ x² = 4', r'x=2\Rightarrow x^2=4')),
        ('⇔', 'genau dann, wenn', ('x + 1 = 3 ⇔ x = 2', r'x+1=3\Leftrightarrow x=2')),
        ('∀', 'für alle', ('∀ x ∈ ℝ gilt x² ≥ 0', r'\forall x\in\mathbb{R}\colon x^2\ge 0')),
        ('∃', 'es gibt mindestens ein', ('∃ x ∈ ℤ mit x² = 9', r'\exists x\in\mathbb{Z}\colon x^2=9')),
        ('∃!', 'es gibt genau ein', ('∃! x ∈ ℝ mit 2x = 6', r'\exists!x\in\mathbb{R}\colon 2x=6')),
    )),
    ('Geometrie', (
        ('∠', 'Winkel mit Scheitel im mittleren Punkt', ('∠ABC = 60°', r'\angle ABC=60^\circ')),
        (('°', r'{}^\circ'), 'Grad als Winkelmaß', ('180° = π rad', r'180^\circ=\pi\,\mathrm{rad}')),
        ('∥', 'ist parallel zu', 'g∥h'),
        (('⊥', r'\perp'), 'steht senkrecht auf', ('g ⊥ h', r'g\perp h')),
        (('△', r'\triangle'), 'Dreieck mit drei Eckpunkten', ('△ABC', r'\triangle ABC')),
        ('≅', 'ist kongruent, also deckungsgleich mit', ('△ABC ≅ △DEF', r'\triangle ABC\cong\triangle DEF')),
        ('∼', 'ist geometrisch ähnlich zu', ('△ABC ∼ △DEF', r'\triangle ABC\sim\triangle DEF')),
        ('π', 'Kreiszahl, Verhältnis von Umfang zu Durchmesser', 'U=2πr'),
    )),
    ('Analysis', (
        ('Δ', 'Änderung einer Größe', ('Δx = x₂ − x₁', r'\Delta x=x_2-x_1')),
        (('∑', r'\sum'), 'Summe über einen Index', ('∑ (k = 1 bis 4) k = 10', r'\sum_{k=1}^{4} k=10')),
        (('∏', r'\prod'), 'Produkt über einen Index', ('∏ (k = 1 bis 4) k = 24', r'\prod_{k=1}^{4} k=24')),
        ('∞', 'Unendlich, hier unbegrenztes Wachstum', ('n → ∞', r'n\to\infty')),
        (('lim', r'\lim'), 'Grenzwert', ('lim (n → ∞) 1/n = 0', r'\lim_{n\to\infty}\frac{1}{n}=0')),
        (('f′', "f'"), 'Erste Ableitung einer Funktion', ('f(x) = x² ⇒ f′(x) = 2x', r"f(x)=x^2\Rightarrow f'(x)=2x")),
        ('∂', 'Partielle Ableitung nach einer Variablen', ('∂(x²y)/∂x = 2xy', r'\frac{\partial}{\partial x}(x^2y)=2xy')),
        (('∫', r'\int'), 'Integral, hier mit unterer und oberer Grenze', ('∫ von 0 bis 1 x dx = 1/2', r'\int_0^1 x\,dx=\frac{1}{2}')),
    )),
)


def math_symbols_html(dark, web=True, *, groups=SYMBOL_GROUPS):
    scripts = mathjax_head() if web else ''

    def formula(value):
        plain, tex = (value, value) if isinstance(value, str) else value
        if not scripts:
            return escape(plain)
        return r'\(\displaystyle ' + escape(tex) + r'\)'

    background, ink, accent, line, panel = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#445164', '#1d293b') if dark else
        ('#f8f2e4', '#292017', '#784b1d', '#c4b498', '#efe4d0')
    )
    # Der Filter nutzt nur CSS. MathJax bleibt das einzige Skript der Seite.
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
        for symbol, meaning, example in entries:
            rows.append(f'<tr><td class="symbol" align="center">{formula(symbol)}</td>'
                        f'<td class="meaning">{escape(meaning)}</td>'
                        f'<td class="example">{formula(example)}</td></tr>')
        sections.append(
            f'<section id="group{i}"><h2>{escape(topic)}</h2>'
            '<table cellpadding="5" cellspacing="0"><thead><tr>'
            '<th scope="col">Symbol</th><th scope="col">Bedeutung</th>'
            '<th scope="col">Beispiel</th></tr></thead><tbody>'
            + ''.join(rows) + '</tbody></table></section>'
        )
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Mathematische Symbole</title>
{scripts}
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 16px; background: {background}; color: {ink};
        font: 16px/1.4 "Segoe UI", Arial, sans-serif; }}
main {{ max-width: 1050px; margin: auto; }}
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
th, td {{ text-align: left; padding: .62em .7em; border-bottom: 1px solid {line}; }}
th {{ font-size: 14px; background: {panel}; }}
th:first-child, .symbol {{ width: 16%; text-align: center; }}
.symbol {{ font-size: 21px; color: {accent}; }}
.meaning {{ width: 43%; }}
.example {{ white-space: nowrap; font-size: 17px; }}
@media (max-width: 600px) {{
  body {{ padding: 10px; }}
  table, tbody {{ display: block; }}
  thead {{ position: absolute; clip: rect(0,0,0,0); }}
  tbody tr {{ display: grid; grid-template-columns: 24% 76%;
              border-bottom: 1px solid {line}; padding: 8px 0; }}
  td {{ display: block; padding: 4px; border: 0; }}
  .symbol {{ grid-row: 1 / 3; width: auto; align-self: center; font-size: 18px; }}
  .meaning {{ width: auto; }}
  .example {{ font-size: 15px; overflow-x: auto; }}
}}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>Mathematische Symbole</h1>
{''.join(controls)}
{''.join(sections)}
</main></body></html>"""
