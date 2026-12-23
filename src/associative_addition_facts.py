"""Stage 821 – Assoziativgesetz der Addition in MathJax und im QTextBrowser."""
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


ROOT = 'law_associative_add'
BRANCHES = {
    'assoc_add_basics': ('assoc_add_steps', 'assoc_add_tree', 'assoc_add_line',
                         'assoc_add_four', 'assoc_add_many'),
    'assoc_add_numbers': ('assoc_add_natural', 'assoc_add_integer', 'assoc_add_fraction',
                          'assoc_add_decimal', 'assoc_add_real', 'assoc_add_complex'),
    'assoc_add_strategy': ('assoc_add_round', 'assoc_add_inverse', 'assoc_add_minus',
                           'assoc_add_pairs', 'assoc_add_swap'),
    'assoc_add_algebra': ('assoc_add_variable', 'assoc_add_like', 'assoc_add_polynomial',
                          'assoc_add_functions', 'assoc_add_sigma'),
    'assoc_add_examples': ('assoc_add_vector', 'assoc_add_matrix', 'assoc_add_clock',
                           'assoc_add_modulo', 'assoc_add_xor'),
    'assoc_add_limits': ('assoc_add_subtract', 'assoc_add_sign', 'assoc_add_mixed',
                         'assoc_add_rounding', 'assoc_add_float'),
}

PAGES = {
    ROOT: Lesson(
        'Assoziativgesetz Addition',
        'Das Assoziativgesetz der Addition heißt auch Verbindungsgesetz. Bei drei reellen Summanden darf man wählen, welche zwei benachbarten Zahlen man zuerst addiert. Die Reihenfolge der Summanden bleibt gleich.',
        r'(a+b)+c=a+(b+c),\qquad a,b,c\in\mathbb R',
        '(a + b) + c = a + (b + c) für reelle Zahlen a, b und c',
        'Wie viel ist 4 + 8 + 2, wenn man zuerst links oder zuerst rechts rechnet?',
        r'\begin{aligned}(4+8)+2&=12+2=14\\4+(8+2)&=4+10=14\end{aligned}',
        '(4 + 8) + 2 = 12 + 2 = 14,  4 + (8 + 2) = 4 + 10 = 14',
        'Die Zwischensummen 12 und 10 sind verschieden. Beide Wege ergeben 14. Rechts kann man mit einem vollen Zehner weiterrechnen.'),

    'assoc_add_basics': Lesson(
        'Grundlagen und Klammern',
        'Eine Klammer fasst einen Teil der Summe zu einer Recheneinheit zusammen. Bei einer reinen Summe aus drei Zahlen sind genau zwei vollständige Klammerungen möglich.',
        r'\underbrace{(a+b)}_{\text{zuerst}}+c=a+\underbrace{(b+c)}_{\text{zuerst}}',
        '(a + b) + c = a + (b + c). Zuerst wird die Klammer berechnet.',
        'Welche Zwischensummen entstehen bei 5 + 3 + 7?',
        r'(5+3)+7=8+7=15,\qquad 5+(3+7)=5+10=15',
        '(5 + 3) + 7 = 8 + 7 = 15,  5 + (3 + 7) = 5 + 10 = 15',
        'Die Zahlen stehen in beiden Ausdrücken von links nach rechts als 5, 3 und 7. Nur die erste Teilrechnung ändert sich.'),
    'assoc_add_steps': Lesson(
        'Zwischensummen bilden',
        'Eine Zwischensumme ersetzt zwei benachbarte Summanden durch ihren gemeinsamen Wert. Für die linke Klammerung nennt man diesen Wert s, für die rechte t.',
        r's=a+b,\quad t=b+c,\qquad s+c=a+t',
        's = a + b,  t = b + c,  s + c = a + t',
        'Berechne 16 + 9 + 1 über beide Zwischensummen.',
        r's=25,\quad t=10,\qquad 25+1=16+10=26',
        's = 25,  t = 10,  25 + 1 = 16 + 10 = 26',
        'Bei s fehlt noch die 1, bei t fehlt noch die 16. Würde man s und t direkt addieren, zählte die 9 doppelt.'),
    'assoc_add_tree': Lesson(
        'Rechenbäume',
        'Ein Rechenbaum zeigt, wie die Teilergebnisse zusammenhängen. Unten stehen die Summanden. Jeder darüberliegende Rechenknoten addiert die Werte der beiden verbundenen Knoten.',
        r'L=(a+b)+c,\qquad R=a+(b+c),\qquad L=R',
        'L = (a + b) + c,  R = a + (b + c),  L = R',
        'Welche Knoten unterscheiden sich in den beiden Rechenbäumen für 2 + 3 + 5?',
        r'(2+3)+5=5+5=10,\qquad 2+(3+5)=2+8=10',
        '(2 + 3) + 5 = 5 + 5 = 10,  2 + (3 + 5) = 2 + 8 = 10',
        'Links entsteht zuerst die 5 aus 2 und 3. Rechts entsteht zuerst die 8 aus 3 und 5. Die obersten Knoten tragen beide den Wert 10.'),
    'assoc_add_line': Lesson(
        'Zahlenstrahl',
        'Auf dem Zahlenstrahl entspricht eine positive Addition einem Schritt nach rechts. Zwei aufeinanderfolgende Schritte dürfen zu einem Schritt mit ihrer Gesamtlänge zusammengefasst werden.',
        r'(x+s)+t=x+(s+t),\qquad s,t\ge0',
        '(x + s) + t = x + (s + t) für s, t ≥ 0',
        'Starte bei 2. Wo landest du nach drei und anschließend vier Schritten nach rechts?',
        r'(2+3)+4=5+4=9,\qquad 2+(3+4)=2+7=9',
        '(2 + 3) + 4 = 5 + 4 = 9,  2 + (3 + 4) = 2 + 7 = 9',
        'Der Weg über 5 und der direkte Sprung um 7 haben denselben Anfangs- und Endpunkt.'),
    'assoc_add_four': Lesson(
        'Vier Summanden',
        'Für vier Summanden in fester Reihenfolge gibt es fünf vollständige Klammerungen. Durch wiederholtes Anwenden des Assoziativgesetzes kann man jede davon in die anderen überführen.',
        r'((a+b)+c)+d=(a+b)+(c+d)=a+(b+(c+d))',
        '((a + b) + c) + d = (a + b) + (c + d) = a + (b + (c + d))',
        'Welches Ergebnis liefern die fünf Klammerungen von 1 + 2 + 3 + 4?',
        r'(1+2)+(3+4)=3+7=10',
        '(1 + 2) + (3 + 4) = 3 + 7 = 10',
        'Die Tabelle enthält alle fünf Varianten. In jeder Zeile kommen die Ziffern 1, 2, 3 und 4 genau einmal in dieser Reihenfolge vor.'),
    'assoc_add_many': Lesson(
        'Beliebig viele Summanden',
        'Jede endliche Summe lässt sich an einer beliebigen Stelle in zwei aufeinanderfolgende Teilsummen zerlegen. Durch weiteres Umklammern kann man auch innerhalb der beiden Blöcke frei gruppieren.',
        r'a_1+\cdots+a_n=(a_1+\cdots+a_k)+(a_{k+1}+\cdots+a_n),\quad 1\le k<n',
        'a₁ + … + aₙ = (a₁ + … + aₖ) + (aₖ₊₁ + … + aₙ) für 1 ≤ k < n',
        'Teile die Summe der Zahlen von 1 bis 6 nach dem dritten Summanden.',
        r'(1+2+3)+(4+5+6)=6+15=21',
        '(1 + 2 + 3) + (4 + 5 + 6) = 6 + 15 = 21',
        'Bei jedem Umklammern kann ein ganzer Block die Rolle eines einzigen Summanden übernehmen. So reicht das Gesetz für drei Summanden auch für längere endliche Summen.'),

    'assoc_add_numbers': Lesson(
        'Zahlenbereiche',
        'Die exakte Addition ist bei natürlichen, ganzen, rationalen, reellen und komplexen Zahlen assoziativ. In jedem dieser Bereiche gilt dieselbe Regel für alle drei Summanden.',
        r'(a+b)+c=a+(b+c),\qquad a,b,c\in M,\quad M\in\{\mathbb N,\mathbb Z,\mathbb Q,\mathbb R,\mathbb C\}',
        '(a + b) + c = a + (b + c) für a, b, c aus demselben Zahlenbereich ℕ, ℤ, ℚ, ℝ oder ℂ',
        'Wie addiert man die ganze Zahl −2, den Bruch 1/2 und die Dezimalzahl 1,5?',
        r'\left(-2+\frac12\right)+1{,}5=-2+\left(\frac12+1{,}5\right)=-2+2=0',
        '(−2 + 1/2) + 1,5 = −2 + (1/2 + 1,5) = −2 + 2 = 0',
        'Alle drei Werte sind rationale Zahlen. Die unterschiedliche Schreibweise steht dem Umklammern nicht im Weg.'),
    'assoc_add_natural': Lesson(
        'Natürliche Zahlen',
        'Bei natürlichen Zahlen kann man die Addition als Zusammenzählen getrennter Gruppen verstehen. Die Wahl der ersten beiden Gruppen verändert die Gesamtanzahl nicht.',
        r'(a+b)+c=a+(b+c),\quad a,b,c\in\mathbb N',
        '(a + b) + c = a + (b + c) für natürliche Zahlen a, b, c',
        'Drei Schachteln enthalten 12, 8 und 7 Stifte. Wie viele Stifte sind es insgesamt?',
        r'(12+8)+7=20+7=27,\qquad 12+(8+7)=12+15=27',
        '(12 + 8) + 7 = 20 + 7 = 27,  12 + (8 + 7) = 12 + 15 = 27',
        'Wer die ersten beiden Schachteln zusammenzählt, kann mit der runden Zwischensumme 20 weiterrechnen.'),
    'assoc_add_integer': Lesson(
        'Ganze Zahlen mit Vorzeichen',
        'Bei einer Summe ganzer Zahlen gehört das Vorzeichen zum jeweiligen Summanden. Beim Verschieben einer Additionsklammer bleiben sämtliche Vorzeichen erhalten.',
        r'(a+(-b))+c=a+((-b)+c)',
        '(a + (−b)) + c = a + ((−b) + c)',
        'Die Temperatur beträgt 6 °C, sinkt um 9 Grad und steigt dann um 4 Grad. Wie hoch ist sie am Ende?',
        r'(6+(-9))+4=-3+4=1,\quad 6+((-9)+4)=6+(-5)=1',
        '(6 + (−9)) + 4 = −3 + 4 = 1,  6 + ((−9) + 4) = 6 + (−5) = 1',
        'Links berechnet man zuerst die Temperatur nach dem Absinken. Rechts fasst man beide Änderungen zu −5 Grad zusammen. Am Ende sind es 1 °C.'),
    'assoc_add_fraction': Lesson(
        'Brüche',
        'Bei Brüchen kann man die Klammer so setzen, dass zuerst zwei Summanden mit gleichem Nenner addiert werden. Auf einem gemeinsamen Nenner folgt das Gesetz unmittelbar aus der Addition der Zähler.',
        r'\left(\frac ad+\frac bd\right)+\frac cd=\frac{(a+b)+c}{d}=\frac{a+(b+c)}d,\qquad d\ne0',
        '(a/d + b/d) + c/d = ((a + b) + c)/d = (a + (b + c))/d für d ≠ 0',
        'Welche zwei Brüche in 1/3 + 1/4 + 3/4 ergeben zuerst eine ganze Zahl?',
        r'\left(\frac13+\frac14\right)+\frac34=\frac7{12}+\frac9{12}=\frac43=\frac13+\left(\frac14+\frac34\right)',
        '(1/3 + 1/4) + 3/4 = 7/12 + 9/12 = 4/3 = 1/3 + (1/4 + 3/4)',
        'Die rechte Klammer ergibt 1. So kann man direkt 1 + 1/3 berechnen und spart sich das Erweitern auf Zwölftel.'),
    'assoc_add_decimal': Lesson(
        'Endliche Dezimalzahlen',
        'Endliche Dezimalzahlen lassen sich durch eine gemeinsame Zehnerpotenz als gleichnamige Brüche darstellen. Die exakte Summe bleibt daher beim Umklammern gleich.',
        r'\left(\frac a{100}+\frac b{100}\right)+\frac c{100}=\frac{a+(b+c)}{100}',
        '(a/100 + b/100) + c/100 = (a + (b + c))/100',
        'Ein Einkauf umfasst Beträge von 2,35 €, 1,65 € und 0,80 €. Welche Zwischensumme ist besonders einfach?',
        r'(2{,}35+1{,}65)+0{,}80=4{,}00+0{,}80=2{,}35+2{,}45=4{,}80',
        '(2,35 + 1,65) + 0,80 = 4,00 + 0,80 = 2,35 + 2,45 = 4,80',
        'Die ersten beiden Beträge ergeben genau 4 €. Die Probe mit ganzen Cent liefert 235 + 165 + 80 = 480 Cent.'),
    'assoc_add_real': Lesson(
        'Reelle Zahlen und Wurzeln',
        'Auch irrationale Summanden lassen sich exakt umklammern. Mit einer passenden Klammer können sich entgegengesetzte Wurzelwerte aufheben, ohne dass man sie runden muss.',
        r'(a+\sqrt b)+(-\sqrt b)=a+(\sqrt b-\sqrt b)=a,\quad b\ge0',
        '(a + √b) + (−√b) = a + (√b − √b) = a für b ≥ 0',
        'Bestimme den exakten Wert von (7 + √2) + (−√2).',
        r'(7+\sqrt2)+(-\sqrt2)=7+(\sqrt2-\sqrt2)=7+0=7',
        '(7 + √2) + (−√2) = 7 + (√2 − √2) = 7 + 0 = 7',
        'Die beiden Wurzeln heben sich exakt auf. Ein Dezimalwert für √2 ist dafür überflüssig.'),
    'assoc_add_complex': Lesson(
        'Komplexe Zahlen',
        'Komplexe Zahlen werden durch getrenntes Addieren der Realteile und der Imaginärteile addiert. Weil die reelle Addition in beiden Komponenten assoziativ ist, gilt das Gesetz auch für komplexe Zahlen.',
        r'(z_1+z_2)+z_3=z_1+(z_2+z_3),\quad z_j=x_j+i y_j,\quad i^2=-1',
        '(z₁ + z₂) + z₃ = z₁ + (z₂ + z₃) mit zⱼ = xⱼ + i · yⱼ und i² = −1',
        'Addiere die Zahlen 1 + 2i, 3 − i und −2 + 4i in dieser Reihenfolge.',
        r'(4+i)+(-2+4i)=(1+2i)+(1+3i)=2+5i',
        '(4 + i) + (−2 + 4i) = (1 + 2i) + (1 + 3i) = 2 + 5i',
        'Links entsteht zuerst 4 + i, rechts 1 + 3i. Der Realteil ist in beiden Fällen 2, der Imaginärteil 5.'),

    'assoc_add_strategy': Lesson(
        'Geschickt rechnen',
        'Beim Kopfrechnen sucht man benachbarte Summanden, die zusammen eine einfache Zwischensumme ergeben. Die Klammer legt fest, welches Paar man zuerst berechnet.',
        r'(a+b)+c=a+\underbrace{(b+c)}_{\text{günstiges Paar}}',
        '(a + b) + c = a + (b + c), wenn man b und c zuerst addieren möchte.',
        'Welche Klammer erleichtert die Rechnung 57 + 18 + 82?',
        r'(57+18)+82=57+(18+82)=57+100=157',
        '(57 + 18) + 82 = 57 + (18 + 82) = 57 + 100 = 157',
        'Die benachbarten Zahlen 18 und 82 ergänzen sich zu 100. Dafür muss keine Zahl ihren Platz wechseln.'),
    'assoc_add_round': Lesson(
        'Zehner und Hunderter ergänzen',
        'Zwei Zahlen ergänzen sich zu einem Zielwert T, wenn ihre Summe genau T beträgt. Mit einem runden Zielwert wird die restliche Addition oft leichter.',
        r'(a+b)+(T-b)=a+\bigl(b+(T-b)\bigr)=a+T',
        '(a + b) + (T − b) = a + (b + (T − b)) = a + T',
        'Nutze bei 468 + 37 + 63 den Zielwert 100.',
        r'468+(37+63)=468+100=568',
        '468 + (37 + 63) = 468 + 100 = 568',
        'Der Ergänzungspartner von 37 ist 100 − 37 = 63. Beide stehen bereits nebeneinander.'),
    'assoc_add_inverse': Lesson(
        'Gegenzahlen und Null',
        'Eine Zahl und ihre Gegenzahl ergeben null. Die Null ist das neutrale Element der Addition, denn ihre Addition lässt jeden Wert unverändert.',
        r'(a+b)+(-b)=a+(b+(-b))=a+0=a',
        '(a + b) + (−b) = a + (b + (−b)) = a + 0 = a',
        'Wie wirkt sich eine Gutschrift von 27 € mit anschließender vollständiger Rückbuchung auf einen Stand von 85 € aus?',
        r'(85+27)+(-27)=85+(27+(-27))=85',
        '(85 + 27) + (−27) = 85 + (27 + (−27)) = 85',
        'Die beiden Änderungen ergeben zusammen null. Der Endstand beträgt wieder 85 €.'),
    'assoc_add_minus': Lesson(
        'Subtraktion als Addition',
        'Eine Differenz lässt sich als Addition einer Gegenzahl darstellen. Bei einer Folge von Abzügen kann man so die negativen Summanden gemeinsam einklammern.',
        r'(a-b)-c=a+((-b)+(-c))=a-(b+c)',
        '(a − b) − c = a + ((−b) + (−c)) = a − (b + c)',
        'Von 120 Punkten werden zuerst 17 und danach 13 abgezogen. Wie viele bleiben?',
        r'(120-17)-13=120+((-17)+(-13))=120-30=90',
        '(120 − 17) − 13 = 120 + ((−17) + (−13)) = 120 − 30 = 90',
        'Die Abzüge werden addiert und gemeinsam abgezogen. Die Klammer nach dem äußeren Minus enthält daher ein Plus.'),
    'assoc_add_pairs': Lesson(
        'Teilsummen und Blöcke',
        'Eine längere Summe kann man in benachbarte Blöcke aufteilen. Jeder Block liefert eine Teilsumme. Danach addiert man die Teilsummen.',
        r'((a+b)+c)+d=(a+b)+(c+d)',
        '((a + b) + c) + d = (a + b) + (c + d)',
        'Vier Wegabschnitte sind 15 m, 35 m, 28 m und 22 m lang. Wie lang ist der gesamte Weg?',
        r'\bigl((15+35)+(28+22)\bigr)\,\mathrm{m}=(50+50)\,\mathrm{m}=100\,\mathrm{m}',
        '((15 + 35) + (28 + 22)) m = (50 + 50) m = 100 m',
        'Die ersten beiden Abschnitte bilden einen 50-m-Block, die letzten beiden einen zweiten. Alle vier Abschnitte bleiben in der ursprünglichen Reihenfolge.'),
    'assoc_add_swap': Lesson(
        'Umklammern und Vertauschen',
        'Das Assoziativgesetz ändert die Gruppierung. Um zwei Summanden zu vertauschen, braucht man zusätzlich das Kommutativgesetz. Zusammen helfen die Regeln, auch getrennte Summanden zu einem Paar zu verbinden.',
        r'(a+b)+c=a+(b+c)=a+(c+b)=(a+c)+b',
        '(a + b) + c = a + (b + c) = a + (c + b) = (a + c) + b',
        'Wie bringt man in 28 + 19 + 72 die beiden Ergänzungspartner zusammen?',
        r'(28+19)+72=28+(19+72)=28+(72+19)=(28+72)+19=119',
        '(28 + 19) + 72 = 28 + (19 + 72) = 28 + (72 + 19) = (28 + 72) + 19 = 119',
        'Nur der Wechsel von 19 + 72 zu 72 + 19 vertauscht Summanden. Die beiden anderen Umformungen verschieben eine Klammer.'),

    'assoc_add_algebra': Lesson(
        'Terme und Summen',
        'Auch zusammengesetzte Terme können Summanden sein. Solange alle Teilterme definiert sind, darf man ihre Addition neu gruppieren. Der Inhalt jedes Summanden bleibt dabei erhalten.',
        r'\bigl(A(x)+B(x)\bigr)+C(x)=A(x)+\bigl(B(x)+C(x)\bigr)',
        '(A(x) + B(x)) + C(x) = A(x) + (B(x) + C(x))',
        'Fasse in (x² + 3x) + 2x die beiden linearen Terme zusammen.',
        r'(x^2+3x)+2x=x^2+(3x+2x)=x^2+5x',
        '(x² + 3x) + 2x = x² + (3x + 2x) = x² + 5x',
        'Das Umklammern bringt die beiden Vielfachen von x zusammen. Das anschließende Ausklammern von x folgt aus dem Distributivgesetz.'),
    'assoc_add_variable': Lesson(
        'Konstanten zusammenfassen',
        'Eine Konstante behält ihren Wert für jede Belegung der Variablen. Benachbarte konstante Summanden lassen sich deshalb schon vor dem Einsetzen zusammenrechnen.',
        r'(x+a)+b=x+(a+b)',
        '(x + a) + b = x + (a + b)',
        'Vereinfache (x + 14) + 6 und setze anschließend x = 9 ein.',
        r'(x+14)+6=x+(14+6)=x+20,\qquad 9+20=29',
        '(x + 14) + 6 = x + (14 + 6) = x + 20,  9 + 20 = 29',
        'Die ursprüngliche Form liefert mit x = 9 zuerst 23 und dann 29. Die vereinfachte Form spart eine Addition pro eingesetztem Wert.'),
    'assoc_add_like': Lesson(
        'Gleichartige Summanden',
        'Terme mit demselben Variablenteil können über ihre Vorfaktoren addiert werden. Für die Vorfaktoren gilt das Assoziativgesetz der Zahlenaddition.',
        r'(ax+bx)+cx=((a+b)+c)x=(a+(b+c))x',
        '(ax + bx) + cx = ((a + b) + c)x = (a + (b + c))x',
        'Fasse (7x + 3x) + 2x auf beiden Wegen zusammen.',
        r'(7x+3x)+2x=10x+2x=7x+5x=7x+(3x+2x)=12x',
        '(7x + 3x) + 2x = 10x + 2x = 7x + 5x = 7x + (3x + 2x) = 12x',
        'Links addiert man zuerst 7 und 3, rechts zuerst 3 und 2. Beide Wege ergeben den Vorfaktor 12.'),
    'assoc_add_polynomial': Lesson(
        'Polynome addieren',
        'Bei der Polynomaddition addiert man für jede Potenz von x die zugehörigen Koeffizienten. Eine fehlende Potenz hat den Koeffizienten null.',
        r'((P+Q)+R)_k=(p_k+q_k)+r_k=p_k+(q_k+r_k)',
        'Für den Koeffizienten von xᵏ gilt (pₖ + qₖ) + rₖ = pₖ + (qₖ + rₖ).',
        'Addiere P = x² + 2x, Q = 3x + 1 und R = −x² + 4.',
        r'\begin{aligned}(P+Q)+R&=(x^2+5x+1)+(-x^2+4)\\P+(Q+R)&=(x^2+2x)+(-x^2+3x+5)\\&=5x+5\end{aligned}',
        '(P + Q) + R = (x² + 5x + 1) + (−x² + 4) = P + (Q + R) = (x² + 2x) + (−x² + 3x + 5) = 5x + 5',
        'Die quadratischen Anteile heben sich auf. Der Koeffizient von x und das konstante Glied sind jeweils 5.'),
    'assoc_add_functions': Lesson(
        'Funktionen punktweise addieren',
        'Bei der punktweisen Addition berechnet man die Funktionswerte für dasselbe Argument x und addiert diese Werte. Das Assoziativgesetz gilt auf dem gemeinsamen Definitionsbereich.',
        r'((f+g)+h)(x)=(f(x)+g(x))+h(x)=f(x)+(g(x)+h(x))',
        '((f + g) + h)(x) = (f(x) + g(x)) + h(x) = f(x) + (g(x) + h(x))',
        'Seien f(x) = x², g(x) = 2x und h(x) = 1. Wie groß ist ihre Summe an der Stelle x = 3?',
        r'(9+6)+1=15+1=9+(6+1)=16',
        '(9 + 6) + 1 = 15 + 1 = 9 + (6 + 1) = 16',
        'Jede Funktion erhält dieselbe Eingabe 3. Bei einer Verkettung würde dagegen der Wert einer Funktion als Eingabe der nächsten dienen.'),
    'assoc_add_sigma': Lesson(
        'Summenzeichen und Teilsummen',
        'Das Summenzeichen Σ steht für die Summe der durch einen Index bezeichneten Terme. Bei einer endlichen Summe darf man hinter dem Index k trennen und die beiden Teilsummen getrennt ausrechnen.',
        r'\sum_{i=1}^{n}a_i=\sum_{i=1}^{k}a_i+\sum_{i=k+1}^{n}a_i,\qquad 1\le k<n',
        'Σ(i=1 bis n) aᵢ = Σ(i=1 bis k) aᵢ + Σ(i=k+1 bis n) aᵢ für 1 ≤ k < n',
        'Berechne die Summe der ersten fünf Quadratzahlen ab 1 und trenne nach dem dritten Glied.',
        r'\sum_{i=1}^{5}i^2=(1+4+9)+(16+25)=14+41=55',
        'Σ(i=1 bis 5) i² = (1 + 4 + 9) + (16 + 25) = 14 + 41 = 55',
        'Der zweite Block beginnt bei 4. So wird das Quadrat von 3 genau einmal gezählt.'),

    'assoc_add_examples': Lesson(
        'Weitere Anwendungen',
        'Das Verbindungsgesetz gilt auch für andere Additionen. Bei einer komponentenweisen Addition kann man es für jede einzelne Koordinate prüfen. Bei Restklassen rechnet man mit den Resten einer ganzzahligen Summe.',
        r'((u+v)+w)_j=(u_j+v_j)+w_j=u_j+(v_j+w_j)',
        'Für jede Komponente j gilt ((u + v) + w)ⱼ = (uⱼ + vⱼ) + wⱼ = uⱼ + (vⱼ + wⱼ).',
        'Drei Lieferungen enthalten jeweils rote und blaue Stifte. Addiere die Stückzahlen (2, 1), (3, 4) und (5, 2).',
        r'(5,5)+(5,2)=(2,1)+(8,6)=(10,7)',
        '(5, 5) + (5, 2) = (2, 1) + (8, 6) = (10, 7)',
        'Die erste Komponente zählt die zehn roten Stifte, die zweite die sieben blauen. Jede Farbe wird für sich addiert.'),
    'assoc_add_vector': Lesson(
        'Vektoraddition',
        'Vektoren gleicher Dimension werden komponentenweise addiert. Fasst man zwei aufeinanderfolgende Verschiebungen zu einer einzigen zusammen, bleibt der Endpunkt erhalten.',
        r'(\vec u+\vec v)+\vec w=\vec u+(\vec v+\vec w)',
        '(u + v) + w = u + (v + w) für Vektoren gleicher Dimension',
        'Gehe vom Ursprung aus um u = (2, 1), v = (1, 2) und w = (3, −1) weiter.',
        r'\begin{pmatrix}3\\3\end{pmatrix}+\begin{pmatrix}3\\-1\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}+\begin{pmatrix}4\\1\end{pmatrix}=\begin{pmatrix}6\\2\end{pmatrix}',
        '(3, 3) + (3, −1) = (2, 1) + (4, 1) = (6, 2)',
        'Links fasst man die ersten zwei Schritte zu (3, 3) zusammen, rechts die letzten zwei zu (4, 1). Beide Wege enden bei (6, 2).'),
    'assoc_add_matrix': Lesson(
        'Matrizenaddition',
        'Drei Matrizen gleicher Größe werden eintragsweise addiert. Wegen des Assoziativgesetzes für die einzelnen Einträge stimmen die beiden Ergebnismatrizen an jeder Position überein.',
        r'\bigl((A+B)+C\bigr)_{ij}=(a_{ij}+b_{ij})+c_{ij}=a_{ij}+(b_{ij}+c_{ij})',
        '((A + B) + C)ᵢⱼ = (aᵢⱼ + bᵢⱼ) + cᵢⱼ = aᵢⱼ + (bᵢⱼ + cᵢⱼ)',
        'Addiere die drei Matrizen A, B und C aus der Tabelle. Wie unterscheiden sich die Zwischensummen?',
        r'(A+B)+C=A+(B+C)=\begin{pmatrix}6&3\\4&8\end{pmatrix}',
        '(A + B) + C = A + (B + C) = [[6, 3], [4, 8]]',
        'Links oben ergibt sich (1 + 3) + 2 = 1 + (3 + 2) = 6. Für die übrigen Positionen geht man genauso vor.'),
    'assoc_add_clock': Lesson(
        'Uhrzeiten im 24-Stunden-System',
        'Bei ganzen Stunden auf einer 24-Stunden-Uhr beginnt die Zählung nach 23 wieder bei 0. Das Addieren läuft damit auf eine Rechnung mit Resten bei Division durch 24 hinaus.',
        r'a\oplus b=(a+b)\bmod 24,\quad (a\oplus b)\oplus c=a\oplus(b\oplus c)',
        'a ⊕ b = (a + b) mod 24,  (a ⊕ b) ⊕ c = a ⊕ (b ⊕ c)',
        'Ein Vorgang beginnt um 22 Uhr und dauert zunächst 5 Stunden, dann weitere 4 Stunden. Wie spät ist es am Ende?',
        r'(22\oplus5)\oplus4=3\oplus4=7,\quad 22\oplus(5\oplus4)=22\oplus9=7',
        '(22 ⊕ 5) ⊕ 4 = 3 ⊕ 4 = 7,  22 ⊕ (5 ⊕ 4) = 22 ⊕ 9 = 7',
        'Um 3 Uhr ist der erste Abschnitt abgeschlossen. Nach vier weiteren Stunden ist es 7 Uhr am Folgetag. Die Rechnung setzt gleich lange Stunden ohne Zeitumstellung voraus.'),
    'assoc_add_modulo': Lesson(
        'Addition modulo m',
        'Bei der Addition modulo einer positiven ganzen Zahl m wird der Rest der Summe verwendet. Das Entfernen ganzer Vielfacher von m aus einem Zwischenergebnis ändert den Endrest nicht.',
        r'((a+b)\bmod m+c)\bmod m=(a+b+c)\bmod m=(a+(b+c)\bmod m)\bmod m',
        '((a + b) mod m + c) mod m = (a + b + c) mod m = (a + (b + c) mod m) mod m',
        'Ein Zähler zeigt nur die letzten acht Bits einer nichtnegativen ganzen Zahl. Welcher Wert bleibt von 250 + 15 + 20?',
        r'(9+20)\bmod256=(250+35)\bmod256=285\bmod256=29',
        '(9 + 20) mod 256 = (250 + 35) mod 256 = 285 mod 256 = 29',
        'Nach den ersten beiden Summanden ist 265 erreicht. Die unteren acht Bits stellen 9 dar. Addiert man zuerst 15 und 20, erhält man am Ende denselben Rest 29.'),
    'assoc_add_xor': Lesson(
        'Bitweise Addition ohne Übertrag',
        'XOR addiert an jeder Bitposition modulo 2. Ein Übertrag zur nächsten Stelle entfällt. Weil die Addition modulo 2 assoziativ ist, darf man auch drei gleich lange Bitmuster beliebig klammern.',
        r'(a\oplus b)\oplus c=a\oplus(b\oplus c),\qquad a,b,c\in\{0,1\}',
        '(a ⊕ b) ⊕ c = a ⊕ (b ⊕ c) für einzelne Bits a, b und c',
        'Verknüpfe die drei Bitmuster 1010, 1100 und 0110 durch bitweises XOR.',
        r'\begin{aligned}(1010_2\oplus1100_2)\oplus0110_2&=0110_2\oplus0110_2=0000_2\\1010_2\oplus(1100_2\oplus0110_2)&=1010_2\oplus1010_2=0000_2\end{aligned}',
        '(1010 ⊕ 1100) ⊕ 0110 = 0110 ⊕ 0110 = 0000,  1010 ⊕ (1100 ⊕ 0110) = 1010 ⊕ 1010 = 0000',
        'An jeder Stelle ist die Zahl der Einsen gerade. In Python ergibt 0b1010 ^ 0b1100 ^ 0b0110 daher 0.'),

    'assoc_add_limits': Lesson(
        'Grenzen und Fehlerquellen',
        'Ob man Klammern verschieben darf, hängt von der jeweiligen Verknüpfung ab. Das Zeichen ⋆ steht hier für eine Rechenoperation auf einer Menge M. Für Assoziativität muss die Gleichheit für alle Tripel aus M gelten.',
        r'(a\star b)\star c=a\star(b\star c)\qquad\text{für alle }a,b,c\in M',
        '(a ⋆ b) ⋆ c = a ⋆ (b ⋆ c) für alle a, b, c aus M',
        'Gilt das Gesetz auch, wenn man statt der Summe jeweils den Mittelwert zweier Zahlen bildet?',
        r'a\star b=\frac{a+b}{2},\qquad (2\star6)\star10=7,\quad 2\star(6\star10)=5',
        'a ⋆ b = (a + b)/2,  (2 ⋆ 6) ⋆ 10 = 7,  2 ⋆ (6 ⋆ 10) = 5',
        'Der zuletzt einbezogene Wert zählt zur Hälfte. Die beiden früher verarbeiteten Zahlen zählen jeweils nur zu einem Viertel. Die Mittelwertbildung ist kommutativ, aber nicht assoziativ.'),
    'assoc_add_subtract': Lesson(
        'Subtraktion als Gegenbeispiel',
        'Die Subtraktion ist nicht assoziativ. Wird eine Differenz als Ganzes abgezogen, kehrt das äußere Minus die Vorzeichen beider Terme in der Klammer um.',
        r'(a-b)-c=a-b-c,\qquad a-(b-c)=a-b+c',
        '(a − b) − c = a − b − c,  a − (b − c) = a − b + c',
        'Berechne die beiden Klammerungen mit 12, 5 und 2.',
        r'(12-5)-2=7-2=5,\qquad 12-(5-2)=12-3=9',
        '(12 − 5) − 2 = 7 − 2 = 5,  12 − (5 − 2) = 12 − 3 = 9',
        'Im ersten Ausdruck wird die 2 abgezogen, im zweiten wirkt sie nach dem Auflösen der Klammer als +2.'),
    'assoc_add_sign': Lesson(
        'Plus- und Minusklammern',
        'Eine Plusklammer kann man ohne Änderung der Vorzeichen auflösen. Bei einer Minusklammer wechselt das Vorzeichen jedes Summanden in der Klammer.',
        r'a+(b-c)=a+b-c,\qquad a-(b+c)=a-b-c',
        'a + (b − c) = a + b − c,  a − (b + c) = a − b − c',
        'Wie muss man 20 − 7 + 3 schreiben, wenn die letzten beiden Zahlen in eine Klammer hinter dem Minus sollen?',
        r'20-7+3=20-(7-3)=16,\qquad 20-(7+3)=10',
        '20 − 7 + 3 = 20 − (7 − 3) = 16,  20 − (7 + 3) = 10',
        'Damit die 3 nach dem Auflösen positiv bleibt, muss sie innerhalb der Minusklammer ein Minus tragen.'),
    'assoc_add_mixed': Lesson(
        'Addition und Multiplikation mischen',
        'Das Assoziativgesetz der Addition verbindet Teilsummen. Greift eine Klammer in ein Produkt ein, muss man berücksichtigen, auf welche Summanden der Faktor wirkt.',
        r'(a+b)c=ac+bc,\qquad a+(bc)=a+bc',
        '(a + b) · c = a · c + b · c,  a + (b · c) = a + b · c',
        'Welchen Unterschied macht die Klammer bei 2 + 3 · 4?',
        r'(2+3)\cdot4=5\cdot4=20,\qquad 2+(3\cdot4)=2+12=14',
        '(2 + 3) · 4 = 5 · 4 = 20,  2 + (3 · 4) = 2 + 12 = 14',
        'Links wird die ganze Summe mit 4 multipliziert. Rechts wird nur die 3 mit 4 multipliziert. Ohne Klammer gilt Punktrechnung vor Strichrechnung.'),
    'assoc_add_rounding': Lesson(
        'Runden von Zwischensummen',
        'Wer nach jeder Addition auf ganze Zahlen rundet, verwendet eine neue Rechenoperation. Die Rundung kann bei verschiedenen Klammerungen unterschiedliche Anteile der Summe entfernen.',
        r'a\star b=\operatorname{rund}(a+b)',
        'a ⋆ b = rund(a + b) mit Rundung auf die nächste ganze Zahl',
        'Addiere die Zahlen 0,1 und 0,3 und anschließend 0,4 mit Rundung nach jedem Schritt. Welche Ergebnisse erhältst du?',
        r'(0{,}1\star0{,}3)\star0{,}4=0\star0{,}4=0,\quad 0{,}1\star(0{,}3\star0{,}4)=0{,}1\star1=1',
        '(0,1 ⋆ 0,3) ⋆ 0,4 = 0 ⋆ 0,4 = 0,  0,1 ⋆ (0,3 ⋆ 0,4) = 0,1 ⋆ 1 = 1',
        'Ohne Zwischenrundung beträgt die Summe 0,8. Wer erst das Endergebnis auf eine ganze Zahl rundet, erhält bei beiden Klammerungen 1.'),
    'assoc_add_float': Lesson(
        'Gleitkommaaddition in Python',
        'Bei binären Gleitkommazahlen ist die Genauigkeit begrenzt. Hier bezeichnet fl die Rundung auf die nächste darstellbare Zahl im Format binary64. Bei einem Gleichstand wird zur geraden letzten Stelle gerundet.',
        r'a\oplus b=\operatorname{fl}(a+b),\qquad (a\oplus b)\oplus c\ne a\oplus(b\oplus c)\ \text{ist möglich}',
        'a ⊕ b = fl(a + b). Dabei können (a ⊕ b) ⊕ c und a ⊕ (b ⊕ c) verschieden sein.',
        'Vergleiche die beiden Python-Ausdrücke für a = 1e16, b = −1e16 und c = 1.0.',
        r'\begin{aligned}(10^{16}\oplus(-10^{16}))\oplus1&=0\oplus1=1\\10^{16}\oplus((-10^{16})\oplus1)&=10^{16}\oplus(-10^{16})=0\end{aligned}',
        '(1e16 + (−1e16)) + 1.0 = 1.0,  1e16 + ((−1e16) + 1.0) = 0.0',
        'Nahe 10¹⁶ beträgt der Abstand benachbarter binary64-Zahlen 2. Im rechten Ausdruck geht die 1 bereits beim ersten Addieren durch Rundung verloren. Mit exakten ganzen Zahlen ergeben beide Wege 1.'),
}

TABLES = {
    ROOT: (
        ('Klammerung', 'Erster Schritt', 'Zweiter Schritt'),
        ('(4 + 8) + 2', '4 + 8 = 12', '12 + 2 = 14'),
        ('4 + (8 + 2)', '8 + 2 = 10', '4 + 10 = 14')),
    'assoc_add_tree': (
        ('Klammerung', 'Erster Knoten', 'Oberster Knoten'),
        ('(2 + 3) + 5', '2 + 3 = 5', '5 + 5 = 10'),
        ('2 + (3 + 5)', '3 + 5 = 8', '2 + 8 = 10')),
    'assoc_add_line': (
        ('Start', 'Schritte', 'Ziel'),
        ('2', '+3, dann +4', '9'), ('2', '+7', '9')),
    'assoc_add_four': (
        ('Klammerung', 'Nach der ersten Addition', 'Letzter Schritt'),
        ('((1 + 2) + 3) + 4', '(3 + 3) + 4', '6 + 4 = 10'),
        ('(1 + (2 + 3)) + 4', '(1 + 5) + 4', '6 + 4 = 10'),
        ('(1 + 2) + (3 + 4)', '3 + (3 + 4)', '3 + 7 = 10'),
        ('1 + ((2 + 3) + 4)', '1 + (5 + 4)', '1 + 9 = 10'),
        ('1 + (2 + (3 + 4))', '1 + (2 + 7)', '1 + 9 = 10')),
    'assoc_add_swap': (
        ('Umformung', 'Verwendetes Gesetz'),
        ('(28 + 19) + 72 → 28 + (19 + 72)', 'Assoziativgesetz'),
        ('28 + (19 + 72) → 28 + (72 + 19)', 'Kommutativgesetz'),
        ('28 + (72 + 19) → (28 + 72) + 19', 'Assoziativgesetz')),
    'assoc_add_polynomial': (
        ('Polynom', 'x²', 'x', 'Konstante'),
        ('P', '1', '2', '0'), ('Q', '0', '3', '1'), ('R', '−1', '0', '4'),
        ('P + Q', '1', '5', '1'), ('Q + R', '−1', '3', '5'),
        ('P + Q + R', '0', '5', '5')),
    'assoc_add_vector': (
        ('Rechenweg', 'Erster Schritt', 'Zweiter Schritt', 'Endpunkt'),
        ('(u + v) + w', '(3, 3)', '(3, −1)', '(6, 2)'),
        ('u + (v + w)', '(2, 1)', '(4, 1)', '(6, 2)')),
    'assoc_add_matrix': (
        ('Matrix', 'Zeile 1', 'Zeile 2'),
        ('A', '(1, 2)', '(0, 3)'), ('B', '(3, −1)', '(5, 1)'),
        ('C', '(2, 2)', '(−1, 4)'), ('A + B', '(4, 1)', '(5, 4)'),
        ('B + C', '(5, 1)', '(4, 5)'), ('A + B + C', '(6, 3)', '(4, 8)')),
    'assoc_add_xor': (
        ('a', 'b', 'c', '(a ⊕ b) ⊕ c', 'a ⊕ (b ⊕ c)'),
        *((str(a), str(b), str(c), str((a ^ b) ^ c), str(a ^ (b ^ c)))
          for a in range(2) for b in range(2) for c in range(2))),
    'assoc_add_float': (
        ('Python-Ausdruck', 'Zwischensumme', 'Ergebnis'),
        ('(1e16 + (-1e16)) + 1.0', '0.0', '1.0'),
        ('1e16 + ((-1e16) + 1.0)', '-1e16', '0.0')),
}


def _trees():
    parts = []
    for center, side, subtotal, label in (
            (120, -1, 5, '(2 + 3) + 5'), (360, 1, 8, '2 + (3 + 5)')):
        mid = center + side*36
        outer = center + side*72
        single = center - side*72
        parts.append(f'<path d="M{outer} 138L{mid} 82L{center} 138 '
                     f'M{mid} 82L{center} 25L{single} 138" fill="none" '
                     'stroke="currentColor" stroke-width="1.7"/>')
        for x, y, value in ((center,25,10), (mid,82,subtotal),
                            (center-72,138,2), (center,138,3), (center+72,138,5)):
            highlight = ' class="curve"' if y == 82 else ''
            parts.append(f'<circle cx="{x}" cy="{y}" r="17"{highlight}/>'
                         f'<text x="{x}" y="{y+5}" class="node-label">{value}</text>')
        parts.append(f'<text x="{center}" y="182">{label}</text>')
    return ''.join(parts)


def _line():
    parts = []
    for y, steps in ((59, ((2, 5), (5, 9))), (151, ((2, 9),))):
        parts.append(f'<path d="M21 {y}H457m-7 -4l7 4 -7 4" stroke="currentColor" fill="none"/>')
        for k in range(10):
            x = 30 + 44*k
            parts.append(f'<path d="M{x} {y-4}v8" stroke="currentColor"/>')
            parts.append(f'<text x="{x}" y="{y+21}">{k}</text>')
        for a,b in steps:
            start,end = 30+44*a,30+44*b
            mid = (start+end)//2
            parts.append(f'<path d="M{start} {y-5} Q{mid} {y-55} {end} {y-5} '
                         f'm-9 0h9v-9" class="line" stroke-width="2.5" fill="none"/>')
            parts.append(f'<text x="{mid}" y="{y-36}">+{b-a}</text>')
        for px in (118,426):
            parts.append(f'<circle cx="{px}" cy="{y}" r="4" class="curve"/>')
    return ''.join(parts)


def _vectors():
    # Beide Koordinatensysteme verwenden 30 Pixel pro Einheit.
    parts = []
    for x0, dx, dy, title in ((28,3,3,'(u + v) + w'), (268,2,1,'u + (v + w)')):
        x1, y1 = x0+30*dx, 145-30*dy
        x2, y2 = x0+180, 85
        parts.append(f'<path d="M{x0} 27V145h201" stroke="currentColor" fill="none"/>')
        parts.append(f'<path d="M{x0} 145L{x1} {y1}L{x2} {y2}" '
                     'stroke-width="2.5" class="line" fill="none"/>')
        for x,y in ((x0,145),(x1,y1),(x2,y2)):
            parts.append(f'<circle cx="{x}" cy="{y}" r="4" class="curve"/>')
        parts.append(f'<text x="{x0}" y="163">0</text>'
                     f'<text x="{x1}" y="{y1-14}">({dx}, {dy})</text>'
                     f'<text x="{x2}" y="70">(6, 2)</text>'
                     f'<text x="{x0+90}" y="182">{title}</text>')
    return ''.join(parts)


FIGURES = {
    'assoc_add_tree': ('Zwei Rechenbäume mit den Zwischensummen 5 und 8', _trees),
    'assoc_add_line': ('Von 2 nach 9 in zwei Schritten oder einem Schritt', _line),
    'assoc_add_vector': ('Vektoraddition über (3, 3) oder (2, 1) zum Punkt (6, 2)', _vectors),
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


def addition_body(key, mathjax=False):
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


def addition_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = addition_body(key, bool(scripts))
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
