"""Stage 819 – Wurzelgesetze im Reellen, mit lokaler MathJax- und Textausgabe."""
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


ROOT = 'root_rules'
BRANCHES = {
    'rad_basics': ('rad_square', 'rad_cube', 'rad_nth', 'rad_even', 'rad_odd', 'rad_perfect'),
    'rad_laws': ('rad_product', 'rad_quotient', 'rad_square_root', 'rad_abs',
                 'rad_nested', 'rad_inverse'),
    'rad_simplify': ('rad_extract', 'rad_insert', 'rad_add', 'rad_subtract',
                     'rad_sum', 'rad_variables'),
    'rad_powers': ('rad_fraction', 'rad_reciprocal', 'rad_extend', 'rad_reduce',
                   'rad_common', 'rad_mixed'),
    'rad_rational': ('rad_denominator', 'rad_conjugate', 'rad_two_roots', 'rad_cube_den'),
    'rad_equations': ('rad_domain', 'rad_isolate', 'rad_check', 'rad_pair',
                      'rad_solve_odd', 'rad_inequality'),
    'rad_use': ('rad_graph', 'rad_compare', 'rad_bound', 'rad_heron',
                'rad_pythagoras', 'rad_mean'),
}

# Diese Regeln standen bereits in der bisherigen Qt-Übersicht.
OVERVIEW = ('rad_product', 'rad_quotient', 'rad_square_root', 'rad_abs', 'rad_nested')

PAGES = {
    ROOT: Lesson(
        'Wurzel Gesetze',
        'Wurzelziehen kehrt das Potenzieren für eine festgelegte Auswahl der Basis um. Die Quadratwurzel aus a ist die nichtnegative Zahl, deren Quadrat a ergibt. Alle Seiten rechnen mit reellen Zahlen.',
        r'y=\sqrt a\ \Longleftrightarrow\ y\ge0\ \text{ und }\ y^2=a,\quad a\ge0',
        'y = √a genau dann, wenn y ≥ 0 und y² = a, für a ≥ 0',
        'Welche Seitenlänge hat ein Quadrat mit einem Flächeninhalt von 64 cm²?',
        r's=\sqrt{64\,\mathrm{cm}^2}=8\,\mathrm{cm}',
        's = √(64 cm²) = 8 cm',
        'Die Probe ergibt 8 cm · 8 cm = 64 cm². Auch −8 hat das Quadrat 64, aber eine Seitenlänge ist nicht negativ.'),
    'rad_basics': Lesson(
        'Grundbegriffe',
        'Beim Wurzelausdruck ⁿ√a ist n der Wurzelgrad oder Wurzelexponent, a der Radikand und das Ergebnis der Wurzelwert. Der Wurzelstrich zeigt, welche Terme zum Radikanden gehören.',
        r'\sqrt[n]{a}=b\ \Longrightarrow\ b^n=a,\qquad n=2,3,\ldots',
        'Aus ⁿ√a = b folgt bⁿ = a für n = 2, 3, …',
        'Welche Bedeutung haben die Zahlen in der dritten Wurzel aus 125?',
        r'\sqrt[3]{125}=5,\qquad 5^3=5\cdot5\cdot5=125',
        '³√125 = 5,  5³ = 5 · 5 · 5 = 125',
        'Der Grad 3 gibt die Anzahl der gleichen Faktoren an. 125 ist der Radikand und 5 der Wurzelwert.'),
    'rad_square': Lesson(
        'Quadratwurzel',
        'Die Quadratwurzel ist die Wurzel zweiten Grades. Die kleine 2 am Wurzelzeichen wird üblicherweise weggelassen. Der Wert ist immer nichtnegativ.',
        r'\sqrt[2]{a}=\sqrt a\ge0,\quad a\ge0',
        '²√a = √a ≥ 0 für a ≥ 0',
        'Welche Zahl bezeichnet das Wurzelzeichen bei √49?',
        r'\sqrt{49}=7,\qquad 7^2=49',
        '√49 = 7,  7² = 49',
        'Der Ausdruck √49 hat einen einzigen Wert. Die Gleichung x² = 49 besitzt dagegen die zwei Lösungen −7 und 7.'),
    'rad_cube': Lesson(
        'Kubikwurzel',
        'Die Kubikwurzel aus a ist die eindeutig bestimmte reelle Zahl, deren dritte Potenz a ergibt. Sie liefert zum Beispiel die Kantenlänge aus dem Volumen eines Würfels.',
        r'y=\sqrt[3]{a}\ \Longleftrightarrow\ y^3=a',
        'y = ³√a genau dann, wenn y³ = a',
        'Ein Würfel hat ein Volumen von 216 cm³. Wie lang ist eine Kante?',
        r's=\sqrt[3]{216\,\mathrm{cm}^3}=6\,\mathrm{cm}',
        's = ³√(216 cm³) = 6 cm',
        'Die Probe mit drei Faktoren der Länge 6 cm liefert wieder 216 cm³.'),
    'rad_nth': Lesson(
        'n-te Wurzel',
        'Für einen nichtnegativen Radikanden a und eine ganze Zahl n ab 2 ist die n-te Wurzel die eindeutig bestimmte nichtnegative Zahl, die in der n-ten Potenz a ergibt.',
        r'y=\sqrt[n]{a}\ \Longleftrightarrow\ y^n=a\ \text{ und }\ y\ge0,\quad a\ge0',
        'Für a ≥ 0 gilt y = ⁿ√a genau dann, wenn yⁿ = a und y ≥ 0.',
        'Welche Zahl ergibt als fünfte Potenz 32?',
        r'\sqrt[5]{32}=\sqrt[5]{2^5}=2',
        '⁵√32 = ⁵√(2⁵) = 2',
        'Fünf Faktoren 2 ergeben 32. Der Wurzelgrad 5 gilt für den gesamten Radikanden.'),
    'rad_even': Lesson(
        'Gerader Wurzelgrad',
        'Eine Wurzel mit geradem Grad besitzt genau dann einen reellen Wert, wenn der Radikand nichtnegativ ist. Ausgewählt wird der nichtnegative Wurzelwert.',
        r'\sqrt[2k]{a}\in\mathbb R\ \Longleftrightarrow\ a\ge0,\quad k=1,2,\ldots',
        'Die (2k)-te Wurzel aus a ist genau für a ≥ 0 reell, k = 1, 2, …',
        'Welche vierte Wurzel hat 81 und was ändert sich bei −81?',
        r'\sqrt[4]{81}=3,\qquad \{x\in\mathbb R:x^4=-81\}=\varnothing',
        '⁴√81 = 3,  x⁴ = −81 hat keine reelle Lösung.',
        'Sowohl 3 als auch −3 ergeben in der vierten Potenz 81. Keine reelle vierte Potenz ist negativ.'),
    'rad_odd': Lesson(
        'Ungerader Wurzelgrad',
        'Bei ungeradem Wurzelgrad besitzt jede reelle Zahl genau eine reelle Wurzel. Ein negatives Vorzeichen kann vor die Wurzel gezogen werden.',
        r'\sqrt[2k+1]{-a}=-\sqrt[2k+1]{a},\qquad k=1,2,\ldots',
        'Die (2k+1)-te Wurzel aus −a ist das Negative der (2k+1)-ten Wurzel aus a, k ≥ 1 ganz.',
        'Wie groß ist die dritte Wurzel aus −64?',
        r'\sqrt[3]{-64}=-\sqrt[3]{64}=-4',
        '³√(−64) = −³√64 = −4',
        'Die Probe (−4) · (−4) · (−4) = −64 bestätigt das negative Ergebnis.'),
    'rad_perfect': Lesson(
        'Vollständige Potenzen erkennen',
        'Eine nichtnegative ganze Zahl ist eine vollständige n-te Potenz, wenn sie sich als n-te Potenz einer ganzen Zahl schreiben lässt. Für positive Zahlen erkennt man das an den Exponenten der Primfaktoren.',
        r'\sqrt[n]{p^n q^n}=pq,\qquad p,q\ge0,\quad n=2,3,\ldots',
        'ⁿ√(pⁿ · qⁿ) = p · q für p, q ≥ 0 und ganze n ≥ 2',
        'Ist 144 eine Quadratzahl?',
        r'144=2^4\cdot3^2,\qquad \sqrt{144}=2^2\cdot3=12',
        '144 = 2⁴ · 3²,  √144 = 2² · 3 = 12',
        'Beide Exponenten sind durch 2 teilbar. Beim Wurzelziehen halbiert man sie. Bei einer vollständigen dritten Potenz wären alle Exponenten durch 3 teilbar.'),

    'rad_laws': Lesson(
        'Wurzelgesetze',
        'Die Rechenregeln für Wurzeln beschreiben, wann man Radikanden verbinden und Wurzeln mit Potenzen aufheben darf. Bei geradem Grad ist jeder einzelne Radikand vor der Umformung zu prüfen.',
        r'\sqrt[n]{a}\cdot\sqrt[n]{b}=\sqrt[n]{ab},\quad a,b\ge0,\quad n=2,3,\ldots',
        'ⁿ√a · ⁿ√b = ⁿ√(a · b) für a, b ≥ 0 und ganze n ≥ 2',
        'Wie lässt sich das Produkt aus den dritten Wurzeln von 2 und 4 vereinfachen?',
        r'\sqrt[3]2\cdot\sqrt[3]4=\sqrt[3]8=2',
        '³√2 · ³√4 = ³√8 = 2',
        'Der gemeinsame Wurzelgrad bleibt 3. Das Produkt der beiden Radikanden ist eine vollständige dritte Potenz.'),
    'rad_product': Lesson(
        'Produktregel',
        'Zwei Quadratwurzeln mit nichtnegativen Radikanden lassen sich zu einer Wurzel aus dem Produkt zusammenfassen. Die Regel kann auch zum Zerlegen eines Produkts verwendet werden.',
        r'\sqrt a\cdot\sqrt b=\sqrt{ab},\quad a,b\ge0',
        '√a · √b = √(a · b) für a, b ≥ 0',
        'Welchen Wert hat das Produkt √4 · √9?',
        r'\sqrt4\cdot\sqrt9=\sqrt{36}=6',
        '√4 · √9 = √36 = 6',
        'Zur Kontrolle kann man die Wurzeln einzeln berechnen und anschließend 2 mit 3 multiplizieren.'),
    'rad_quotient': Lesson(
        'Quotientenregel',
        'Der Quotient zweier Quadratwurzeln ist die Quadratwurzel des Quotienten. Die Wurzel im Nenner muss definiert und von null verschieden sein.',
        r'\frac{\sqrt a}{\sqrt b}=\sqrt{\frac ab},\quad a\ge0,\ b>0',
        '√a / √b = √(a/b) für a ≥ 0 und b > 0',
        'Wie berechnet man √36 geteilt durch √4 unter einer Wurzel?',
        r'\frac{\sqrt{36}}{\sqrt4}=\sqrt{\frac{36}{4}}=\sqrt9=3',
        '√36 / √4 = √(36/4) = √9 = 3',
        'Einzeln berechnet ergeben die Wurzeln 6 und 2. Der Quotient ist ebenfalls 3.'),
    'rad_square_root': Lesson(
        'Quadrat und Wurzel',
        'Quadriert man eine definierte reelle Quadratwurzel, erhält man ihren Radikanden zurück.',
        r'(\sqrt a)^2=a,\quad a\ge0',
        '(√a)² = a für a ≥ 0',
        'Muss man √7 als Dezimalzahl kennen, um ihr Quadrat zu berechnen?',
        r'(\sqrt7)^2=\sqrt7\cdot\sqrt7=7',
        '(√7)² = √7 · √7 = 7',
        'Das Ergebnis ist exakt. Eine vorherige Rundung der Wurzel könnte eine Abweichung erzeugen.'),
    'rad_abs': Lesson(
        'Wurzel aus einem Quadrat',
        'Zieht man aus dem Quadrat einer reellen Zahl die Quadratwurzel, erhält man ihren Betrag. Beim Quadrieren geht das Vorzeichen verloren.',
        r'\sqrt{a^2}=|a|,\quad a\in\mathbb R',
        '√(a²) = |a| für alle reellen a',
        'Was geschieht, wenn man −5 zuerst quadriert und dann die Wurzel zieht?',
        r'\sqrt{(-5)^2}=\sqrt{25}=|-5|=5',
        '√((−5)²) = √25 = |−5| = 5',
        'Das Wurzelzeichen liefert den nichtnegativen Wert 5. Deshalb braucht die allgemeine Regel die Betragsstriche.'),
    'rad_nested': Lesson(
        'Verschachtelte Wurzel',
        'Bei einer Wurzel aus einer weiteren Wurzel multipliziert man die beiden Wurzelgrade. Für nichtnegative Radikanden gilt die Regel für alle ganzzahligen Grade ab 2.',
        r'\sqrt[m]{\sqrt[n]{a}}=\sqrt[mn]{a},\quad a\ge0,\quad m,n\ge2',
        'ᵐ√(ⁿ√a) = (m · n)-te Wurzel aus a für a ≥ 0 und ganze m, n ≥ 2',
        'Welchen Wert hat die Quadratwurzel aus der Quadratwurzel von 16?',
        r'\sqrt{\sqrt{16}}=\sqrt[4]{16}=\sqrt4=2',
        '√(√16) = ⁴√16 = √4 = 2',
        'Zweimal Wurzelgrad 2 ergibt den Grad 4. Alternativ rechnet man von innen nach außen und erhält erst 4, dann 2.'),
    'rad_inverse': Lesson(
        'Wurzel und Potenz gleichen Grades',
        'Die n-te Wurzel einer n-ten Potenz liefert bei ungeradem Grad die ursprüngliche Zahl und bei geradem Grad ihren Betrag.',
        r'\sqrt[n]{a^n}=\begin{cases}|a|&n\ \text{gerade}\\a&n\ \text{ungerade}\end{cases}\qquad n=2,3,\ldots',
        'ⁿ√(aⁿ) = |a| bei geradem n und a bei ungeradem n, n = 2, 3, …',
        'Vergleiche bei der Basis −2 den Wurzelgrad 3 mit dem Wurzelgrad 4.',
        r'\sqrt[3]{(-2)^3}=-2,\qquad\sqrt[4]{(-2)^4}=2',
        '³√((−2)³) = −2,  ⁴√((−2)⁴) = 2',
        'Die dritte Potenz ist −8, die vierte Potenz ist 16. Nur die ungerade Potenz behält das negative Vorzeichen.'),

    'rad_simplify': Lesson(
        'Wurzelterme vereinfachen',
        'Beim Vereinfachen zerlegt man einen Radikanden in Faktoren. Eine enthaltene Quadratzahl kann man vollständig aus der Quadratwurzel ziehen. Der restliche Faktor bleibt unter dem Wurzelzeichen.',
        r'\sqrt{k^2a}=k\sqrt a,\quad k,a\ge0',
        '√(k² · a) = k · √a für k, a ≥ 0',
        'Welche kürzere Form hat √50?',
        r'\sqrt{50}=\sqrt{25\cdot2}=5\sqrt2',
        '√50 = √(25 · 2) = 5√2',
        'Das Quadrat des Ergebnisses ist 25 · 2 = 50. Der Faktor 2 enthält keinen weiteren quadratischen Teiler größer als 1.'),
    'rad_extract': Lesson(
        'Teilweises Wurzelziehen',
        'Beim teilweisen Wurzelziehen sucht man eine vollständige Potenz als Faktor des Radikanden. Für einen ganzzahligen Radikanden wählt man möglichst den größten solchen Teiler.',
        r'\sqrt[n]{c^n a}=c\sqrt[n]{a},\quad c,a\ge0,\quad n=2,3,\ldots',
        'ⁿ√(cⁿ · a) = c · ⁿ√a für c, a ≥ 0 und ganze n ≥ 2',
        'Vereinfache die dritte Wurzel aus 54.',
        r'\sqrt[3]{54}=\sqrt[3]{27\cdot2}=3\sqrt[3]2',
        '³√54 = ³√(27 · 2) = 3 · ³√2',
        'Der Faktor 27 ist die dritte Potenz von 3. Bei einer Kubikwurzel sucht man deshalb nach Dreiergruppen gleicher Faktoren.'),
    'rad_insert': Lesson(
        'Faktor unter die Wurzel ziehen',
        'Ein nichtnegativer Vorfaktor kann unter eine Quadratwurzel gezogen werden, indem man ihn zuvor quadriert. Ein negatives Vorzeichen bleibt außen.',
        r'c\sqrt a=\sqrt{c^2a},\quad c,a\ge0',
        'c · √a = √(c² · a) für c, a ≥ 0',
        'Schreibe 3√5 mit nur einem Wurzelzeichen und ohne Vorfaktor.',
        r'3\sqrt5=\sqrt{3^2\cdot5}=\sqrt{45}',
        '3√5 = √(3² · 5) = √45',
        'Bei −3√5 lautet das Ergebnis −√45. Das äußere Minus würde sonst verloren gehen.'),
    'rad_add': Lesson(
        'Gleichartige Wurzeln addieren',
        'Haben zwei Wurzelterme nach dem Vereinfachen denselben Wurzelgrad und denselben Radikanden, kann man ihre Vorfaktoren addieren.',
        r'c\sqrt a+d\sqrt a=(c+d)\sqrt a,\qquad a\ge0',
        'c · √a + d · √a = (c + d) · √a für a ≥ 0',
        'Wie lassen sich √8 und √18 zusammenfassen?',
        r'\sqrt8+\sqrt{18}=2\sqrt2+3\sqrt2=5\sqrt2',
        '√8 + √18 = 2√2 + 3√2 = 5√2',
        'Die Zerlegungen 8 = 4 · 2 und 18 = 9 · 2 machen den gemeinsamen Faktor √2 sichtbar.'),
    'rad_subtract': Lesson(
        'Gleichartige Wurzeln subtrahieren',
        'Bei einer Differenz gleichartiger Wurzeln subtrahiert man die Vorfaktoren und behält den gemeinsamen Wurzelterm bei.',
        r'c\sqrt a-d\sqrt a=(c-d)\sqrt a,\qquad a\ge0',
        'c · √a − d · √a = (c − d) · √a für a ≥ 0',
        'Wie groß ist die Differenz √12 − √27?',
        r'\sqrt{12}-\sqrt{27}=2\sqrt3-3\sqrt3=-\sqrt3',
        '√12 − √27 = 2√3 − 3√3 = −√3',
        'Die beiden Quadratwurzeln sind positiv. Ihre Differenz ist negativ, weil der zweite Wert größer ist.'),
    'rad_sum': Lesson(
        'Wurzel aus einer Summe',
        'Die Quadratwurzel einer Summe lässt sich im Allgemeinen nicht auf die Summanden verteilen. Beim Quadrieren der Summe zweier Wurzeln entsteht ein zusätzlicher gemischter Term.',
        r'(\sqrt a+\sqrt b)^2=a+2\sqrt{ab}+b,\quad a,b\ge0',
        '(√a + √b)² = a + 2√(a · b) + b für a, b ≥ 0',
        'Sind √(9 + 16) und √9 + √16 gleich?',
        r'\sqrt{9+16}=5,\qquad \sqrt9+\sqrt{16}=3+4=7',
        '√(9 + 16) = 5,  √9 + √16 = 3 + 4 = 7',
        'Der Wurzelstrich entscheidet, ob die Addition vor oder nach dem Wurzelziehen erfolgt. Die Ergebnisse unterscheiden sich hier um 2.'),
    'rad_variables': Lesson(
        'Variablen und Beträge',
        'Wenn das Vorzeichen einer Variablen unbekannt ist, muss beim Herausziehen ihres Quadrats aus einer Quadratwurzel der Betrag berücksichtigt werden.',
        r'\sqrt{a x^2}=|x|\sqrt a,\quad x\in\mathbb R,\quad a\ge0',
        '√(a · x²) = |x| · √a für reelle x und a ≥ 0',
        'Vereinfache √(12x²) und setze anschließend x = −3 ein.',
        r'\sqrt{12x^2}=2|x|\sqrt3,\qquad 2|-3|\sqrt3=6\sqrt3',
        '√(12x²) = 2|x|√3,  2|−3|√3 = 6√3',
        'Die Probe führt auf √108. Ohne Betragsstriche ergäbe sich bei x = −3 ein unzulässiger negativer Wert für die Quadratwurzel.'),

    'rad_powers': Lesson(
        'Wurzeln und Bruchpotenzen',
        'Eine Wurzel aus einer nichtnegativen Zahl lässt sich als Potenz mit einem Stammbruch schreiben. Der Nenner des Exponenten ist der Wurzelgrad.',
        r'\sqrt[n]{a}=a^{1/n},\qquad a\ge0,\quad n=2,3,\ldots',
        'ⁿ√a = a^(1/n) für a ≥ 0 und ganze n ≥ 2',
        'Wie schreibt man die vierte Wurzel aus 256 als Potenz?',
        r'\sqrt[4]{256}=256^{1/4}=(4^4)^{1/4}=4',
        '⁴√256 = 256^(1/4) = (4⁴)^(1/4) = 4',
        'Die Darstellung als Bruchpotenz erlaubt es, mit den Potenzgesetzen weiterzurechnen.'),
    'rad_fraction': Lesson(
        'Wurzel aus einer Potenz',
        'Bei einer nichtnegativen Basis kann man zuerst die n-te Wurzel ziehen und anschließend mit m potenzieren. In der Bruchpotenz steht m im Zähler und n im Nenner.',
        r'\sqrt[n]{a^m}=(\sqrt[n]a)^m=a^{m/n},\quad a\ge0,\quad m,n\in\mathbb Z_{>0}',
        'ⁿ√(aᵐ) = (ⁿ√a)ᵐ = a^(m/n) für a ≥ 0 und positive ganze m, n',
        'Welche Reihenfolge macht die dritte Wurzel aus 8 hoch 4 leicht berechenbar?',
        r'\sqrt[3]{8^4}=(\sqrt[3]8)^4=2^4=16',
        '³√(8⁴) = (³√8)⁴ = 2⁴ = 16',
        'Wer die Wurzel zuerst zieht, rechnet mit der kleinen Basis 2 und spart sich die Zwischenrechnung 8⁴ = 4 096.'),
    'rad_reciprocal': Lesson(
        'Kehrwert und negativer Exponent',
        'Ein negativer Bruch als Exponent steht für den Kehrwert der zugehörigen positiven Bruchpotenz. Für eine positive Basis ist dieser Kehrwert stets definiert.',
        r'a^{-m/n}=\frac1{\sqrt[n]{a^m}},\quad a>0,\quad m,n\in\mathbb Z_{>0}',
        'a^(−m/n) = 1/ⁿ√(aᵐ) für a > 0 und positive ganze m, n',
        'Wie wird 27 hoch minus zwei Drittel als Wurzelbruch berechnet?',
        r'27^{-2/3}=\frac1{(\sqrt[3]{27})^2}=\frac1{3^2}=\frac19',
        '27^(−2/3) = 1/(³√27)² = 1/3² = 1/9',
        'Die Basis null scheidet aus, weil sie im Nenner eine Division durch null ergeben würde.'),
    'rad_extend': Lesson(
        'Wurzelexponenten erweitern',
        'Bei nichtnegativer Basis darf man den Wurzelgrad und den Exponenten des Radikanden mit derselben positiven ganzen Zahl multiplizieren.',
        r'\sqrt[n]{a^m}=\sqrt[kn]{a^{km}},\quad a\ge0,\quad k,m,n\in\mathbb Z_{>0}',
        'ⁿ√(aᵐ) = (kn)-te Wurzel aus a^(km) für a ≥ 0 und positive ganze k, m, n',
        'Schreibe √3 als sechste Wurzel.',
        r'\sqrt3=3^{1/2}=3^{3/6}=\sqrt[6]{27}',
        '√3 = 3^(1/2) = 3^(3/6) = ⁶√27',
        'Der Exponent 1/2 wird mit 3 erweitert. Die sechste Potenz von √3 ist tatsächlich 27.'),
    'rad_reduce': Lesson(
        'Wurzelexponenten kürzen',
        'Bei einer nichtnegativen Basis darf ein gemeinsamer positiver Teiler von Wurzelgrad und Potenzexponent gekürzt werden. Das entspricht dem Kürzen eines Bruchs.',
        r'\sqrt[kn]{a^{km}}=\sqrt[n]{a^m},\quad a\ge0,\quad k,m,n\in\mathbb Z_{>0}',
        '(kn)-te Wurzel aus a^(km) = ⁿ√(aᵐ) für a ≥ 0 und positive ganze k, m, n',
        'Kürze die sechste Wurzel aus 8².',
        r'\sqrt[6]{8^2}=8^{2/6}=8^{1/3}=\sqrt[3]8=2',
        '⁶√(8²) = 8^(2/6) = 8^(1/3) = ³√8 = 2',
        'Bei negativen Basen muss man zuerst das Vorzeichen prüfen. So ist √((−3)²) gleich 3. Einfaches Kürzen der beiden Zweien würde fälschlich −3 liefern.'),
    'rad_common': Lesson(
        'Gleichen Wurzelgrad herstellen',
        'Verschiedene Wurzelgrade lassen sich bei nichtnegativen Radikanden auf einen gemeinsamen Grad N erweitern. Der kleinste mögliche gemeinsame Grad ist das kleinste gemeinsame Vielfache der beiden Grade.',
        r'N=\operatorname{kgV}(m,n),\quad\sqrt[m]a=\sqrt[N]{a^{N/m}},\quad\sqrt[n]b=\sqrt[N]{b^{N/n}}',
        'N = kgV(m,n),  ᵐ√a = N-te Wurzel aus a^(N/m),  ⁿ√b = N-te Wurzel aus b^(N/n)',
        'Bringe √2 und ³√3 auf denselben Wurzelgrad.',
        r'N=6,\qquad\sqrt2=\sqrt[6]8,\quad\sqrt[3]3=\sqrt[6]9',
        'N = 6,  √2 = ⁶√8,  ³√3 = ⁶√9',
        'Der erste Grad wird mit 3 und der zweite mit 2 erweitert. Wegen 8 < 9 gilt damit auch √2 < ³√3.'),
    'rad_mixed': Lesson(
        'Verschiedene Wurzelgrade multiplizieren',
        'Wurzeln mit unterschiedlichen Graden lassen sich nach dem Erweitern auf einen gemeinsamen Grad multiplizieren. Bei derselben positiven Basis kann man die gebrochenen Exponenten direkt addieren.',
        r'\sqrt[m]a\cdot\sqrt[n]a=a^{1/m+1/n},\quad a>0,\quad m,n\ge2',
        'ᵐ√a · ⁿ√a = a^(1/m + 1/n) für a > 0 und ganze m, n ≥ 2',
        'Welchen Wert hat √64 · ³√64?',
        r'\sqrt{64}\cdot\sqrt[3]{64}=64^{1/2+1/3}=64^{5/6}=2^5=32',
        '√64 · ³√64 = 64^(1/2 + 1/3) = 64^(5/6) = 2⁵ = 32',
        'Die Einzelwerte liefern die Gegenprobe. Die Quadratwurzel ist 8, die Kubikwurzel ist 4 und ihr Produkt ist 32.'),

    'rad_rational': Lesson(
        'Nenner rational machen',
        'Beim Rationalisieren erweitert man einen Bruch so, dass die Wurzel im Nenner verschwindet. Zähler und Nenner werden mit demselben von null verschiedenen Faktor multipliziert.',
        r'\frac AB=\frac{A\cdot C}{B\cdot C},\qquad B\ne0,\quad C\ne0',
        'A/B = (A · C)/(B · C) für B ≠ 0 und C ≠ 0',
        'Wie kann man 1/√2 mit einer ganzen Zahl im Nenner schreiben?',
        r'\frac1{\sqrt2}=\frac{\sqrt2}{\sqrt2\cdot\sqrt2}=\frac{\sqrt2}{2}',
        '1/√2 = √2/(√2 · √2) = √2/2',
        'Der Erweiterungsfaktor √2/√2 hat den Wert 1. Deshalb bleibt der Wert des Bruchs erhalten.'),
    'rad_denominator': Lesson(
        'Einzelne Quadratwurzel im Nenner',
        'Bei einer einzelnen Quadratwurzel im Nenner erweitert man mit derselben Wurzel. Der Nenner enthält anschließend den ursprünglichen Radikanden als Faktor.',
        r'\frac c{\sqrt a}=\frac{c\sqrt a}{a},\qquad a>0',
        'c/√a = (c · √a)/a für a > 0',
        'Vereinfache 6/√3.',
        r'\frac6{\sqrt3}=\frac{6\sqrt3}{3}=2\sqrt3',
        '6/√3 = (6√3)/3 = 2√3',
        'Nach dem Erweitern kürzt man den Faktor 3. Zur Kontrolle ergibt 2√3 · √3 wieder 6.'),
    'rad_conjugate': Lesson(
        'Konjugierter Ausdruck',
        'Bei einem Nenner aus einer Summe von Zahl und Quadratwurzel wechselt man für den konjugierten Ausdruck das Vorzeichen zwischen den Termen. Die dritte binomische Formel beseitigt die Wurzel im Produkt.',
        r'(c+\sqrt a)(c-\sqrt a)=c^2-a,\qquad a\ge0',
        '(c + √a) · (c − √a) = c² − a für a ≥ 0',
        'Wie lässt sich 1/(3 + √5) rationalisieren?',
        r'\frac1{3+\sqrt5}=\frac{3-\sqrt5}{9-5}=\frac{3-\sqrt5}{4}',
        '1/(3 + √5) = (3 − √5)/(9 − 5) = (3 − √5)/4',
        'Die gemischten Terme heben sich auf. Vor dem Erweitern müssen sowohl der Nenner als auch der konjugierte Ausdruck von null verschieden sein.'),
    'rad_two_roots': Lesson(
        'Zwei Quadratwurzeln im Nenner',
        'Bei einer Differenz zweier unterschiedlicher Quadratwurzeln erweitert man mit ihrer Summe. Im Nenner bleibt die Differenz der Radikanden.',
        r'\frac1{\sqrt a-\sqrt b}=\frac{\sqrt a+\sqrt b}{a-b},\quad a,b\ge0,\quad a\ne b',
        '1/(√a − √b) = (√a + √b)/(a − b) für a, b ≥ 0 und a ≠ b',
        'Wie vereinfacht sich der Kehrwert von √7 − √6?',
        r'\frac1{\sqrt7-\sqrt6}=\frac{\sqrt7+\sqrt6}{7-6}=\sqrt7+\sqrt6',
        '1/(√7 − √6) = (√7 + √6)/(7 − 6) = √7 + √6',
        'Weil 7 und 6 benachbart sind, ist der neue Nenner genau 1.'),
    'rad_cube_den': Lesson(
        'Kubikwurzel im Nenner',
        'Bei einer Kubikwurzel kann man den Radikanden im Nenner durch Erweitern zu einer dritten Potenz ergänzen. Dazu fehlen bei einem einzelnen Faktor noch zwei gleiche Faktoren.',
        r'\frac1{\sqrt[3]a}=\frac{\sqrt[3]{a^2}}{a},\qquad a\ne0',
        '1/³√a = ³√(a²)/a für a ≠ 0',
        'Wie wird der Nenner von 1/³√2 rational?',
        r'\frac1{\sqrt[3]2}=\frac{\sqrt[3]4}{\sqrt[3]8}=\frac{\sqrt[3]4}{2}',
        '1/³√2 = ³√4/³√8 = ³√4/2',
        'Der fehlende Faktor ist ³√4. Zusammen mit ³√2 entsteht ³√8 und damit die ganze Zahl 2.'),

    'rad_equations': Lesson(
        'Wurzelgleichungen und Ungleichungen',
        'Bei einer Wurzelgleichung steht die Unbekannte unter mindestens einem Wurzelzeichen. Eine isolierte Quadratwurzel kann nur einem nichtnegativen Wert entsprechen.',
        r'\sqrt{u}=v\ \Longleftrightarrow\ u=v^2\ \text{ und }\ v\ge0',
        '√u = v genau dann, wenn u = v² und v ≥ 0',
        'Welche Zahl erfüllt √(x + 5) = 4?',
        r'\sqrt{x+5}=4\ \Longleftrightarrow\ x+5=16\ \Longleftrightarrow\ x=11',
        '√(x + 5) = 4 genau dann, wenn x + 5 = 16, also x = 11',
        'Die rechte Seite ist positiv. Setzt man 11 in die Ausgangsgleichung ein, ergibt sich √16 = 4.'),
    'rad_domain': Lesson(
        'Definitionsbereich bestimmen',
        'Der Definitionsbereich enthält alle erlaubten Werte einer Variablen. Unter einer Quadratwurzel darf keine negative Zahl stehen. Steht die Wurzel allein im Nenner, ist zusätzlich der Wert null ausgeschlossen.',
        r'\frac1{\sqrt{u(x)}}\ \text{ist definiert}\ \Longleftrightarrow\ u(x)>0',
        '1/√u(x) ist genau dann definiert, wenn u(x) > 0.',
        'Für welche reellen x ist 1/√(2x − 6) erlaubt?',
        r'2x-6>0\ \Longleftrightarrow\ x>3,\quad D=(3,\infty)',
        '2x − 6 > 0 genau dann, wenn x > 3,  D = (3, ∞)',
        'Bei x = 3 wäre der Nenner null. Für kleinere Werte wäre der Radikand negativ.'),
    'rad_isolate': Lesson(
        'Wurzel isolieren und quadrieren',
        'Beim Isolieren bringt man den Wurzelterm allein auf eine Seite. Danach prüft man das Vorzeichen der Gegenseite und quadriert beide Seiten.',
        r'c+\sqrt{u}=d\ \Longleftrightarrow\ u=(d-c)^2\ \text{ und }\ d\ge c',
        'c + √u = d genau dann, wenn u = (d − c)² und d ≥ c',
        'Löse 2 + √(3x + 1) = 7.',
        r'\sqrt{3x+1}=5\ \Longleftrightarrow\ 3x+1=25\ \Longleftrightarrow\ x=8',
        '√(3x + 1) = 5,  3x + 1 = 25,  x = 8',
        'Durch Subtraktion von 2 erhält man zuerst die isolierte Wurzel. Die Probe 2 + √25 = 7 stimmt.'),
    'rad_check': Lesson(
        'Scheinlösungen und Probe',
        'Beim Quadrieren können verschiedene Zahlen denselben Wert ergeben. Eine Scheinlösung erfüllt die umgeformte Gleichung, scheitert aber an der ursprünglichen Gleichung.',
        r'u^2=v^2\ \Longleftrightarrow\ u=v\ \text{ oder }\ u=-v',
        'u² = v² genau dann, wenn u = v oder u = −v',
        'Welche Kandidaten aus dem Quadrieren von √(x + 2) = x bestehen die Probe?',
        r'x+2=x^2\ \Longleftrightarrow\ (x-2)(x+1)=0,\qquad x\in\{-1,2\}',
        'x + 2 = x²,  (x − 2)(x + 1) = 0,  Kandidaten −1 und 2',
        'Nur x = 2 löst die Ausgangsgleichung. Die Scheinlösung −1 hätte man auch schon an der Bedingung x ≥ 0 für die rechte Seite erkannt.'),
    'rad_pair': Lesson(
        'Zwei Wurzelterme',
        'Sind zwei Quadratwurzeln gleich, müssen ihre Radikanden gleich und nichtnegativ sein. Innerhalb des gemeinsamen Definitionsbereichs ist das Quadrieren beider Seiten umkehrbar.',
        r'\sqrt u=\sqrt v\ \Longleftrightarrow\ u=v\ge0',
        '√u = √v genau dann, wenn u = v ≥ 0',
        'Löse √(2x + 3) = √(x + 7).',
        r'2x+3=x+7\ \Longleftrightarrow\ x=4,\qquad\sqrt{11}=\sqrt{11}',
        '2x + 3 = x + 7,  x = 4,  √11 = √11',
        'Bei x = 4 sind beide Radikanden gleich 11 und damit zulässig.'),
    'rad_solve_odd': Lesson(
        'Gleichungen mit Kubikwurzeln',
        'Die dritte Potenz ist auf den reellen Zahlen streng monoton steigend. Deshalb kann man bei einer Gleichung mit isolierter Kubikwurzel beide Seiten ohne Vorzeichenbeschränkung hoch drei nehmen.',
        r'\sqrt[3]{u}=v\ \Longleftrightarrow\ u=v^3',
        '³√u = v genau dann, wenn u = v³',
        'Welche Zahl erfüllt ³√(2x − 1) = −3?',
        r'2x-1=(-3)^3=-27\ \Longleftrightarrow\ x=-13',
        '2x − 1 = (−3)³ = −27,  x = −13',
        'Einsetzen ergibt ³√(−27) = −3. Eine negative rechte Seite ist hier möglich.'),
    'rad_inequality': Lesson(
        'Wurzelungleichungen',
        'Auf den nichtnegativen Zahlen erhält das Quadrieren die Reihenfolge. Eine obere Schranke für eine Quadratwurzel liefert daher auch eine obere Schranke für den Radikanden. Dessen Untergrenze null bleibt erhalten.',
        r'\sqrt u\le c\ \Longleftrightarrow\ 0\le u\le c^2,\quad c\ge0',
        'Für c ≥ 0 gilt √u ≤ c genau dann, wenn 0 ≤ u ≤ c².',
        'Für welche x gilt √(x − 1) ≤ 3?',
        r'0\le x-1\le9\ \Longleftrightarrow\ 1\le x\le10',
        '0 ≤ x − 1 ≤ 9 genau dann, wenn 1 ≤ x ≤ 10',
        'Die Grenzen sind eingeschlossen. Bei x = 1 ist die Wurzel null und bei x = 10 ist sie genau 3.'),

    'rad_use': Lesson(
        'Wurzelfunktionen und Anwendungen',
        'Eine Wurzelfunktion ordnet einer Zahl den Wert einer Wurzel zu. Die Quadratwurzelfunktion kehrt die Quadratfunktion auf der nichtnegativen Halbachse um.',
        r'f(x)=\sqrt x,\quad x\ge0,\qquad f(x)^2=x',
        'f(x) = √x für x ≥ 0,  f(x)² = x',
        'Was geschieht mit der Seitenlänge eines Quadrats, wenn sich die Fläche von 9 cm² auf 36 cm² vervierfacht?',
        r'\frac{\sqrt{36}}{\sqrt9}=\frac63=2',
        '√36 / √9 = 6/3 = 2',
        'Die Seitenlänge verdoppelt sich von 3 cm auf 6 cm. Allgemein gilt für eine nichtnegative Fläche A die Beziehung √(4A) = 2√A.'),
    'rad_graph': Lesson(
        'Graphen der Quadrat- und Kubikwurzel',
        'Der Graph von y = √x beginnt im Ursprung und verläuft im ersten Quadranten. Der Graph von y = ³√x ist auch für negative x definiert und punktsymmetrisch zum Ursprung.',
        r'f(x)=\sqrt x\ (x\ge0),\qquad g(x)=\sqrt[3]x\ (x\in\mathbb R)',
        'f(x) = √x für x ≥ 0,  g(x) = ³√x für alle reellen x',
        'Welche Punkte ergeben sich bei x = 4 für f und bei x = −8 für g?',
        r'f(4)=2,\quad P=(4,2),\qquad g(-8)=-2,\quad Q=(-8,-2)',
        'f(4) = 2,  P = (4, 2),  g(−8) = −2,  Q = (−8, −2)',
        'Die Punkte der Tabelle lassen sich durch Quadrieren beziehungsweise Kubieren der y-Werte prüfen.'),
    'rad_compare': Lesson(
        'Wurzeln vergleichen',
        'Die Quadratwurzelfunktion ist streng monoton steigend. Zwei nichtnegative Zahlen kann man deshalb vergleichen, indem man ihre Quadrate vergleicht.',
        r'0\le a<b\ \Longleftrightarrow\ 0\le\sqrt a<\sqrt b\quad(a,b\ge0)',
        'Für a, b ≥ 0 gilt a < b genau dann, wenn √a < √b.',
        'Welche Zahl ist größer, 3√2 oder 2√5?',
        r'(3\sqrt2)^2=18<20=(2\sqrt5)^2\ \Longrightarrow\ 3\sqrt2<2\sqrt5',
        '(3√2)² = 18 < 20 = (2√5)²,  also 3√2 < 2√5',
        'Beide Ausgangswerte sind positiv. Ihre Quadrate liefern die Reihenfolge ohne Rundungsfehler.'),
    'rad_bound': Lesson(
        'Wurzeln eingrenzen',
        'Eine Wurzel lässt sich zwischen zwei nichtnegativen Zahlen einschließen, wenn deren Quadrate den Radikanden einschließen. Durch kleinere Schritte wird das Intervall enger.',
        r'0\le u<v,\quad u^2<a<v^2\ \Longrightarrow\ u<\sqrt a<v',
        'Für 0 ≤ u < v folgt aus u² < a < v² die Abschätzung u < √a < v.',
        'Zwischen welchen benachbarten Zehnteln liegt √20?',
        r'4{,}4^2=19{,}36<20<20{,}25=4{,}5^2\ \Longrightarrow\ 4{,}4<\sqrt{20}<4{,}5',
        '4,4² = 19,36 < 20 < 20,25 = 4,5²,  also 4,4 < √20 < 4,5',
        'Die erste grobe Abschätzung ergibt 4 < √20 < 5. Die beiden Quadrate grenzen den Wert auf ein Intervall der Länge 0,1 ein.'),
    'rad_heron': Lesson(
        'Heron-Verfahren',
        'Das Heron-Verfahren nähert die Quadratwurzel einer positiven Zahl a schrittweise an. Aus einem positiven Startwert bildet man immer wieder den Mittelwert des aktuellen Wertes und des Quotienten a durch diesen Wert.',
        r'x_{k+1}=\frac12\left(x_k+\frac a{x_k}\right),\quad a>0,\quad x_0>0',
        'x(k+1) = (x(k) + a/x(k))/2 für a > 0 und x(0) > 0',
        'Wie nähert man √2 mit dem Startwert 1 an?',
        r'x_1=\frac{1+2}{2}=\frac32,\qquad x_2=\frac12\left(\frac32+\frac43\right)=\frac{17}{12}',
        'x₁ = (1 + 2)/2 = 3/2,  x₂ = (3/2 + 4/3)/2 = 17/12',
        'Nach vier Schritten stimmt der gerundete Wert auf fünf Nachkommastellen mit √2 überein. Für die nächste Rechnung verwendet man jeweils den ungerundeten Wert.'),
    'rad_pythagoras': Lesson(
        'Satz des Pythagoras',
        'Im rechtwinkligen Dreieck ist das Quadrat der Hypotenuse c gleich der Summe der Kathetenquadrate. Die positive Wurzel liefert die gesuchte Länge.',
        r'c=\sqrt{a^2+b^2},\qquad a,b>0',
        'c = √(a² + b²) für a, b > 0',
        'Wie lang ist die Diagonale eines Rechtecks mit den Seiten 5 cm und 12 cm?',
        r'c=\sqrt{5^2+12^2}\,\mathrm{cm}=\sqrt{169}\,\mathrm{cm}=13\,\mathrm{cm}',
        'c = √(5² + 12²) cm = √169 cm = 13 cm',
        'Die Diagonale teilt das Rechteck in zwei rechtwinklige Dreiecke. Die Seiten 5 cm und 12 cm sind ihre Katheten.'),
    'rad_mean': Lesson(
        'Geometrisches Mittel',
        'Das geometrische Mittel zweier positiver Zahlen ist die Seitenlänge eines Quadrats, dessen Fläche dem Produkt dieser Zahlen entspricht. Es liefert auch den gleichbleibenden Faktor für zwei aufeinanderfolgende Änderungen.',
        r'G=\sqrt{ab},\qquad a,b>0',
        'G = √(a · b) für a, b > 0',
        'Ein Rechteck ist 4 cm breit und 9 cm lang. Welche Seitenlänge hat ein flächengleiches Quadrat?',
        r'G=\sqrt{4\cdot9}\,\mathrm{cm}=\sqrt{36}\,\mathrm{cm}=6\,\mathrm{cm}',
        'G = √(4 · 9) cm = √36 cm = 6 cm',
        'Beide Flächen messen 36 cm². Das arithmetische Mittel von 4 und 9 wäre 6,5 und würde eine größere Quadratfläche ergeben.'),
}

TABLES = {
    'rad_basics': (
        ('Wurzelgrad', 'Radikand', 'Wurzelwert', 'Probe'),
        ('2', '25', '5', '5² = 25'),
        ('3', '125', '5', '5³ = 125'),
        ('4', '625', '5', '5⁴ = 625')),
    'rad_abs': (
        ('a', '−5', '−2', '0', '2', '5'),
        ('a²', '25', '4', '0', '4', '25'),
        ('√(a²)', '5', '2', '0', '2', '5')),
    'rad_check': (
        ('Kandidat x', '√(x + 2)', 'Rechte Seite x', 'Probe'),
        ('−1', '1', '−1', 'Scheinlösung'),
        ('2', '2', '2', 'Lösung')),
    'rad_graph': (
        ('Funktion', 'Punkt 1', 'Punkt 2', 'Punkt 3', 'Punkt 4', 'Punkt 5'),
        ('√x', '(0, 0)', '(1, 1)', '(4, 2)', '(9, 3)', '(16, 4)'),
        ('³√x', '(−8, −2)', '(−1, −1)', '(0, 0)', '(1, 1)', '(8, 2)')),
    'rad_heron': (
        ('Schritt k', 'Exakter Wert', 'Auf fünf Nachkommastellen'),
        ('0', '1', '1,00000'), ('1', '3/2', '1,50000'),
        ('2', '17/12', '1,41667'), ('3', '577/408', '1,41422'),
        ('4', '665857/470832', '1,41421')),
}


def _graphs():
    """Exakte parametrische Graphen (t²,t) und (t³,t) als Bézierkurven."""
    parts = ['<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
             'class="plots" role="img" aria-labelledby="root-title root-desc" viewBox="0 0 540 286">',
             '<title id="root-title">Quadratwurzel und Kubikwurzel</title>',
             '<desc id="root-desc">Die Quadratwurzel beginnt bei null. '
             'Die Kubikwurzel nimmt auch negative Werte an. '
             'Alle zehn Punkte stehen in der folgenden Tabelle.</desc>',
             '<g font-size="13" fill="currentColor" text-anchor="middle">']
    for degree, cx, cy, dx, values, path, title in (
            (2, 36, 222, 12, range(5), 'M36 222 Q36 138 228 54', 'y = √x'),
            (3, 405, 138, 13, range(-2, 3), 'M301 222 C509 166 301 110 509 54', 'y = ³√x')):
        x0, x1 = (23, 249) if degree == 2 else (289, 521)
        parts.append(f'<text x="{(x0+x1)//2}" y="20" font-size="17" font-weight="bold">{title}</text>')
        parts.append(f'<path d="M{x0} {cy}H{x1}m-5 -3l5 3 -5 3 M{cx} 241V33m-3 5l3 -5 3 5" '
                     'stroke="currentColor" fill="none"/>')
        parts.append(f'<text x="{x1}" y="{cy-9}">x</text><text x="{cx+13}" y="38">y</text>')
        parts.append(f'<path d="{path}" class="line" stroke-width="2.6" fill="none"/>')
        for t in values:
            x = t**degree
            px, py = cx+dx*x, cy-42*t
            parts.append(f'<path d="M{px} {cy-3}v6 M{cx-3} {py}h6" stroke="currentColor"/>')
            if t:
                parts.append(f'<text x="{cx+(15 if t < 0 else -13)}" y="{py+4}">{t}</text>')
            if t or degree == 2:
                parts.append(f'<text x="{px if t else px-6}" y="{cy-10 if t < 0 else cy+18}">{x}</text>')
            parts.append(f'<circle cx="{px}" cy="{py}" r="3.6" class="curve"/>')
        label = 'Für x ≥ 0 definiert' if degree == 2 else 'Für alle reellen x definiert'
        parts.append(f'<text x="{(x0+x1)//2}" y="271">{label}</text>')
    return ''.join(parts) + '</g></svg></div>'


def _table(key, mathjax):
    if key == ROOT:
        rows = [('Regel', 'Formel', 'Beispiel')]
        for topic in OVERVIEW:
            rule = PAGES[topic]
            rows.append((rule.title, rule.formula if mathjax else rule.plain,
                         rule.example if mathjax else rule.result))
    else:
        rows = TABLES[key]
    parts = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(rows):
        parts.append('<tr>')
        for j, text in enumerate(row):
            tag = 'th' if i == 0 or j == 0 else 'td'
            cell = escape(text)
            if key == ROOT and i and j and mathjax:
                cell = r'\(' + cell + r'\)'
            parts.append(f'<{tag}>{cell}</{tag}>')
        parts.append('</tr>')
    return ''.join(parts) + '</table></div>'


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def root_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if key == 'rad_graph' and mathjax:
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


def root_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = root_body(key, bool(scripts))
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
