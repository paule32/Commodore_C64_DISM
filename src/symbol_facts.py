"""Stage 831 – Nachschlagewerk für mathematische Zeichen."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from math_symbols_fact import SYMBOL_GROUPS, math_symbols_html
from symbol_diagrams import diagram


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: str
    plain: str
    question: str
    example: str
    result: str
    explanation: str
    symbol: str = ''
    tex: str = ''


ROOT = 'math_symbols'
BRANCHES = {
    'symbol_arithmetic': (
        'symbol_add', 'symbol_subtract', 'symbol_times',
        'symbol_dot', 'symbol_divide', 'symbol_obelus',
        'symbol_fraction', 'symbol_percent'),
    'symbol_compare': (
        'symbol_equal', 'symbol_unequal', 'symbol_less',
        'symbol_greater', 'symbol_le', 'symbol_ge',
        'symbol_approx', 'symbol_proportional'),
    'symbol_algebra': (
        'symbol_plusminus', 'symbol_power', 'symbol_sqrt',
        'symbol_root', 'symbol_abs', 'symbol_factorial',
        'symbol_log', 'symbol_mod'),
    'symbol_numbers': (
        'symbol_natural', 'symbol_integer', 'symbol_rational',
        'symbol_real', 'symbol_complex', 'symbol_imaginary',
        'symbol_in', 'symbol_notin'),
    'symbol_sets': (
        'symbol_empty', 'symbol_subset', 'symbol_proper',
        'symbol_union', 'symbol_intersect', 'symbol_difference',
        'symbol_size', 'symbol_powerset'),
    'symbol_logic': (
        'symbol_not', 'symbol_and', 'symbol_or',
        'symbol_implies', 'symbol_iff', 'symbol_forall',
        'symbol_exists', 'symbol_unique'),
    'symbol_geometry': (
        'symbol_angle', 'symbol_degree', 'symbol_parallel',
        'symbol_perp', 'symbol_triangle', 'symbol_congruent',
        'symbol_similar', 'symbol_pi'),
    'symbol_calculus': (
        'symbol_delta', 'symbol_sum', 'symbol_product',
        'symbol_infinity', 'symbol_limit', 'symbol_derivative',
        'symbol_partial', 'symbol_integral'),
    'symbol_functions': (
        'symbol_arrow', 'symbol_maps', 'symbol_value',
        'symbol_compose', 'symbol_inverse', 'symbol_closed',
        'symbol_open', 'symbol_halfopen'),
    'symbol_linear': (
        'symbol_vector', 'symbol_norm', 'symbol_inner',
        'symbol_cross', 'symbol_transpose', 'symbol_det',
        'symbol_identity', 'symbol_matrix_inverse'),
    'symbol_stats': (
        'symbol_omega', 'symbol_prob', 'symbol_complement',
        'symbol_conditional', 'symbol_expect', 'symbol_mean',
        'symbol_variance', 'symbol_sigma'),
    'symbol_discrete': (
        'symbol_divides', 'symbol_notdivides', 'symbol_gcd',
        'symbol_lcm', 'symbol_congruence', 'symbol_binomial',
        'symbol_floor', 'symbol_ceil'),
}

PAGES = {
    'symbol_arithmetic': Lesson(
        'Rechnen',
        'Rechenzeichen legen fest, wie Zahlen miteinander verknüpft werden. Klammern kennzeichnen Teilausdrücke, die zuerst ausgewertet werden.',
        r"a + b \cdot c = a + \left(b \cdot c\right)",
        'a + b · c = a + (b · c)',
        'Wie unterscheiden sich die Ergebnisse mit und ohne Klammer um die Summe?',
        r"2 + 3 \cdot 4 = 14,\quad \left(2 + 3\right) \cdot 4 = 20",
        '2 + 3 · 4 = 14,  (2 + 3) · 4 = 20',
        'Ohne die Klammer wird zuerst multipliziert. Im zweiten Term bildet die Summe 5 den ersten Faktor.'),
    'symbol_add': Lesson(
        'Addition',
        'Das Pluszeichen verbindet zwei Summanden zu einer Summe. Eine positive Zahl zu addieren entspricht auf der Zahlengeraden einer Bewegung nach rechts.',
        r"s = a + b = b + a",
        's = a + b = b + a',
        'Auf dem Zahlenstrahl startest du bei −2 und gehst 5 Schritte nach rechts. Wo landest du?',
        r"-2 + 5 = 3",
        '−2 + 5 = 3',
        'Zwei Schritte führen zur Null, drei weitere zum Ergebnis. Die Gegenprobe lautet 3 − 5 = −2.',
        '+', r"+"),
    'symbol_subtract': Lesson(
        'Subtraktion',
        'Beim Minuszeichen zwischen zwei Zahlen wird der Subtrahend b vom Minuenden a abgezogen. Vor einer einzelnen Zahl kennzeichnet das Minus deren Gegenzahl.',
        r"a - b = a + \left(-b\right)",
        'a − b = a + (−b)',
        'Was passiert, wenn man von 7 die Zahl −3 abzieht?',
        r"7 - \left(-3\right) = 7 + 3 = 10",
        '7 − (−3) = 7 + 3 = 10',
        'Die Gegenzahl von −3 ist +3. Deshalb wächst der Wert in diesem Beispiel.',
        '−', r"-"),
    'symbol_times': Lesson(
        'Malkreuz',
        'Das Malkreuz steht zwischen zwei Faktoren. Für eine positive ganze Anzahl n gleicher Gruppen gibt das Produkt die Gesamtzahl an.',
        r"n \times a = a + \ldots + a\quad \left(n\,\text{Summanden}\right)",
        'n × a = a + … + a  (n Summanden)',
        'Ein Regal hat vier Fächer mit je drei Büchern. Wie viele Bücher stehen darin?',
        r"4 \times 3 = 3 + 3 + 3 + 3 = 12",
        '4 × 3 = 3 + 3 + 3 + 3 = 12',
        'Die vier Gruppen enthalten jeweils drei Bücher. Das Malkreuz unterscheidet sich typografisch von der Variablen x.',
        '×', r"\times"),
    'symbol_dot': Lesson(
        'Malpunkt',
        'Der mittig gesetzte Punkt kennzeichnet die Multiplikation. Zwischen einer Zahl und einer Variablen lässt man ihn häufig weg.',
        r"a \cdot \left(b + c\right) = a \cdot b + a \cdot c",
        'a · (b + c) = a · b + a · c',
        'Zerlege die Rechnung 6 · 14 in zwei Teilprodukte.',
        r"6 \cdot \left(10 + 4\right) = 60 + 24 = 84",
        '6 · (10 + 4) = 60 + 24 = 84',
        'Im Term 6x steht zwischen 6 und x derselbe Multiplikationsoperator. Bei reinen Zahlen verhindert der Punkt Verwechslungen.',
        '⋅', r"\cdot"),
    'symbol_divide': Lesson(
        'Division mit Doppelpunkt',
        'Der Doppelpunkt bezeichnet den Quotienten aus Dividend a und Divisor b. Gesucht ist der Faktor, der mit b multipliziert wieder a ergibt.',
        r"a \mathbin{:} b = q \Leftrightarrow q \cdot b = a,\quad b \ne 0",
        'a : b = q ⇔ q · b = a,  b ≠ 0',
        'Wie viele ganze Schachteln zu je sechs Stiften lassen sich aus 42 Stiften füllen?',
        r"42 \mathbin{:} 6 = 7,\quad 7 \cdot 6 = 42",
        '42 : 6 = 7,  7 · 6 = 42',
        'Das Produkt bestätigt die Rechnung. Eine Division durch null ist nicht definiert.',
        ':', r"\mathbin{:}"),
    'symbol_obelus': Lesson(
        'Geteiltzeichen',
        'Das Geteiltzeichen schreibt die Division in einer Zeile. Es hat dieselbe Bedeutung wie der Divisionsdoppelpunkt oder ein Bruchstrich.',
        r"a \div b = \frac{a}{b},\quad b \ne 0",
        'a ÷ b = a/b,  b ≠ 0',
        'Teile 15 Liter gleichmäßig auf sechs Behälter auf.',
        r"15 \div 6 = \frac{15}{6} = \frac{5}{2} = 2{,}5",
        '15 ÷ 6 = 15/6 = 5/2 = 2,5',
        'Jeder Behälter erhält 2,5 Liter. Der Quotient muss keine ganze Zahl sein.',
        '÷', r"\div"),
    'symbol_fraction': Lesson(
        'Bruchstrich',
        'Ein Bruchstrich teilt den gesamten Zähler durch den gesamten Nenner. Der Nenner muss von null verschieden sein.',
        r"\frac{a + b}{c} = \frac{a}{c} + \frac{b}{c},\quad c \ne 0",
        '(a + b)/c = a/c + b/c,  c ≠ 0',
        'Wie rechnet man den Bruch mit 8 + 4 im Zähler und 2 + 1 im Nenner aus?',
        r"\frac{8 + 4}{2 + 1} = \frac{12}{3} = 4",
        '(8 + 4)/(2 + 1) = 12/3 = 4',
        'Bei der Eingabe in einer Zeile braucht man um beide Summen Klammern. Schreibe (8 + 4)/(2 + 1).',
        'a/b', r"\frac{a}{b}"),
    'symbol_percent': Lesson(
        'Prozent',
        'Das Prozentzeichen bedeutet Hundertstel. Die Prozentzahl p beschreibt, wie viele von hundert gleich großen Teilen des Grundwerts G gemeint sind.',
        r"p\,\% = \frac{p}{100},\quad W = \frac{p}{100} \cdot G",
        'p % = p/100,  W = p/100 · G',
        'Wie viele von 80 Feldern sind bei einem Anteil von 25 Prozent markiert?',
        r"25\,\% \cdot 80 = \frac{25}{100} \cdot 80 = 20",
        '25 % · 80 = 25/100 · 80 = 20',
        '25 Prozent entsprechen einem Viertel. Ein Viertel von 80 sind 20 Felder.',
        '%', r"\%"),
    'symbol_compare': Lesson(
        'Vergleiche',
        'Ein Vergleichszeichen stellt eine Beziehung zwischen zwei Ausdrücken her. Eine wahre Ungleichung bleibt beim Addieren derselben Zahl auf beiden Seiten erhalten.',
        r"a < b \Rightarrow a + c < b + c",
        'a < b ⇒ a + c < b + c',
        'Ist die Reihenfolge nach dem Addieren von 5 noch dieselbe?',
        r"-2 < 3 \Rightarrow -2 + 5 < 3 + 5 \Rightarrow 3 < 8",
        '−2 < 3 ⇒ −2 + 5 < 3 + 5 ⇒ 3 < 8',
        'Auf der Zahlengeraden verschieben sich beide Punkte gleich weit nach rechts. Ihr Abstand bleibt gleich.'),
    'symbol_equal': Lesson(
        'Gleichheit',
        'Das Gleichheitszeichen sagt aus, dass links und rechts derselbe Wert steht. Die beiden Ausdrücke dürfen unterschiedlich aussehen.',
        r"a = b \Leftrightarrow a - b = 0",
        'a = b ⇔ a − b = 0',
        'Sind 3 · 4 und 7 + 5 gleich?',
        r"3 \cdot 4 = 12 = 7 + 5",
        '3 · 4 = 12 = 7 + 5',
        'In einer Gleichungskette muss jedes Glied denselben Wert haben. Für aufeinanderfolgende Schlussfolgerungen eignet sich ein Folgerungspfeil.',
        '=', r"="),
    'symbol_unequal': Lesson(
        'Ungleichheit',
        'Das durchgestrichene Gleichheitszeichen bedeutet, dass zwei Werte verschieden sind. Es legt keine Reihenfolge fest.',
        r"a \ne b \Leftrightarrow \neg \left(a = b\right)",
        'a ≠ b ⇔ ¬(a = b)',
        'Sind zwei Drittel und drei Viertel gleich groß?',
        r"\frac{2}{3} = \frac{8}{12} \ne \frac{9}{12} = \frac{3}{4}",
        '2/3 = 8/12 ≠ 9/12 = 3/4',
        'Nach dem Erweitern auf den gemeinsamen Nenner 12 unterscheiden sich die Zähler um eins.',
        '≠', r"\ne"),
    'symbol_less': Lesson(
        'Kleiner als',
        'Das Kleinerzeichen beschreibt eine strenge Ordnung. Bei reellen Zahlen liegt die linke Zahl auf der Zahlengeraden weiter links.',
        r"a < b \Leftrightarrow b - a > 0",
        'a < b ⇔ b − a > 0',
        'Welche der Zahlen −4 und −1 ist kleiner?',
        r"-4 < -1,\quad \left(-1\right) - \left(-4\right) = 3 > 0",
        '−4 < −1,  (−1) − (−4) = 3 > 0',
        'Die offene Seite des Vergleichszeichens zeigt zum größeren Wert.',
        '<', r"<"),
    'symbol_greater': Lesson(
        'Größer als',
        'Das Größerzeichen verlangt, dass der linke Wert den rechten übertrifft. Bei Multiplikation mit einer negativen Zahl kehrt sich die Richtung um.',
        r"a > b \Rightarrow -a < -b",
        'a > b ⇒ −a < −b',
        'Multipliziere beide Seiten von 7 > 2 mit −1.',
        r"7 > 2 \Rightarrow -7 < -2",
        '7 > 2 ⇒ −7 < −2',
        'Die Zahlen spiegeln sich an der Null. Dadurch vertauscht sich ihre Reihenfolge.',
        '>', r">"),
    'symbol_le': Lesson(
        'Kleiner oder gleich',
        'Die schwache Ungleichung erlaubt sowohl einen kleineren Wert als auch die Gleichheit. Eine obere Grenze ist eingeschlossen.',
        r"x \le b \Leftrightarrow \left(x < b\right) \lor \left(x = b\right)",
        'x ≤ b ⇔ (x < b) ∨ (x = b)',
        'Für welche reellen Zahlen gilt 2x ≤ 8?',
        r"2x \le 8 \Leftrightarrow x \le 4",
        '2x ≤ 8 ⇔ x ≤ 4',
        'Die Division durch die positive Zahl 2 erhält die Richtung. Der Wert 4 erfüllt die Bedingung mit Gleichheit.',
        '≤', r"\le"),
    'symbol_ge': Lesson(
        'Größer oder gleich',
        'Das Zeichen beschreibt eine eingeschlossene untere Grenze. Jeder größere Wert und der Grenzwert selbst erfüllen die Bedingung.',
        r"x \ge a \Leftrightarrow \left(x > a\right) \lor \left(x = a\right)",
        'x ≥ a ⇔ (x > a) ∨ (x = a)',
        'Löse −2x ≤ −6 nach x auf.',
        r"-2x \le -6 \Leftrightarrow x \ge 3",
        '−2x ≤ −6 ⇔ x ≥ 3',
        'Beim Dividieren durch −2 dreht sich das Vergleichszeichen um. Einsetzen von 3 ergibt −6 ≤ −6.',
        '≥', r"\ge"),
    'symbol_approx': Lesson(
        'Näherungsweise gleich',
        'Das Näherungszeichen kennzeichnet einen gerundeten oder geschätzten Wert. Bei einer Fehlerschranke ε ≥ 0 für den Näherungswert a darf sein Abstand zum exakten Wert x höchstens ε betragen.',
        r"\lvert x - a\rvert \le \varepsilon",
        '|x − a| ≤ ε',
        'Runde ein Drittel auf zwei Nachkommastellen und bestimme den absoluten Fehler.',
        r"\frac{1}{3} \approx 0{,}33,\quad \lvert \frac{1}{3} - 0{,}33\rvert = \frac{1}{300} < 0{,}005",
        '1/3 ≈ 0,33,  |1/3 − 0,33| = 1/300 < 0,005',
        'Die Zahl 0,33 ist genau 33/100. Für eine exakte Rechnung behält man den Bruch 1/3 bei.',
        '≈', r"\approx"),
    'symbol_proportional': Lesson(
        'Proportionalität',
        'Zwei Größen sind direkt proportional, wenn sich die eine aus der anderen durch einen festen Faktor k ergibt.',
        r"y \propto x \Leftrightarrow y = kx\quad \left(k\ \text{konstant}\right)",
        'y ∝ x ⇔ y = kx  (k konstant)',
        'Drei identische Teile wiegen insgesamt 12 g. Wie viel wiegen fünf Teile?',
        r"k = \frac{12}{3} = 4,\quad y = 4 \cdot 5 = 20",
        'k = 12/3 = 4,  y = 4 · 5 = 20',
        'Jedes Teil wiegt 4 g. Für fünf Teile ergibt sich eine Masse von 20 g.',
        '∝', r"\propto"),
    'symbol_algebra': Lesson(
        'Algebra',
        'Algebraische Symbole beschreiben Rechenoperationen mit Zahlen und Variablen. Beim Einsetzen negativer Werte bestimmen Klammern, ob das Vorzeichen zur Basis gehört.',
        r"\left(-x\right)^2 = x^2,\quad -x^2 = -\left(x^2\right)",
        '(−x)² = x²,  −x² = −(x²)',
        'Unterscheide das Quadrat von −3 und die Gegenzahl des Quadrats von 3.',
        r"\left(-3\right)^2 = 9,\quad -3^2 = -9",
        '(−3)² = 9,  −3² = −9',
        'Die Potenz bezieht sich im ersten Ausdruck auf die gesamte Klammer. Im zweiten Ausdruck wird zuerst 3 quadriert.'),
    'symbol_plusminus': Lesson(
        'Plus oder minus',
        'Das Doppelzeichen fasst eine Addition und eine Subtraktion zusammen. Bei einer quadratischen Gleichung können so zwei verschiedene Lösungen angegeben werden.',
        r"x^2 = a \Leftrightarrow x = \pm \sqrt{a},\quad a \ge 0",
        'x² = a ⇔ x = ±√(a),  a ≥ 0',
        'Löse x² = 25 über den reellen Zahlen.',
        r"x = \pm \sqrt{25} = \pm 5,\quad L = \{-5, 5\}",
        'x = ±√(25) = ±5,  L = {−5, 5}',
        'Die Quadratwurzel selbst ist 5. Die beiden Vorzeichen entstehen beim Lösen der Gleichung. Für a = 0 fallen die Lösungen zusammen.',
        '±', r"\pm"),
    'symbol_power': Lesson(
        'Potenz',
        'Ein positiver ganzzahliger Exponent n gibt an, wie oft die Basis a als Faktor vorkommt. Gleiche Basen erlauben beim Multiplizieren das Addieren der Exponenten.',
        r"a^{m} \cdot a^{n} = a^{m+n},\quad m,n \in \mathbb{N}",
        'a^m · a^n = a^(m+n),  m,n ∈ ℕ',
        'Berechne das Produkt aus 2³ und 2⁴.',
        r"2^3 \cdot 2^4 = 2^{3+4} = 2^7 = 128",
        '2³ · 2⁴ = 2^(3+4) = 2⁷ = 128',
        'Das Produkt enthält insgesamt sieben Faktoren mit dem Wert 2.',
        'aⁿ', r"a^n"),
    'symbol_sqrt': Lesson(
        'Quadratwurzel',
        'Die reelle Quadratwurzel einer nichtnegativen Zahl x ist die eindeutig bestimmte nichtnegative Zahl, deren Quadrat x ergibt.',
        r"\sqrt{x^2} = \lvert x\rvert",
        '√(x²) = |x|',
        'Was ergibt die Quadratwurzel aus dem Quadrat von −7?',
        r"\sqrt{\left(-7\right)^2} = \sqrt{49} = 7",
        '√((−7)²) = √(49) = 7',
        'Das Quadrieren entfernt das Vorzeichen. Deswegen steht rechts in der allgemeinen Formel der Betrag.',
        '√x', r"\sqrt{x}"),
    'symbol_root': Lesson(
        'n-te Wurzel',
        'Die n-te Wurzel kehrt das Potenzieren mit einem positiven ganzzahligen Exponenten n um. Bei geradem n wählt man die nichtnegative reelle Wurzel und verlangt einen nichtnegativen Radikanden.',
        r"\sqrt[n]{x} = y \Rightarrow y^{n} = x",
        'ⁿ√x = y ⇒ y^n = x',
        'Welche reelle Zahl hat die dritte Potenz −27?',
        r"\sqrt[3]{-27} = -3,\quad \left(-3\right)^3 = -27",
        '³√(−27) = −3,  (−3)³ = −27',
        'Bei ungeradem Wurzelexponenten sind auch negative Radikanden zulässig. Die kleine Zahl links am Wurzelzeichen ist der Wurzelexponent.',
        'ⁿ√x', r"\sqrt[n]{x}"),
    'symbol_abs': Lesson(
        'Betrag',
        'Der Betrag einer reellen Zahl ist ihr Abstand von der Null. Der Betrag der Differenz zweier Zahlen misst ihren Abstand voneinander.',
        r"d\left(a,b\right) = \lvert a - b\rvert = \lvert b - a\rvert",
        'd(a,b) = |a − b| = |b − a|',
        'Wie weit liegen −3 und 4 auf der Zahlengeraden auseinander?',
        r"\lvert -3 - 4\rvert = \lvert -7\rvert = 7",
        '|−3 − 4| = |−7| = 7',
        'Die Reihenfolge der beiden Punkte verändert den Abstand nicht.',
        '|x|', r"\lvert x\rvert"),
    'symbol_factorial': Lesson(
        'Fakultät',
        'Die Fakultät einer positiven ganzen Zahl n ist das Produkt aller ganzen Zahlen von 1 bis n. Für null ist das leere Produkt als 1 definiert.',
        r"0! = 1,\quad n! = n \cdot \left(n - 1\right)!\quad \left(n \ge 1\right)",
        '0! = 1,  n! = n · (n − 1)!  (n ≥ 1)',
        'Auf wie viele Arten lassen sich fünf verschiedene Bücher in einer Reihe anordnen?',
        r"5! = 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 120",
        '5! = 5 · 4 · 3 · 2 · 1 = 120',
        'Für den ersten Platz gibt es fünf Möglichkeiten, für den zweiten noch vier und so weiter. Jede neue Reihenfolge zählt einmal.',
        '!', r"!"),
    'symbol_log': Lesson(
        'Logarithmus',
        'Der Logarithmus von x zur Basis a ist der Exponent, mit dem a potenziert werden muss, um x zu erhalten. Es gelten a > 0, a ≠ 1 und x > 0.',
        r"\log_a x = y \Leftrightarrow a^{y} = x",
        'logₐ x = y ⇔ a^y = x',
        'Bestimme den Logarithmus von 32 zur Basis 2.',
        r"2^5 = 32 \Rightarrow \log_2 32 = 5",
        '2⁵ = 32 ⇒ log₂ 32 = 5',
        'Die Zahl 2 ist die Basis, 32 das Argument und 5 der gesuchte Exponent.',
        'logₐ', r"\log_a"),
    'symbol_mod': Lesson(
        'Divisionsrest',
        'Bei ganzzahliger Division durch eine positive ganze Zahl m bezeichnet a mod m den eindeutigen Rest r zwischen 0 einschließlich und m ausschließlich.',
        r"a = qm + r,\quad 0 \le r < m,\quad a \bmod m = r",
        'a = qm + r,  0 ≤ r < m,  a mod m = r',
        'Welcher Rest bleibt bei 29 geteilt durch 6?',
        r"29 = 4 \cdot 6 + 5 \Rightarrow 29 \bmod 6 = 5",
        '29 = 4 · 6 + 5 ⇒ 29 mod 6 = 5',
        'Vier volle Sechsergruppen enthalten 24 Elemente. Der Rest 5 ist kleiner als der Divisor 6.',
        'mod', r"\mathrm{mod}"),
    'symbol_numbers': Lesson(
        'Zahlbereiche',
        'Zahlbereiche ordnen Zahlen nach ihren Eigenschaften. Von den natürlichen bis zu den komplexen Zahlen ist jeder der hier aufgeführten Bereiche im nächsten enthalten.',
        r"\mathbb{N} \subsetneq \mathbb{Z} \subsetneq \mathbb{Q} \subsetneq \mathbb{R} \subsetneq \mathbb{C}",
        'ℕ ⊊ ℤ ⊊ ℚ ⊊ ℝ ⊊ ℂ',
        'In welchem kleinsten dieser Bereiche liegt −3/2?',
        r"-\frac{3}{2} = -1{,}5 \in \mathbb{Q},\quad -\frac{3}{2} \notin \mathbb{Z}",
        '−3/2 = −1,5 ∈ ℚ,  −3/2 ∉ ℤ',
        'Der Bruch lässt sich aus zwei ganzen Zahlen bilden. Sein Wert ist keine ganze Zahl.'),
    'symbol_natural': Lesson(
        'Natürliche Zahlen',
        'Natürliche Zahlen dienen zum Zählen. In diesem Projekt beginnt ℕ mit 1. Das Symbol ℕ₀ schließt die Null ausdrücklich ein.',
        r"\mathbb{N} = \{1, 2, 3, \ldots \},\quad \mathbb{N}_0 = \mathbb{N} \cup \{0\}",
        'ℕ = {1, 2, 3, …},  ℕ₀ = ℕ ∪ {0}',
        'Zu welchem der beiden Bereiche gehört die Anzahl der Elemente einer leeren Liste?',
        r"0 \in \mathbb{N}_0,\quad 0 \notin \mathbb{N}",
        '0 ∈ ℕ₀,  0 ∉ ℕ',
        'In manchen Büchern gehört 0 bereits zu ℕ. Prüfe deshalb immer die verwendete Konvention.',
        'ℕ', r"\mathbb{N}"),
    'symbol_integer': Lesson(
        'Ganze Zahlen',
        'Zu den ganzen Zahlen gehören die positiven und negativen ganzen Zahlen sowie null. Die Differenz zweier ganzer Zahlen ist wieder ganzzahlig.',
        r"a,b \in \mathbb{Z} \Rightarrow a - b \in \mathbb{Z}",
        'a,b ∈ ℤ ⇒ a − b ∈ ℤ',
        'In welchem Zahlbereich lässt sich 3 − 8 ausführen, ohne den Bereich zu verlassen?',
        r"3 - 8 = -5 \in \mathbb{Z}",
        '3 − 8 = −5 ∈ ℤ',
        'Beide Ausgangswerte sind natürlich. Für das negative Ergebnis benötigt man mindestens die ganzen Zahlen.',
        'ℤ', r"\mathbb{Z}"),
    'symbol_rational': Lesson(
        'Rationale Zahlen',
        'Eine rationale Zahl lässt sich als Quotient zweier ganzer Zahlen mit einem von null verschiedenen Nenner darstellen. Ihre Dezimaldarstellung ist endlich oder schließlich periodisch.',
        r"\mathbb{Q} = \{\frac{p}{q} \mid p,q \in \mathbb{Z}, q \ne 0\}",
        'ℚ = {p/q ∣ p,q ∈ ℤ, q ≠ 0}',
        'Zeige, dass 0,125 rational ist.',
        r"0{,}125 = \frac{125}{1000} = \frac{1}{8} \in \mathbb{Q}",
        '0,125 = 125/1000 = 1/8 ∈ ℚ',
        'Sowohl der Zähler 1 als auch der Nenner 8 sind ganze Zahlen.',
        'ℚ', r"\mathbb{Q}"),
    'symbol_real': Lesson(
        'Reelle Zahlen',
        'Die reellen Zahlen entsprechen den Punkten der Zahlengeraden. Dazu gehören die rationalen und die irrationalen Zahlen.',
        r"\mathbb{R} = \mathbb{Q} \cup \left(\mathbb{R} \setminus \mathbb{Q}\right)",
        'ℝ = ℚ ∪ (ℝ ∖ ℚ)',
        'Welche positive reelle Zahl löst x² = 2?',
        r"x = \sqrt{2} \approx 1{,}4142,\quad \sqrt{2} \in \mathbb{R} \setminus \mathbb{Q}",
        'x = √(2) ≈ 1,4142,  √(2) ∈ ℝ ∖ ℚ',
        'Die Dezimalzahl ist gerundet. Der exakte Wert √2 lässt sich nicht als Quotient ganzer Zahlen darstellen.',
        'ℝ', r"\mathbb{R}"),
    'symbol_complex': Lesson(
        'Komplexe Zahlen',
        'Jede komplexe Zahl z besitzt eine eindeutige Darstellung mit dem Realteil a und dem Imaginärteil b. Beide Komponenten sind reell.',
        r"z = a + bi,\quad a,b \in \mathbb{R},\quad i^2 = -1",
        'z = a + bi,  a,b ∈ ℝ,  i² = −1',
        'Addiere die komplexen Zahlen 2 + 3i und 4 − 5i.',
        r"\left(2 + 3i\right) + \left(4 - 5i\right) = \left(2 + 4\right) + \left(3 - 5\right)i = 6 - 2i",
        '(2 + 3i) + (4 − 5i) = (2 + 4) + (3 − 5)i = 6 − 2i',
        'Die Summe hat den Realteil 6 und den Imaginärteil −2. Die Komponenten werden getrennt addiert.',
        'ℂ', r"\mathbb{C}"),
    'symbol_imaginary': Lesson(
        'Imaginäre Einheit',
        'Die imaginäre Einheit i ist eine fest gewählte komplexe Zahl mit dem Quadrat −1. Ihre Potenzen wiederholen sich nach vier Schritten.',
        r"i^2 = -1,\quad i^3 = -i,\quad i^4 = 1",
        'i² = −1,  i³ = −i,  i⁴ = 1',
        'Vereinfache die siebte Potenz von i.',
        r"i^7 = i^4 \cdot i^3 = 1 \cdot \left(-i\right) = -i",
        'i⁷ = i⁴ · i³ = 1 · (−i) = −i',
        'Jeder vollständige Block aus vier Faktoren i ergibt 1.',
        'i', r"i"),
    'symbol_in': Lesson(
        'Element von',
        'Das Elementzeichen verbindet ein einzelnes Objekt mit einer Menge, die dieses Objekt enthält. Die Reihenfolge der Elemente in der Menge spielt keine Rolle.',
        r"x \in \{a, b\} \Leftrightarrow \left(x = a\right) \lor \left(x = b\right)",
        'x ∈ {a, b} ⇔ (x = a) ∨ (x = b)',
        'Ist 3 ein Element der Menge der positiven ungeraden Zahlen unter 6?',
        r"A = \{1, 3, 5\},\quad 3 \in A",
        'A = {1, 3, 5},  3 ∈ A',
        'Die Zahl 3 ist ein Element. Die Menge mit dem einzigen Element 3 ist eine Teilmenge von A.',
        '∈', r"\in"),
    'symbol_notin': Lesson(
        'Kein Element von',
        'Das durchgestrichene Elementzeichen verneint die Mitgliedschaft eines Objekts in einer Menge.',
        r"x \notin A \Leftrightarrow \neg \left(x \in A\right)",
        'x ∉ A ⇔ ¬(x ∈ A)',
        'Gehört 4 zur Menge der Primzahlen?',
        r"4 = 2 \cdot 2 \Rightarrow 4 \notin \{2, 3, 5, 7, 11, \ldots \}",
        '4 = 2 · 2 ⇒ 4 ∉ {2, 3, 5, 7, 11, …}',
        'Die Zahl 4 besitzt außer 1 und 4 den Teiler 2 und ist daher keine Primzahl.',
        '∉', r"\notin"),
    'symbol_sets': Lesson(
        'Mengen',
        'Eine Menge fasst unterscheidbare Objekte zusammen. Reihenfolge und Wiederholung ändern die Menge nicht. Zwei Mengen sind gleich, wenn sie dieselben Elemente haben.',
        r"A = B \Leftrightarrow \forall x \left(x \in A \Leftrightarrow x \in B\right)",
        'A = B ⇔ ∀x (x ∈ A ⇔ x ∈ B)',
        'Beschreiben die beiden Aufzählungen dieselbe Menge?',
        r"\{3, 1, 3, 2\} = \{1, 2, 3\}",
        '{3, 1, 3, 2} = {1, 2, 3}',
        'Die doppelt geschriebene 3 zählt nur einmal. Beide Mengen haben genau drei Elemente.'),
    'symbol_empty': Lesson(
        'Leere Menge',
        'Die leere Menge enthält kein einziges Element. Sie ist eine Teilmenge jeder Menge.',
        r"\lvert \emptyset \rvert = 0,\quad \emptyset \subseteq A",
        '|∅| = 0,  ∅ ⊆ A',
        'Wie viele Elemente hat eine Menge, die nur die leere Menge enthält?',
        r"B = \{\emptyset \},\quad \lvert B\rvert = 1,\quad B \ne \emptyset",
        'B = {∅},  |B| = 1,  B ≠ ∅',
        'Die äußeren Klammern legen eine neue Menge fest. Ihr einziges Element ist selbst eine Menge.',
        '∅', r"\emptyset"),
    'symbol_subset': Lesson(
        'Teilmenge',
        'A ist eine Teilmenge von B, wenn jedes Element von A auch zu B gehört. Die beiden Mengen dürfen gleich sein.',
        r"A \subseteq B \Leftrightarrow \forall x \left(x \in A \Rightarrow x \in B\right)",
        'A ⊆ B ⇔ ∀x (x ∈ A ⇒ x ∈ B)',
        'Welche Teilmengenbeziehung besteht zwischen {1, 3} und {1, 2, 3}?',
        r"\{1, 3\} \subseteq \{1, 2, 3\}",
        '{1, 3} ⊆ {1, 2, 3}',
        'Beide Elemente der linken Menge kommen rechts vor. Die zusätzliche 2 verhindert die umgekehrte Inklusion.',
        '⊆', r"\subseteq"),
    'symbol_proper': Lesson(
        'Echte Teilmenge',
        'Eine echte Teilmenge ist in der anderen Menge enthalten und von ihr verschieden. Mindestens ein Element der größeren Menge fehlt in der kleineren.',
        r"A \subsetneq B \Leftrightarrow \left(A \subseteq B\right) \land \left(A \ne B\right)",
        'A ⊊ B ⇔ (A ⊆ B) ∧ (A ≠ B)',
        'Vergleiche A = {2, 4} und B = {2, 4, 6}.',
        r"A \subsetneq B,\quad 6 \in B,\quad 6 \notin A",
        'A ⊊ B,  6 ∈ B,  6 ∉ A',
        'Die 6 belegt den Unterschied. Bei A = B wäre lediglich A ⊆ B richtig.',
        '⊊', r"\subsetneq"),
    'symbol_union': Lesson(
        'Vereinigung',
        'Die Vereinigung enthält alle Elemente, die in mindestens einer der beiden Mengen vorkommen.',
        r"x \in A \cup B \Leftrightarrow \left(x \in A\right) \lor \left(x \in B\right)",
        'x ∈ A ∪ B ⇔ (x ∈ A) ∨ (x ∈ B)',
        'Vereinige A = {1, 2, 3} und B = {3, 4, 5}.',
        r"\{1, 2, 3\} \cup \{3, 4, 5\} = \{1, 2, 3, 4, 5\}",
        '{1, 2, 3} ∪ {3, 4, 5} = {1, 2, 3, 4, 5}',
        'Die 3 gehört zu beiden Mengen und erscheint im Ergebnis nur einmal.',
        '∪', r"\cup"),
    'symbol_intersect': Lesson(
        'Schnittmenge',
        'Die Schnittmenge enthält genau die Elemente, die gleichzeitig in beiden Mengen liegen.',
        r"x \in A \cap B \Leftrightarrow \left(x \in A\right) \land \left(x \in B\right)",
        'x ∈ A ∩ B ⇔ (x ∈ A) ∧ (x ∈ B)',
        'Bestimme die gemeinsamen Elemente von A = {1, 2, 3} und B = {3, 4, 5}.',
        r"\{1, 2, 3\} \cap \{3, 4, 5\} = \{3\}",
        '{1, 2, 3} ∩ {3, 4, 5} = {3}',
        'Nur die 3 kommt in beiden Aufzählungen vor. Haben Mengen kein gemeinsames Element, heißt ihr Schnitt leer.',
        '∩', r"\cap"),
    'symbol_difference': Lesson(
        'Mengendifferenz',
        'Die Differenz A ∖ B enthält alle Elemente von A, die nicht zu B gehören. Die Reihenfolge der beiden Mengen ist entscheidend.',
        r"x \in A \setminus B \Leftrightarrow \left(x \in A\right) \land \left(x \notin B\right)",
        'x ∈ A ∖ B ⇔ (x ∈ A) ∧ (x ∉ B)',
        'Entferne aus A = {1, 2, 3} alle Elemente von B = {3, 4, 5}.',
        r"A \setminus B = \{1, 2\},\quad B \setminus A = \{4, 5\}",
        'A ∖ B = {1, 2},  B ∖ A = {4, 5}',
        'Die 3 fällt in beiden Rechnungen weg. Übrig bleiben jeweils die ausschließlich zur ersten Menge gehörenden Elemente.',
        '∖', r"\setminus"),
    'symbol_size': Lesson(
        'Mächtigkeit',
        'Die Mächtigkeit einer endlichen Menge ist die Anzahl ihrer verschiedenen Elemente. Bei einer Vereinigung muss man doppelt gezählte Elemente einmal abziehen.',
        r"\lvert A \cup B\rvert = \lvert A\rvert + \lvert B\rvert - \lvert A \cap B\rvert",
        '|A ∪ B| = |A| + |B| − |A ∩ B|',
        'Wie viele verschiedene Elemente enthalten A = {1, 2, 3} und B = {3, 4, 5} zusammen?',
        r"\lvert A \cup B\rvert = 3 + 3 - 1 = 5",
        '|A ∪ B| = 3 + 3 − 1 = 5',
        'Die senkrechten Striche zählen hier Elemente. Um eine reelle Zahl geschrieben bezeichnen sie deren Betrag.',
        '|A|', r"\lvert A\rvert"),
    'symbol_powerset': Lesson(
        'Potenzmenge',
        'Die Potenzmenge einer Menge A enthält alle Teilmengen von A, einschließlich der leeren Menge und A selbst. Für endliche Mengen gilt die folgende Zählregel.',
        r"\lvert \mathcal{P}\left(A\right)\rvert = 2^{\lvert A\rvert }",
        '|𝒫(A)| = 2^(|A|)',
        'Liste alle Teilmengen der Menge {1, 2} auf.',
        r"\mathcal{P}\left(\{1, 2\}\right) = \{\emptyset , \{1\}, \{2\}, \{1, 2\}\},\quad 2^2 = 4",
        '𝒫({1, 2}) = {∅, {1}, {2}, {1, 2}},  2² = 4',
        'Jedes der beiden Elemente kann man aufnehmen oder weglassen. Die beiden Entscheidungen ergeben vier Möglichkeiten.',
        '𝒫', r"\mathcal{P}"),
    'symbol_logic': Lesson(
        'Logik',
        'Die Aussagenlogik untersucht Aussagen mit den Wahrheitswerten wahr und falsch. Verknüpfungszeichen bilden daraus neue Aussagen. Eine Wahrheitstabelle prüft alle Belegungen.',
        r"\neg \left(P \land Q\right) \Leftrightarrow \left(\neg P \lor \neg Q\right)",
        '¬(P ∧ Q) ⇔ (¬P ∨ ¬Q)',
        'Werte die Verneinung von „2 < 3 und 5 < 4“ aus.',
        r"\neg \left(\left(2 < 3\right) \land \left(5 < 4\right)\right) = \mathrm{wahr}",
        '¬((2 < 3) ∧ (5 < 4)) = wahr',
        'Die zweite Teilaussage ist falsch. Damit ist das Und falsch und seine Verneinung wahr. In der Tabelle stehen W und F für wahr und falsch.'),
    'symbol_not': Lesson(
        'Negation',
        'Die Negation vertauscht wahr und falsch. Die doppelte Verneinung hat wieder denselben Wahrheitswert wie die ursprüngliche Aussage.',
        r"\neg \left(\neg P\right) \Leftrightarrow P",
        '¬(¬P) ⇔ P',
        'Verneine die Aussage „7 ist kleiner als 4“.',
        r"\neg \left(7 < 4\right) \Leftrightarrow 7 \ge 4",
        '¬(7 < 4) ⇔ 7 ≥ 4',
        'Die Verneinung von „kleiner“ schließt auch Gleichheit ein. Hier ist die verneinte Aussage wahr.',
        '¬', r"\neg"),
    'symbol_and': Lesson(
        'Konjunktion',
        'Das logische Und ist genau dann wahr, wenn beide Teilaussagen wahr sind.',
        r"\left(a < x\right) \land \left(x < b\right) \Leftrightarrow a < x < b",
        '(a < x) ∧ (x < b) ⇔ a < x < b',
        'Erfüllt x = 4 beide Bedingungen 2 < x und x < 6?',
        r"\left(2 < 4\right) \land \left(4 < 6\right) = \mathrm{wahr}",
        '(2 < 4) ∧ (4 < 6) = wahr',
        'Der Wert 4 liegt zwischen den beiden Grenzen. An einer der Grenzen wäre die strenge Ungleichung falsch.',
        '∧', r"\land"),
    'symbol_or': Lesson(
        'Disjunktion',
        'Das einschließende Oder ist wahr, wenn mindestens eine Teilaussage wahr ist. Auch zwei wahre Teilaussagen erfüllen die Bedingung.',
        r"P \lor Q \Leftrightarrow \neg \left(\neg P \land \neg Q\right)",
        'P ∨ Q ⇔ ¬(¬P ∧ ¬Q)',
        'Prüfe für 6 die Bedingung „durch 2 oder durch 3 teilbar“.',
        r"\left(2 \mid 6\right) \lor \left(3 \mid 6\right) = \mathrm{wahr}",
        '(2 ∣ 6) ∨ (3 ∣ 6) = wahr',
        'Beide Teilbarkeitsaussagen sind wahr. Beim ausschließenden Oder würde genau eine wahre Aussage verlangt.',
        '∨', r"\lor"),
    'symbol_implies': Lesson(
        'Implikation',
        'Die Implikation P ⇒ Q ist nur dann falsch, wenn die Voraussetzung P wahr und die Folgerung Q falsch ist.',
        r"\left(P \Rightarrow Q\right) \Leftrightarrow \left(\neg P \lor Q\right)",
        '(P ⇒ Q) ⇔ (¬P ∨ Q)',
        'Welche Aussage folgt aus x = 3 durch Quadrieren?',
        r"x = 3 \Rightarrow x^2 = 9",
        'x = 3 ⇒ x² = 9',
        'Die Umkehrung gilt nicht allgemein. Auch −3 erfüllt die Gleichung x² = 9.',
        '⇒', r"\Rightarrow"),
    'symbol_iff': Lesson(
        'Äquivalenz',
        'Zwei Aussagen sind äquivalent, wenn sie denselben Wahrheitswert haben. Man liest das Zeichen als „genau dann, wenn“.',
        r"\left(P \Leftrightarrow Q\right) \Leftrightarrow \left(\left(P \Rightarrow Q\right) \land \left(Q \Rightarrow P\right)\right)",
        '(P ⇔ Q) ⇔ ((P ⇒ Q) ∧ (Q ⇒ P))',
        'Welche Umformungen lösen die Gleichung 2x + 1 = 9?',
        r"2x + 1 = 9 \Leftrightarrow 2x = 8 \Leftrightarrow x = 4",
        '2x + 1 = 9 ⇔ 2x = 8 ⇔ x = 4',
        'Das Subtrahieren von 1 und das Dividieren durch 2 sind umkehrbar. Die Lösungsmenge bleibt unverändert.',
        '⇔', r"\Leftrightarrow"),
    'symbol_forall': Lesson(
        'Allquantor',
        'Der Allquantor verlangt, dass eine Eigenschaft für jedes Element des angegebenen Bereichs gilt. Ein einziges Gegenbeispiel widerlegt die Aussage.',
        r"\neg \left(\forall x \in A \colon P\left(x\right)\right) \Leftrightarrow \exists x \in A \colon \neg P\left(x\right)",
        '¬(∀x ∈ A ∶ P(x)) ⇔ ∃x ∈ A ∶ ¬P(x)',
        'Gilt für jede reelle Zahl x die strenge Ungleichung x² > 0?',
        r"0^2 = 0 \Rightarrow \neg \left(\forall x \in \mathbb{R} \colon x^2 > 0\right)",
        '0² = 0 ⇒ ¬(∀x ∈ ℝ ∶ x² > 0)',
        'Die Null ist das Gegenbeispiel. Die abgeschwächte Aussage x² ≥ 0 gilt für alle reellen Zahlen.',
        '∀', r"\forall"),
    'symbol_exists': Lesson(
        'Existenzquantor',
        'Der Existenzquantor bedeutet, dass es mindestens ein Element mit der geforderten Eigenschaft gibt. Ein passendes Beispiel genügt als Nachweis.',
        r"\exists x \in A \colon P\left(x\right) \Leftrightarrow \neg \left(\forall x \in A \colon \neg P\left(x\right)\right)",
        '∃x ∈ A ∶ P(x) ⇔ ¬(∀x ∈ A ∶ ¬P(x))',
        'Gibt es eine ganze Zahl, deren Quadrat 16 ist?',
        r"4^2 = 16 \Rightarrow \exists x \in \mathbb{Z} \colon x^2 = 16",
        '4² = 16 ⇒ ∃x ∈ ℤ ∶ x² = 16',
        'Schon die Zahl 4 belegt die Existenz. Die weitere Lösung −4 ist ebenfalls zulässig.',
        '∃', r"\exists"),
    'symbol_unique': Lesson(
        'Eindeutige Existenz',
        'Das Ausrufezeichen am Existenzquantor fordert genau eine Lösung. Man muss sowohl ihre Existenz als auch ihre Eindeutigkeit zeigen.',
        r"\exists!x \in A \colon P\left(x\right) \Leftrightarrow \lvert \{x \in A \mid P\left(x\right)\}\rvert = 1",
        '∃!x ∈ A ∶ P(x) ⇔ |{x ∈ A ∣ P(x)}| = 1',
        'Wie viele reelle Zahlen erfüllen 3x = 12?',
        r"3x = 12 \Leftrightarrow x = 4 \Rightarrow \exists!x \in \mathbb{R} \colon 3x = 12",
        '3x = 12 ⇔ x = 4 ⇒ ∃!x ∈ ℝ ∶ 3x = 12',
        'Die Division durch die von null verschiedene Zahl 3 liefert genau einen Kandidaten. Einsetzen bestätigt ihn.',
        '∃!', r"\exists!"),
    'symbol_geometry': Lesson(
        'Geometrie',
        'Geometrische Zeichen beschreiben Figuren, Winkel und Lagebeziehungen. Bei einem Dreieck benennt die Reihenfolge der Eckpunkte die zugehörigen Winkel und Seiten.',
        r"\alpha + \beta + \gamma = 180^\circ",
        'α + β + γ = 180°',
        'Zwei Innenwinkel eines ebenen Dreiecks sind 50° und 60°. Wie groß ist der dritte?',
        r"\gamma = 180^\circ - 50^\circ - 60^\circ = 70^\circ",
        'γ = 180° − 50° − 60° = 70°',
        'Das Dreieckssymbol △ benennt eine Figur. Das große griechische Delta Δ wird etwa für Änderungen von Messwerten verwendet.'),
    'symbol_angle': Lesson(
        'Winkel',
        'Ein Winkel wird von zwei Strahlen mit gemeinsamem Anfangspunkt gebildet. Bei drei Buchstaben steht der Scheitelpunkt in der Mitte.',
        r"\angle ABC = \angle ABD + \angle DBC",
        '∠ABC = ∠ABD + ∠DBC',
        'Der Strahl BD verläuft im Inneren des Winkels ABC. Die Teilwinkel betragen 25° und 35°. Wie groß ist der Gesamtwinkel?',
        r"\angle ABC = 25^\circ + 35^\circ = 60^\circ",
        '∠ABC = 25° + 35° = 60°',
        'Der Scheitelpunkt ist B. Die beiden äußeren Schenkel sind die Strahlen BA und BC.',
        '∠', r"\angle"),
    'symbol_degree': Lesson(
        'Gradmaß',
        'Ein Grad ist der 360. Teil einer vollen Drehung. Eine halbe Umdrehung entspricht 180° oder π Radiant.',
        r"180^\circ = \pi \,\mathrm{rad}",
        '180° = π rad',
        'Wandle einen Winkel von 45° ins Bogenmaß um.',
        r"45^\circ = \frac{45}{180}\pi \,\mathrm{rad} = \frac{\pi }{4}\,\mathrm{rad}",
        '45° = 45/180π rad = π/4 rad',
        'Das hochgestellte kleine Kreissymbol kennzeichnet hier das Gradmaß eines Winkels.',
        '°', r"{}^\circ"),
    'symbol_parallel': Lesson(
        'Parallelität',
        'Zwei verschiedene Geraden einer Ebene heißen parallel, wenn sie dieselbe Richtung haben und sich nicht schneiden. Bei nicht vertikalen Geraden kann man dazu die Steigungen vergleichen.',
        r"g \parallel h \Leftrightarrow m_{g} = m_{h}\quad \left(g \ne h\right)",
        'g ∥ h ⇔ m_g = m_h  (g ≠ h)',
        'Liegen die Graphen von g(x) = 2x + 1 und h(x) = 2x − 3 parallel?',
        r"m_{g} = m_{h} = 2 \Rightarrow g \parallel h",
        'm_g = m_h = 2 ⇒ g ∥ h',
        'Die Achsenabschnitte unterscheiden sich um 4. Damit sind die Geraden verschieden. Für vertikale Geraden benutzt man direkt die Richtung.',
        '∥', r"\parallel"),
    'symbol_perp': Lesson(
        'Senkrechtstellung',
        'Zwei Geraden stehen senkrecht aufeinander, wenn sie sich im rechten Winkel schneiden. Bei zwei endlichen Steigungen ist ihr Produkt dann −1.',
        r"g \perp h \Leftrightarrow m_{g} \cdot m_{h} = -1",
        'g ⊥ h ⇔ m_g · m_h = −1',
        'Prüfe Geraden mit den Steigungen 2 und −1/2.',
        r"2 \cdot \left(-\frac{1}{2}\right) = -1 \Rightarrow g \perp h",
        '2 · (−1/2) = −1 ⇒ g ⊥ h',
        'Eine waagerechte und eine vertikale Gerade stehen ebenfalls senkrecht aufeinander. Die Produktregel setzt jedoch zwei definierte Steigungen voraus.',
        '⊥', r"\perp"),
    'symbol_triangle': Lesson(
        'Dreieck',
        'Das Dreieckssymbol vor drei nicht auf einer Geraden liegenden Punkten bezeichnet die von ihnen gebildete Figur. Der Umfang ist die Summe der drei Seitenlängen.',
        r"U_{\triangle ABC} = a + b + c",
        'U_△ABC = a + b + c',
        'Die Seiten eines Dreiecks messen 3 cm, 4 cm und 5 cm. Wie groß ist sein Umfang?',
        r"U = \left(3 + 4 + 5\right)\,\mathrm{cm} = 12\,\mathrm{cm}",
        'U = (3 + 4 + 5) cm = 12 cm',
        'Die Seite a liegt gegenüber A, die Seite b gegenüber B und die Seite c gegenüber C.',
        '△', r"\triangle"),
    'symbol_congruent': Lesson(
        'Kongruenz',
        'Kongruente Figuren haben dieselbe Form und Größe. Durch Verschieben, Drehen oder Spiegeln lassen sie sich zur Deckung bringen.',
        r"\triangle ABC \cong \triangle DEF \Rightarrow \lvert AB\rvert = \lvert DE\rvert",
        '△ABC ≅ △DEF ⇒ |AB| = |DE|',
        'Beide Dreiecke haben einander entsprechende Seiten der Längen 3 cm, 4 cm und 5 cm. Welche Beziehung gilt nach dem SSS-Satz?',
        r"\lvert AB\rvert = \lvert DE\rvert ,\quad \lvert BC\rvert = \lvert EF\rvert ,\quad \lvert CA\rvert = \lvert FD\rvert \Rightarrow \triangle ABC \cong \triangle DEF",
        '|AB| = |DE|,  |BC| = |EF|,  |CA| = |FD| ⇒ △ABC ≅ △DEF',
        'Die Seitenlängen 3 cm, 4 cm und 5 cm stimmen paarweise überein. Die Reihenfolge ordnet A dem Punkt D, B dem Punkt E und C dem Punkt F zu. Alle entsprechenden Winkel stimmen überein.',
        '≅', r"\cong"),
    'symbol_similar': Lesson(
        'Ähnlichkeit',
        'Ähnliche Dreiecke haben gleiche entsprechende Winkel. Die Längen entsprechender Seiten unterscheiden sich um denselben positiven Maßstabsfaktor k.',
        r"\triangle ABC \sim \triangle DEF \Rightarrow \frac{\lvert DE\rvert }{\lvert AB\rvert } = \frac{\lvert EF\rvert }{\lvert BC\rvert } = \frac{\lvert FD\rvert }{\lvert CA\rvert } = k",
        '△ABC ∼ △DEF ⇒ |DE|/|AB| = |EF|/|BC| = |FD|/|CA| = k',
        'Vergleiche die Seitenlängen 3, 4, 5 mit 6, 8, 10.',
        r"\frac{6}{3} = \frac{8}{4} = \frac{10}{5} = 2",
        '6/3 = 8/4 = 10/5 = 2',
        'Die Längen verdoppeln sich und die Flächen vervierfachen sich. Bei einem Faktor von 1 sind ähnliche Dreiecke kongruent.',
        '∼', r"\sim"),
    'symbol_pi': Lesson(
        'Kreiszahl',
        'Die Konstante π ist das Verhältnis von Kreisumfang U zu Durchmesser d. Es ist bei jedem Kreis gleich.',
        r"\pi = \frac{U}{d},\quad U = 2\pi r",
        'π = U/d,  U = 2πr',
        'Wie groß ist der Umfang eines Kreises mit Radius 4 cm?',
        r"U = 2\pi \cdot 4\,\mathrm{cm} = 8\pi \,\mathrm{cm} \approx 25{,}13\,\mathrm{cm}",
        'U = 2π · 4 cm = 8π cm ≈ 25,13 cm',
        'Der Ausdruck 8π cm ist exakt. Der Dezimalwert ist auf zwei Nachkommastellen gerundet.',
        'π', r"\pi"),
    'symbol_calculus': Lesson(
        'Analysis',
        'Die Analysis beschreibt Änderungen und Grenzprozesse. Der Differenzenquotient misst die mittlere Änderung einer Funktion, sein Grenzwert die momentane Änderung.',
        r"\frac{\Delta y}{\Delta x} = \frac{f\left(x + h\right) - f\left(x\right)}{h},\quad h \ne 0",
        'Δy/Δx = (f(x + h) − f(x))/h,  h ≠ 0',
        'Wie groß ist die mittlere Steigung von f(x) = x² zwischen x = 1 und x = 3?',
        r"\frac{f\left(3\right) - f\left(1\right)}{3 - 1} = \frac{9 - 1}{2} = 4",
        '(f(3) − f(1))/(3 − 1) = (9 − 1)/2 = 4',
        'Die Gerade durch die Punkte (1, 1) und (3, 9) ist eine Sekante. Ihre Steigung ist 4.'),
    'symbol_delta': Lesson(
        'Änderung einer Größe',
        'Ein großes Delta vor einer Größe bezeichnet häufig den Endwert minus Anfangswert. Die Differenz kann negativ sein.',
        r"\Delta x = x_2 - x_1",
        'Δx = x₂ − x₁',
        'Ein Messwert sinkt von 12 auf 7. Welche Änderung hat er erfahren?',
        r"\Delta x = 7 - 12 = -5",
        'Δx = 7 − 12 = −5',
        'Das negative Vorzeichen zeigt die Abnahme. Der Betrag der Änderung ist 5.',
        'Δ', r"\Delta"),
    'symbol_sum': Lesson(
        'Summenzeichen',
        'Das Summenzeichen addiert die Werte eines Terms für aufeinanderfolgende Indexwerte. Unter dem Zeichen steht der Startwert und darüber der Endwert.',
        r"\sum_{k=1}^{n} k = \frac{n\left(n + 1\right)}{2}",
        '∑ (k=1 bis n) k = (n(n + 1))/2',
        'Addiere die ersten vier Quadratzahlen.',
        r"\sum_{k=1}^{4} k^2 = 1 + 4 + 9 + 16 = 30",
        '∑ (k=1 bis 4) k² = 1 + 4 + 9 + 16 = 30',
        'Der Index k nimmt nacheinander die Werte 1, 2, 3 und 4 an. Erst wird jeweils quadriert, anschließend summiert.',
        '∑', r"\sum"),
    'symbol_product': Lesson(
        'Produktzeichen',
        'Das Produktzeichen steht für das Produkt aller Termwerte eines Indexbereichs. Ein Produkt ohne Faktoren erhält den Wert 1.',
        r"\prod_{k=1}^{n} k = n!",
        '∏ (k=1 bis n) k = n!',
        'Multipliziere die geraden Zahlen von 2 bis 8.',
        r"\prod_{k=1}^{4} 2k = 2 \cdot 4 \cdot 6 \cdot 8 = 384",
        '∏ (k=1 bis 4) 2k = 2 · 4 · 6 · 8 = 384',
        'Der Term 2k erzeugt für die vier Indexwerte die vier geraden Faktoren.',
        '∏', r"\prod"),
    'symbol_infinity': Lesson(
        'Unendlich',
        'Das Unendlichkeitszeichen bezeichnet in einer Grenzwertaussage ein Wachstum über jede endliche Schranke hinaus. Es ist keine reelle Zahl.',
        r"n \to \infty \Rightarrow n^2 \to \infty",
        'n → ∞ ⇒ n² → ∞',
        'Ab welchem positiven ganzzahligen Index übertrifft n² die Schranke 100?',
        r"10^2 = 100,\quad 11^2 = 121 > 100",
        '10² = 100,  11² = 121 > 100',
        'Ab n = 11 liegen alle weiteren Quadrate darüber. Bei jeder höheren endlichen Schranke findet man wieder einen passenden Index.',
        '∞', r"\infty"),
    'symbol_limit': Lesson(
        'Grenzwert',
        'Ein Grenzwert L beschreibt den Wert, dem sich die Glieder einer Folge beliebig genau annähern. Ab einem geeigneten Index bleiben alle weiteren Glieder innerhalb jeder vorgegebenen positiven Toleranz.',
        r"\lim_{n\to \infty } a_{n} = L",
        'lim(n→∞) a_n = L',
        'Welchem Wert nähert sich die Folge aₙ = 3 + 1/n für immer größere positive n?',
        r"\lim_{n\to \infty } \left(3 + \frac{1}{n}\right) = 3 + 0 = 3",
        'lim(n→∞) (3 + 1/n) = 3 + 0 = 3',
        'Für n > 100 ist der Abstand zu 3 bereits kleiner als 0,01. Kein endliches Folgenglied muss den Grenzwert erreichen.',
        'lim', r"\lim"),
    'symbol_derivative': Lesson(
        'Erste Ableitung',
        'Die Ableitung einer differenzierbaren Funktion an einer Stelle ist der Grenzwert ihrer Differenzenquotienten. Sie gibt die Tangentensteigung an.',
        r"f'\left(x\right) = \lim_{h\to 0} \frac{f\left(x + h\right) - f\left(x\right)}{h}",
        'f′(x) = lim(h→0) (f(x + h) − f(x))/h',
        'Bestimme die Steigung von f(x) = x² an der Stelle 3.',
        r"f'\left(3\right) = \lim_{h\to 0} \frac{\left(3 + h\right)^2 - 9}{h} = \lim_{h\to 0} \left(6 + h\right) = 6",
        'f′(3) = lim(h→0) ((3 + h)² − 9)/h = lim(h→0) (6 + h) = 6',
        'Beim Kürzen ist h noch ungleich null. Erst danach wird der Grenzübergang ausgeführt.',
        'f′', r"f'"),
    'symbol_partial': Lesson(
        'Partielle Ableitung',
        'Eine partielle Ableitung beschreibt die Änderung einer Funktion mehrerer Variablen in einer Koordinatenrichtung. Alle übrigen Variablen bleiben fest.',
        r"\frac{\partial f}{\partial x} = \lim_{h\to 0} \frac{f\left(x + h,y\right) - f\left(x,y\right)}{h}",
        '∂f/∂x = lim(h→0) (f(x + h,y) − f(x,y))/h',
        'Leite f(x,y) = x²y nach x ab und setze (2, 3) ein.',
        r"\frac{\partial f}{\partial x} = 2xy,\quad \frac{\partial f}{\partial x}\left(2, 3\right) = 2 \cdot 2 \cdot 3 = 12",
        '∂f/∂x = 2xy,  ∂f/∂x(2, 3) = 2 · 2 · 3 = 12',
        'Bei der Ableitung nach x verhält sich y wie ein konstanter Faktor. Nach y abgeleitet ergäbe sich stattdessen x².',
        '∂', r"\partial"),
    'symbol_integral': Lesson(
        'Bestimmtes Integral',
        'Das bestimmte Integral erfasst die vorzeichenbehaftete Fläche zwischen Graph und x-Achse. Für stetiges f und eine Stammfunktion F gilt der Hauptsatz der Differential- und Integralrechnung.',
        r"\int_a^b f\left(x\right)\,dx = F\left(b\right) - F\left(a\right),\quad F' = f",
        '∫ von a bis b f(x) dx = F(b) − F(a),  F′ = f',
        'Berechne die Fläche unter f(x) = x im Intervall von 0 bis 2.',
        r"\int_0^2 x\,dx = \frac{2^2}{2} - \frac{0^2}{2} = 2",
        '∫ von 0 bis 2 x dx = 2²/2 − 0²/2 = 2',
        'Der Graph begrenzt mit den Achsen und der Geraden x = 2 ein Dreieck mit Grundseite 2 und Höhe 2. Die Dreiecksformel bestätigt das Ergebnis.',
        '∫', r"\int"),
    'symbol_functions': Lesson(
        'Funktionen und Intervalle',
        'Eine Funktion ordnet jedem Element ihrer Definitionsmenge genau ein Element der Zielmenge zu. Die Schreibweise f(x) steht für den Wert an der Stelle x.',
        r"f \colon \mathbb{R} \to \mathbb{R},\quad x \mapsto 2x + 1",
        'f ∶ ℝ → ℝ,  x ↦ 2x + 1',
        'Welchen Wert liefert die Funktion für x = 4?',
        r"f\left(4\right) = 2 \cdot 4 + 1 = 9",
        'f(4) = 2 · 4 + 1 = 9',
        'Der erste Pfeil verbindet die Mengen. Der Zuordnungspfeil zeigt, was mit einem einzelnen Argument geschieht.'),
    'symbol_arrow': Lesson(
        'Abbildung zwischen Mengen',
        'In einer Funktionsdeklaration steht links vom Pfeil die Definitionsmenge und rechts die Zielmenge. Die tatsächlich erreichten Werte bilden die Bildmenge.',
        r"f \colon A \to B,\quad f\left(A\right) \subseteq B",
        'f ∶ A → B,  f(A) ⊆ B',
        'Welche Werte erreicht die Quadratfunktion f von ℝ nach ℝ?',
        r"f\left(x\right) = x^2 \Rightarrow f\left(\mathbb{R}\right) = \{y \in \mathbb{R} \mid y \ge 0\}",
        'f(x) = x² ⇒ f(ℝ) = {y ∈ ℝ ∣ y ≥ 0}',
        'Obwohl negative Zahlen zur Zielmenge gehören, nimmt die reelle Quadratfunktion keinen negativen Wert an.',
        '→', r"\to"),
    'symbol_maps': Lesson(
        'Zuordnung eines Elements',
        'Der Pfeil mit dem senkrechten Anfangsstrich beschreibt, welchem Bild ein einzelnes Argument zugeordnet wird.',
        r"x \mapsto f\left(x\right)",
        'x ↦ f(x)',
        'Wende die Vorschrift x ↦ 3x − 2 auf 5 an.',
        r"5 \mapsto 3 \cdot 5 - 2 = 13",
        '5 ↦ 3 · 5 − 2 = 13',
        'Die Schreibweise benennt die Rechenvorschrift auch ohne einen eigenen Funktionsnamen.',
        '↦', r"\mapsto"),
    'symbol_value': Lesson(
        'Funktionswert',
        'Der Ausdruck f(x) bezeichnet den Wert einer Funktion f an der Stelle x. Die Klammer enthält das einzusetzende Argument.',
        r"f\left(x\right) = x^2 - 2x",
        'f(x) = x² − 2x',
        'Setze −3 ein. Welcher Funktionswert entsteht?',
        r"f\left(-3\right) = \left(-3\right)^2 - 2 \cdot \left(-3\right) = 9 + 6 = 15",
        'f(−3) = (−3)² − 2 · (−3) = 9 + 6 = 15',
        'Beim Einsetzen ersetzt man jedes x durch dieselbe eingeklammerte Zahl.',
        'f(x)', r"f(x)"),
    'symbol_compose': Lesson(
        'Verkettung',
        'Bei einer Verkettung wird zuerst die rechte Funktion g ausgewertet. Ihr Ergebnis dient als Eingabe für die linke Funktion f und muss in deren Definitionsmenge liegen.',
        r"\left(f \circ g\right)\left(x\right) = f\left(g\left(x\right)\right)",
        '(f ∘ g)(x) = f(g(x))',
        'Für f(x) = x² und g(x) = x + 1 soll die Reihenfolge bei x = 3 verglichen werden.',
        r"\left(f \circ g\right)\left(3\right) = 4^2 = 16,\quad \left(g \circ f\right)\left(3\right) = 9 + 1 = 10",
        '(f ∘ g)(3) = 4² = 16,  (g ∘ f)(3) = 9 + 1 = 10',
        'Die Reihenfolge entscheidet, ob die 1 vor oder nach dem Quadrieren addiert wird.',
        '∘', r"\circ"),
    'symbol_inverse': Lesson(
        'Umkehrfunktion',
        'Eine bijektive Funktion besitzt eine Umkehrfunktion. Diese ordnet jedem Bildwert wieder das ursprüngliche Argument zu.',
        r"f^{-1}\left(f\left(x\right)\right) = x,\quad f\left(f^{-1}\left(y\right)\right) = y",
        'f⁻¹(f(x)) = x,  f(f⁻¹(y)) = y',
        'Bestimme die Umkehrfunktion von f(x) = 2x + 3 über den reellen Zahlen und werte sie bei 11 aus.',
        r"f^{-1}\left(y\right) = \frac{y - 3}{2},\quad f^{-1}\left(11\right) = \frac{11 - 3}{2} = 4",
        'f⁻¹(y) = (y − 3)/2,  f⁻¹(11) = (11 − 3)/2 = 4',
        'Die Gegenprobe ist f(4) = 11. Die hochgestellte −1 bezeichnet hier die Umkehrfunktion. Den Kehrwert schreibt man 1/f(x).',
        'f⁻¹', r"f^{-1}"),
    'symbol_closed': Lesson(
        'Abgeschlossenes Intervall',
        'Ein abgeschlossenes reelles Intervall enthält beide Randpunkte sowie alle reellen Zahlen dazwischen. Es gilt a ≤ b.',
        r"[a, b] = \{x \in \mathbb{R} \mid a \le x \le b\}",
        '[a, b] = {x ∈ ℝ ∣ a ≤ x ≤ b}',
        'Welche ganzen Zahlen gehören zum abgeschlossenen Intervall von −1 bis 2?',
        r"[-1, 2] \cap \mathbb{Z} = \{-1, 0, 1, 2\}",
        '[−1, 2] ∩ ℤ = {−1, 0, 1, 2}',
        'Die eckigen Klammern schließen beide Randpunkte ein. Dem reellen Intervall gehören außerdem unendlich viele Zwischenwerte an.',
        '[a,b]', r"[a,b]"),
    'symbol_open': Lesson(
        'Offenes Intervall',
        'Ein offenes Intervall umfasst genau die reellen Zahlen, die strikt zwischen den beiden Grenzen liegen.',
        r"\left(a, b\right) = \{x \in \mathbb{R} \mid a < x < b\}",
        '(a, b) = {x ∈ ℝ ∣ a < x < b}',
        'Welche ganzen Zahlen liegen im offenen Intervall von −1 bis 2?',
        r"\left(-1, 2\right) \cap \mathbb{Z} = \{0, 1\}",
        '(−1, 2) ∩ ℤ = {0, 1}',
        'Die runden Klammern schließen beide Randpunkte aus. In einem Koordinatensystem kann dieselbe Schreibweise auch ein Zahlenpaar bezeichnen.',
        '(a,b)', r"(a,b)"),
    'symbol_halfopen': Lesson(
        'Halboffenes Intervall',
        'Beim links abgeschlossenen und rechts offenen Intervall gehört die linke Grenze zur Menge. Die rechte Grenze ist ausgeschlossen.',
        r"\left[a, b\right) = \{x \in \mathbb{R} \mid a \le x < b\}",
        '[a, b) = {x ∈ ℝ ∣ a ≤ x < b}',
        'Welche ganzzahligen Indizes sind im Intervall von 0 einschließlich bis 4 ausschließlich erlaubt?',
        r"\left[0, 4\right) \cap \mathbb{Z} = \{0, 1, 2, 3\}",
        '[0, 4) ∩ ℤ = {0, 1, 2, 3}',
        'Diese vier Indizes passen zu einer Liste mit vier Elementen und nullbasierter Nummerierung. Der nächste Bereich kann direkt bei 4 beginnen.',
        '[a,b)', r"[a,b)"),
    'symbol_linear': Lesson(
        'Vektoren und Matrizen',
        'Vektoren fassen Komponenten in einer festen Reihenfolge zusammen. Matrizen ordnen Einträge nach Zeilen und Spalten an. Eine Matrix mit n Spalten kann einen Spaltenvektor mit n Komponenten transformieren.',
        r"A \in \mathbb{R}^{m\times n},\quad x \in \mathbb{R}^{n} \Rightarrow Ax \in \mathbb{R}^{m}",
        'A ∈ ℝ^(m×n),  x ∈ ℝ^n ⇒ Ax ∈ ℝ^m',
        'Wende eine diagonale Matrix mit den Faktoren 2 und 3 auf den Vektor mit den Komponenten 4 und 1 an.',
        r"\begin{pmatrix}2&0\\0&3\end{pmatrix} \begin{pmatrix}4\\1\end{pmatrix} = \begin{pmatrix}8\\3\end{pmatrix}",
        '((2,0), (0,3)) (4, 1)ᵀ = (8, 3)ᵀ',
        'Die erste Koordinate verdoppelt sich, die zweite verdreifacht sich. Jeder Ausgabewert stammt aus einer Zeile der Matrix.'),
    'symbol_vector': Lesson(
        'Vektor',
        'Ein Pfeil über einem Buchstaben kennzeichnet einen Vektor. Ein Verschiebungsvektor vom Punkt A zum Punkt B entsteht durch Subtraktion der Startkoordinaten von den Zielkoordinaten.',
        r"\overrightarrow{AB} = \begin{pmatrix}x_{B} - x_{A}\\y_{B} - y_{A}\end{pmatrix}",
        'Vektor AB = (x_B − x_A, y_B − y_A)ᵀ',
        'Berechne den Verschiebungsvektor von A = (1, 2) nach B = (4, 6).',
        r"\overrightarrow{AB} = \begin{pmatrix}4 - 1\\6 - 2\end{pmatrix} = \begin{pmatrix}3\\4\end{pmatrix}",
        'Vektor AB = (4 − 1, 6 − 2)ᵀ = (3, 4)ᵀ',
        'Vom Startpunkt geht man drei Einheiten nach rechts und vier nach oben.',
        'a⃗', r"\vec{a}"),
    'symbol_norm': Lesson(
        'Euklidische Norm',
        'Doppelte senkrechte Striche bezeichnen eine Norm. Die euklidische Norm eines Vektors ist seine Länge und immer nichtnegativ.',
        r"\Vert v\Vert = \sqrt{v_1^2 + v_2^2}",
        '‖v‖ = √(v₁² + v₂²)',
        'Bestimme die Länge des Vektors mit den Komponenten 3 und 4.',
        r"\Vert v\Vert = \sqrt{3^2 + 4^2} = \sqrt{25} = 5",
        '‖v‖ = √(3² + 4²) = √(25) = 5',
        'Die Komponenten bilden die Katheten eines rechtwinkligen Dreiecks. Die Länge ist die Hypotenuse.',
        '‖v‖', r"\lVert v\rVert"),
    'symbol_inner': Lesson(
        'Skalarprodukt',
        'Das reelle Standardskalarprodukt ist die Summe der Produkte entsprechender Komponenten. Das Ergebnis ist eine Zahl. Zwei von null verschiedene Vektoren sind bei Skalarprodukt null orthogonal.',
        r"\langle u, v\rangle = u_1v_1 + u_2v_2",
        '⟨u, v⟩ = u₁v₁ + u₂v₂',
        'Sind u = (3, 4) und v = (4, −3) senkrecht zueinander?',
        r"\langle u, v\rangle = 3 \cdot 4 + 4 \cdot \left(-3\right) = 12 - 12 = 0",
        '⟨u, v⟩ = 3 · 4 + 4 · (−3) = 12 − 12 = 0',
        'Beide Vektoren sind von null verschieden. Das Ergebnis bestätigt die Senkrechtstellung.',
        '⟨u,v⟩', r"\langle u,v\rangle"),
    'symbol_cross': Lesson(
        'Kreuzprodukt',
        'In einem rechtshändigen dreidimensionalen Koordinatensystem steht das Kreuzprodukt zweier nicht paralleler Vektoren auf beiden senkrecht. Seine Länge ist die Fläche des aufgespannten Parallelogramms.',
        r"\Vert u \times v\Vert = \Vert u\Vert \cdot \Vert v\Vert \cdot \sin \alpha",
        '‖u × v‖ = ‖u‖ · ‖v‖ · sin α',
        'Ein Vektor zeigt zwei Einheiten in x-Richtung, ein zweiter drei in y-Richtung. Wie lautet ihr Kreuzprodukt?',
        r"\left(2, 0, 0\right) \times \left(0, 3, 0\right) = \left(0, 0, 6\right)",
        '(2, 0, 0) × (0, 3, 0) = (0, 0, 6)',
        'Die rechte Hand bestimmt die positive z-Richtung. Vertauscht man die Faktoren, kehrt sich die Richtung um.',
        'u×v', r"u\times v"),
    'symbol_transpose': Lesson(
        'Transponierte Matrix',
        'Beim Transponieren werden Zeilen und Spalten vertauscht. Der Eintrag in Zeile i und Spalte j gelangt in Zeile j und Spalte i.',
        r"\left(A^{\mathsf T}\right)_{ij} = A_{ji}",
        '(Aᵀ)_ij = A_ji',
        'Transponiere eine Matrix mit den Zeilen (1, 2) und (3, 4).',
        r"\begin{pmatrix}1&2\\3&4\end{pmatrix}^{\mathsf T} = \begin{pmatrix}1&3\\2&4\end{pmatrix}",
        '((1,2), (3,4))ᵀ = ((1,3), (2,4))',
        'Die Diagonale bleibt unverändert. Zweimaliges Transponieren ergibt wieder die Ausgangsmatrix.',
        'Aᵀ', r"A^{\mathsf T}"),
    'symbol_det': Lesson(
        'Determinante',
        'Die Determinante einer quadratischen Matrix ist eine Zahl. In der Ebene beschreibt ihr Betrag den Flächenfaktor einer linearen Abbildung. Ein negatives Vorzeichen bedeutet einen Orientierungswechsel.',
        r"\det \begin{pmatrix}a&b\\c&d\end{pmatrix} = ad - bc",
        'det ((a,b), (c,d)) = ad − bc',
        'Berechne die Determinante der Matrix mit den Zeilen (2, 1) und (3, 4).',
        r"\det \begin{pmatrix}2&1\\3&4\end{pmatrix} = 2 \cdot 4 - 1 \cdot 3 = 5",
        'det ((2,1), (3,4)) = 2 · 4 − 1 · 3 = 5',
        'Die Abbildung vergrößert Flächen um den Faktor 5. Wegen der von null verschiedenen Determinante ist die Matrix invertierbar.',
        'det', r"\det"),
    'symbol_identity': Lesson(
        'Einheitsmatrix',
        'Die Einheitsmatrix der Größe n hat auf der Hauptdiagonalen Einsen und sonst Nullen. Bei der Multiplikation lässt sie jeden passenden Vektor unverändert.',
        r"I_{n} v = v",
        'I_n v = v',
        'Multipliziere die Einheitsmatrix der Größe 2 mit dem Vektor (3, 4).',
        r"\begin{pmatrix}1&0\\0&1\end{pmatrix} \begin{pmatrix}3\\4\end{pmatrix} = \begin{pmatrix}3\\4\end{pmatrix}",
        '((1,0), (0,1)) (3, 4)ᵀ = (3, 4)ᵀ',
        'Jede Zeile übernimmt genau eine Komponente. Eine Matrix, die überall Einsen enthält, hat diese Eigenschaft ab Größe 2 nicht.',
        'Iₙ', r"I_n"),
    'symbol_matrix_inverse': Lesson(
        'Inverse Matrix',
        'Die inverse Matrix macht die Wirkung einer invertierbaren quadratischen Matrix rückgängig. Sie existiert für reelle quadratische Matrizen genau bei einer von null verschiedenen Determinante.',
        r"A^{-1} A = A A^{-1} = I_{n}",
        'A⁻¹ A = A A⁻¹ = I_n',
        'Wie macht man die Skalierung mit den Faktoren 2 und 4 rückgängig?',
        r"\begin{pmatrix}1/2&0\\0&1/4\end{pmatrix} \begin{pmatrix}2&0\\0&4\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix}",
        '((1/2,0), (0,1/4)) ((2,0), (0,4)) = ((1,0), (0,1))',
        'Bei einer Diagonalmatrix genügt es, die von null verschiedenen Diagonaleinträge durch ihre Kehrwerte zu ersetzen. Für allgemeine Matrizen gilt diese einfache Regel nicht.',
        'A⁻¹', r"A^{-1}"),
    'symbol_stats': Lesson(
        'Wahrscheinlichkeit und Statistik',
        'Die Wahrscheinlichkeitsrechnung beschreibt mögliche Ergebnisse eines Zufallsversuchs. In der Statistik fasst man beobachtete Werte mit Kennzahlen zusammen.',
        r"h\left(A\right) = \frac{n\left(A\right)}{n}",
        'h(A) = n(A)/n',
        'Bei 40 Würfen eines Würfels fällt neunmal die Sechs. Wie groß ist die relative Häufigkeit?',
        r"h\left(A\right) = \frac{9}{40} = 0{,}225 = 22{,}5\,\%",
        'h(A) = 9/40 = 0,225 = 22,5 %',
        'Die beobachtete Häufigkeit darf von der theoretischen Wahrscheinlichkeit 1/6 für einen fairen Würfel abweichen.'),
    'symbol_omega': Lesson(
        'Ergebnismenge',
        'Das große Omega bezeichnet die Menge aller möglichen Ergebnisse eines Zufallsversuchs. Ein Ereignis ist eine Teilmenge dieser Ergebnismenge.',
        r"A \subseteq \Omega ,\quad P\left(\Omega \right) = 1",
        'A ⊆ Ω,  P(Ω) = 1',
        'Gib die Ergebnismenge beim einmaligen Wurf eines sechsseitigen Würfels und das Ereignis „gerade Zahl“ an.',
        r"\Omega = \{1, 2, 3, 4, 5, 6\},\quad A = \{2, 4, 6\}",
        'Ω = {1, 2, 3, 4, 5, 6},  A = {2, 4, 6}',
        'Eine einzelne Augenzahl ist ein Ergebnis. Das Ereignis A fasst drei Ergebnisse zusammen.',
        'Ω', r"\Omega"),
    'symbol_prob': Lesson(
        'Wahrscheinlichkeit',
        'P(A) misst die Wahrscheinlichkeit eines Ereignisses A. Bei endlich vielen gleich wahrscheinlichen Ergebnissen teilt man deren günstige Anzahl durch die Gesamtzahl.',
        r"P\left(A\right) = \frac{\lvert A\rvert }{\lvert \Omega \rvert },\quad 0 \le P\left(A\right) \le 1",
        'P(A) = |A|/|Ω|,  0 ≤ P(A) ≤ 1',
        'Wie wahrscheinlich ist beim fairen Würfel eine Augenzahl größer als vier?',
        r"A = \{5, 6\},\quad P\left(A\right) = \frac{2}{6} = \frac{1}{3} \approx 33{,}33\,\%",
        'A = {5, 6},  P(A) = 2/6 = 1/3 ≈ 33,33 %',
        'Zwei der sechs Möglichkeiten sind günstig. Bei unterschiedlichen Einzelwahrscheinlichkeiten müsste man die Wahrscheinlichkeiten der günstigen Ergebnisse addieren.',
        'P(A)', r"P(A)"),
    'symbol_complement': Lesson(
        'Gegenereignis',
        'Das Gegenereignis umfasst alle Ergebnisse der Ergebnismenge, die nicht zu A gehören. A und sein Gegenereignis schließen sich aus und decken zusammen alle Möglichkeiten ab.',
        r"A^{c} = \Omega \setminus A,\quad P\left(A^{c}\right) = 1 - P\left(A\right)",
        'Aᶜ = Ω ∖ A,  P(Aᶜ) = 1 − P(A)',
        'Wie wahrscheinlich ist es, bei einem fairen Würfel keine Sechs zu erhalten?',
        r"P\left(A^{c}\right) = 1 - \frac{1}{6} = \frac{5}{6}",
        'P(Aᶜ) = 1 − 1/6 = 5/6',
        'Hier steht A für „eine Sechs“. Das Gegenereignis enthält die Ergebnisse 1 bis 5.',
        'Aᶜ', r"A^c"),
    'symbol_conditional': Lesson(
        'Bedingte Wahrscheinlichkeit',
        'Bei der bedingten Wahrscheinlichkeit wird vorausgesetzt, dass B eingetreten ist. Der senkrechte Strich wird als „unter der Bedingung“ gelesen. Es muss P(B) > 0 gelten.',
        r"P\left(A\mid B\right) = \frac{P\left(A \cap B\right)}{P\left(B\right)}",
        'P(A∣B) = P(A ∩ B)/P(B)',
        'Ein fairer Würfel zeigt eine gerade Zahl B. Wie wahrscheinlich ist nun eine Zahl größer als drei, also A?',
        r"B = \{2, 4, 6\},\quad A \cap B = \{4, 6\},\quad P\left(A\mid B\right) = \frac{2}{3}",
        'B = {2, 4, 6},  A ∩ B = {4, 6},  P(A∣B) = 2/3',
        'Von den drei noch möglichen gleich wahrscheinlichen Ergebnissen erfüllen zwei die Zusatzbedingung A.',
        'P(A|B)', r"P(A\mid B)"),
    'symbol_expect': Lesson(
        'Erwartungswert',
        'Der Erwartungswert einer Zufallsgröße mit endlich vielen möglichen Werten ist deren gewichteter Mittelwert. Das Gewicht pᵢ ist die Wahrscheinlichkeit des Werts xᵢ.',
        r"E\left(X\right) = \sum_{i=1}^{n} x_{i} \cdot p_{i}",
        'E(X) = ∑ (i=1 bis n) x_i · p_i',
        'Ein Spiel liefert mit Wahrscheinlichkeit 1/4 vier Punkte und sonst null Punkte. Wie viele Punkte erwartet man im Mittel je Runde?',
        r"E\left(X\right) = 4 \cdot \frac{1}{4} + 0 \cdot \frac{3}{4} = 1",
        'E(X) = 4 · 1/4 + 0 · 3/4 = 1',
        'Eine einzelne Runde liefert nie genau einen Punkt. Der Erwartungswert beschreibt hier den langfristigen Durchschnitt.',
        'E(X)', r"E(X)"),
    'symbol_mean': Lesson(
        'Arithmetisches Mittel',
        'Ein Querstrich über x bezeichnet hier den Mittelwert von n beobachteten Werten. Die Summe wird durch die positive Anzahl der Beobachtungen geteilt.',
        r"\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_{i}",
        'x̄ = 1/n ∑ (i=1 bis n) x_i',
        'Berechne den Mittelwert der Messreihe 2, 4, 4, 6.',
        r"\bar{x} = \frac{2 + 4 + 4 + 6}{4} = \frac{16}{4} = 4",
        'x̄ = (2 + 4 + 4 + 6)/4 = 16/4 = 4',
        'Beide Beobachtungen mit dem Wert 4 werden einzeln berücksichtigt. Messreihen können denselben Wert mehrfach enthalten.',
        'x̄', r"\bar{x}"),
    'symbol_variance': Lesson(
        'Varianz',
        'Die Varianz ist der Erwartungswert der quadrierten Abweichungen vom Erwartungswert. Die Quadrate verhindern, dass sich positive und negative Abweichungen aufheben.',
        r"\operatorname{Var}\left(X\right) = E\left(\left(X - \mu \right)^2\right),\quad \mu = E\left(X\right)",
        'Var(X) = E((X − μ)²),  μ = E(X)',
        'Eine Zufallsgröße nimmt die Werte 2 und 6 mit gleicher Wahrscheinlichkeit an. Bestimme ihre Varianz bei μ = 4.',
        r"\operatorname{Var}\left(X\right) = \frac{\left(2 - 4\right)^2 + \left(6 - 4\right)^2}{2} = 4",
        'Var(X) = ((2 − 4)² + (6 − 4)²)/2 = 4',
        'Die beiden Abweichungen sind −2 und 2. Die Varianz verwendet die quadrierte Einheit der Messgröße.',
        'Var(X)', r"\operatorname{Var}(X)"),
    'symbol_sigma': Lesson(
        'Standardabweichung',
        'Die Standardabweichung ist die nichtnegative Quadratwurzel der Varianz. Sie besitzt dieselbe Einheit wie die Zufallsgröße.',
        r"\sigma = \sqrt{\operatorname{Var}\left(X\right)}",
        'σ = √(Var(X))',
        'Eine Längenmessung hat eine Varianz von 9 cm². Wie groß ist die Standardabweichung?',
        r"\sigma = \sqrt{9\,\mathrm{cm}^2} = 3\,\mathrm{cm}",
        'σ = √(9 cm²) = 3 cm',
        'Mit der Wurzel wird auch die quadrierte Längeneinheit wieder zur gewöhnlichen Längeneinheit.',
        'σ', r"\sigma"),
    'symbol_discrete': Lesson(
        'Zahlentheorie und Kombinatorik',
        'Die Zahlentheorie untersucht Eigenschaften ganzer Zahlen. Die Kombinatorik bestimmt die Anzahl möglicher Auswahlen oder Anordnungen. Die Produktregel verbindet aufeinanderfolgende Entscheidungen mit festen Anzahlen von Möglichkeiten.',
        r"N = n_1 \cdot n_2",
        'N = n₁ · n₂',
        'Es gibt drei Farben und vier Formen. Wie viele verschiedene Paare aus einer Farbe und einer Form kann man bilden?',
        r"N = 3 \cdot 4 = 12",
        'N = 3 · 4 = 12',
        'Für jede Farbe stehen vier Formen zur Wahl. Die Anzahl ist deshalb ein Produkt.'),
    'symbol_divides': Lesson(
        'Teilt',
        'Die Schreibweise a ∣ b bedeutet, dass es eine ganze Zahl k mit b = ak gibt. Für die übliche Teilbarkeitsprüfung wird a ungleich null gewählt.',
        r"a \mid b \Leftrightarrow \exists k \in \mathbb{Z} \colon b = ak",
        'a ∣ b ⇔ ∃k ∈ ℤ ∶ b = ak',
        'Ist 7 ein Teiler von 42?',
        r"42 = 7 \cdot 6 \Rightarrow 7 \mid 42",
        '42 = 7 · 6 ⇒ 7 ∣ 42',
        'Das Zeichen zwischen 7 und 42 bildet eine Aussage. Ein Bruchstrich würde dagegen eine Division bezeichnen.',
        '∣', r"\mid"),
    'symbol_notdivides': Lesson(
        'Teilt nicht',
        'Das durchgestrichene Teilbarkeitszeichen sagt aus, dass ein ganzzahliges Vielfaches von a den Wert b nicht erreichen kann.',
        r"a \nmid b \Leftrightarrow \neg \left(a \mid b\right)",
        'a ∤ b ⇔ ¬(a ∣ b)',
        'Prüfe, ob 5 ein Teiler von 23 ist.',
        r"23 = 4 \cdot 5 + 3 \Rightarrow 5 \nmid 23",
        '23 = 4 · 5 + 3 ⇒ 5 ∤ 23',
        'Der von null verschiedene Rest 3 schließt eine ganzzahlige Division ohne Rest aus.',
        '∤', r"\nmid"),
    'symbol_gcd': Lesson(
        'Größter gemeinsamer Teiler',
        'Der größte gemeinsame Teiler zweier positiver ganzer Zahlen ist die größte positive Zahl, die beide teilt. Beim euklidischen Algorithmus ersetzt man das Paar durch den zweiten Wert und den Divisionsrest.',
        r"\operatorname{ggT}\left(a,b\right) = \operatorname{ggT}\left(b, a \bmod b\right),\quad b > 0",
        'ggT(a,b) = ggT(b, a mod b),  b > 0',
        'Bestimme den größten gemeinsamen Teiler von 18 und 12.',
        r"\operatorname{ggT}\left(18, 12\right) = \operatorname{ggT}\left(12, 6\right) = \operatorname{ggT}\left(6, 0\right) = 6",
        'ggT(18, 12) = ggT(12, 6) = ggT(6, 0) = 6',
        'Der letzte von null verschiedene Rest beträgt 6. Sowohl 18 als auch 12 sind Vielfache von 6.',
        'ggT', r"\operatorname{ggT}"),
    'symbol_lcm': Lesson(
        'Kleinstes gemeinsames Vielfaches',
        'Das kleinste gemeinsame Vielfache zweier positiver ganzer Zahlen ist die kleinste positive Zahl, die durch beide teilbar ist.',
        r"\operatorname{kgV}\left(a,b\right) = \frac{ab}{\operatorname{ggT}\left(a,b\right)}",
        'kgV(a,b) = ab/ggT(a,b)',
        'Zwei Lampen blinken alle 6 und 8 Sekunden. Wann blinken sie nach einem gemeinsamen Start wieder gleichzeitig?',
        r"\operatorname{kgV}\left(6, 8\right) = \frac{6 \cdot 8}{2} = 24",
        'kgV(6, 8) = (6 · 8)/2 = 24',
        'Die erste Lampe hat dann vier Intervalle durchlaufen und die zweite drei. Beide treffen sich nach 24 Sekunden.',
        'kgV', r"\operatorname{kgV}"),
    'symbol_congruence': Lesson(
        'Kongruenz modulo m',
        'Zwei ganze Zahlen heißen kongruent modulo einer positiven ganzen Zahl m, wenn die Differenz durch m teilbar ist. Beide lassen dann denselben Rest.',
        r"a \equiv b \pmod{m} \Leftrightarrow m \mid \left(a - b\right)",
        'a ≡ b (mod m) ⇔ m ∣ (a − b)',
        'Welche Beziehung besteht zwischen 17 und 5 modulo 12?',
        r"17 - 5 = 12 \Rightarrow 17 \equiv 5 \pmod{12}",
        '17 − 5 = 12 ⇒ 17 ≡ 5 (mod 12)',
        'Auf einer Uhr mit zwölf Stunden zeigen 17 Uhr und 5 Uhr dieselbe Zeigerstellung.',
        '≡', r"\equiv"),
    'symbol_binomial': Lesson(
        'Binomialkoeffizient',
        'Der Binomialkoeffizient zählt Auswahlen von k verschiedenen Objekten aus n ohne Beachtung ihrer Reihenfolge. Es gilt 0 ≤ k ≤ n für ganze Zahlen n und k.',
        r"\binom{n}{k} = \frac{n!}{k!\left(n - k\right)!}",
        '(n über k) = n!/(k!(n − k)!)',
        'Wie viele Zweierteams kann man aus fünf Personen bilden?',
        r"\binom{5}{2} = \frac{5 \cdot 4}{2 \cdot 1} = 10",
        '(5 über 2) = (5 · 4)/(2 · 1) = 10',
        'Die Reihenfolge im Team spielt keine Rolle. Deshalb teilt man die 20 geordneten Paare durch 2.',
        '(n über k)', r"\binom{n}{k}"),
    'symbol_floor': Lesson(
        'Abrundungsfunktion',
        'Die Abrundungsfunktion ordnet einer reellen Zahl die größte ganze Zahl zu, die höchstens so groß ist wie die Eingabe.',
        r"n = \lfloor x\rfloor \Leftrightarrow n \le x < n + 1,\quad n \in \mathbb{Z}",
        'n = ⌊x⌋ ⇔ n ≤ x < n + 1,  n ∈ ℤ',
        'Welche ganze Zahl erhält man beim Abrunden von −2,3?',
        r"-3 \le -2{,}3 < -2 \Rightarrow \lfloor -2{,}3\rfloor = -3",
        '−3 ≤ −2,3 < −2 ⇒ ⌊−2,3⌋ = −3',
        'Abrunden geht auf der Zahlengeraden nach links. Das bloße Abschneiden der Nachkommastellen ergäbe hier −2 und wäre falsch.',
        '⌊x⌋', r"\lfloor x\rfloor"),
    'symbol_ceil': Lesson(
        'Aufrundungsfunktion',
        'Die Aufrundungsfunktion liefert die kleinste ganze Zahl, die mindestens so groß ist wie die Eingabe.',
        r"n = \lceil x\rceil \Leftrightarrow n - 1 < x \le n,\quad n \in \mathbb{Z}",
        'n = ⌈x⌉ ⇔ n − 1 < x ≤ n,  n ∈ ℤ',
        'Für 23 Gegenstände stehen Kartons mit jeweils fünf Plätzen bereit. Wie viele Kartons werden mindestens benötigt?',
        r"\lceil \frac{23}{5}\rceil = \lceil 4{,}6\rceil = 5",
        '⌈23/5⌉ = ⌈4,6⌉ = 5',
        'Vier Kartons reichen nur für 20 Gegenstände. Die übrigen drei benötigen einen fünften Karton.',
        '⌈x⌉', r"\lceil x\rceil"),
}

CATALOG = SYMBOL_GROUPS + (
    ('Funktionen und Intervalle', (
        (('→', '\\to'), 'Abbildung zwischen Mengen', ('f ∶ ℤ → ℝ', 'f \\colon \\mathbb{Z} \\to \\mathbb{R}')),
        (('↦', '\\mapsto'), 'Zuordnung eines Elements', ('3 ↦ 7', '3 \\mapsto 7')),
        (('f(x)', 'f(x)'), 'Funktionswert', ('f(x) = x²', 'f\\left(x\\right) = x^2')),
        (('∘', '\\circ'), 'Verkettung', ('(f ∘ g)(x) = f(g(x))', '\\left(f \\circ g\\right)\\left(x\\right) = f\\left(g\\left(x\\right)\\right)')),
        (('f⁻¹', 'f^{-1}'), 'Umkehrfunktion', ('f⁻¹(f(4)) = 4', 'f^{-1}\\left(f\\left(4\\right)\\right) = 4')),
        (('[a,b]', '[a,b]'), 'Abgeschlossenes Intervall', ('2 ∈ [−1, 2]', '2 \\in [-1, 2]')),
        (('(a,b)', '(a,b)'), 'Offenes Intervall', ('2 ∉ (−1, 2)', '2 \\notin \\left(-1, 2\\right)')),
        (('[a,b)', '[a,b)'), 'Halboffenes Intervall', ('0 ∈ [0, 4)', '0 \\in \\left[0, 4\\right)')),
    )),
    ('Vektoren und Matrizen', (
        (('a⃗', '\\vec{a}'), 'Vektor', ('Vektor AB = (3, 4)ᵀ', '\\overrightarrow{AB} = \\begin{pmatrix}3\\\\4\\end{pmatrix}')),
        (('‖v‖', '\\lVert v\\rVert'), 'Euklidische Norm', ('‖v‖ = 5', '\\Vert v\\Vert = 5')),
        (('⟨u,v⟩', '\\langle u,v\\rangle'), 'Skalarprodukt', ('⟨u, v⟩ = 0', '\\langle u, v\\rangle = 0')),
        (('u×v', 'u\\times v'), 'Kreuzprodukt', ('u × u = 0', 'u \\times u = 0')),
        (('Aᵀ', 'A^{\\mathsf T}'), 'Transponierte Matrix', ('(Aᵀ)ᵀ = A', '\\left(A^{\\mathsf T}\\right)^{\\mathsf T} = A')),
        (('det', '\\det'), 'Determinante', ('det I₂ = 1', '\\det I_2 = 1')),
        (('Iₙ', 'I_n'), 'Einheitsmatrix', ('I₂ v = v', 'I_2 v = v')),
        (('A⁻¹', 'A^{-1}'), 'Inverse Matrix', ('A A⁻¹ = I_n', 'A A^{-1} = I_{n}')),
    )),
    ('Wahrscheinlichkeit und Statistik', (
        (('Ω', '\\Omega'), 'Ergebnismenge', ('P(Ω) = 1', 'P\\left(\\Omega \\right) = 1')),
        (('P(A)', 'P(A)'), 'Wahrscheinlichkeit', ('P(A) = 1/3', 'P\\left(A\\right) = \\frac{1}{3}')),
        (('Aᶜ', 'A^c'), 'Gegenereignis', ('P(Aᶜ) = 5/6', 'P\\left(A^{c}\\right) = \\frac{5}{6}')),
        (('P(A|B)', 'P(A\\mid B)'), 'Bedingte Wahrscheinlichkeit', ('P(A∣B) = 2/3', 'P\\left(A\\mid B\\right) = \\frac{2}{3}')),
        (('E(X)', 'E(X)'), 'Erwartungswert', ('E(X) = 1', 'E\\left(X\\right) = 1')),
        (('x̄', '\\bar{x}'), 'Arithmetisches Mittel', ('x̄ = 16/4 = 4', '\\bar{x} = \\frac{16}{4} = 4')),
        (('Var(X)', '\\operatorname{Var}(X)'), 'Varianz', ('Var(X) = 4', '\\operatorname{Var}\\left(X\\right) = 4')),
        (('σ', '\\sigma'), 'Standardabweichung', ('σ = √(9) = 3', '\\sigma = \\sqrt{9} = 3')),
    )),
    ('Zahlentheorie und Kombinatorik', (
        (('∣', '\\mid'), 'Teilt', ('7 ∣ 42', '7 \\mid 42')),
        (('∤', '\\nmid'), 'Teilt nicht', ('5 ∤ 23', '5 \\nmid 23')),
        (('ggT', '\\operatorname{ggT}'), 'Größter gemeinsamer Teiler', ('ggT(18, 12) = 6', '\\operatorname{ggT}\\left(18, 12\\right) = 6')),
        (('kgV', '\\operatorname{kgV}'), 'Kleinstes gemeinsames Vielfaches', ('kgV(6, 8) = 24', '\\operatorname{kgV}\\left(6, 8\\right) = 24')),
        (('≡', '\\equiv'), 'Kongruenz modulo m', ('17 ≡ 5 (mod 12)', '17 \\equiv 5 \\pmod{12}')),
        (('(n über k)', '\\binom{n}{k}'), 'Binomialkoeffizient', ('(5 über 2) = 10', '\\binom{5}{2} = 10')),
        (('⌊x⌋', '\\lfloor x\\rfloor'), 'Abrundungsfunktion', ('⌊−2,3⌋ = −3', '\\lfloor -2{,}3\\rfloor = -3')),
        (('⌈x⌉', '\\lceil x\\rceil'), 'Aufrundungsfunktion', ('⌈4,6⌉ = 5', '\\lceil 4{,}6\\rceil = 5')),
    )),
)


def symbol_overview_html(dark, web=True):
    """Alle Gruppen mit den bisherigen Themenfiltern der Symboltafel."""
    return math_symbols_html(dark, web, groups=CATALOG)


def tree_label(key):
    page = PAGES[key]
    return f'{page.symbol}  {page.title}' if page.symbol else page.title


def _formula(plain, tex, mathjax, display=True):
    if not mathjax:
        return escape(plain)
    start, end = (r'\[', r'\]') if display else (r'\(', r'\)')
    return start + escape(tex) + end


def _table(rows):
    items = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(rows):
        cell = 'th' if i == 0 else 'td'
        items.append('<tr>' + ''.join(f'<{cell}>{value}</{cell}>' for value in row) + '</tr>')
    return ''.join(items) + '</table></div>'


def _logic_table():
    rows = [('P', 'Q', '¬P', 'P ∧ Q', 'P ∨ Q', 'P ⇒ Q', 'P ⇔ Q')]
    for p in (True, False):
        for q in (True, False):
            values = (p, q, not p, p and q, p or q, not p or q, p == q)
            rows.append(tuple('W' if v else 'F' for v in values))
    return _table(rows)


def symbol_body(key, mathjax=False):
    page = PAGES[key]
    items = []
    if page.symbol:
        items.append('<div class="sign" align="center">' +
                     _formula(page.symbol, page.tex, mathjax) + '</div>')
    items.extend(('<h2>Definition</h2>', '<p>'+escape(page.definition)+'</p>',
                  '<h2>Mathematische Formel</h2>', '<div class="equation" align="center">',
                  _formula(page.plain, page.formula, mathjax), '</div>',
                  '<h2>Beispiel</h2>', '<p>'+escape(page.question)+'</p>',
                  '<div class="equation" align="center">',
                  _formula(page.result, page.example, mathjax), '</div>'))
    if mathjax:
        items.append(diagram(key, page.title))
    items.append('<p class="note">'+escape(page.explanation)+'</p>')
    if key in ('symbol_logic', 'symbol_not', 'symbol_and', 'symbol_or', 'symbol_implies', 'symbol_iff'):
        items.append('<h2>Wahrheitstabelle</h2>')
        items.append(_logic_table())
        items.append('<p>W bedeutet wahr, F bedeutet falsch.</p>')
    if key in BRANCHES:
        items.append('<h2>Zeichen in dieser Gruppe</h2>')
        rows = [('Symbol', 'Bedeutung')]
        for child in BRANCHES[key]:
            entry = PAGES[child]
            rows.append((_formula(entry.symbol, entry.tex, mathjax, False), escape(entry.title)))
        items.append(_table(rows))
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for label, src in [('Symbol', page.tex), ('Formel', page.formula), ('Beispiel', page.example)]:
            if src:
                items.append('<p>'+label+'</p><pre><code>'+escape(src)+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def symbol_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = symbol_body(key, bool(scripts))
    bg, fg, accent, panel, line, blue = (
        ('#151e2b', '#f7eedc', '#edcc8f', '#1d293b', '#516273', '#7dcfff') if dark else
        ('#f8f6f1', '#292017', '#784b1d', '#efe4d0', '#b9aa94', '#155f8b'))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{title}</title>
{scripts}
<style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px/1.5 "Segoe UI",sans-serif; }}
main {{ max-width:860px; margin:auto; }}
h1,h2 {{ font-family:Georgia,"Times New Roman",serif; overflow-wrap:anywhere; }}
h1 {{ text-align:center; font-size:28px; margin:0 0 .45em; }}
h2 {{ color:{accent}; font-size:20px; margin:1.1em 0 .4em; }}
p {{ margin:.45em 0 .8em; }}
.scroll,.sign,.equation,pre {{ overflow-x:auto; margin:10px 0; }}
.sign {{ font-size:30px; color:{accent}; }}
.sign mjx-container[display="true"] {{ margin:.25em 0 !important; }}
.equation {{ background:{panel}; font-size:19px; padding:12px; border-radius:5px; }}
.equation mjx-container[display="true"] {{ margin:.35em 0 !important; min-width:max-content; }}
.note {{ padding:6px 0 6px 12px; border-left:3px solid {accent}; }}
.plots {{ width:100%; min-width:330px; max-width:540px; display:block; margin:auto; }}
.shape {{ fill:{blue}; fill-opacity:0.22; stroke:{blue}; stroke-width:2; }}
.curve {{ fill:none; stroke:{blue}; stroke-width:2.6; }}
.guide {{ fill:none; stroke:currentColor; stroke-width:1.4; stroke-dasharray:6 4; }}
.measure {{ fill:none; stroke:{accent}; stroke-width:3; }}
.axis {{ fill:none; stroke:currentColor; stroke-width:1.6; }}
.grid {{ fill:none; stroke:{line}; stroke-width:1; }}
.point {{ fill:{accent}; }}
.hollow {{ fill:{bg}; stroke:{accent}; stroke-width:2.5; }}
.caption {{ text-align:center; font-size:14px; margin:.1em 0 .75em; }}
table {{ border-collapse:collapse; width:100%; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; white-space:nowrap; }}
th {{ background:{panel}; }}
details {{ margin:1em 0; padding:9px; border-top:1px solid {line}; }}
summary {{ cursor:pointer; color:{accent}; }}
pre {{ padding:10px; background:{panel}; white-space:pre-wrap; overflow-wrap:anywhere; user-select:all; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
