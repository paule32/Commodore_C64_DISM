"""Stage 818 – Potenzen über den reellen Zahlen, für MathJax und QTextBrowser."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: str
    plain: str
    question: str
    example: str
    result: str
    explanation: str


ROOT = 'powers_rules'
BRANCHES = {
    'pow_basics': ('pow_square', 'pow_cube', 'pow_first', 'pow_unit', 'pow_zero_base'),
    'pow_exponents': ('pow_zero', 'pow_negative', 'pow_root', 'pow_fraction',
                      'pow_negative_fraction', 'pow_negative_radical', 'pow_real'),
    'pow_laws': ('pow_multiply', 'pow_divide', 'pow_nested', 'pow_product',
                 'pow_quotient', 'pow_combine', 'pow_factor'),
    'pow_signs': ('pow_even', 'pow_odd', 'pow_minus', 'pow_tower', 'pow_sum'),
    'pow_ten': ('pow_large', 'pow_small', 'pow_scientific', 'pow_sci_product',
                'pow_sci_quotient', 'pow_sci_add'),
    'pow_functions': ('pow_graph', 'pow_inverse', 'pow_solve_even', 'pow_solve_odd',
                      'pow_log', 'pow_growth'),
}

PAGES = {
    ROOT: Lesson(
        'Potenzen',
        'Eine Potenz fasst für einen positiven ganzzahligen Exponenten n ein Produkt aus n gleichen Faktoren zusammen. Die Zahl a heißt Basis, n heißt Exponent und das Ergebnis heißt Potenzwert.',
        r'a^n=\underbrace{a\cdot a\cdots a}_{n\ \text{Faktoren}},\qquad n=1,2,3,\ldots',
        'aⁿ = a · a · … · a  (n Faktoren, n = 1, 2, 3, …)',
        'Wie viele verschiedene Folgen aus vier Bits gibt es, wenn jedes Bit 0 oder 1 sein darf?',
        r'2^4=2\cdot2\cdot2\cdot2=16',
        '2⁴ = 2 · 2 · 2 · 2 = 16',
        'Für jede der vier Stellen gibt es zwei Möglichkeiten. Auch Folgen mit führenden Nullen zählen mit. Die folgenden Seiten behandeln Potenzen im Bereich der reellen Zahlen.'),
    'pow_basics': Lesson(
        'Grundbegriffe',
        'Bei einer Potenz mit positivem ganzzahligem Exponenten gibt die Basis an, welcher Faktor wiederholt wird. Der Exponent zählt die Faktoren.',
        r'a^{n+1}=a^n\cdot a,\qquad n\ge1,\quad n\in\mathbb Z',
        'a^(n+1) = aⁿ · a für ganze n ≥ 1',
        'Wie lässt sich aus dem bekannten Wert 3³ = 27 die nächste Potenz berechnen?',
        r'3^4=3^3\cdot3=27\cdot3=81',
        '3⁴ = 3³ · 3 = 27 · 3 = 81',
        'Der Exponent steigt um eins. Dazu kommt ein weiterer Faktor 3 hinzu. Für vier Faktoren braucht man drei Multiplikationszeichen.'),
    'pow_square': Lesson(
        'Quadrat und Quadratzahlen',
        'Das Quadrat einer Zahl ist das Produkt der Zahl mit sich selbst. Das Quadrat einer ganzen Zahl heißt Quadratzahl.',
        r'a^2=a\cdot a',
        'a² = a · a',
        'Wie groß ist die Fläche eines Quadrats mit 7 cm Seitenlänge?',
        r'A=(7\,\mathrm{cm})^2=7\cdot7\,\mathrm{cm}^2=49\,\mathrm{cm}^2',
        'A = (7 cm)² = 7 · 7 cm² = 49 cm²',
        'Sieben Reihen mit je sieben Einheitsquadraten ergeben 49 Quadratzentimeter. Auch die Einheit wird quadriert.'),
    'pow_cube': Lesson(
        'Kubik und Kubikzahlen',
        'Die dritte Potenz einer ganzen Zahl heißt Kubikzahl. Sie beschreibt zum Beispiel die Anzahl der Einheitswürfel in einem Würfel mit ganzzahliger Kantenlänge.',
        r'a^3=a\cdot a\cdot a',
        'a³ = a · a · a',
        'Wie groß ist das Volumen eines Würfels mit 4 cm Kantenlänge?',
        r'V=(4\,\mathrm{cm})^3=4\cdot4\cdot4\,\mathrm{cm}^3=64\,\mathrm{cm}^3',
        'V = (4 cm)³ = 4 · 4 · 4 cm³ = 64 cm³',
        'Vier Schichten mit je 16 Einheitswürfeln füllen den Würfel aus.'),
    'pow_first': Lesson(
        'Exponent eins',
        'Die erste Potenz enthält die Basis genau einmal. Das gilt auch für null, negative Zahlen und Brüche.',
        r'a^1=a',
        'a¹ = a',
        'Was ist die erste Potenz von minus fünf Siebteln?',
        r'\left(-\frac57\right)^1=-\frac57',
        '(−5/7)¹ = −5/7',
        'In einem Term wie 3x darf man den Exponenten 1 bei x weglassen.'),
    'pow_unit': Lesson(
        'Basis eins und minus eins',
        'Jede ganzzahlige Potenz von 1 hat den Wert 1. Bei der Basis −1 entscheidet die gerade oder ungerade Anzahl der Minuszeichen über das Vorzeichen.',
        r'1^n=1,\quad (-1)^{2k}=1,\quad (-1)^{2k+1}=-1,\quad n,k\in\mathbb Z',
        '1ⁿ = 1,  (−1)^(2k) = 1,  (−1)^(2k+1) = −1 für ganze n und k',
        'Was ergibt die Summe zweier aufeinanderfolgender Potenzen von −1?',
        r'(-1)^{20}+(-1)^{21}=1-1=0',
        '(−1)²⁰ + (−1)²¹ = 1 − 1 = 0',
        'Die beiden Werte haben denselben Betrag und entgegengesetzte Vorzeichen.'),
    'pow_zero_base': Lesson(
        'Basis null und der Sonderfall 0⁰',
        'Null hoch einer positiven Zahl ergibt null. Ein negativer Exponent bei Basis null würde eine Division durch null verlangen. Den Ausdruck 0⁰ lassen wir in dieser Einführung undefiniert.',
        r'0^x=0\quad(x>0),\qquad 0^{-1}\ \text{ist nicht definiert}',
        '0^x = 0 für x > 0.  0⁻¹ würde 1/0 erfordern und ist nicht definiert.',
        'Welche Werte haben 0⁵ und 5⁰?',
        r'0^5=0\cdot0\cdot0\cdot0\cdot0=0,\qquad 5^0=1',
        '0⁵ = 0 · 0 · 0 · 0 · 0 = 0,  5⁰ = 1',
        'Eine Null in der Basis und eine Null im Exponenten haben verschiedene Bedeutungen. In der Kombinatorik wird 0⁰ häufig als leeres Produkt mit dem Wert 1 vereinbart.'),

    'pow_exponents': Lesson(
        'Arten von Exponenten',
        'Die Potenzschreibweise lässt sich über positive ganze Exponenten hinaus erweitern. Bei positiver Basis führt ein Schritt nach links in der Exponentenfolge zur Division durch die Basis.',
        r'a^{x-1}=\frac{a^x}{a},\qquad a>0',
        'a^(x−1) = a^x / a für a > 0',
        'Wie geht die Folge der Zweierpotenzen unterhalb von 2¹ weiter?',
        r'2^1=2,\qquad 2^0=1,\qquad 2^{-1}=\frac12,\qquad 2^{-2}=\frac14',
        '2¹ = 2,  2⁰ = 1,  2⁻¹ = 1/2,  2⁻² = 1/4',
        'Jeder Schritt zu einem um eins kleineren Exponenten halbiert den Wert. Ein negativer Exponent kann also einen positiven Wert ergeben.'),
    'pow_zero': Lesson(
        'Exponent null',
        'Die nullte Potenz jeder von null verschiedenen Basis ist eins. Diese Festlegung erhält die Divisionsregel für gleiche Exponenten.',
        r'a^0=1\qquad(a\ne0)',
        'a⁰ = 1 für a ≠ 0',
        'Warum ist auch die nullte Potenz von −4 gleich eins?',
        r'(-4)^0=\frac{(-4)^2}{(-4)^2}=\frac{16}{16}=1',
        '(−4)⁰ = (−4)²/(−4)² = 16/16 = 1',
        'Zähler und Nenner sind gleich und beide von null verschieden. Bei der Basis null wäre dieser Quotient unzulässig.'),
    'pow_negative': Lesson(
        'Negative ganze Exponenten',
        'Ein negativer ganzzahliger Exponent bedeutet, dass man den Kehrwert der entsprechenden positiven Potenz bildet. Die Basis muss von null verschieden sein.',
        r'a^{-n}=\frac{1}{a^n},\qquad a\ne0,\quad n=1,2,\ldots',
        'a^(−n) = 1/aⁿ für a ≠ 0 und n = 1, 2, …',
        'Wie groß ist zwei Drittel hoch minus drei?',
        r'\left(\frac23\right)^{-3}=\left(\frac32\right)^3=\frac{27}{8}',
        '(2/3)⁻³ = (3/2)³ = 27/8',
        'Durch den Kehrwert tauschen Zähler und Nenner ihre Plätze. Danach wird der Bruch mit positivem Exponenten potenziert.'),
    'pow_root': Lesson(
        'Stammbrüche und n-te Wurzeln',
        'Der Exponent 1/n bezeichnet für eine nichtnegative Basis die nichtnegative n-te Wurzel. Die Wurzel ist die Zahl, deren n-te Potenz wieder die Basis ergibt.',
        r'a^{1/n}=\sqrt[n]{a},\qquad a\ge0,\quad n=2,3,\ldots',
        'a^(1/n) = n-te Wurzel aus a für a ≥ 0 und ganze n ≥ 2',
        'Welche Zahl ergibt in der vierten Potenz 81 und ist nicht negativ?',
        r'81^{1/4}=\sqrt[4]{81}=3,\qquad 3^4=81',
        '81^(1/4) = ⁴√81 = 3,  3⁴ = 81',
        'Auch −3 hat die vierte Potenz 81. Das Wurzelzeichen für eine gerade Wurzel bezeichnet den nichtnegativen Wert.'),
    'pow_fraction': Lesson(
        'Gebrochene Exponenten',
        'Bei einem positiven Bruch m/n als Exponenten gibt der Nenner den Wurzelgrad an. Der Zähler gibt an, mit welcher ganzen Zahl die Wurzel anschließend potenziert wird.',
        r'a^{m/n}=(\sqrt[n]{a})^m=\sqrt[n]{a^m},\quad a\ge0,\quad m,n\in\mathbb Z_{>0}',
        'a^(m/n) = (ⁿ√a)ᵐ = ⁿ√(aᵐ) für a ≥ 0 und positive ganze m, n',
        'Wie lässt sich 27 hoch zwei Drittel im Kopf berechnen?',
        r'27^{2/3}=(\sqrt[3]{27})^2=3^2=9',
        '27^(2/3) = (³√27)² = 3² = 9',
        'Die dritte Wurzel aus 27 ist eine kleine ganze Zahl. Wer zuerst die Wurzel zieht, spart sich die Rechnung mit 729.'),
    'pow_negative_fraction': Lesson(
        'Negative Bruchpotenzen',
        'Ein negativer Bruch im Exponenten verbindet das Wurzelziehen und Potenzieren mit der Bildung des Kehrwerts. Für positive Basen sind alle drei Schritte zulässig.',
        r'a^{-m/n}=\frac{1}{(\sqrt[n]{a})^m},\quad a>0,\quad m,n\in\mathbb Z_{>0}',
        'a^(−m/n) = 1/(ⁿ√a)ᵐ für a > 0 und positive ganze m, n',
        'Wie groß ist 16 hoch minus drei Viertel?',
        r'16^{-3/4}=\frac{1}{(\sqrt[4]{16})^3}=\frac{1}{2^3}=\frac18',
        '16^(−3/4) = 1/(⁴√16)³ = 1/2³ = 1/8',
        'Der Nenner 4 bestimmt den Wurzelgrad, die 3 die Potenz und das Minus den Kehrwert.'),
    'pow_negative_radical': Lesson(
        'Negative Basis bei Bruchpotenzen',
        'Für eine negative Basis verwenden wir die reelle Wurzeldefinition mit vollständig gekürztem Exponenten m/n. Bei positivem ungeradem Nenner ist die Wurzel reell. Bei geradem Nenner gibt es keinen reellen Wert.',
        r'(-a)^{m/n}=(-\sqrt[n]{a})^m,\quad a>0,\quad m\in\mathbb Z,\quad n=1,3,5,\ldots',
        '(−a)^(m/n) = (−ⁿ√a)ᵐ für a > 0, ganze m und ungerade positive n, m/n gekürzt',
        'Welche Rolle spielt das Kürzen bei (−8) hoch vier Sechstel?',
        r'(-8)^{4/6}=(-8)^{2/3}=(\sqrt[3]{-8})^2=(-2)^2=4',
        '(−8)^(4/6) = (−8)^(2/3) = (³√(−8))² = (−2)² = 4',
        'Nach dem Kürzen ist der Nenner 3. Dagegen hat (−8) hoch 1/2 keinen reellen Wert, weil kein reelles Quadrat negativ ist.'),
    'pow_real': Lesson(
        'Reelle und irrationale Exponenten',
        'Für eine positive Basis a definiert die Exponentialfunktion zusammen mit dem natürlichen Logarithmus die Potenz für jeden reellen Exponenten x. Dazu gehören auch irrationale Zahlen wie √2.',
        r'a^x=\exp(x\ln a),\qquad a>0,\quad x\in\mathbb R',
        'a^x = exp(x · ln(a)) für a > 0 und reelle x',
        'Welchen Näherungswert hat 2 hoch √2?',
        r'2^{\sqrt2}=\exp(\sqrt2\ln2)\approx2{,}66514',
        '2^√2 = exp(√2 · ln(2)) ≈ 2,66514',
        'Der Exponent liegt zwischen 1 und 2. Der Wert muss deshalb zwischen 2¹ und 2² liegen.'),

    'pow_laws': Lesson(
        'Potenzgesetze',
        'Potenzgesetze vereinfachen Produkte, Quotienten und verschachtelte Potenzen. Bei gleicher Basis lässt sich ein Produkt durch Addition der Exponenten zusammenfassen. Bei gleichem Exponenten lassen sich die Basen multiplizieren.',
        r'a^ma^n=a^{m+n},\qquad a^nb^n=(ab)^n\quad(a,b>0)',
        'aᵐ · aⁿ = a^(m+n),  aⁿ · bⁿ = (a · b)ⁿ für a, b > 0',
        'Wie lassen sich 2³ · 2² und 2³ · 5³ jeweils vereinfachen?',
        r'2^3\cdot2^2=2^5=32,\qquad 2^3\cdot5^3=10^3=1\,000',
        '2³ · 2² = 2⁵ = 32,  2³ · 5³ = 10³ = 1 000',
        'Beim ersten Produkt ist die Basis 2 gleich, beim zweiten der Exponent 3. Für ganzzahlige Exponenten gelten die folgenden Regeln auch für negative Basen, sofern alle Terme definiert sind.'),
    'pow_multiply': Lesson(
        'Multiplizieren bei gleicher Basis',
        'Beim Multiplizieren zweier Potenzen mit derselben Basis addiert man die Exponenten. Die Basis bleibt erhalten. Für positive Basen dürfen die Exponenten beliebige reelle Zahlen sein.',
        r'a^m\cdot a^n=a^{m+n}\quad(a>0)',
        'aᵐ · aⁿ = a^(m+n) für a > 0',
        'Wie viele Faktoren 3 enthält das Produkt 3² · 3³?',
        r'3^2\cdot3^3=3^{2+3}=3^5=243',
        '3² · 3³ = 3^(2+3) = 3⁵ = 243',
        'Die erste Potenz liefert zwei Faktoren 3 und die zweite drei weitere. Ihre Anzahlen addieren sich.'),
    'pow_divide': Lesson(
        'Dividieren bei gleicher Basis',
        'Bei einem Quotienten gleicher Basis wird der Exponent des Nenners vom Exponenten des Zählers abgezogen. Die Basis darf nicht null sein.',
        r'\frac{a^m}{a^n}=a^{m-n},\qquad a\ne0,\quad m,n\in\mathbb Z',
        'aᵐ/aⁿ = a^(m−n) für a ≠ 0 und ganze m, n',
        'Was geschieht, wenn im Nenner mehr Faktoren stehen als im Zähler?',
        r'\frac{5^2}{5^4}=5^{2-4}=5^{-2}=\frac1{25}',
        '5²/5⁴ = 5^(2−4) = 5⁻² = 1/25',
        'Zwei Faktoren 5 kürzen sich heraus. Zwei bleiben im Nenner stehen.'),
    'pow_nested': Lesson(
        'Potenzieren einer Potenz',
        'Wird eine Potenz nochmals potenziert, multipliziert man die beiden Exponenten. Für positive Basen gilt diese Regel bei allen reellen Exponenten.',
        r'(a^m)^n=a^{mn}\quad(a>0)',
        '(aᵐ)ⁿ = a^(m · n) für a > 0',
        'Wie lässt sich der Ausdruck (2³)² ohne Zwischenrechnung vereinfachen?',
        r'(2^3)^2=2^3\cdot2^3=2^{3\cdot2}=2^6=64',
        '(2³)² = 2³ · 2³ = 2^(3 · 2) = 2⁶ = 64',
        'Zwei Gruppen mit je drei Faktoren ergeben sechs Faktoren. Für negative Basen und Wurzeln muss man aufpassen. Die Quadratwurzel aus (−3)² ist 3.'),
    'pow_product': Lesson(
        'Potenz eines Produkts',
        'Die Potenz eines Produkts ist das Produkt der Potenzen aller Faktoren. Für positive ganze Exponenten dürfen die Faktoren beliebige reelle Zahlen sein.',
        r'(ab)^n=a^nb^n,\qquad n=1,2,\ldots',
        '(a · b)ⁿ = aⁿ · bⁿ für ganze n ≥ 1',
        'Wie berechnet man 25² · 4² am einfachsten?',
        r'25^2\cdot4^2=(25\cdot4)^2=100^2=10\,000',
        '25² · 4² = (25 · 4)² = 100² = 10 000',
        'Wenn beide Exponenten gleich sind, kann man die Regel rückwärts anwenden und zuerst die Basen multiplizieren.'),
    'pow_quotient': Lesson(
        'Potenz eines Quotienten',
        'Beim Potenzieren eines Bruchs erhalten Zähler und Nenner denselben Exponenten. Der Nenner muss von null verschieden sein.',
        r'\left(\frac ab\right)^n=\frac{a^n}{b^n},\qquad b\ne0,\quad n=1,2,\ldots',
        '(a/b)ⁿ = aⁿ/bⁿ für b ≠ 0 und ganze n ≥ 1',
        'Was ist die dritte Potenz von drei Vierteln?',
        r'\left(\frac34\right)^3=\frac{3^3}{4^3}=\frac{27}{64}',
        '(3/4)³ = 3³/4³ = 27/64',
        'Drei Faktoren 3 stehen im Zähler, drei Faktoren 4 im Nenner.'),
    'pow_combine': Lesson(
        'Addieren und Subtrahieren',
        'Gleichartige Potenzterme haben denselben Potenzteil. Beim Addieren oder Subtrahieren fasst man ihre Vorfaktoren zusammen. Der Exponent bleibt gleich.',
        r'c\,a^n+d\,a^n=(c+d)a^n',
        'c · aⁿ + d · aⁿ = (c + d) · aⁿ',
        'Fasse 7x² + 2x² − 4x² zusammen und setze anschließend x = 3 ein.',
        r'7x^2+2x^2-4x^2=5x^2,\qquad 5\cdot3^2=45',
        '7x² + 2x² − 4x² = 5x²,  5 · 3² = 45',
        'Die Vorfaktoren ergeben 7 + 2 − 4 = 5. Für x² + x³ kann man diese Zusammenfassung nicht verwenden.'),
    'pow_factor': Lesson(
        'Gemeinsame Potenz ausklammern',
        'Bei verschiedenen positiven ganzzahligen Exponenten derselben Basis kann man die kleinere Potenz als gemeinsamen Faktor vor die Klammer ziehen.',
        r'a^m+a^n=a^n(a^{m-n}+1),\qquad m>n\ge1,\quad m,n\in\mathbb Z',
        'aᵐ + aⁿ = aⁿ · (a^(m−n) + 1) für ganze m > n ≥ 1',
        'Wie lässt sich 2⁷ + 2⁵ mithilfe einer gemeinsamen Potenz berechnen?',
        r'2^7+2^5=2^5(2^2+1)=32\cdot5=160',
        '2⁷ + 2⁵ = 2⁵ · (2² + 1) = 32 · 5 = 160',
        'Der zweite Summand ist genau der ausgeklammerte Faktor. Deshalb bleibt an seiner Stelle in der Klammer die 1 stehen.'),

    'pow_signs': Lesson(
        'Vorzeichen und Klammern',
        'Eine Klammer legt fest, was zur Basis gehört. Steht ein Minus vor einer Potenz ohne Klammer um die negative Zahl, wird es erst nach dem Potenzieren angewendet.',
        r'(-a)^n=(-1)^na^n,\qquad -a^n=-(a^n),\quad n=1,2,\ldots',
        '(−a)ⁿ = (−1)ⁿ · aⁿ,  −aⁿ = −(aⁿ) für ganze n ≥ 1',
        'Welchen Unterschied machen die Klammern bei (−3)² und −3²?',
        r'(-3)^2=(-3)(-3)=9,\qquad -3^2=-(3\cdot3)=-9',
        '(−3)² = (−3) · (−3) = 9,  −3² = −(3 · 3) = −9',
        'Links wird die negative Zahl quadriert. Rechts wird das Quadrat von 3 anschließend mit −1 multipliziert.'),
    'pow_even': Lesson(
        'Gerader Exponent',
        'Bei einem positiven geraden Exponenten treten die negativen Faktoren paarweise auf. Der Potenzwert einer reellen Basis ist dann immer größer oder gleich null.',
        r'(-a)^{2k}=a^{2k}\ge0,\quad k=1,2,\ldots',
        '(−a)^(2k) = a^(2k) ≥ 0 für k = 1, 2, …',
        'Wie lässt sich (−2)⁶ durch Paarbildung berechnen?',
        r'(-2)^6=\bigl((-2)(-2)\bigr)^3=4^3=64',
        '(−2)⁶ = ((−2) · (−2))³ = 4³ = 64',
        'Sechs negative Faktoren ergeben drei positive Paare.'),
    'pow_odd': Lesson(
        'Ungerader Exponent',
        'Bei positivem ungeradem Exponenten behält die Potenz das Vorzeichen ihrer Basis. Nach der Paarbildung bleibt bei einer negativen Basis ein negativer Faktor übrig.',
        r'(-a)^{2k+1}=-a^{2k+1},\quad k=0,1,2,\ldots',
        '(−a)^(2k+1) = −a^(2k+1) für k = 0, 1, 2, …',
        'Was ist die fünfte Potenz von −2?',
        r'(-2)^5=(-2)^4\cdot(-2)=16\cdot(-2)=-32',
        '(−2)⁵ = (−2)⁴ · (−2) = 16 · (−2) = −32',
        'Die ersten vier Faktoren ergeben 16. Der letzte Faktor entscheidet über das negative Vorzeichen.'),
    'pow_minus': Lesson(
        'Minuszeichen im Exponenten',
        'Ein Minus im Exponenten fordert den Kehrwert. Ein Minus vor dem gesamten Term ändert dagegen dessen Vorzeichen. Beide Zeichen können zugleich auftreten.',
        r'-a^{-n}=-\frac1{a^n},\quad (-a)^{-n}=\frac1{(-a)^n},\quad a>0,\quad n=1,2,\ldots',
        '−a^(−n) = −1/aⁿ,  (−a)^(−n) = 1/(−a)ⁿ für a > 0 und ganze n ≥ 1',
        'Welches Vorzeichen haben −2⁻² und (−2)⁻²?',
        r'-2^{-2}=-\frac14,\qquad (-2)^{-2}=\frac1{(-2)^2}=\frac14',
        '−2⁻² = −1/4,  (−2)⁻² = 1/(−2)² = 1/4',
        'In beiden Fällen bildet man den Kehrwert. Nur in der Klammer wird das Minus der Basis mitquadriert.'),
    'pow_tower': Lesson(
        'Potenztürme',
        'Bei einem Potenzturm steht eine weitere Potenz im Exponenten. Man wertet zuerst den obersten Exponenten aus. Eine Klammer um die untere Potenz ändert die Reihenfolge.',
        r'a^{b^c}=a^{(b^c)},\qquad (a^b)^c=a^{bc}\quad(a,b>0)',
        'a^(b^c) ist ein Potenzturm,  (a^b)^c = a^(b · c) für a, b > 0',
        'Vergleiche den Turm mit Basis 2 und Exponent 3² mit dem Quadrat von 2³.',
        r'2^{3^2}=2^9=512,\qquad (2^3)^2=8^2=64',
        '2^(3²) = 2⁹ = 512,  (2³)² = 8² = 64',
        'Beim Turm steht die 2 oben rechts an der 3. Im zweiten Term wirkt sie auf die gesamte Klammer.'),
    'pow_sum': Lesson(
        'Potenz einer Summe',
        'Beim Quadrieren einer Summe entstehen neben den beiden Quadraten zwei gemischte Produkte. Die erste binomische Formel fasst sie zum Term 2ab zusammen.',
        r'(a+b)^2=a^2+2ab+b^2',
        '(a + b)² = a² + 2ab + b²',
        'Warum ist (3 + 4)² größer als 3² + 4²?',
        r'(3+4)^2=9+2\cdot3\cdot4+16=49,\qquad 3^2+4^2=25',
        '(3 + 4)² = 9 + 2 · 3 · 4 + 16 = 49,  3² + 4² = 25',
        'Die Differenz von 24 stammt aus den beiden Produkten 3 · 4 und 4 · 3. Bei einer Summe darf man den Exponenten nicht einfach auf beide Summanden verteilen.'),

    'pow_ten': Lesson(
        'Zehnerpotenzen',
        'Eine Zehnerpotenz hat die Basis 10. Das Dezimalsystem ordnet jeder Stelle einer Zahl eine Zehnerpotenz zu. Die Einerstelle gehört zum Exponenten null.',
        r'10^{k+1}=10\cdot10^k,\qquad k\in\mathbb Z',
        '10^(k+1) = 10 · 10^k für ganze k',
        'Wie setzt sich 305,2 aus ihren Stellenwerten zusammen?',
        r'3\cdot10^2+0\cdot10^1+5\cdot10^0+2\cdot10^{-1}=305{,}2',
        '3 · 10² + 0 · 10¹ + 5 · 10⁰ + 2 · 10⁻¹ = 305,2',
        'Drei Hunderter, keine Zehner, fünf Einer und zwei Zehntel ergeben die Zahl.'),
    'pow_large': Lesson(
        'Positive Zehnerpotenzen',
        'Zehn hoch einer positiven ganzen Zahl n schreibt man als eine Eins mit n folgenden Nullen. Die Multiplikation mit dieser Potenz verschiebt das Komma um n Stellen nach rechts.',
        r'10^n=1\underbrace{00\ldots0}_{n\ \text{Nullen}},\qquad n=1,2,\ldots',
        '10ⁿ = eine Eins mit n Nullen für ganze n ≥ 1',
        'Wie viele Meter entsprechen 3,75 km?',
        r'3{,}75\,\mathrm{km}=3{,}75\cdot10^3\,\mathrm{m}=3\,750\,\mathrm{m}',
        '3,75 km = 3,75 · 10³ m = 3 750 m',
        'Die Vorsilbe Kilo steht für den Faktor 1 000. Nach zwei Stellen sind die vorhandenen Nachkommastellen aufgebraucht, für die dritte wird eine Null ergänzt.'),
    'pow_small': Lesson(
        'Negative Zehnerpotenzen',
        'Eine negative ganzzahlige Zehnerpotenz ist der Kehrwert der zugehörigen positiven Zehnerpotenz. Beim Multiplizieren verschiebt sich das Komma nach links.',
        r'10^{-n}=\frac1{10^n},\qquad n=1,2,\ldots',
        '10^(−n) = 1/10ⁿ für ganze n ≥ 1',
        'Wie viele Sekunden sind 7,5 Millisekunden?',
        r'7{,}5\,\mathrm{ms}=7{,}5\cdot10^{-3}\,\mathrm{s}=0{,}0075\,\mathrm{s}',
        '7,5 ms = 7,5 · 10⁻³ s = 0,0075 s',
        'Eine Millisekunde ist eine Tausendstelsekunde. Das Komma rückt drei Stellen nach links.'),
    'pow_scientific': Lesson(
        'Wissenschaftliche Schreibweise',
        'In der normierten wissenschaftlichen Schreibweise ist eine von null verschiedene Zahl das Produkt eines Vorfaktors c und einer ganzzahligen Zehnerpotenz. Der Betrag des Vorfaktors liegt zwischen 1 einschließlich und 10 ausschließlich.',
        r'x=c\cdot10^k,\qquad 1\le |c|<10,\quad k\in\mathbb Z',
        'x = c · 10^k mit 1 ≤ |c| < 10 und ganzem k',
        'Wie schreibt man 0,000072 in normierter Form?',
        r'0{,}000072=7{,}2\cdot10^{-5}',
        '0,000072 = 7,2 · 10⁻⁵',
        'Der Vorfaktor 7,2 ist 100 000-mal so groß wie der Ausgangswert. Die Potenz 10⁻⁵ gleicht das aus.'),
    'pow_sci_product': Lesson(
        'Multiplizieren mit Zehnerpotenzen',
        'Man multipliziert die Vorfaktoren und addiert die Exponenten der Zehnerpotenzen. Bei Bedarf bringt man das Produkt wieder in die normierte Form.',
        r'(c\cdot10^m)(d\cdot10^n)=cd\cdot10^{m+n}',
        '(c · 10ᵐ) · (d · 10ⁿ) = c · d · 10^(m+n)',
        'Multipliziere 4 · 10⁵ mit 3 · 10⁻² und normiere das Ergebnis.',
        r'(4\cdot10^5)(3\cdot10^{-2})=12\cdot10^3=1{,}2\cdot10^4',
        '(4 · 10⁵) · (3 · 10⁻²) = 12 · 10³ = 1,2 · 10⁴',
        'Weil 12 größer als 10 ist, wird der Vorfaktor durch 10 geteilt und der Exponent um eins erhöht. Der Wert bleibt 12 000.'),
    'pow_sci_quotient': Lesson(
        'Dividieren mit Zehnerpotenzen',
        'Man dividiert die Vorfaktoren und subtrahiert den Exponenten des Nenners von dem des Zählers. Der Vorfaktor im Nenner muss von null verschieden sein.',
        r'\frac{c\cdot10^m}{d\cdot10^n}=\frac cd\cdot10^{m-n},\qquad d\ne0',
        '(c · 10ᵐ)/(d · 10ⁿ) = (c/d) · 10^(m−n) für d ≠ 0',
        'Dividiere 6 · 10⁻³ durch 2 · 10⁻⁵.',
        r'\frac{6\cdot10^{-3}}{2\cdot10^{-5}}=3\cdot10^{-3-(-5)}=3\cdot10^2=300',
        '(6 · 10⁻³)/(2 · 10⁻⁵) = 3 · 10^(−3−(−5)) = 3 · 10² = 300',
        'Die Subtraktion der negativen Zahl −5 entspricht der Addition von 5. Der neue Exponent ist daher 2.'),
    'pow_sci_add': Lesson(
        'Addieren mit Zehnerpotenzen',
        'Vor dem Addieren oder Subtrahieren bringt man die Summanden auf denselben Zehnerexponenten. Dann kann man die gemeinsame Zehnerpotenz ausklammern.',
        r'c\cdot10^k+d\cdot10^k=(c+d)\cdot10^k',
        'c · 10^k + d · 10^k = (c + d) · 10^k',
        'Addiere 3,2 · 10⁴ und 5 · 10³.',
        r'3{,}2\cdot10^4+5\cdot10^3=(3{,}2+0{,}5)\cdot10^4=3{,}7\cdot10^4',
        '3,2 · 10⁴ + 5 · 10³ = (3,2 + 0,5) · 10⁴ = 3,7 · 10⁴',
        '5 · 10³ entspricht 0,5 · 10⁴. Die Probe in Dezimalschreibweise ergibt 32 000 + 5 000 = 37 000.'),

    'pow_functions': Lesson(
        'Funktionen und Gleichungen',
        'Bei einer Potenzfunktion steht die Variable in der Basis und der Exponent ist fest. Bei einer Exponentialfunktion steht die Variable im Exponenten und die Basis ist fest, positiv und von 1 verschieden.',
        r'f(x)=x^n,\qquad g(x)=a^x\quad(a>0,\ a\ne1)',
        'f(x) = xⁿ,  g(x) = a^x für a > 0 und a ≠ 1',
        'Vergleiche f(x) = x² und g(x) = 2ˣ für x = 5.',
        r'f(5)=5^2=25,\qquad g(5)=2^5=32',
        'f(5) = 5² = 25,  g(5) = 2⁵ = 32',
        'Bei x = 2 und x = 4 liefern die beiden Funktionen jeweils denselben Wert. Die übrigen Tabellenwerte zeigen, dass die beiden Funktionen verschieden sind.'),
    'pow_graph': Lesson(
        'Symmetrie von Potenzfunktionen',
        'Eine Potenzfunktion mit positivem geradem ganzzahligem Exponenten ist zur y-Achse symmetrisch. Bei positivem ungeradem ganzzahligem Exponenten ist ihr Graph punktsymmetrisch zum Ursprung.',
        r'f(x)=x^n,\qquad f(-x)=(-1)^nf(x),\quad n=1,2,\ldots',
        'f(x) = xⁿ,  f(−x) = (−1)ⁿ · f(x) für ganze n ≥ 1',
        'Welche Funktionswerte ergeben sich bei x = −2 und x = 2 für Quadrat und Kubik?',
        r'(-2)^2=2^2=4,\qquad (-2)^3=-8,\quad 2^3=8',
        '(−2)² = 2² = 4,  (−2)³ = −8,  2³ = 8',
        'Beim Quadrat liegen die Punkte auf gleicher Höhe. Bei der dritten Potenz wechseln beide Koordinaten das Vorzeichen.'),
    'pow_inverse': Lesson(
        'Potenzfunktionen mit negativem Exponenten',
        'Ein negativer ganzzahliger Exponent liefert den Kehrwert einer positiven ganzzahligen Potenz. Die Stelle x = 0 ist aus dem Definitionsbereich ausgeschlossen.',
        r'f(x)=x^{-n}=\frac{1}{x^n},\qquad x\ne0,\quad n=1,2,\ldots',
        'f(x) = x^(−n) = 1/xⁿ für x ≠ 0 und ganze n ≥ 1',
        'Wie verändert sich der Wert von f(x) = x⁻², wenn x von 2 auf 4 verdoppelt wird?',
        r'f(2)=\frac14,\qquad f(4)=\frac1{16}=\frac14 f(2)',
        'f(2) = 1/4,  f(4) = 1/16 = (1/4) · f(2)',
        'Durch Verdopplung von x vervierfacht sich der Nenner. Der Funktionswert sinkt auf ein Viertel.'),
    'pow_solve_even': Lesson(
        'Potenzgleichungen mit geradem Exponenten',
        'Bei einer geraden positiven ganzzahligen Potenz haben zwei entgegengesetzte Basen denselben positiven Wert. Eine positive rechte Seite liefert daher zwei reelle Lösungen.',
        r'x^{2k}=b\ \Longleftrightarrow\ x=\pm\sqrt[2k]{b},\quad b>0,\quad k=1,2,\ldots',
        'x^(2k) = b genau dann, wenn x = ±(2k)-te Wurzel aus b, für b > 0 und ganze k ≥ 1',
        'Welche reellen Zahlen erfüllen x⁴ = 81?',
        r'x=\pm\sqrt[4]{81}=\pm3,\qquad L=\{-3,3\}',
        'x = ±⁴√81 = ±3,  L = {−3, 3}',
        'Beide Lösungen ergeben beim Einsetzen 81. Für b = 0 bleibt nur x = 0. Für b < 0 gibt es keine reelle Lösung.'),
    'pow_solve_odd': Lesson(
        'Potenzgleichungen mit ungeradem Exponenten',
        'Jede reelle Zahl hat genau eine reelle Wurzel ungeraden Grades. Daher besitzt eine Gleichung mit ungeradem positivem ganzzahligem Exponenten und reeller rechter Seite genau eine reelle Lösung.',
        r'x^{2k+1}=b\ \Longleftrightarrow\ x=\sqrt[2k+1]{b},\quad k=0,1,2,\ldots',
        'x^(2k+1) = b genau dann, wenn x die (2k+1)-te Wurzel aus b ist, k = 0, 1, 2, …',
        'Welche reelle Zahl hat die dritte Potenz −125?',
        r'x^3=-125\ \Longrightarrow\ x=\sqrt[3]{-125}=-5',
        'x³ = −125 ergibt x = ³√(−125) = −5',
        'Die Probe ergibt (−5) · (−5) · (−5) = −125. Die positive Zahl 5 würde dagegen 125 liefern.'),
    'pow_log': Lesson(
        'Exponenten mit Logarithmen bestimmen',
        'Ist der Exponent unbekannt, fragt der Logarithmus, mit welcher Zahl die Basis potenziert werden muss. ln bezeichnet den natürlichen Logarithmus.',
        r'a^x=b\ \Longleftrightarrow\ x=\log_a b=\frac{\ln b}{\ln a},\quad a>0,\quad a\ne1,\quad b>0',
        'a^x = b genau dann, wenn x = logₐ(b) = ln(b)/ln(a), für a > 0, a ≠ 1 und b > 0',
        'Wie viele Bits benötigt man für genau 1 024 verschiedene Bitfolgen gleicher Länge?',
        r'2^x=1\,024\ \Longrightarrow\ x=\frac{\ln 1\,024}{\ln 2}=10',
        '2^x = 1 024 ergibt x = ln(1 024)/ln(2) = 10',
        'Mit zehn Stellen und zwei Möglichkeiten pro Stelle erhält man 2¹⁰ = 1 024 verschiedene Folgen.'),
    'pow_growth': Lesson(
        'Exponentielles Wachstum und Abnahme',
        'Wird eine Größe in gleichen Zeitabständen immer mit demselben positiven Faktor q multipliziert, folgt sie einem exponentiellen Modell. Bei positivem Anfangswert steht q > 1 für Wachstum und 0 < q < 1 für Abnahme.',
        r'B_n=B_0q^n,\qquad n=0,1,2,\ldots',
        'Bₙ = B₀ · qⁿ für n = 0, 1, 2, …',
        'Ein Signal mit dem Anfangswert 80 wird in jeder von drei Stufen halbiert. Welcher Wert bleibt übrig?',
        r'B_3=80\left(\frac12\right)^3=\frac{80}{8}=10',
        'B₃ = 80 · (1/2)³ = 80/8 = 10',
        'Die Zwischenwerte sind 40 und 20. Verdoppelt man den Anfangswert stattdessen in jeder Stufe, erhält man 80 · 2³ = 640.'),
}

TABLES = {
    ROOT: (
        ('Kurzüberblick', 'Regel', 'Gültig für'),
        ('Quadrat', 'a² = a · a', 'a reell'),
        ('Kubik', 'a³ = a · a · a', 'a reell'),
        ('Produkt', 'aᵐ · aⁿ = a^(m+n)', 'a ≠ 0, m und n ganz'),
        ('Quotient', 'aᵐ / aⁿ = a^(m−n)', 'a ≠ 0, m und n ganz'),
        ('Potenz einer Potenz', '(aᵐ)ⁿ = a^(m · n)', 'a ≠ 0, m und n ganz')),
    'pow_exponents': (
        ('Exponent n', '3', '2', '1', '0', '−1', '−2', '−3'),
        ('Wert 2ⁿ', '8', '4', '2', '1', '1/2', '1/4', '1/8')),
    'pow_signs': (
        ('Exponent n', '1', '2', '3', '4'),
        ('(−3)ⁿ', '−3', '9', '−27', '81'),
        ('−3ⁿ', '−3', '−9', '−27', '−81')),
    'pow_ten': (
        ('Stelle', 'Hunderter', 'Zehner', 'Einer', 'Zehntel'),
        ('Gewicht', '10²', '10¹', '10⁰', '10⁻¹'),
        ('Ziffer', '3', '0', '5', '2'),
        ('Beitrag', '300', '0', '5', '0,2')),
    'pow_functions': (
        ('x', '0', '1', '2', '3', '4', '5', '6'),
        ('x²', '0', '1', '4', '9', '16', '25', '36'),
        ('2ˣ', '1', '2', '4', '8', '16', '32', '64')),
    'pow_graph': (
        ('x', '−2', '−1', '0', '1', '2'),
        ('x²', '4', '1', '0', '1', '4'),
        ('x³', '−8', '−1', '0', '1', '8')),
}

# Die fünf bisherigen Regeln stehen zusätzlich auf der Einstiegsseite.
OVERVIEW_TEX = (
    r'a^2=a\cdot a',
    r'a^3=a\cdot a\cdot a',
    r'a^ma^n=a^{m+n}',
    r'\frac{a^m}{a^n}=a^{m-n}',
    r'(a^m)^n=a^{mn}',
)


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def _table(key, mathjax):
    parts = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(TABLES[key]):
        parts.append('<tr>')
        for j, text in enumerate(row):
            tag = 'th' if i == 0 or j == 0 else 'td'
            cell = escape(text)
            if key == ROOT and i and j == 1 and mathjax:
                cell = r'\(' + escape(OVERVIEW_TEX[i-1]) + r'\)'
            parts.append(f'<{tag}>{cell}</{tag}>')
        parts.append('</tr>')
    return ''.join(parts) + '</table></div>'


def _graphs():
    """Exakte Polynomkurven als kubische Béziersegmente für −2 ≤ x ≤ 2."""
    parts = ['<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
             'class="plots" role="img" aria-labelledby="plot-title plot-desc" viewBox="0 0 540 286">',
             '<title id="plot-title">Achsensymmetrie und Punktsymmetrie</title>',
             '<desc id="plot-desc">Links liegt die Parabel spiegelbildlich zur y-Achse. '
             'Rechts verläuft die kubische Kurve punktsymmetrisch zum Ursprung. '
             'Die markierten Punkte entsprechen der Wertetabelle.</desc>',
             '<g font-size="13" fill="currentColor" text-anchor="middle">']
    for degree, center, origin, scale, label in (
            (2, 135, 222, 42, 'y = x²'), (3, 405, 138, 10.5, 'y = x³')):
        parts.append(f'<text x="{center}" y="20" font-size="17" font-weight="bold">{label}</text>')
        parts.append(f'<path d="M{center-112} {origin}h224m-5 -3l5 3 -5 3 '
                     f'M{center} 240V34m-3 5l3 -5 3 5" stroke="currentColor" fill="none"/>')
        parts.append(f'<text x="{center+116}" y="{origin-7}">x</text>')
        parts.append(f'<text x="{center+12}" y="40">y</text>')
        for y in ((1, 2, 3, 4) if degree == 2 else (-8, -4, 4, 8)):
            py = origin - scale*y
            parts.append(f'<path d="M{center-3} {py}h6" stroke="currentColor"/>')
            parts.append(f'<text x="{center-14}" y="{py+4}">{y}</text>')
        for x in range(-2, 3):
            px = center + 46*x
            py = origin - scale*x**degree
            parts.append(f'<path d="M{px} {origin-3}v6" stroke="currentColor"/>')
            parts.append(f'<text x="{px if x else px-10}" y="{origin-9 if degree == 3 and x < 0 else origin+18}">{x}</text>')
            parts.append(f'<circle cx="{px}" cy="{py}" r="4" class="curve"/>')
        # Bernstein-Koeffizienten von (4t − 2)² bzw. (4t − 2)³ auf [0, 1].
        coeffs = (4, -4/3, -4/3, 4) if degree == 2 else (-8, 8, -8, 8)
        points = [f'{center-92+184*j/3:.3f} {origin-scale*v:.3f}' for j,v in enumerate(coeffs)]
        parts.append(f'<path d="M{points[0]} C{" ".join(points[1:])}" '
                     'class="line" fill="none" stroke-width="2.6"/>')
        caption = 'Spiegelung an der y-Achse' if degree == 2 else 'Drehung um 180° um den Ursprung'
        parts.append(f'<text x="{center}" y="270">{caption}</text>')
    return ''.join(parts) + '</g></svg></div>'


def power_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if key == 'pow_graph' and mathjax:
        parts.append(_graphs())
    if key in TABLES and key != ROOT:
        parts.append(_table(key, mathjax))
    parts.append('<p class="note">' + escape(page.explanation) + '</p>')
    if key == ROOT:
        parts.append(_table(key, mathjax))
    children = tuple(BRANCHES) if key == ROOT else BRANCHES.get(key, ())
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[k].title) + '</li>' for k in children) + '</ul>')
    return ''.join(parts)


def power_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = power_body(key, bool(scripts))
    bg, fg, accent, panel, line = (
        ('#151e2b', '#f0f6fc', '#ff8585', '#1d2b3d', '#516273') if dark else
        ('#f8f6f1', '#181818', '#ad2222', '#efebe3', '#b8b2a7'))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{title}</title>
{scripts}
<style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px "Segoe UI",sans-serif; line-height:1.55; }}
main {{ max-width:860px; margin:auto; }}
h1 {{ color:{accent}; font-size:26px; margin:0 0 .6em; overflow-wrap:anywhere; }}
h2 {{ color:{accent}; font-size:19px; margin:1.15em 0 .4em; }}
p {{ margin:.45em 0 .8em; }}
.scroll,.equation {{ overflow-x:auto; margin:10px 0; }}
.equation {{ background:{panel}; font-size:19px; padding:12px; border-radius:5px; }}
.equation mjx-container[display="true"] {{ margin:.35em 0 !important; min-width:max-content; }}
.note {{ padding:6px 0 6px 12px; border-left:3px solid {accent}; }}
.plots {{ width:100%; min-width:500px; max-width:680px; display:block; margin:auto; }}
.curve {{ fill:{accent}; }}
.line {{ stroke:{accent}; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
