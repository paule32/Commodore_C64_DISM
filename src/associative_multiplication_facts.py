"""Stage 822 – Assoziativgesetz der Multiplikation in MathJax und im QTextBrowser."""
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


ROOT = 'law_associative_multiply'
BRANCHES = {
    'assoc_mul_basics': ('assoc_mul_steps', 'assoc_mul_tree', 'assoc_mul_blocks',
                         'assoc_mul_four', 'assoc_mul_many'),
    'assoc_mul_numbers': ('assoc_mul_natural', 'assoc_mul_signed', 'assoc_mul_fractions',
                          'assoc_mul_decimal', 'assoc_mul_real', 'assoc_mul_complex'),
    'assoc_mul_strategy': ('assoc_mul_hundred', 'assoc_mul_inverse', 'assoc_mul_split',
                           'assoc_mul_pairs', 'assoc_mul_swap'),
    'assoc_mul_algebra': ('assoc_mul_variable', 'assoc_mul_powers', 'assoc_mul_polynomial',
                          'assoc_mul_functions', 'assoc_mul_pi'),
    'assoc_mul_examples': ('assoc_mul_vector', 'assoc_mul_matrix', 'assoc_mul_cost',
                           'assoc_mul_percent', 'assoc_mul_modulo', 'assoc_mul_and'),
    'assoc_mul_limits': ('assoc_mul_division', 'assoc_mul_mixed', 'assoc_mul_tower',
                         'assoc_mul_cross', 'assoc_mul_float'),
}

PAGES = {
    ROOT: Lesson(
        'Assoziativgesetz Multiplikation',
        'Das Assoziativgesetz der Multiplikation heißt auch Verbindungsgesetz. Bei drei reellen Faktoren darf man entweder die ersten beiden oder die letzten beiden zuerst multiplizieren. Die Reihenfolge der Faktoren bleibt dabei erhalten.',
        r'(a\cdot b)\cdot c=a\cdot(b\cdot c),\qquad a,b,c\in\mathbb R',
        '(a · b) · c = a · (b · c) für reelle Zahlen a, b und c',
        'Welche Klammerung vereinfacht das Produkt 7 · 4 · 25?',
        r'\begin{aligned}(7\cdot4)\cdot25&=28\cdot25=700\\7\cdot(4\cdot25)&=7\cdot100=700\end{aligned}',
        '(7 · 4) · 25 = 28 · 25 = 700,  7 · (4 · 25) = 7 · 100 = 700',
        'Beide Wege führen zu 700. Wer zuerst 4 und 25 multipliziert, kann im letzten Schritt direkt mit 100 rechnen.'),

    'assoc_mul_basics': Lesson(
        'Grundlagen und Klammern',
        'Die Zahlen in einer Multiplikation heißen Faktoren. Ihr Ergebnis ist der Produktwert. Eine Klammer legt fest, welche Faktoren zuerst zu einem Teilprodukt verbunden werden.',
        r'\underbrace{(a\cdot b)}_{\text{zuerst}}\cdot c=a\cdot\underbrace{(b\cdot c)}_{\text{zuerst}}',
        '(a · b) · c = a · (b · c). Zuerst wird die Klammer berechnet.',
        'Welche Teilprodukte entstehen bei 3 · 4 · 5?',
        r'(3\cdot4)\cdot5=12\cdot5=60,\quad 3\cdot(4\cdot5)=3\cdot20=60',
        '(3 · 4) · 5 = 12 · 5 = 60,  3 · (4 · 5) = 3 · 20 = 60',
        'Die erste Rechnung liefert entweder 12 oder 20. Der jeweils übrige Faktor ergänzt das Teilprodukt zum Gesamtprodukt 60.'),
    'assoc_mul_steps': Lesson(
        'Teilprodukte bilden',
        'Ein Teilprodukt ersetzt einen zusammenhängenden Abschnitt einer Faktorenfolge. Jeder ursprüngliche Faktor muss im fertigen Produkt genau einmal an seiner Position berücksichtigt werden.',
        r'p=ab,\quad q=bc,\qquad pc=aq',
        'p = a · b,  q = b · c,  p · c = a · q',
        'Berechne 6 · 5 · 2 über die beiden Teilprodukte p und q.',
        r'p=30,\quad q=10,\qquad 30\cdot2=6\cdot10=60',
        'p = 30,  q = 10,  30 · 2 = 6 · 10 = 60',
        'Bei p fehlt noch die 2, bei q die 6. Wer p und q miteinander multipliziert, verwendet die 5 doppelt.'),
    'assoc_mul_tree': Lesson(
        'Rechenbäume',
        'Im Rechenbaum stehen die Faktoren unten in ihrer ursprünglichen Reihenfolge. Jeder darüberliegende Knoten multipliziert die beiden verbundenen Werte. Der oberste Knoten enthält das Endergebnis.',
        r'L=(ab)c,\qquad R=a(bc),\qquad L=R',
        'L = (a · b) · c,  R = a · (b · c),  L = R',
        'Welcher Knoten ändert sich beim Umklammern von 2 · 3 · 4?',
        r'(2\cdot3)\cdot4=6\cdot4=24,\quad 2\cdot(3\cdot4)=2\cdot12=24',
        '(2 · 3) · 4 = 6 · 4 = 24,  2 · (3 · 4) = 2 · 12 = 24',
        'Links entsteht zuerst die 6, rechts die 12. Die unteren Faktoren und der oberste Wert 24 stimmen überein.'),
    'assoc_mul_blocks': Lesson(
        'Gruppen und Reihen',
        'Bei verschachtelten Gruppen zählt das erste Teilprodukt entweder die Anzahl der kleineren Gruppen oder die Zahl der einzelnen Objekte pro großer Gruppe.',
        r'(\text{Kartons}\cdot\text{Beutel je Karton})\cdot\text{Stück je Beutel}=\text{Stückzahl}',
        '(Kartons · Beutel je Karton) · Stück je Beutel = Stückzahl',
        'Zwei Kartons enthalten jeweils drei Beutel mit je vier Kugeln. Wie viele Kugeln sind es insgesamt?',
        r'(2\cdot3)\cdot4=6\cdot4=2\cdot12=2\cdot(3\cdot4)=24',
        '(2 · 3) · 4 = 6 · 4 = 2 · 12 = 2 · (3 · 4) = 24',
        'Links zählt man sechs Beutel mit je vier Kugeln. Rechts fasst man erst die zwölf Kugeln eines Kartons zusammen.'),
    'assoc_mul_four': Lesson(
        'Vier Faktoren',
        'Bei vier Faktoren in fester Reihenfolge gibt es fünf vollständige Klammerungen mit jeweils zwei Operanden pro Multiplikation. Durch wiederholtes Umklammern lässt sich jede in die anderen überführen.',
        r'((ab)c)d=(ab)(cd)=a(b(cd))',
        '((a · b) · c) · d = (a · b) · (c · d) = a · (b · (c · d))',
        'Vergleiche die fünf Klammerungen von 2 · 3 · 4 · 5.',
        r'(2\cdot3)(4\cdot5)=6\cdot20=120',
        '(2 · 3) · (4 · 5) = 6 · 20 = 120',
        'Die Tabelle zeigt alle fünf Möglichkeiten. Jede benötigt drei Multiplikationen, aber die Teilprodukte unterscheiden sich.'),
    'assoc_mul_many': Lesson(
        'Beliebig viele Faktoren',
        'Ein endliches Produkt lässt sich an jeder Stelle zwischen zwei Faktoren aufteilen. Beide Blöcke können unabhängig voneinander berechnet und anschließend miteinander multipliziert werden.',
        r'a_1\cdots a_n=(a_1\cdots a_k)(a_{k+1}\cdots a_n),\quad 1\le k<n',
        'a₁ · … · aₙ = (a₁ · … · aₖ) · (aₖ₊₁ · … · aₙ) für 1 ≤ k < n',
        'Teile das Produkt der Zahlen von 1 bis 6 nach dem dritten Faktor.',
        r'(1\cdot2\cdot3)(4\cdot5\cdot6)=6\cdot120=720',
        '(1 · 2 · 3) · (4 · 5 · 6) = 6 · 120 = 720',
        'Jeder Block kann selbst als ein Faktor aufgefasst werden. So reicht das Gesetz für drei Faktoren auch für längere endliche Produkte.'),

    'assoc_mul_numbers': Lesson(
        'Zahlenbereiche',
        'Bei exakter Multiplikation gilt das Assoziativgesetz für natürliche, ganze, rationale, reelle und komplexe Zahlen. Summen innerhalb eines Faktors bleiben beim Umklammern als Einheit erhalten.',
        r'(ab)c=a(bc),\quad a,b,c\in M,\quad M\in\{\mathbb N,\mathbb Z,\mathbb Q,\mathbb R,\mathbb C\}',
        '(a · b) · c = a · (b · c) für a, b, c aus demselben Zahlenbereich ℕ, ℤ, ℚ, ℝ oder ℂ',
        'Kombiniere die Zahl −8 mit dem Bruch 1/4 und der Dezimalzahl 0,5.',
        r'\left((-8)\cdot\frac14\right)\cdot0{,}5=(-8)\cdot\left(\frac14\cdot0{,}5\right)=(-8)\cdot\frac18=-1',
        '((−8) · 1/4) · 0,5 = (−8) · (1/4 · 0,5) = (−8) · 1/8 = −1',
        'Alle drei Faktoren sind rationale Zahlen. Links kommt man über −2 und rechts über 1/8 zum selben Ergebnis.'),
    'assoc_mul_natural': Lesson(
        'Natürliche Zahlen und Volumen',
        'Bei einem Quader mit ganzzahligen Kantenlängen kann man die Einheitswürfel schichtweise zählen. Die Wahl der Grundfläche entscheidet, welche beiden Längen man zuerst multipliziert.',
        r'V=(a\cdot b)\cdot c=a\cdot(b\cdot c)',
        'V = (a · b) · c = a · (b · c)',
        'Wie groß ist das Volumen eines Quaders mit Kantenlängen von 5 cm, 3 cm und 2 cm?',
        r'15\,\mathrm{cm}^2\cdot2\,\mathrm{cm}=5\,\mathrm{cm}\cdot6\,\mathrm{cm}^2=30\,\mathrm{cm}^3',
        '15 cm² · 2 cm = 5 cm · 6 cm² = 30 cm³',
        'Man kann zwei Schichten zu je 15 Würfeln zählen oder fünf Schichten zu je sechs Würfeln. Jede Schicht ist einen Zentimeter dick.'),
    'assoc_mul_signed': Lesson(
        'Faktoren mit Vorzeichen',
        'Das Vorzeichen gehört zum jeweiligen Faktor. Bei einem Produkt ohne Nullfaktoren bestimmt die Anzahl negativer Faktoren das Vorzeichen, unabhängig von der Klammerung.',
        r'\bigl((-a)b\bigr)(-c)=(-a)\bigl(b(-c)\bigr)=abc,\quad a,b,c>0',
        '((−a) · b) · (−c) = (−a) · (b · (−c)) = a · b · c für a, b, c > 0',
        'Multipliziere −3, 4 und −5 in dieser Reihenfolge.',
        r'\bigl((-3)\cdot4\bigr)(-5)=(-12)(-5)=(-3)(-20)=60',
        '((−3) · 4) · (−5) = (−12) · (−5) = (−3) · (−20) = 60',
        'Die Teilprodukte −12 und −20 sind beide negativ. Der jeweils verbleibende negative Faktor macht das Gesamtprodukt positiv.'),
    'assoc_mul_fractions': Lesson(
        'Brüche multiplizieren',
        'Beim Multiplizieren von Brüchen bildet man das Produkt der Zähler und das Produkt der Nenner. In beiden Produkten dürfen die Klammern verschoben werden. Alle Nenner müssen von null verschieden sein.',
        r'\left(\frac ab\cdot\frac cd\right)\frac ef=\frac{ace}{bdf}=\frac ab\left(\frac cd\cdot\frac ef\right),\quad bdf\ne0',
        '(a/b · c/d) · e/f = (a · c · e)/(b · d · f) = a/b · (c/d · e/f) für b · d · f ≠ 0',
        'Welche Teilprodukte ergeben sich bei 2/3 · 3/5 · 5/7?',
        r'\left(\frac23\cdot\frac35\right)\frac57=\frac25\cdot\frac57=\frac23\cdot\frac37=\frac27',
        '(2/3 · 3/5) · 5/7 = 2/5 · 5/7 = 2/3 · 3/7 = 2/7',
        'Links kürzt man zuerst den Faktor 3 und rechts zuerst den Faktor 5. Beide Wege ergeben zwei Siebtel.'),
    'assoc_mul_decimal': Lesson(
        'Endliche Dezimalzahlen',
        'Endliche Dezimalzahlen lassen sich als Brüche mit Zehnerpotenzen im Nenner schreiben. Bei exakter Rechnung kann man sie deshalb wie andere rationale Zahlen umklammern.',
        r'\left(\frac a{10}\cdot\frac b{100}\right)c=\frac a{10}\left(\frac b{100}\cdot c\right)',
        '(a/10 · b/100) · c = a/10 · (b/100 · c)',
        'Wie berechnet man 3,6 · 0,25 · 4 mit möglichst wenig Aufwand?',
        r'(3{,}6\cdot0{,}25)\cdot4=0{,}9\cdot4=3{,}6\cdot(0{,}25\cdot4)=3{,}6',
        '(3,6 · 0,25) · 4 = 0,9 · 4 = 3,6 · (0,25 · 4) = 3,6',
        'Die beiden letzten Faktoren ergeben genau 1. Damit bleibt der erste Faktor 3,6 unverändert.'),
    'assoc_mul_real': Lesson(
        'Reelle Zahlen und Wurzeln',
        'Bei reellen Wurzeltermen kann man gleiche Quadratwurzeln zu einem Produkt zusammenfassen. Das Quadrat einer definierten Quadratwurzel ergibt ihren Radikanden.',
        r'(a\sqrt b)\sqrt b=a(\sqrt b\sqrt b)=ab,\qquad b\ge0',
        '(a · √b) · √b = a · (√b · √b) = a · b für b ≥ 0',
        'Bestimme den exakten Wert von 5 · √3 · √3.',
        r'(5\sqrt3)\sqrt3=5(\sqrt3\sqrt3)=5\cdot3=15',
        '(5 · √3) · √3 = 5 · (√3 · √3) = 5 · 3 = 15',
        'Die rechte Klammer ergibt 3. So lässt sich die Rechnung ohne gerundeten Wert für √3 abschließen.'),
    'assoc_mul_complex': Lesson(
        'Komplexe Zahlen',
        'Die Multiplikation komplexer Zahlen ist assoziativ. Beim Ausmultiplizieren ersetzt man das Quadrat der imaginären Einheit i durch −1. Ein Produkt aus zwei konjugierten Zahlen ist reell.',
        r'\bigl(z(a+bi)\bigr)(a-bi)=z\bigl((a+bi)(a-bi)\bigr)=z(a^2+b^2),\quad a,b\in\mathbb R',
        '(z · (a + bi)) · (a − bi) = z · ((a + bi) · (a − bi)) = z · (a² + b²) für reelle a und b',
        'Berechne das Produkt aus 2i, 1 + i und 1 − i.',
        r'\bigl(2i(1+i)\bigr)(1-i)=(-2+2i)(1-i)=2i\bigl((1+i)(1-i)\bigr)=4i',
        '(2i · (1 + i)) · (1 − i) = (−2 + 2i) · (1 − i) = 2i · ((1 + i) · (1 − i)) = 4i',
        'Rechts liefern die beiden konjugierten Faktoren zuerst 1 − i² = 2. Die letzte Multiplikation ergibt 2i · 2 = 4i.'),

    'assoc_mul_strategy': Lesson(
        'Geschickt rechnen',
        'Beim Kopfrechnen sucht man nach benachbarten Faktoren mit einem einfachen Teilprodukt. Die Klammer legt fest, welches Paar man zuerst berechnet.',
        r'(a\cdot b)\cdot c=a\cdot\underbrace{(b\cdot c)}_{\text{günstiges Paar}}',
        '(a · b) · c = a · (b · c), wenn man b und c zuerst multiplizieren möchte.',
        'Welche Klammer erleichtert die Rechnung 37 · 5 · 2?',
        r'(37\cdot5)\cdot2=37\cdot(5\cdot2)=37\cdot10=370',
        '(37 · 5) · 2 = 37 · (5 · 2) = 37 · 10 = 370',
        'Die Faktoren 5 und 2 stehen bereits nebeneinander. Das Teilprodukt 10 macht den letzten Schritt einfach.'),
    'assoc_mul_hundred': Lesson(
        'Zehnerpotenzen bilden',
        'Ergeben zwei benachbarte Faktoren eine Zehnerpotenz, verschiebt sich bei der anschließenden Multiplikation das Dezimalkomma um die entsprechende Anzahl von Stellen nach rechts.',
        r'(ab)c=a\cdot10^n\quad\text{falls }bc=10^n,\quad n=1,2,\ldots',
        '(a · b) · c = a · 10ⁿ, wenn b · c = 10ⁿ für ganze n ≥ 1',
        'Berechne 48 · 8 · 125 im Kopf.',
        r'48\cdot(8\cdot125)=48\cdot1\,000=48\,000',
        '48 · (8 · 125) = 48 · 1 000 = 48 000',
        '8 · 125 ergibt 1 000. Entsprechend liefern die Paare 2 und 5 einen Zehner sowie 4 und 25 einen Hunderter.'),
    'assoc_mul_inverse': Lesson(
        'Kehrwert, Eins und Null',
        'Die Eins ist neutral, denn die Multiplikation mit 1 lässt einen Wert unverändert. Eine Zahl ungleich null und ihr Kehrwert ergeben zusammen 1. Ein Nullfaktor macht dagegen das ganze Produkt null.',
        r'(ab)\frac1b=a\left(b\frac1b\right)=a\quad(b\ne0),\qquad (ab)0=a(b\cdot0)=0',
        '(a · b) · (1/b) = a · (b · 1/b) = a für b ≠ 0,  (a · b) · 0 = a · (b · 0) = 0',
        'Welchen Unterschied macht der letzte Faktor bei 19 · 7 · 1/7 und 19 · 7 · 0?',
        r'19\left(7\cdot\frac17\right)=19,\qquad 19(7\cdot0)=0',
        '19 · (7 · 1/7) = 19,  19 · (7 · 0) = 0',
        'Im ersten Ausdruck hebt der Kehrwert die Multiplikation mit 7 auf. Im zweiten reicht der Blick auf die Null.'),
    'assoc_mul_split': Lesson(
        'Faktoren zerlegen',
        'Eine Zahl kann durch ein gleichwertiges Produkt ersetzt werden. Danach erlaubt das Assoziativgesetz, einen der neuen Faktoren mit seinem Nachbarn zusammenzufassen.',
        r'a\cdot b=a\cdot(uv)=(au)v,\qquad b=uv',
        'a · b = a · (u · v) = (a · u) · v für b = u · v',
        'Berechne 25 · 36, indem du 36 passend zerlegst.',
        r'25\cdot36=25\cdot(4\cdot9)=(25\cdot4)\cdot9=100\cdot9=900',
        '25 · 36 = 25 · (4 · 9) = (25 · 4) · 9 = 100 · 9 = 900',
        'Die Zerlegung 36 = 4 · 9 stellt die 4 direkt neben die 25. Die Klammer kann nun nach links wechseln.'),
    'assoc_mul_pairs': Lesson(
        'Paarweise multiplizieren',
        'Bei vier Faktoren kann man zuerst zwei voneinander unabhängige Teilprodukte bilden. Anschließend multipliziert man die beiden Ergebnisse.',
        r'((ab)c)d=(ab)(cd)',
        '((a · b) · c) · d = (a · b) · (c · d)',
        'Wie lässt sich 4 · 25 · 5 · 6 in zwei einfache Rechnungen zerlegen?',
        r'(4\cdot25)(5\cdot6)=100\cdot30=3\,000',
        '(4 · 25) · (5 · 6) = 100 · 30 = 3 000',
        'Die Paarbildung erhält die Reihenfolge 4, 25, 5, 6. Beide Klammern lassen sich unabhängig voneinander berechnen.'),
    'assoc_mul_swap': Lesson(
        'Umklammern und Vertauschen',
        'Das Assoziativgesetz verändert die Gruppierung. Das Kommutativgesetz erlaubt bei reellen Zahlen zusätzlich, zwei Faktoren zu vertauschen. So lässt sich auch ein getrenntes Paar zusammenbringen.',
        r'(ab)c=a(bc)=a(cb)=(ac)b',
        '(a · b) · c = a · (b · c) = a · (c · b) = (a · c) · b',
        'Wie verbindet man bei 25 · 13 · 4 die Faktoren 25 und 4 zu einem Hunderter?',
        r'(25\cdot13)\cdot4=25(13\cdot4)=25(4\cdot13)=(25\cdot4)\cdot13=1\,300',
        '(25 · 13) · 4 = 25 · (13 · 4) = 25 · (4 · 13) = (25 · 4) · 13 = 1 300',
        'Nur der Schritt von 13 · 4 zu 4 · 13 verändert die Reihenfolge. Die Klammerwechsel davor und danach folgen aus dem Assoziativgesetz.'),

    'assoc_mul_algebra': Lesson(
        'Terme und Produkte',
        'Ein ganzer Term kann als Faktor auftreten. Beim Umklammern eines Produkts bleibt der Inhalt jedes Faktors erhalten. Für jeden eingesetzten Wert müssen alle Faktoren definiert sein.',
        r'\bigl(A(x)B(x)\bigr)C(x)=A(x)\bigl(B(x)C(x)\bigr)',
        '(A(x) · B(x)) · C(x) = A(x) · (B(x) · C(x))',
        'Fasse in 2 · 5 · (x + 3) zuerst die Zahlen zusammen und setze x = 4 ein.',
        r'2\bigl(5(x+3)\bigr)=(2\cdot5)(x+3)=10(x+3),\quad 10(4+3)=70',
        '2 · (5 · (x + 3)) = (2 · 5) · (x + 3) = 10 · (x + 3),  10 · (4 + 3) = 70',
        'Die Summe x + 3 bleibt ein vollständiger Faktor. Ihre Klammer darf nicht einfach entfallen.'),
    'assoc_mul_variable': Lesson(
        'Koeffizienten zusammenfassen',
        'Der Zahlenfaktor vor einer Variablen heißt Koeffizient. Sind mehrere Zahlenfaktoren benachbart, kann man sie unabhängig vom Wert der Variablen zusammenfassen.',
        r'a(bx)=(ab)x',
        'a · (b · x) = (a · b) · x',
        'Vereinfache 6 · (7x) und berechne den Wert für x = 3.',
        r'6(7x)=(6\cdot7)x=42x,\qquad 42\cdot3=126',
        '6 · (7x) = (6 · 7)x = 42x,  42 · 3 = 126',
        'Die Probe in der ursprünglichen Form ergibt 6 · 21 = 126. Der zusammengefasste Koeffizient 42 gilt für jeden Wert von x.'),
    'assoc_mul_powers': Lesson(
        'Potenzen gleicher Basis',
        'Eine Potenz mit positivem ganzzahligem Exponenten fasst gleiche Faktoren zusammen. Beim Multiplizieren von Potenzen gleicher Basis addieren sich die Anzahlen der Faktoren.',
        r'(x^m x^n)x^p=x^{(m+n)+p}=x^{m+(n+p)}=x^m(x^n x^p),\quad m,n,p\in\mathbb Z_{>0}',
        '(xᵐ · xⁿ) · xᵖ = x^((m+n)+p) = x^(m+(n+p)) = xᵐ · (xⁿ · xᵖ) für positive ganze m, n, p',
        'Vergleiche die Klammerungen von 2² · 2³ · 2.',
        r'(2^2\cdot2^3)\cdot2=2^5\cdot2=2^2\cdot2^4=2^6=64',
        '(2² · 2³) · 2 = 2⁵ · 2 = 2² · 2⁴ = 2⁶ = 64',
        'In beiden Fällen enthält das Gesamtprodukt sechs Faktoren 2. Die Addition der Exponenten ist ihrerseits assoziativ.'),
    'assoc_mul_polynomial': Lesson(
        'Polynome multiplizieren',
        'Beim Multiplizieren dreier Polynome darf man das erste Teilprodukt frei unter den benachbarten Paaren wählen. Eine günstige Wahl macht oft eine binomische Formel nutzbar.',
        r'(P\cdot Q)\cdot R=P\cdot(Q\cdot R)',
        '(P · Q) · R = P · (Q · R)',
        'Multipliziere P = x + 1, Q = x − 1 und R = x + 2. Welches Paar liefert eine Differenz von Quadraten?',
        r'\begin{aligned}(PQ)R&=(x^2-1)(x+2)=x^3+2x^2-x-2\\P(QR)&=(x+1)(x^2+x-2)=x^3+2x^2-x-2\end{aligned}',
        '(PQ)R = (x² − 1)(x + 2) = x³ + 2x² − x − 2,  P(QR) = (x + 1)(x² + x − 2) = x³ + 2x² − x − 2',
        'Das erste Paar liefert mit der dritten binomischen Formel sofort x² − 1. Die andere Klammerung führt über das dreigliedrige Zwischenpolynom x² + x − 2.'),
    'assoc_mul_functions': Lesson(
        'Funktionen punktweise multiplizieren',
        'Bei der punktweisen Multiplikation von Funktionen setzt man in jede Funktion dasselbe Argument ein. Die Funktionswerte werden anschließend auf dem gemeinsamen Definitionsbereich multipliziert.',
        r'((fg)h)(x)=(f(x)g(x))h(x)=f(x)(g(x)h(x))',
        '((f · g) · h)(x) = (f(x) · g(x)) · h(x) = f(x) · (g(x) · h(x))',
        'Seien f(x) = x, g(x) = x + 1 und h(x) = x − 1. Welcher Produktwert entsteht für x = 4?',
        r'(4\cdot5)\cdot3=20\cdot3=4\cdot(5\cdot3)=4\cdot15=60',
        '(4 · 5) · 3 = 20 · 3 = 4 · (5 · 3) = 4 · 15 = 60',
        'Alle drei Funktionen erhalten die Eingabe 4. Die erste Teilrechnung ergibt je nach Klammerung 20 oder 15.'),
    'assoc_mul_pi': Lesson(
        'Produktzeichen und Teilprodukte',
        'Das große griechische Pi bezeichnet ein Produkt über die angegebenen Indexwerte. Man kann ein endliches Produkt nach dem Index k aufteilen und beide Teile getrennt berechnen.',
        r'\prod_{i=1}^{n}a_i=\left(\prod_{i=1}^{k}a_i\right)\left(\prod_{i=k+1}^{n}a_i\right),\quad 1\le k<n',
        'Π(i=1 bis n) aᵢ = Π(i=1 bis k) aᵢ · Π(i=k+1 bis n) aᵢ für 1 ≤ k < n',
        'Berechne das Produkt der ersten fünf positiven geraden Zahlen. Trenne nach dem dritten Faktor.',
        r'\prod_{i=1}^{5}(2i)=(2\cdot4\cdot6)(8\cdot10)=48\cdot80=3\,840',
        'Π(i=1 bis 5) (2i) = (2 · 4 · 6) · (8 · 10) = 48 · 80 = 3 840',
        'Der erste Block endet bei i = 3, der zweite beginnt bei i = 4. So fehlt kein Faktor und keiner wird doppelt gezählt.'),

    'assoc_mul_examples': Lesson(
        'Weitere Anwendungen',
        'Bei einer Folge von Skalierungen wird ein Ausgangswert mehrfach mit einem Faktor multipliziert. Man kann entweder die Skalierungen nacheinander anwenden oder zuerst ihren Gesamtfaktor bilden.',
        r'(xq_1)q_2=x(q_1q_2)',
        '(x · q₁) · q₂ = x · (q₁ · q₂)',
        'Ein Bild ist 800 Pixel breit. Die Breite wird zuerst halbiert und anschließend verdreifacht. Wie breit ist das Ergebnis?',
        r'(800\cdot0{,}5)\cdot3=400\cdot3=800\cdot1{,}5=1\,200',
        '(800 · 0,5) · 3 = 400 · 3 = 800 · 1,5 = 1 200',
        'Der Gesamtfaktor ist 1,5. Die Rechnung beschreibt die Breite in Pixeln. Die Bildqualität kann sich bei wiederholtem Skalieren verändern.'),
    'assoc_mul_vector': Lesson(
        'Skalarmultiplikation von Vektoren',
        'Beim Multiplizieren eines Vektors mit einer Zahl wird jede Komponente mit dieser Zahl multipliziert. Zwei aufeinanderfolgende Skalierungen lassen sich durch das Produkt der Skalare ersetzen.',
        r'a(b\vec v)=(ab)\vec v,\qquad a,b\in\mathbb R',
        'a · (b · v) = (a · b) · v für reelle Skalare a, b und einen Vektor v',
        'Skaliere den Vektor (2, −1) zuerst mit 3 und anschließend mit 4.',
        r'4\begin{pmatrix}6\\-3\end{pmatrix}=(4\cdot3)\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}24\\-12\end{pmatrix}',
        '4 · (6, −3) = (4 · 3) · (2, −1) = (24, −12)',
        'Das innere Produkt liefert (6, −3). Beide Komponenten kann man auch direkt mit 12 multiplizieren.'),
    'assoc_mul_matrix': Lesson(
        'Matrizen multiplizieren',
        'Die Multiplikation von Matrizen mit passenden Abmessungen ist assoziativ. Man kann zuerst AB oder zuerst BC bilden. Die Reihenfolge A, B, C muss erhalten bleiben.',
        r'(AB)C=A(BC),\quad A\in\mathbb R^{m\times n},\ B\in\mathbb R^{n\times p},\ C\in\mathbb R^{p\times q}',
        '(AB)C = A(BC) für die Matrixgrößen A mit m × n, B mit n × p und C mit p × q',
        'Multipliziere die drei Matrizen A, B und C aus der Tabelle. Welcher Eintrag steht in beiden Endprodukten links oben?',
        r'(AB)C=A(BC)=\begin{pmatrix}5&3\\3&3\end{pmatrix}',
        '(AB)C = A(BC) = [[5, 3], [3, 3]]',
        'Links oben ergibt sich bei (AB)C der Wert 2 · 1 + 3 · 1 = 5. Bei A(BC) erhält man 1 · 2 + 1 · 3 = 5. Das Vertauschen von A und B wäre hier unzulässig, denn AB und BA sind verschieden.'),
    'assoc_mul_cost': Lesson(
        'Rechenaufwand bei Matrixketten',
        'Bei der klassischen Multiplikation einer m × n-Matrix mit einer n × p-Matrix sind m · n · p einzelne Zahlenmultiplikationen nötig. In einer Kette bestimmt die Klammerung die Größe des Zwischenprodukts.',
        r'N_{(AB)C}=mnp+mpq,\qquad N_{A(BC)}=npq+mnq',
        'N für (AB)C = m·n·p + m·p·q,  N für A(BC) = n·p·q + m·n·q',
        'A hat 10 × 2, B hat 2 × 20 und C hat 20 × 3 Einträge. Wie viele Multiplikationen braucht jede Klammerung bei m = 10, n = 2, p = 20 und q = 3?',
        r'\begin{aligned}N_{(AB)C}&=10\cdot2\cdot20+10\cdot20\cdot3=1\,000\\N_{A(BC)}&=2\cdot20\cdot3+10\cdot2\cdot3=180\end{aligned}',
        'N für (AB)C = 10 · 2 · 20 + 10 · 20 · 3 = 1 000,  N für A(BC) = 2 · 20 · 3 + 10 · 2 · 3 = 180',
        'AB enthält 200 Einträge, BC nur 6. Wer zuerst BC bildet, spart hier 820 Multiplikationen. Beide Wege liefern bei exakter Rechnung dieselbe 10 × 3-Matrix.'),
    'assoc_mul_percent': Lesson(
        'Aufeinanderfolgende Prozentänderungen',
        'Jede prozentuale Änderung wirkt auf den jeweils aktuellen Wert. Der Faktor für eine Erhöhung um p Prozent ist 1 + p/100, für eine Senkung um q Prozent ist er 1 − q/100.',
        r'\left(K\left(1+\frac p{100}\right)\right)\left(1-\frac q{100}\right)=K\left[\left(1+\frac p{100}\right)\left(1-\frac q{100}\right)\right]',
        '(K · (1 + p/100)) · (1 − q/100) = K · ((1 + p/100) · (1 − q/100))',
        'Eine Länge von 200 cm wird um 20 % vergrößert und danach um 20 % verkleinert. Welche Länge bleibt?',
        r'(200\cdot1{,}2)\cdot0{,}8=240\cdot0{,}8=200\cdot0{,}96=192',
        '(200 · 1,2) · 0,8 = 240 · 0,8 = 200 · 0,96 = 192',
        'Das Ergebnis ist 192 cm. Die zweite Änderung bezieht sich auf 240 cm. Der Gesamtfaktor 0,96 entspricht einer Abnahme um 4 %.'),
    'assoc_mul_modulo': Lesson(
        'Multiplikation modulo m',
        'Bei ganzzahligen Produkten darf man nach jedem Schritt den Rest bei Division durch eine positive ganze Zahl m bilden. Durch das Entfernen ganzer Vielfacher von m bleibt der Endrest unverändert.',
        r'\bigl((ab\bmod m)c\bigr)\bmod m=abc\bmod m=\bigl(a(bc\bmod m)\bigr)\bmod m',
        '((ab mod m) · c) mod m = (abc) mod m = (a · (bc mod m)) mod m',
        'Welche letzte Dezimalziffer hat das Produkt 17 · 8 · 9?',
        r'(6\cdot9)\bmod10=(17\cdot2)\bmod10=4',
        '(6 · 9) mod 10 = (17 · 2) mod 10 = 4',
        '17 · 8 endet auf 6 und 8 · 9 endet auf 2. Die letzte Ziffer des vollständigen Produkts 1 224 ist ebenfalls 4.'),
    'assoc_mul_and': Lesson(
        'Boolesche Multiplikation und Bitmasken',
        'Für die Bits 0 und 1 entspricht die Multiplikation dem logischen UND. Bei einer bitweisen UND-Verknüpfung gilt das Assoziativgesetz getrennt an jeder Stelle.',
        r'(a\land b)\land c=a\land(b\land c)=abc,\qquad a,b,c\in\{0,1\}',
        '(a ∧ b) ∧ c = a ∧ (b ∧ c) = a · b · c für Bits a, b und c',
        'Verknüpfe die Bitmuster 1110, 1011 und 0111 mit bitweisem UND.',
        r'\begin{aligned}(1110_2\land1011_2)\land0111_2&=1010_2\land0111_2=0010_2\\1110_2\land(1011_2\land0111_2)&=1110_2\land0011_2=0010_2\end{aligned}',
        '(1110 ∧ 1011) ∧ 0111 = 1010 ∧ 0111 = 0010,  1110 ∧ (1011 ∧ 0111) = 1110 ∧ 0011 = 0010',
        'Nur das zweite Bit von rechts ist in allen drei Mustern gesetzt. In Python liefert 0b1110 & 0b1011 & 0b0111 den Wert 2.'),

    'assoc_mul_limits': Lesson(
        'Grenzen und Fehlerquellen',
        'Eine Verknüpfung ist assoziativ, wenn beide Klammerungen für jedes zulässige Tripel übereinstimmen. Ob eine Operation diese Eigenschaft besitzt, muss man für die jeweilige Rechenart prüfen.',
        r'(a\star b)\star c=a\star(b\star c)\qquad\text{für alle }a,b,c\in M',
        '(a ⋆ b) ⋆ c = a ⋆ (b ⋆ c) für alle a, b, c aus der Menge M',
        'Das geometrische Mittel zweier positiver Zahlen ist die Wurzel ihres Produkts. Lässt sich auch diese Verknüpfung beliebig klammern?',
        r'a\star b=\sqrt{ab},\quad (1\star1)\star16=4,\qquad 1\star(1\star16)=2',
        'a ⋆ b = √(a · b),  (1 ⋆ 1) ⋆ 16 = 4,  1 ⋆ (1 ⋆ 16) = 2',
        'Links wird die Zahl 16 nur einmal unter eine Wurzel gestellt. Rechts wird aus 16 zunächst 4, dann aus 4 die Zahl 2. Dieses Gegenbeispiel widerlegt die Assoziativität.'),
    'assoc_mul_division': Lesson(
        'Division und Kehrwerte',
        'Die Division ist nicht assoziativ. Zwei aufeinanderfolgende Divisionen lassen sich als Multiplikation mit zwei Kehrwerten schreiben. Ein Bruch im Nenner wird dagegen als Ganzes umgekehrt.',
        r'\frac{a/b}{c}=\frac{a}{bc},\qquad \frac{a}{b/c}=\frac{ac}{b},\quad b,c\ne0',
        '(a/b)/c = a/(b · c),  a/(b/c) = (a · c)/b für b, c ≠ 0',
        'Vergleiche die beiden Klammerungen von 24 geteilt durch 6 geteilt durch 2.',
        r'(24\div6)\div2=4\div2=2,\qquad 24\div(6\div2)=24\div3=8',
        '(24 ÷ 6) ÷ 2 = 4 ÷ 2 = 2,  24 ÷ (6 ÷ 2) = 24 ÷ 3 = 8',
        'Der erste Ausdruck entspricht 24 geteilt durch das Produkt 6 · 2. Im zweiten Ausdruck ist der Divisor der Quotient 6/2.'),
    'assoc_mul_mixed': Lesson(
        'Klammern bei Summen und Produkten',
        'Eine Klammer um eine Summe macht diese zu einem einzigen Faktor. Zum Auflösen braucht man das Distributivgesetz, denn der äußere Faktor wirkt auf jeden Summanden.',
        r'a(b+c)=ab+ac,\qquad (ab)+c=ab+c',
        'a · (b + c) = a · b + a · c,  (a · b) + c = a · b + c',
        'Wie unterscheiden sich 4 · (5 + 2) und (4 · 5) + 2?',
        r'4(5+2)=4\cdot7=28,\qquad (4\cdot5)+2=20+2=22',
        '4 · (5 + 2) = 4 · 7 = 28,  (4 · 5) + 2 = 20 + 2 = 22',
        'Im ersten Ausdruck wird die 2 viermal gezählt. Im zweiten Ausdruck kommt sie nur einmal hinzu.'),
    'assoc_mul_tower': Lesson(
        'Potenztürme und Klammern',
        'Das Potenzieren ist nicht assoziativ. Wird eine Potenz nochmals potenziert, multipliziert man die Exponenten. Bei einem Potenzturm wird zuerst die obere Potenz berechnet.',
        r'(a^b)^c=a^{bc},\qquad a^{b^c}=a^{(b^c)},\quad a,b>0',
        '(aᵇ)ᶜ = a^(b · c),  a^(b^c) ist ein Potenzturm, a und b positiv',
        'Vergleiche (2³)² mit dem Potenzturm 2 hoch 3².',
        r'(2^3)^2=2^6=64,\qquad 2^{3^2}=2^9=512',
        '(2³)² = 2⁶ = 64,  2^(3²) = 2⁹ = 512',
        'Links wird der Exponent 3 mit 2 multipliziert. Rechts wird der Exponent 3 quadriert.'),
    'assoc_mul_cross': Lesson(
        'Kreuzprodukt von Vektoren',
        'Das Kreuzprodukt verknüpft zwei Vektoren im dreidimensionalen Raum zu einem Vektor. Trotz des Namens Produkt ist es im Allgemeinen nicht assoziativ.',
        r'(\vec a\times\vec b)\times\vec c=(\vec a\cdot\vec c)\vec b-(\vec b\cdot\vec c)\vec a',
        '(a × b) × c = (a · c)b − (b · c)a für dreidimensionale Vektoren',
        'Vergleiche die Klammerungen der Einheitsvektoren der x-, y- und nochmals y-Achse in einem rechtshändigen Koordinatensystem.',
        r'\begin{aligned}(\vec e_x\times\vec e_y)\times\vec e_y&=\vec e_z\times\vec e_y=-\vec e_x\\\vec e_x\times(\vec e_y\times\vec e_y)&=\vec e_x\times\vec 0=\vec 0\end{aligned}',
        '(eₓ × eᵧ) × eᵧ = e_z × eᵧ = −eₓ,  eₓ × (eᵧ × eᵧ) = eₓ × 0 = 0',
        'Rechts ergibt das Kreuzprodukt der beiden identischen Vektoren sofort den Nullvektor. Links erhält man den Einheitsvektor in negativer x-Richtung.'),
    'assoc_mul_float': Lesson(
        'Gleitkommamultiplikation in Python',
        'Bei binären Gleitkommazahlen können bereits die eingegebenen Dezimalzahlen gerundet sein. Auch jedes Teilprodukt wird auf eine darstellbare Zahl gerundet. Hier bezeichnet fl diese Rundung im Format binary64.',
        r'a\star b=\operatorname{fl}(ab),\qquad (a\star b)\star c\ne a\star(b\star c)\ \text{ist möglich}',
        'a ⋆ b = fl(a · b). Dabei können (a ⋆ b) ⋆ c und a ⋆ (b ⋆ c) verschieden sein.',
        'Welche Werte zeigt Python für die zwei Klammerungen von 0.1 * 0.2 * 0.3 mit üblichen binary64-Floats?',
        r'\begin{aligned}(0{,}1\star0{,}2)\star0{,}3&\approx0{,}006000000000000001\\0{,}1\star(0{,}2\star0{,}3)&\approx0{,}006\end{aligned}',
        '(0.1 * 0.2) * 0.3 ergibt 0.006000000000000001,  0.1 * (0.2 * 0.3) ergibt 0.006',
        'Bei exakter Dezimalrechnung ist der Wert in beiden Fällen 6/1 000. Der kleine Unterschied in der Python-Ausgabe entsteht durch die begrenzte Genauigkeit der binären Darstellung.'),
}

TABLES = {
    ROOT: (
        ('Klammerung', 'Erster Schritt', 'Zweiter Schritt'),
        ('(7 · 4) · 25', '7 · 4 = 28', '28 · 25 = 700'),
        ('7 · (4 · 25)', '4 · 25 = 100', '7 · 100 = 700')),
    'assoc_mul_tree': (
        ('Klammerung', 'Erster Knoten', 'Oberster Knoten'),
        ('(2 · 3) · 4', '2 · 3 = 6', '6 · 4 = 24'),
        ('2 · (3 · 4)', '3 · 4 = 12', '2 · 12 = 24')),
    'assoc_mul_blocks': (
        ('Zählweise', 'Teilprodukt', 'Gesamtzahl'),
        ('Beutel in beiden Kartons', '2 · 3 = 6 Beutel', '6 · 4 = 24'),
        ('Kugeln pro Karton', '3 · 4 = 12 Kugeln', '2 · 12 = 24')),
    'assoc_mul_four': (
        ('Klammerung', 'Nach dem ersten Schritt', 'Letzter Schritt'),
        ('((2 · 3) · 4) · 5', '(6 · 4) · 5', '24 · 5 = 120'),
        ('(2 · (3 · 4)) · 5', '(2 · 12) · 5', '24 · 5 = 120'),
        ('(2 · 3) · (4 · 5)', '6 · (4 · 5)', '6 · 20 = 120'),
        ('2 · ((3 · 4) · 5)', '2 · (12 · 5)', '2 · 60 = 120'),
        ('2 · (3 · (4 · 5))', '2 · (3 · 20)', '2 · 60 = 120')),
    'assoc_mul_swap': (
        ('Umformung', 'Gesetz'),
        ('(25 · 13) · 4 → 25 · (13 · 4)', 'Assoziativgesetz'),
        ('25 · (13 · 4) → 25 · (4 · 13)', 'Kommutativgesetz'),
        ('25 · (4 · 13) → (25 · 4) · 13', 'Assoziativgesetz')),
    'assoc_mul_matrix': (
        ('Matrix', 'Zeile 1', 'Zeile 2'),
        ('A', '(1, 1)', '(0, 1)'), ('B', '(2, 0)', '(0, 3)'),
        ('C', '(1, 0)', '(1, 1)'), ('AB', '(2, 3)', '(0, 3)'),
        ('BC', '(2, 0)', '(3, 3)'), ('ABC', '(5, 3)', '(3, 3)')),
    'assoc_mul_cost': (
        ('Rechenweg', 'Zwischenmatrix', 'Schritt 1', 'Schritt 2', 'Gesamt'),
        ('(AB)C', '10 × 20', '400', '600', '1 000'),
        ('A(BC)', '2 × 3', '120', '60', '180')),
    'assoc_mul_and': (
        ('a', 'b', 'c', '(a ∧ b) ∧ c', 'a ∧ (b ∧ c)'),
        *((str(a), str(b), str(c), str((a & b) & c), str(a & (b & c)))
          for a in range(2) for b in range(2) for c in range(2))),
    'assoc_mul_float': (
        ('Python-Ausdruck', 'Teilprodukt', 'Ergebnis'),
        ('(0.1 * 0.2) * 0.3', '0.020000000000000004', '0.006000000000000001'),
        ('0.1 * (0.2 * 0.3)', '0.06', '0.006')),
}


def _trees():
    parts = []
    for center, side, subtotal, label in (
            (120, -1, 6, '(2 · 3) · 4'), (360, 1, 12, '2 · (3 · 4)')):
        mid = center + side*36
        outer = center + side*72
        single = center - side*72
        parts.append(f'<path d="M{outer} 138L{mid} 82L{center} 138 '
                     f'M{mid} 82L{center} 25L{single} 138" fill="none" '
                     'stroke="currentColor" stroke-width="1.7"/>')
        for x, y, value in ((center,25,24), (mid,82,subtotal),
                            (center-72,138,2), (center,138,3), (center+72,138,4)):
            highlight = ' class="curve"' if y == 82 else ''
            parts.append(f'<circle cx="{x}" cy="{y}" r="17"{highlight}/>'
                         f'<text x="{x}" y="{y+5}" class="node-label">{value}</text>')
        parts.append(f'<text x="{center}" y="182">{label}</text>')
    return ''.join(parts)


def _blocks():
    parts = []
    for i, cx in enumerate((125, 355), 1):
        parts.append(f'<text x="{cx}" y="20">Karton {i}</text>')
        parts.append(f'<rect x="{cx-93}" y="31" width="186" height="123" rx="8" '
                     'stroke="currentColor" fill="none" stroke-width="1.5"/>')
        for row in range(3):
            y = 55 + row*37
            parts.append(f'<rect x="{cx-76}" y="{y-14}" width="152" height="28" '
                         'rx="14" class="line" fill="none" stroke-width="1.4"/>')
            for j in range(4):
                parts.append(f'<circle cx="{cx-51+34*j}" cy="{y}" r="8" class="curve"/>')
        parts.append(f'<text x="{cx}" y="178">3 Beutel mit je 4 Kugeln</text>')
    return ''.join(parts)


def _cost():
    parts = ['<text x="240" y="21">Anzahl der Zahlenmultiplikationen</text>']
    for i, (name, _, first, second, total) in enumerate(TABLES['assoc_mul_cost'][1:]):
        y = 43+53*i
        w1, w2 = int(first)*0.32, int(second)*0.32
        parts.append(f'<text x="39" y="{y+19}">{name}</text>')
        parts.append(f'<rect x="79" y="{y}" width="{w1}" height="28" class="curve"/>')
        parts.append(f'<rect x="{79+w1}" y="{y}" width="{w2}" height="28"/>')
        parts.append(f'<text x="{79+w1+w2+34}" y="{y+19}">{total}</text>')
    parts.append('<rect x="82" y="153" width="15" height="15" class="curve"/>'
                 '<text x="160" y="166">Erster Schritt</text>'
                 '<rect x="256" y="153" width="15" height="15"/>'
                 '<text x="341" y="166">Zweiter Schritt</text>')
    return ''.join(parts)


FIGURES = {
    'assoc_mul_tree': ('Zwei Rechenbäume mit den Teilprodukten 6 und 12', _trees),
    'assoc_mul_blocks': ('Zwei Kartons mit je drei Beuteln zu je vier Kugeln', _blocks),
    'assoc_mul_cost': ('1 000 Multiplikationen für (AB)C und 180 für A(BC)', _cost),
}


def _table(key):
    parts = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(TABLES[key]):
        parts.append('<tr>')
        for j, text in enumerate(row):
            tag = 'th' if i == 0 or j == 0 else 'td'
            parts.append(f'<{tag}>{escape(text)}</{tag}>')
        parts.append('</tr>')
    return ''.join(parts) + '</table></div>'


def _figure(key):
    title, draw = FIGURES[key]
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'viewBox="0 0 480 190" role="img" aria-labelledby="figure-title" class="plots">'
            '<title id="figure-title">' + escape(title) + '</title>'
            '<g fill="currentColor" font-size="15" text-anchor="middle">' +
            draw() + '</g></svg></div>')


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def multiplication_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if key in FIGURES and mathjax:
        parts.append(_figure(key))
    if key in TABLES and key != ROOT:
        parts.append(_table(key))
    parts.append('<p class="note">' + escape(page.explanation) + '</p>')
    if key == ROOT:
        parts.append(_table(key))
    children = tuple(BRANCHES) if key == ROOT else BRANCHES.get(key, ())
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[k].title) + '</li>' for k in children) + '</ul>')
    return ''.join(parts)


def multiplication_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = multiplication_body(key, bool(scripts))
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
.plots {{ width:100%; min-width:410px; max-width:600px; display:block; margin:auto; }}
.curve {{ fill:{accent}; }}
.node-label {{ fill:{bg}; font-weight:bold; }}
.line {{ stroke:{accent}; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
