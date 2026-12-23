"""Stage 814 – Rechenregeln und Beispiele für das Mathematik-Dock."""
from html import escape
import re
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


class Equation(NamedTuple):
    tex: str
    text: str


class Lesson(NamedTuple):
    title: str
    rule: str
    formula: Equation
    question: str
    steps: tuple
    note: str


# Dieselben Matrixeinträge für MathJax und den QTextBrowser.
# @(...;...) trennt Zeilen durch Semikola und Spalten durch Leerzeichen.
_MATRIX = re.compile(r'@\(([^()]+)\)')


def eq(tex, text=None):
    """Erweitert kompakte Zahlenmatrizen, auch in längeren Gleichungen."""
    def matrix(match, web):
        rows = [row.split() for row in match[1].split(';')]
        if not rows[0] or any(len(row) != len(rows[0]) for row in rows):
            raise ValueError('Ungültige Matrix in ' + match[0])
        if web:
            return (r'\begin{pmatrix}' + r'\\'.join(' & '.join(row) for row in rows)
                    + r'\end{pmatrix}')
        return '[' + ' ; '.join(', '.join(row) for row in rows) + ']'

    if text is None:
        text = tex
    if _MATRIX.findall(tex) != _MATRIX.findall(text):
        raise ValueError('Abweichende Matrixeinträge in der Textfassung')
    return Equation(_MATRIX.sub(lambda m: matrix(m, True), tex).replace('λ', r'\lambda'),
                    _MATRIX.sub(lambda m: matrix(m, False), text).replace('-', '−'))


# Zwei vorhandene Qt-Seiten behalten ihre Schlüssel und ihre Widgets.
LEGACY = {'matrix_multiplication': 'Multiplikation', 'matrix_rotation': '3D Verschieben'}
OVERVIEW = 'matrix_calculations'
LESSONS = {
    'matrix_calc_add': Lesson(
        'Addition',
        'Zwei Matrizen lassen sich addieren, wenn sie gleich viele Zeilen und gleich viele Spalten haben. Addiere jeweils die Einträge an derselben Stelle.',
        eq(r'(A+B)_{ij}=a_{ij}+b_{ij}', '(A + B)ᵢⱼ = aᵢⱼ + bᵢⱼ'),
        'Addiere die beiden Matrizen. In der ersten Zeile treffen dabei zwei negative Zahlen auf positive Zahlen.',
        (eq('@(2 -1;3 4)+@(-5 6;1 2)'),
         eq('=@(2-5 -1+6;3+1 4+2)=@(-3 5;4 6)')),
        'Die Summe hat wieder zwei Zeilen und zwei Spalten. Die Reihenfolge der Summanden ist beliebig.'),
    'matrix_calc_subtract': Lesson(
        'Subtraktion',
        'Subtrahiere bei zwei Matrizen desselben Formats die Einträge positionsweise. Dabei ist die Reihenfolge wichtig.',
        eq(r'(A-B)_{ij}=a_{ij}-b_{ij}', '(A − B)ᵢⱼ = aᵢⱼ − bᵢⱼ'),
        'Ziehe B von A ab. Beachte den negativen Eintrag links unten in B.',
        (eq(r'A=@(4 3;1 6),\quad B=@(2 5;-3 1)', 'A = @(4 3;1 6),  B = @(2 5;-3 1)'),
         eq('A-B=@(4-2 3-5;1+3 6-1)=@(2 -2;4 5)')),
        'Links unten ergibt sich 1 − (−3) = 4. Beim Vertauschen der Matrizen wechseln alle Vorzeichen.'),
    'matrix_calc_scale': Lesson(
        'Multiplikation mit einem Skalar',
        'Multipliziere jeden Eintrag der Matrix mit derselben Zahl. Die Abmessungen bleiben erhalten.',
        eq(r'(\lambda A)_{ij}=\lambda a_{ij}', '(λA)ᵢⱼ = λaᵢⱼ'),
        'Multipliziere die Matrix mit −3.',
        (eq(r'A=@(2 -1;0 4),\qquad \lambda=-3', 'A = @(2 -1;0 4),  λ = −3'),
         eq(r'-3A=-3\cdot@(2 -1;0 4)=@(-6 3;0 -12)', '−3A = −3 · @(2 -1;0 4) = @(-6 3;0 -12)')),
        'Der Eintrag −1 wird zu 3. Die Null bleibt unverändert.'),
    'matrix_calc_divide': Lesson(
        'Division durch einen Skalar',
        'Teile alle Einträge durch dieselbe Zahl ungleich null. Das entspricht der Multiplikation mit ihrem Kehrwert.',
        eq(r'\frac{A}{s}=\frac1s A,\qquad s\ne0', 'A / s = (1/s) · A,  s ≠ 0'),
        'Teile die folgende Matrix durch 4.',
        (eq('A=@(8 -4;12 0)'),
         eq(r'\frac{A}{4}=@(8/4 -4/4;12/4 0/4)=@(2 -1;3 0)', 'A / 4 = @(8/4 -4/4;12/4 0/4) = @(2 -1;3 0)')),
        'Bei einer Gleichung mit einer Matrix als Faktor ist die Seite der Multiplikation entscheidend. Dazu dient das Lernblatt „Matrixgleichungen“.'),
    'matrix_calc_combination': Lesson(
        'Linearkombination',
        'Multipliziere Matrizen gleichen Formats mit ihren jeweiligen Koeffizienten und addiere die Ergebnisse.',
        eq(r'C=\sum_{k=1}^{p}\lambda_k A_k', 'C = λ₁A₁ + … + λₚAₚ'),
        'Berechne 2A − 3B. Multipliziere zuerst die einzelnen Matrizen.',
        (eq(r'A=@(1 2;0 3),\quad B=@(0 1;2 -1)', 'A = @(1 2;0 3), B = @(0 1;2 -1)'),
         eq('2A-3B=@(2 4;0 6)-@(0 3;6 -3)'),
         eq('C=@(2 1;-6 9)')),
        'Der Eintrag rechts unten ist 6 − (−3) = 9.'),
    'matrix_calc_vector': Lesson(
        'Matrix-Vektor-Multiplikation',
        'Bilde das Skalarprodukt jeder Zeile mit dem Spaltenvektor. Eine Matrix mit m Zeilen und n Spalten verarbeitet n Eingabewerte und liefert m Ausgabewerte.',
        eq(r'y_i=\sum_{j=1}^n a_{ij}x_j,\quad \vec y=A\vec x', 'yᵢ = aᵢ₁x₁ + … + aᵢₙxₙ,  y = Ax'),
        'Multipliziere eine 2 × 3-Matrix mit einem Vektor mit drei Komponenten.',
        (eq(r'A\vec x=@(1 2 -1;0 3 2)@(2;1;4)', 'Ax = @(1 2 -1;0 3 2) · @(2;1;4)'),
         eq(r'\vec y=@(2+2-4;0+3+8)=@(0;11)', 'y = @(2+2-4;0+3+8) = @(0;11)')),
        'Die beiden Zeilen liefern die Werte 0 und 11.'),
    'matrix_calc_hadamard': Lesson(
        'Hadamard-Produkt',
        'Multipliziere bei Matrizen gleichen Formats die jeweils übereinanderliegenden Einträge. Es werden keine Produkte aufsummiert.',
        eq(r'(A\circ B)_{ij}=a_{ij}b_{ij}', '(A ∘ B)ᵢⱼ = aᵢⱼ · bᵢⱼ'),
        'Berechne das elementweise Produkt der beiden Matrizen.',
        (eq(r'A\circ B=@(1 2;3 4)\circ@(5 0;-1 2)', 'A ∘ B = @(1 2;3 4) ∘ @(5 0;-1 2)'),
         eq(r'A\circ B=@(5 0;-3 8)', 'A ∘ B = @(5 0;-3 8)')),
        'Oben rechts ergibt sich 2 · 0 = 0. Das gewöhnliche Matrixprodukt hätte dort den Wert 4.'),
    'matrix_calc_kronecker': Lesson(
        'Kronecker-Produkt',
        'Ersetze jeden Eintrag von A durch einen Block, der aus diesem Eintrag mal B besteht. Die Anzahlen der Zeilen und Spalten multiplizieren sich jeweils.',
        eq(r'A\otimes B=(a_{ij}B)_{i,j}', 'A ⊗ B = Blockmatrix mit Blöcken aᵢⱼ · B'),
        'Bilde das Kronecker-Produkt einer 2 × 2-Matrix mit einer Zeile.',
        (eq(r'A=@(1 2;-1 0),\quad B=@(3 4)', 'A = @(1 2;-1 0), B = @(3 4)'),
         eq(r'A\otimes B=@(B 2B;-B 0B)=@(3 4 6 8;-3 -4 0 0)', 'A ⊗ B = @(B 2B;-B 0B) = @(3 4 6 8;-3 -4 0 0)')),
        'Es entstehen zwei Zeilen mit je vier Spalten. Der Block rechts unten enthält nur Nullen.'),
    'matrix_calc_transpose': Lesson(
        'Transponieren',
        'Vertausche die Zeilen mit den Spalten. Zeile i wird zu Spalte i.',
        eq(r'(A^{\mathsf T})_{ij}=a_{ji}', '(Aᵀ)ᵢⱼ = aⱼᵢ'),
        'Transponiere diese Matrix mit zwei Zeilen und drei Spalten.',
        (eq('A=@(1 2 3;4 5 6)'),
         eq(r'A^{\mathsf T}=@(1 4;2 5;3 6)', 'Aᵀ = @(1 4;2 5;3 6)')),
        'Die transponierte Matrix hat drei Zeilen und zwei Spalten. Erneutes Transponieren ergibt wieder A.'),
    'matrix_calc_adjoint': Lesson(
        'Adjungierte Matrix',
        'Transponiere die komplexe Matrix und konjugiere jeden Eintrag. Beim Konjugieren wechselt der Imaginärteil das Vorzeichen.',
        eq(r'A^{\mathsf H}=\overline{A}^{\mathsf T},\qquad (A^{\mathsf H})_{ij}=\overline{a_{ji}}',
           'Aᴴ = konjugiert(A)ᵀ,  (Aᴴ)ᵢⱼ = konjugiert(aⱼᵢ)'),
        'Bestimme die konjugiert transponierte Matrix. Hier ist i die imaginäre Einheit.',
        (eq(r'A=@(1+i 2;i 3-i),\quad A^{\mathsf T}=@(1+i i;2 3-i)', 'A = @(1+i 2;i 3-i), Aᵀ = @(1+i i;2 3-i)'),
         eq(r'A^{\mathsf H}=@(1-i -i;2 3+i)', 'Aᴴ = @(1-i -i;2 3+i)')),
        'Bei reellen Matrizen stimmen die adjungierte und die transponierte Matrix überein.'),
    'matrix_calc_power': Lesson(
        'Matrizen potenzieren',
        'Multipliziere eine quadratische Matrix wiederholt mit sich selbst. Die nullte Potenz ist die Einheitsmatrix I. Negative ganzzahlige Exponenten erfordern eine invertierbare Matrix.',
        eq(r'A^0=I,\quad A^{k+1}=A^k A,\quad k\ge0', 'A⁰ = I,  Aᵏ⁺¹ = Aᵏ · A für ganze k ≥ 0'),
        'Berechne die dritte Potenz. Bestimme zuerst das Quadrat mit der Zeile-mal-Spalte-Regel.',
        (eq(r'A=@(1 2;0 1),\qquad A^2=@(1 4;0 1)', 'A = @(1 2;0 1),  A² = @(1 4;0 1)'),
         eq(r'A^3=A^2A=@(1 4;0 1)@(1 2;0 1)=@(1 6;0 1)', 'A³ = A² · A = @(1 4;0 1) · @(1 2;0 1) = @(1 6;0 1)')),
        'Der Eintrag oben rechts wächst bei jeder Multiplikation mit A um zwei.'),
    'matrix_calc_trace': Lesson(
        'Spur',
        'Die Spur einer quadratischen Matrix ist die Summe ihrer Hauptdiagonaleinträge.',
        eq(r'\operatorname{tr}(A)=\sum_{i=1}^{n}a_{ii}', 'tr(A) = a₁₁ + … + aₙₙ'),
        'Lies die Werte von links oben nach rechts unten ab.',
        (eq('A=@(2 4 0;1 -3 5;6 0 7)'),
         eq(r'\operatorname{tr}(A)=2+(-3)+7=6', 'tr(A) = 2 + (−3) + 7 = 6')),
        'Die übrigen sechs Einträge haben keinen Einfluss auf die Spur.'),
    'matrix_calc_norm': Lesson(
        'Frobeniusnorm',
        'Quadriere die Beträge aller Einträge, addiere die Quadrate und ziehe die Quadratwurzel. Auch rechteckige Matrizen haben eine Frobeniusnorm.',
        eq(r'\|A\|_{\mathrm F}=\sqrt{\sum_{i=1}^{m}\sum_{j=1}^{n}|a_{ij}|^2}', '‖A‖F = √(Summe aller |aᵢⱼ|²)'),
        'Bestimme die Frobeniusnorm der folgenden Matrix.',
        (eq('A=@(1 -2;2 4)'),
         eq(r'\|A\|_{\mathrm F}=\sqrt{1+4+4+16}=\sqrt{25}=5', '‖A‖F = √(1 + 4 + 4 + 16) = √25 = 5')),
        'Im Unterschied zur Spur gehen auch die Einträge außerhalb der Hauptdiagonale in diese Rechnung ein.'),
    'matrix_calc_det2': Lesson(
        'Determinante einer 2×2-Matrix',
        'Multipliziere die beiden Einträge der Hauptdiagonale und ziehe das Produkt der Gegendiagonale ab.',
        eq(r'\det @(a b;c d)=ad-bc', 'det @(a b;c d) = a · d − b · c'),
        'Prüfe anhand der Determinante, ob A invertierbar ist.',
        (eq('A=@(4 7;2 6)'),
         eq(r'\det A=4\cdot6-7\cdot2=24-14=10', 'det A = 4 · 6 − 7 · 2 = 24 − 14 = 10')),
        'Die Determinante ist ungleich null. Daher besitzt A eine Inverse.'),
    'matrix_calc_sarrus': Lesson(
        'Determinante nach Sarrus',
        'Die Regel von Sarrus gilt für 3 × 3-Matrizen. Schreibe die ersten beiden Spalten rechts noch einmal an. Addiere die drei absteigenden Diagonalprodukte und ziehe die drei aufsteigenden ab.',
        eq(r'\det @(a b c;d e f;g h i)=aei+bfg+cdh-ceg-bdi-afh',
           'det @(a b c;d e f;g h i) = aei + bfg + cdh − ceg − bdi − afh'),
        'Bestimme die Determinante. Die Nullen lassen drei der sechs Produkte verschwinden.',
        (eq('A=@(1 2 3;0 4 5;1 0 6)'),
         eq(r'\det A=(24+10+0)-(12+0+0)=22', 'det A = (24 + 10 + 0) − (12 + 0 + 0) = 22')),
        'Für größere quadratische Matrizen eignen sich die Laplace-Entwicklung oder das Gauß-Verfahren.'),
    'matrix_calc_laplace': Lesson(
        'Laplace-Entwicklung',
        'Wähle eine Zeile i mit möglichst vielen Nullen. Streiche für jeden Eintrag die Zeile i und die Spalte j, um die Untermatrix Mᵢⱼ zu erhalten. Das Vorzeichen wechselt schachbrettartig.',
        eq(r'\det A=\sum_{j=1}^n(-1)^{i+j}a_{ij}\det M_{ij}', 'det A = Σⱼ (−1)ⁱ⁺ʲ · aᵢⱼ · det Mᵢⱼ'),
        'Entwickle nach der ersten Zeile. Nur der Eintrag in Spalte 2 trägt bei.',
        (eq('A=@(0 2 0;3 1 4;5 0 6)'),
         eq(r'\det A=-2\det @(3 4;5 6)', 'det A = −2 · det @(3 4;5 6)'),
         eq(r'\det A=-2(18-20)=4', 'det A = −2 · (18 − 20) = 4')),
        'Der Vorzeichenfaktor ist (−1)³ = −1. Die Determinante der Untermatrix ist −2.'),
    'matrix_calc_inverse': Lesson(
        'Inverse Matrix',
        'Eine quadratische Matrix ist genau dann invertierbar, wenn ihre Determinante ungleich null ist. Für das Format 2 × 2 gibt es eine direkte Formel.',
        eq(r'A=@(a b;c d),\quad A^{-1}=\frac1{ad-bc}@(d -b;-c a)',
           'A = @(a b;c d),  A⁻¹ = 1/(ad − bc) · @(d -b;-c a)'),
        'Berechne die Inverse. Vertausche die Einträge auf der Hauptdiagonale und ändere die Vorzeichen der beiden anderen Einträge.',
        (eq(r'A=@(4 7;2 6),\quad\det A=24-14=10', 'A = @(4 7;2 6),  det A = 24 − 14 = 10'),
         eq(r'A^{-1}=\frac1{10}@(6 -7;-2 4)', 'A⁻¹ = (1/10) · @(6 -7;-2 4)'),
         eq(r'AA^{-1}=\frac1{10}@(10 0;0 10)=I_2', 'A · A⁻¹ = (1/10) · @(10 0;0 10) = I₂')),
        'Die Probe ergibt die Einheitsmatrix. Bei einer Determinante von null wäre der Bruch nicht definiert.'),
    'matrix_calc_equation': Lesson(
        'Matrixgleichungen',
        'Zum Auflösen einer Matrixgleichung multipliziert man mit der Inversen auf der passenden Seite. Eine allgemeine Division zweier Matrizen ist nicht definiert. A muss hier invertierbar sein.',
        eq(r'AX=B\Rightarrow X=A^{-1}B,\qquad XA=B\Rightarrow X=BA^{-1}',
           'AX = B ⇒ X = A⁻¹B,  XA = B ⇒ X = BA⁻¹'),
        'Löse AX = B. Weil A links von X steht, multipliziere beide Seiten von links mit der Inversen.',
        (eq(r'A=@(1 1;0 1),\quad B=@(3 5;1 2)', 'A = @(1 1;0 1),  B = @(3 5;1 2)'),
         eq(r'X=@(1 -1;0 1)@(3 5;1 2)=@(2 3;1 2)', 'X = @(1 -1;0 1) · @(3 5;1 2) = @(2 3;1 2)'),
         eq(r'AX=@(1 1;0 1)@(2 3;1 2)=@(3 5;1 2)=B', 'AX = @(1 1;0 1) · @(2 3;1 2) = @(3 5;1 2) = B')),
        'Die Probe bestätigt die Lösung. Bei XA = B ergäbe sich hier eine andere Matrix.'),
    'matrix_calc_rows': Lesson(
        'Elementare Zeilenumformungen',
        'Du darfst zwei Zeilen vertauschen, eine Zeile mit einer Zahl ungleich null multiplizieren oder ein Vielfaches einer anderen Zeile addieren. Bei einem Gleichungssystem wird die rechte Seite stets mit umgeformt.',
        eq(r'Z_i\leftrightarrow Z_j,\quad Z_i\gets cZ_i\ (c\ne0),\quad Z_i\gets Z_i+kZ_j\ (i\ne j)',
           'Zᵢ ↔ Zⱼ,  Zᵢ ← cZᵢ (c ≠ 0),  Zᵢ ← Zᵢ + kZⱼ (i ≠ j)'),
        'Erzeuge eine Null links unten. Ziehe das Dreifache der ersten Zeile von der zweiten ab.',
        (eq(r'@(1 2;3 7)\xrightarrow{Z_2\gets Z_2-3Z_1}@(1 2;0 1)',
            '@(1 2;3 7) → Z₂ ← Z₂ − 3Z₁ → @(1 2;0 1)'),
         eq(r'(3,7)-3(1,2)=(0,1)', '(3, 7) − 3 · (1, 2) = (0, 1)')),
        'Alle drei Schritte sind umkehrbar und erhalten den Rang der Matrix.'),
    'matrix_calc_rank': Lesson(
        'Rang einer Matrix',
        'Bringe die Matrix mit elementaren Zeilenumformungen in Zeilenstufenform. Die Anzahl der verbleibenden Nichtnullzeilen ist der Rang.',
        eq(r'\operatorname{rang}(A)=\dim(\operatorname{Bild} A)\le\min(m,n)',
           'rang(A) = Dimension des Bildes von A ≤ min(m, n)'),
        'Ziehe zweimal die erste Zeile von der zweiten ab und vertausche danach die zweite und dritte Zeile.',
        (eq(r'@(1 2 3;2 4 6;0 1 1)\longrightarrow @(1 2 3;0 0 0;0 1 1)',
            '@(1 2 3;2 4 6;0 1 1) → @(1 2 3;0 0 0;0 1 1)'),
         eq(r'@(1 2 3;0 1 1;0 0 0)\quad\Rightarrow\quad\operatorname{rang}(A)=2',
            '@(1 2 3;0 1 1;0 0 0) ⇒ rang(A) = 2')),
        'Die ursprüngliche zweite Zeile war ein Vielfaches der ersten. Es bleiben zwei unabhängige Zeilen.'),
    'matrix_calc_gauss': Lesson(
        'Lineare Gleichungssysteme mit Gauß',
        'Schreibe die Koeffizienten von Ax = b zusammen mit der rechten Seite in eine erweiterte Matrix. Erzeuge unter den führenden Einträgen Nullen und löse anschließend von unten nach oben.',
        eq(r'Z_i\gets Z_i-\frac{a_{ik}}{a_{kk}}Z_k,\qquad i>k,\ a_{kk}\ne0',
           'Zᵢ ← Zᵢ − (aᵢₖ / aₖₖ) Zₖ für i > k und aₖₖ ≠ 0'),
        'Löse x + y = 5 und 2x − y = 1. Ziehe zweimal die erste Zeile von der zweiten ab.',
        (eq(r'\left(\begin{array}{cc|c}1&1&5\\2&-1&1\end{array}\right)\longrightarrow'
            r'\left(\begin{array}{cc|c}1&1&5\\0&-3&-9\end{array}\right)',
            '[1, 1 | 5 ; 2, −1 | 1] → [1, 1 | 5 ; 0, −3 | −9]'),
         eq(r'-3y=-9\Rightarrow y=3,\qquad x=5-3=2', '−3y = −9 ⇒ y = 3,  x = 5 − 3 = 2'),
         eq(r'\vec x=@(2;3)', 'x = @(2;3)')),
        'Die Probe ergibt 2 + 3 = 5 und 2 · 2 − 3 = 1. Bei einem Nullpivot kann ein Zeilentausch nötig sein.'),
    'matrix_calc_jordan': Lesson(
        'Gauß-Jordan-Verfahren',
        'Schreibe rechts neben die quadratische Matrix A die Einheitsmatrix. Forme beide Blöcke gemeinsam um. Lässt sich die linke Seite zur Einheitsmatrix reduzieren, steht rechts die Inverse.',
        eq(r'(A\mid I)\longrightarrow(I\mid A^{-1})', '(A | I) → (I | A⁻¹)'),
        'Subtrahiere zuerst das Doppelte der ersten Zeile von der zweiten. Ziehe dann die neue zweite Zeile von der ersten ab.',
        (eq(r'\left(\begin{array}{cc|cc}1&1&1&0\\2&3&0&1\end{array}\right)\longrightarrow'
            r'\left(\begin{array}{cc|cc}1&1&1&0\\0&1&-2&1\end{array}\right)',
            '[1, 1 | 1, 0 ; 2, 3 | 0, 1] → [1, 1 | 1, 0 ; 0, 1 | −2, 1]'),
         eq(r'\left(\begin{array}{cc|cc}1&0&3&-1\\0&1&-2&1\end{array}\right)'
            r'\Rightarrow A^{-1}=@(3 -1;-2 1)', '[1, 0 | 3, −1 ; 0, 1 | −2, 1] ⇒ A⁻¹ = @(3 -1;-2 1)')),
        'Das Verfahren funktioniert auch bei größeren invertierbaren Matrizen.'),
    'matrix_calc_cramer': Lesson(
        'Cramersche Regel',
        'Bei einem quadratischen Gleichungssystem Ax = b mit Determinante ungleich null ersetzt du für jede Unbekannte die entsprechende Spalte von A durch b. So entsteht Aᵢ.',
        eq(r'x_i=\frac{\det A_i}{\det A},\qquad \det A\ne0', 'xᵢ = det(Aᵢ) / det(A),  det(A) ≠ 0'),
        'Löse x + y = 5 und 2x − y = 1 mit Determinanten.',
        (eq(r'D=\det @(1 1;2 -1)=-3', 'D = det @(1 1;2 -1) = −3'),
         eq(r'D_x=\det @(5 1;1 -1)=-6,\quad D_y=\det @(1 5;2 1)=-9',
            'Dₓ = det @(5 1;1 -1) = −6, Dᵧ = det @(1 5;2 1) = −9'),
         eq(r'x=\frac{-6}{-3}=2,\qquad y=\frac{-9}{-3}=3', 'x = −6 / (−3) = 2,  y = −9 / (−3) = 3')),
        'Das Gauß-Beispiel liefert für dasselbe Gleichungssystem dieselbe Lösung.'),
    'matrix_calc_eigenvalues': Lesson(
        'Eigenwerte',
        'Ein Eigenwert λ einer quadratischen Matrix A besitzt einen Eigenvektor v ungleich null mit Av = λv. Die Eigenwerte sind die Nullstellen des charakteristischen Polynoms.',
        eq(r'p_A(\lambda)=\det(\lambda I-A)=0', 'pₐ(λ) = det(λI − A) = 0'),
        'Bestimme die beiden Eigenwerte der symmetrischen Matrix A.',
        (eq(r'A=@(2 1;1 2),\quad\lambda I-A=@(λ-2 -1;-1 λ-2)',
            'A = @(2 1;1 2), λI − A = @(λ-2 -1;-1 λ-2)'),
         eq(r'p_A(\lambda)=(\lambda-2)^2-1=(\lambda-3)(\lambda-1)', 'pₐ(λ) = (λ − 2)² − 1 = (λ − 3)(λ − 1)'),
         eq(r'\lambda_1=3,\qquad\lambda_2=1', 'λ₁ = 3,  λ₂ = 1')),
        'Die Summe der beiden Eigenwerte ist die Spur 4. Ihr Produkt ist die Determinante 3.'),
    'matrix_calc_eigenvectors': Lesson(
        'Eigenvektoren',
        'Setze einen bekannten Eigenwert λ ein und löse das homogene Gleichungssystem. Jeder von null verschiedene Lösungsvektor ist ein Eigenvektor zu λ.',
        eq(r'(A-\lambda I)\vec v=\vec0,\qquad \vec v\ne\vec0', '(A − λI)v = 0,  v ≠ 0'),
        'Bestimme für die Matrix aus dem Eigenwertbeispiel einen Eigenvektor zum Eigenwert 3.',
        (eq(r'A-3I=@(2 1;1 2)-@(3 0;0 3)=@(-1 1;1 -1)', 'A − 3I = @(2 1;1 2) − @(3 0;0 3) = @(-1 1;1 -1)'),
         eq(r'-x+y=0\Rightarrow y=x,\qquad \vec v=@(1;1)', '−x + y = 0 ⇒ y = x,  v = @(1;1)'),
         eq(r'A\vec v=@(3;3)=3@(1;1)', 'Av = @(3;3) = 3 · @(1;1)')),
        'Alle von null verschiedenen Vielfachen von (1, 1) sind ebenfalls Eigenvektoren zu 3.'),
    'matrix_calc_diagonalization': Lesson(
        'Diagonalisierung',
        'Hat eine n × n-Matrix n linear unabhängige Eigenvektoren, bilde aus ihnen die Spalten von P. Trage die zugehörigen Eigenwerte in derselben Reihenfolge auf die Diagonale von D ein.',
        eq(r'P^{-1}AP=D\quad\Longleftrightarrow\quad A=PDP^{-1}', 'P⁻¹AP = D ⇔ A = PDP⁻¹'),
        'Verwende für A die Eigenvektoren (1, 1) und (1, −1) mit den Eigenwerten 3 und 1.',
        (eq(r'A=@(2 1;1 2),\quad P=@(1 1;1 -1)', 'A = @(2 1;1 2),  P = @(1 1;1 -1)'),
         eq(r'AP=@(3 1;3 -1),\qquad P^{-1}=\frac12@(1 1;1 -1)',
            'AP = @(3 1;3 -1),  P⁻¹ = (1/2) · @(1 1;1 -1)'),
         eq(r'D=P^{-1}AP=@(3 0;0 1)', 'D = P⁻¹AP = @(3 0;0 1)')),
        'Potenzen von A lassen sich nun über die Potenzen der Diagonaleinträge von D berechnen.'),
    'matrix_calc_lu': Lesson(
        'LU-Zerlegung',
        'Bringe A mit Gauß-Schritten in obere Dreiecksform U. Speichere die Eliminationsfaktoren unter der Hauptdiagonale von L. Die Diagonale von L enthält Einsen.',
        eq(r'A=LU,\qquad \ell_{21}=\frac{a_{21}}{a_{11}}\quad(a_{11}\ne0)',
           'A = LU,  ℓ₂₁ = a₂₁ / a₁₁ für a₁₁ ≠ 0'),
        'Zerlege die folgende Matrix ohne Zeilentausch. Subtrahiere dreimal die erste Zeile von der zweiten.',
        (eq(r'A=@(2 1;6 5),\qquad \ell_{21}=\frac62=3', 'A = @(2 1;6 5),  ℓ₂₁ = 6/2 = 3'),
         eq(r'L=@(1 0;3 1),\quad U=@(2 1;0 2)', 'L = @(1 0;3 1),  U = @(2 1;0 2)'),
         eq(r'LU=@(1 0;3 1)@(2 1;0 2)=@(2 1;6 5)', 'LU = @(1 0;3 1) · @(2 1;0 2) = @(2 1;6 5)')),
        'Sind Zeilentausche erforderlich, beschreibt eine Permutationsmatrix P die Umordnung in PA = LU.'),
    'matrix_calc_qr': Lesson(
        'QR-Zerlegung',
        'Für eine reelle Matrix mit linear unabhängigen Spalten liefert die reduzierte QR-Zerlegung eine Matrix Q mit orthonormalen Spalten und eine obere Dreiecksmatrix R.',
        eq(r'A=QR,\qquad Q^{\mathsf T}Q=I,\qquad R=Q^{\mathsf T}A', 'A = QR,  QᵀQ = I,  R = QᵀA'),
        'Die Spalten dieser Matrix stehen bereits senkrecht aufeinander. Teile sie durch ihre Längen 5 und 10.',
        (eq(r'A=@(3 -8;4 6),\qquad Q=\frac15@(3 -4;4 3)', 'A = @(3 -8;4 6),  Q = (1/5) · @(3 -4;4 3)'),
         eq(r'R=\frac15@(3 4;-4 3)@(3 -8;4 6)=@(5 0;0 10)', 'R = (1/5) · @(3 4;-4 3) · @(3 -8;4 6) = @(5 0;0 10)')),
        'Hier ist R sogar diagonal. Bei nicht orthogonalen Spalten muss man zunächst die Anteile in den bisherigen Basisrichtungen entfernen.'),
    'matrix_calc_scale3d': Lesson(
        '3D-Skalierung',
        'Skaliere einen Punkt relativ zum Ursprung, indem du die Streckfaktoren für die drei Achsen auf die Diagonale einer Matrix setzt.',
        eq(r'S=\operatorname{diag}(s_x,s_y,s_z),\quad \vec p^{\,\prime}=S\vec p',
           'S = diag(sₓ, sᵧ, s_z),  p′ = S · p'),
        'Verdopple die x-Koordinate von P(2 | 4 | 3), halbiere die y-Koordinate und lasse z unverändert.',
        (eq(r'S\vec p=@(2 0 0;0 1/2 0;0 0 1)@(2;4;3)', 'S · p = @(2 0 0;0 1/2 0;0 0 1) · @(2;4;3)'),
         eq(r'\vec p^{\,\prime}=@(4;2;3)', 'p′ = @(4;2;3)')),
        'Der neue Punkt liegt bei P′(4 | 2 | 3). Der Ursprung bleibt fest.'),
    'matrix_calc_translation': Lesson(
        '3D-Translation mit homogenen Koordinaten',
        'Ergänze einen dreidimensionalen Punkt um die vierte Koordinate 1. In der letzten Spalte einer 4 × 4-Matrix stehen dann die drei Verschiebungswerte über einer Eins.',
        eq(r'T=\begin{pmatrix}1&0&0&t_x\\0&1&0&t_y\\0&0&1&t_z\\0&0&0&1\end{pmatrix},'
           r'\quad T@(x;y;z;1)=\begin{pmatrix}x+t_x\\y+t_y\\z+t_z\\1\end{pmatrix}',
           'T = [1,0,0,tₓ ; 0,1,0,tᵧ ; 0,0,1,t_z ; 0,0,0,1],  T · @(x;y;z;1) = [x+tₓ ; y+tᵧ ; z+t_z ; 1]'),
        'Verschiebe den Punkt P(1 | 2 | 3) um den Vektor (4, −2, 1).',
        (eq(r'@(1 0 0 4;0 1 0 -2;0 0 1 1;0 0 0 1)@(1;2;3;1)=@(1+4;2-2;3+1;1)',
            '@(1 0 0 4;0 1 0 -2;0 0 1 1;0 0 0 1) · @(1;2;3;1) = @(1+4;2-2;3+1;1)'),
         eq(r'\vec p_h^{\,\prime}=@(5;0;4;1)', 'p′ₕ = @(5;0;4;1)')),
        'Der verschobene Punkt ist P′(5 | 0 | 4). Ein Richtungsvektor erhält als vierte Koordinate 0 und bleibt bei dieser Verschiebung unverändert.')
}


PRODUCT = Lesson(
    'Matrixmultiplikation',
    'Die Spaltenzahl von A muss der Zeilenzahl von B entsprechen. Für den Eintrag in Zeile i und Spalte j multiplizierst du die i-te Zeile von A mit der j-ten Spalte von B.',
    eq(r'A_{m\times n}B_{n\times p}=C_{m\times p},\quad c_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj}',
       'A (m × n) · B (n × p) = C (m × p),  cᵢⱼ = Σₖ aᵢₖ bₖⱼ'),
    'Bestimme zuerst den Eintrag oben rechts. Berechne die drei anderen Einträge nach derselben Regel.',
    (eq(r'A=@(1 2;3 4),\quad B=@(5 0;-1 2)', 'A = @(1 2;3 4), B = @(5 0;-1 2)'),
     eq(r'c_{12}=1\cdot0+2\cdot2=4', 'c₁₂ = 1 · 0 + 2 · 2 = 4'),
     eq(r'AB=@(3 4;11 8)', 'AB = @(3 4;11 8)')),
    'Im Unterknoten „Multiplikation“ kannst du eigene Werte einsetzen. Das Hadamard-Produkt verwendet dieselben Beispielmatrizen und zeigt den Unterschied zur elementweisen Multiplikation.')


def _tree_items():
    for key, lesson in LESSONS.items():
        if key == 'matrix_calc_scale':
            yield 'matrix_multiplication', LEGACY['matrix_multiplication']
        yield key, lesson.title
    yield 'matrix_rotation', LEGACY['matrix_rotation']


MATRIX_ITEMS = tuple(_tree_items())
MATRIX_TITLES = {OVERVIEW: 'Rechnen mit Matrizen', **{k: v.title for k, v in LESSONS.items()}}


def _equation(expression, mathjax):
    contents = r'\[' + escape(expression.tex) + r'\]' if mathjax else escape(expression.text)
    return '<div class="equation" align="center">' + contents + '</div>'


def matrix_body(key, mathjax=False):
    lesson = PRODUCT if key == OVERVIEW else LESSONS[key]
    parts = []
    if key == OVERVIEW:
        parts.append('<p>Die Unterknoten enthalten Rechenregeln und Beispiele. '
                     'Die folgende Rechnung zeigt, wie die Abmessungen zweier Matrizen das Produkt bestimmen.</p>'
                     '<h2>Matrixmultiplikation</h2>')
    else:
        parts.append('<h2>Rechenregel</h2>')
    parts.extend(('<p>' + escape(lesson.rule) + '</p>', '<h2>Mathematische Formel</h2>',
                  _equation(lesson.formula, mathjax), '<h2>Beispiel</h2>',
                  '<p>' + escape(lesson.question) + '</p>'))
    parts.extend(_equation(step, mathjax) for step in lesson.steps[:-1])
    parts.extend(('<h2>Ergebnis</h2>', _equation(lesson.steps[-1], mathjax),
                  '<p class="note">' + escape(lesson.note) + '</p>'))
    if key == OVERVIEW:
        parts.append('<h2>Rechenarten und Anwendungen</h2><ol>' + ''.join(
            '<li>' + escape(title) + '</li>' for _, title in MATRIX_ITEMS) + '</ol>')
    return ''.join(parts)


def matrix_html(key, dark, web=True):
    title = escape(MATRIX_TITLES[key])
    scripts = mathjax_head() if web else ''
    body = matrix_body(key, bool(scripts))
    bg, fg, accent, panel = (
        ('#151e2b', '#f0f6fc', '#ff8585', '#1d2b3d') if dark else
        ('#f8f6f1', '#181818', '#ad2222', '#efebe3'))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{title}</title>
{scripts}
<style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px "Segoe UI",sans-serif; line-height:1.55; }}
main {{ max-width:860px; margin:auto; }}
h1 {{ color:{accent}; font-size:26px; margin:0 0 .6em; }}
h2 {{ color:{accent}; font-size:19px; margin:1.15em 0 .4em; }}
p {{ margin:.45em 0 .8em; }}
.equation {{ background:{panel}; font-size:19px; overflow-x:auto; padding:12px;
             margin:10px 0; border-radius:5px; }}
.equation mjx-container[display="true"] {{ margin:.35em 0 !important; min-width:max-content; }}
.note {{ padding:6px 0 6px 12px; border-left:3px solid {accent}; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
