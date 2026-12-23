"""Stage 823 – Distributivgesetz in MathJax und im QTextBrowser."""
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


ROOT = 'law_distributive'
BRANCHES = {
    'dist_basics': ('dist_left', 'dist_right', 'dist_difference', 'dist_many', 'dist_area'),
    'dist_numbers': ('dist_place', 'dist_near', 'dist_decimal', 'dist_fraction', 'dist_numerator'),
    'dist_factor': ('dist_gcd', 'dist_variable', 'dist_powers', 'dist_negative',
                    'dist_bracket', 'dist_group'),
    'dist_products': ('dist_double', 'dist_signs', 'dist_binom_plus', 'dist_binom_minus',
                      'dist_squares', 'dist_poly'),
    'dist_algebra': ('dist_like', 'dist_equation', 'dist_both', 'dist_zero', 'dist_sigma'),
    'dist_applications': ('dist_vector', 'dist_dot', 'dist_matrix', 'dist_sets',
                          'dist_logic', 'dist_bits'),
    'dist_pitfalls': ('dist_missing', 'dist_minus', 'dist_denominator', 'dist_power', 'dist_root'),
}

PAGES = {
    ROOT: Lesson(
        'Distributivgesetz',
        'Das Distributivgesetz heißt auch Verteilungsgesetz. Multipliziert man eine Summe mit einem Faktor, kann man jeden Summanden einzeln mit diesem Faktor multiplizieren und die Teilprodukte addieren. In umgekehrter Richtung klammert man den gemeinsamen Faktor aus.',
        r'a\cdot(b+c)=a\cdot b+a\cdot c,\qquad a,b,c\in\mathbb R',
        'a · (b + c) = a · b + a · c für reelle Zahlen a, b und c',
        'In sechs Schachteln liegen jeweils acht rote und zwei blaue Stifte. Wie viele Stifte sind es insgesamt?',
        r'6(8+2)=6\cdot8+6\cdot2=48+12=60',
        '6 · (8 + 2) = 6 · 8 + 6 · 2 = 48 + 12 = 60',
        'Man kann mit zehn Stiften pro Schachtel rechnen oder die 48 roten und die 12 blauen Stifte getrennt zählen. Beide Wege ergeben 60 Stifte.'),

    'dist_basics': Lesson(
        'Grundlagen und Klammern',
        'Beim Ausmultiplizieren wird aus einem Produkt eine Summe von Produkten. Beim Ausklammern wird aus dieser Summe wieder ein Produkt. Beide Schreibweisen haben denselben Wert.',
        r'\underbrace{a(b+c)}_{\text{Produkt}}=\underbrace{ab+ac}_{\text{Summe der Teilprodukte}}',
        'a · (b + c) = a · b + a · c',
        'Wie kann man 4 · (7 + 3) ausmultiplizieren und anschließend wieder ausklammern?',
        r'4(7+3)=4\cdot7+4\cdot3=28+12=40',
        '4 · (7 + 3) = 4 · 7 + 4 · 3 = 28 + 12 = 40',
        'Lies den ersten Schritt rückwärts. In 4 · 7 und 4 · 3 steckt derselbe Faktor 4. Vor der Klammer genügt er einmal.'),
    'dist_left': Lesson(
        'Linksdistributivgesetz',
        'Steht der gemeinsame Faktor links von einer Summe, bleibt er beim Ausmultiplizieren links von jedem Summanden. Dies nennt man Linksdistributivität.',
        r'a(b+c)=ab+ac',
        'a · (b + c) = a · b + a · c',
        'Löse die Klammer in 5 · (12 + 4) auf.',
        r'5(12+4)=5\cdot12+5\cdot4=60+20=80',
        '5 · (12 + 4) = 5 · 12 + 5 · 4 = 60 + 20 = 80',
        'Der Faktor 5 wirkt auf die 12 und auf die 4. Die Probe mit dem Klammerwert 16 liefert ebenfalls 80.'),
    'dist_right': Lesson(
        'Rechtsdistributivgesetz',
        'Steht der gemeinsame Faktor rechts von der Klammer, bleibt er in jedem Teilprodukt rechts. Das ist besonders wichtig, wenn die Reihenfolge der Faktoren eine Rolle spielt.',
        r'(a+b)c=ac+bc',
        '(a + b) · c = a · c + b · c',
        'Wie berechnet man (30 + 2) · 7 über zwei Teilprodukte?',
        r'(30+2)\cdot7=30\cdot7+2\cdot7=210+14=224',
        '(30 + 2) · 7 = 30 · 7 + 2 · 7 = 210 + 14 = 224',
        'Die 7 steht in beiden Produkten rechts. Bei reellen Zahlen könnte man sie auch vertauschen. Bei Matrizen ist das im Allgemeinen unzulässig.'),
    'dist_difference': Lesson(
        'Differenzen ausmultiplizieren',
        'Eine Differenz lässt sich als Summe mit einer Gegenzahl schreiben. Darum wird auch der abzuziehende Term mit dem äußeren Faktor multipliziert.',
        r'a(b-c)=a\bigl(b+(-c)\bigr)=ab-ac',
        'a · (b − c) = a · (b + (−c)) = a · b − a · c',
        'Von neun Reihen mit jeweils 20 Plätzen bleiben pro Reihe zwei Plätze frei. Wie viele sind besetzt?',
        r'9(20-2)=9\cdot20-9\cdot2=180-18=162',
        '9 · (20 − 2) = 9 · 20 − 9 · 2 = 180 − 18 = 162',
        'In jeder der neun Reihen fehlen zwei Personen. Darum werden insgesamt 18 Plätze abgezogen.'),
    'dist_many': Lesson(
        'Mehrere Summanden',
        'Das Verteilungsgesetz gilt auch für eine endliche Summe mit mehr als zwei Summanden. Multipliziere jeden Term einschließlich seines Vorzeichens mit dem äußeren Faktor. So wird aus dem Beitrag −c das Produkt −kc.',
        r'k(a+b-c+d)=ka+kb-kc+kd',
        'k · (a + b − c + d) = k · a + k · b − k · c + k · d',
        'Verteile den Faktor 3 auf die vier Terme in 3 · (10 + 5 − 2 + 1).',
        r'3(10+5-2+1)=30+15-6+3=42',
        '3 · (10 + 5 − 2 + 1) = 30 + 15 − 6 + 3 = 42',
        'Vor dem Zusammenfassen stehen hier vier Teilprodukte für vier Terme. Die Kontrollrechnung ergibt 3 · 14 = 42.'),
    'dist_area': Lesson(
        'Flächenmodell',
        'Ein Rechteck mit der Höhe a und der Breite b + c lässt sich in zwei Rechtecke gleicher Höhe zerlegen. Die Summe der beiden Teilflächen entspricht der Fläche des ganzen Rechtecks.',
        r'A=a(b+c)=\underbrace{ab}_{A_1}+\underbrace{ac}_{A_2}',
        'A = a · (b + c) = a · b + a · c = A₁ + A₂',
        'Ein 5 cm hohes Rechteck ist 10 cm breit. Zerlege die Breite in 7 cm und 3 cm.',
        r'A=5(7+3)\,\mathrm{cm}^2=(35+15)\,\mathrm{cm}^2=50\,\mathrm{cm}^2',
        'A = 5 · (7 + 3) cm² = (35 + 15) cm² = 50 cm²',
        'Die Trennlinie verändert die Fläche nicht. Beide Teilrechtecke haben dieselbe Höhe von 5 cm. Sie ist der gemeinsame Faktor.'),

    'dist_numbers': Lesson(
        'Geschickt rechnen',
        'Beim Kopfrechnen kann man einen Faktor durch eine gleichwertige Summe oder Differenz ersetzen. Man wählt die Zerlegung so, dass die Teilprodukte leicht zu berechnen sind.',
        r'mn=m(p+q)=mp+mq\qquad\text{für }n=p+q',
        'm · n = m · (p + q) = m · p + m · q für n = p + q',
        'Wie berechnet man 8 · 17 im Kopf?',
        r'8\cdot17=8(10+7)=80+56=136',
        '8 · 17 = 8 · (10 + 7) = 80 + 56 = 136',
        'Auch die Zerlegung 17 = 20 − 3 funktioniert. Sie liefert 160 − 24 = 136.'),
    'dist_place': Lesson(
        'Nach Stellenwerten zerlegen',
        'Bei einer dreistelligen Zahl bezeichnen h, z und e die Hunderter-, Zehner- und Einerziffer. Das Ausmultiplizieren der Stellenwerte erklärt die Teilprodukte der schriftlichen Multiplikation.',
        r'k(100h+10z+e)=100kh+10kz+ke',
        'k · (100h + 10z + e) = 100kh + 10kz + ke',
        'Berechne 6 · 243 über die einzelnen Stellenwerte.',
        r'6\cdot243=6(200+40+3)=1\,200+240+18=1\,458',
        '6 · 243 = 6 · (200 + 40 + 3) = 1 200 + 240 + 18 = 1 458',
        'Die Ziffer 4 steht für vier Zehner. Ihr Teilprodukt beträgt daher 6 · 40 = 240.'),
    'dist_near': Lesson(
        'Nahe am Zehner oder Hunderter',
        'Liegt ein Faktor knapp unter einer runden Zahl, multipliziert man zunächst mit dieser Zahl und zieht anschließend die zu viel gezählten Gruppen ab.',
        r'a(T-d)=aT-ad',
        'a · (T − d) = a · T − a · d',
        'Wie lässt sich 37 · 98 mit dem Hunderter berechnen?',
        r'37(100-2)=3\,700-74=3\,626',
        '37 · (100 − 2) = 3 700 − 74 = 3 626',
        'Von 100 Gruppen zu je 37 müssen zwei vollständige Gruppen entfernt werden. Die Korrektur beträgt 74.'),
    'dist_decimal': Lesson(
        'Dezimalzahlen',
        'Eine endliche Dezimalzahl kann man in ihren ganzzahligen Anteil und den Nachkommaanteil zerlegen. Die Teilprodukte behalten die Stellenwerte der jeweiligen Anteile.',
        r'k\left(a+\frac b{10}\right)=ka+\frac{kb}{10}',
        'k · (a + b/10) = k · a + (k · b)/10',
        'Sechs Hefte kosten jeweils 2,40 €. Wie hoch ist der Gesamtpreis?',
        r'6\cdot2{,}40=6(2+0{,}40)=12+2{,}40=14{,}40',
        '6 · 2,40 = 6 · (2 + 0,40) = 12 + 2,40 = 14,40',
        'Zu den 12 € für die ganzen Euro kommen sechsmal 40 Cent hinzu. Der Gesamtpreis ist 14,40 €.'),
    'dist_fraction': Lesson(
        'Brüche und gemeinsame Vielfache',
        'Ein gemeinsames Vielfaches der Nenner kann vor einer Klammer mit Brüchen nützlich sein. Nach dem Verteilen lässt sich jeder Nenner einzeln kürzen.',
        r'k\left(\frac ab+\frac cd\right)=\frac{ka}{b}+\frac{kc}{d},\quad b,d\ne0',
        'k · (a/b + c/d) = (k · a)/b + (k · c)/d für b, d ≠ 0',
        'Berechne 12 · (1/3 + 1/4) ohne die Brüche zuerst zu addieren.',
        r'12\left(\frac13+\frac14\right)=\frac{12}{3}+\frac{12}{4}=4+3=7',
        '12 · (1/3 + 1/4) = 12/3 + 12/4 = 4 + 3 = 7',
        '12 ist durch 3 und durch 4 teilbar. Die Gegenprobe mit dem gemeinsamen Nenner ergibt 12 · 7/12 = 7.'),
    'dist_numerator': Lesson(
        'Summe im Zähler teilen',
        'Die Division durch dieselbe Zahl ungleich null entspricht der Multiplikation mit ihrem Kehrwert. Eine Summe oder Differenz im Zähler darf deshalb aufgeteilt werden.',
        r'\frac{a+b}{c}=(a+b)\frac1c=\frac ac+\frac bc,\quad c\ne0',
        '(a + b)/c = (a + b) · (1/c) = a/c + b/c für c ≠ 0',
        'Zerlege 96 in zwei Vielfache von 6 und berechne 96 geteilt durch 6.',
        r'\frac{96}6=\frac{60+36}6=\frac{60}6+\frac{36}6=10+6=16',
        '96/6 = (60 + 36)/6 = 60/6 + 36/6 = 10 + 6 = 16',
        'Der Nenner 6 bleibt für beide Teile unverändert. Eine Summe im Nenner lässt sich auf diese Weise nicht aufteilen.'),

    'dist_factor': Lesson(
        'Ausklammern',
        'Beim Ausklammern sucht man einen Faktor, der in allen Summanden vorkommt. Man schreibt ihn vor die Klammer und lässt darin die jeweils übrigen Faktoren stehen.',
        r'ab+ac=a(b+c)',
        'a · b + a · c = a · (b + c)',
        'Wie kann man 17 · 6 + 17 · 4 mit nur einer Multiplikation berechnen?',
        r'17\cdot6+17\cdot4=17(6+4)=17\cdot10=170',
        '17 · 6 + 17 · 4 = 17 · (6 + 4) = 17 · 10 = 170',
        'Die Zahl 17 steht in beiden Produkten. Nach dem Ausklammern ergänzen sich die übrigen Faktoren zu 10.'),
    'dist_gcd': Lesson(
        'Größter gemeinsamer Teiler',
        'Der größte gemeinsame Teiler zweier positiver ganzzahliger Koeffizienten ist die größte positive ganze Zahl, die sich aus beiden ausklammern lässt, ohne Brüche zu erzeugen.',
        r'g=\operatorname{ggT}(a,b),\qquad ax+by=g\left(\frac ag x+\frac bg y\right)',
        'g = ggT(a, b),  ax + by = g · ((a/g)x + (b/g)y)',
        'Klammere aus 18x + 24y den größten gemeinsamen Zahlenfaktor aus.',
        r'\operatorname{ggT}(18,24)=6,\qquad 18x+24y=6(3x+4y)',
        'ggT(18, 24) = 6,  18x + 24y = 6 · (3x + 4y)',
        '18 geteilt durch 6 ergibt 3 und 24 geteilt durch 6 ergibt 4. Die beiden neuen Koeffizienten 3 und 4 sind teilerfremd.'),
    'dist_variable': Lesson(
        'Variablen und der Faktor eins',
        'Eine Variable darf ausgeklammert werden, wenn sie in jedem Summanden als Faktor vorkommt. Besteht ein Summand nur aus dem gemeinsamen Faktor, bleibt in der Klammer eine 1 stehen.',
        r'xy+x=x(y+1)',
        'x · y + x = x · (y + 1)',
        'Vereinfache 5xy + 5x und prüfe das Ergebnis für x = 2 und y = 3.',
        r'5xy+5x=5x(y+1),\qquad 5\cdot2(3+1)=40',
        '5xy + 5x = 5x(y + 1),  5 · 2 · (3 + 1) = 40',
        'Der zweite Summand ist 5x · 1. Ohne die 1 würde die Probe nur 30 statt 40 ergeben. Die Gleichheit gilt auch bei x = 0.'),
    'dist_powers': Lesson(
        'Gemeinsame Potenzen',
        'Bei positiven ganzzahligen Exponenten derselben Variablen bestimmt der kleinste Exponent die größte gemeinsame Potenz. Die verbleibenden Exponenten erhält man durch Subtraktion.',
        r'ax^m+bx^n=x^n(ax^{m-n}+b),\qquad m>n\ge1,\quad m,n\in\mathbb Z',
        'axᵐ + bxⁿ = xⁿ · (ax^(m−n) + b) für ganze m > n ≥ 1',
        'Klammere aus 12x⁵ + 8x³ den größten gemeinsamen Zahlenfaktor und die größte gemeinsame Potenz aus.',
        r'12x^5+8x^3=4x^3(3x^2+2)',
        '12x⁵ + 8x³ = 4x³ · (3x² + 2)',
        'Die Koeffizienten haben den größten gemeinsamen Teiler 4. Aus x⁵ bleiben nach dem Herausziehen von x³ zwei Faktoren x übrig.'),
    'dist_negative': Lesson(
        'Negativen Faktor ausklammern',
        'Beim Herausziehen eines negativen Faktors wechselt jedes Vorzeichen in der Klammer. Durch die Rückmultiplikation erhält man die ursprünglichen Vorzeichen.',
        r'-ab+ac=-a(b-c)',
        '−ab + ac = −a · (b − c)',
        'Klammere −4 aus −12x + 20 aus.',
        r'-12x+20=-4(3x-5)',
        '−12x + 20 = −4 · (3x − 5)',
        'Die Multiplikation von −4 mit −5 liefert wieder +20. So lässt sich das Vorzeichen des konstanten Terms kontrollieren.'),
    'dist_bracket': Lesson(
        'Ganze Klammern als Faktor',
        'Auch ein mehrgliedriger Ausdruck kann der gemeinsame Faktor sein. Man behandelt die vollständige Klammer beim Ausklammern wie eine einzelne Zahl.',
        r'p(u+v)+q(u+v)=(p+q)(u+v)',
        'p · (u + v) + q · (u + v) = (p + q) · (u + v)',
        'Wie vereinfacht man 7(x + 2) + 3(x + 2) ohne vorher auszumultiplizieren?',
        r'7(x+2)+3(x+2)=(7+3)(x+2)=10(x+2)',
        '7(x + 2) + 3(x + 2) = (7 + 3)(x + 2) = 10(x + 2)',
        'Die Klammer x + 2 kommt siebenmal und dreimal vor. Insgesamt erhält man zehnmal denselben Ausdruck.'),
    'dist_group': Lesson(
        'Ausklammern durch Gruppieren',
        'Bei vier Summanden kann man zunächst in zwei Gruppen ausklammern. Enthalten beide Gruppen danach denselben Klammerausdruck, kann man ihn in einem zweiten Schritt herausziehen.',
        r'ax+ay+bx+by=a(x+y)+b(x+y)=(a+b)(x+y)',
        'ax + ay + bx + by = a(x + y) + b(x + y) = (a + b)(x + y)',
        'Zerlege x² + 3x + 2x + 6 in zwei Faktoren.',
        r'x^2+3x+2x+6=x(x+3)+2(x+3)=(x+2)(x+3)',
        'x² + 3x + 2x + 6 = x(x + 3) + 2(x + 3) = (x + 2)(x + 3)',
        'Erst klammert man x und 2 getrennt aus. Dann erkennt man den gemeinsamen Faktor x + 3.'),

    'dist_products': Lesson(
        'Klammerprodukte und binomische Formeln',
        'Bei einem Produkt aus zwei Summen multipliziert man jeden Summanden der ersten Klammer mit jedem Summanden der zweiten. Die binomischen Formeln beschreiben besonders häufige Fälle.',
        r'(a+b)(c+d)=a(c+d)+b(c+d)=ac+ad+bc+bd',
        '(a + b)(c + d) = a(c + d) + b(c + d) = ac + ad + bc + bd',
        'Zerlege die Rechnung 13 · 12 in vier Teilprodukte.',
        r'(10+3)(10+2)=100+20+30+6=156',
        '(10 + 3)(10 + 2) = 100 + 20 + 30 + 6 = 156',
        'Jede der vier Teilflächen steht für ein Produkt. Addiert man die Flächen, erhält man den Inhalt des gesamten Rechtecks.'),
    'dist_double': Lesson(
        'Zwei Summen multiplizieren',
        'Beim Ausmultiplizieren zweier linearer Klammern entstehen ein quadratischer Term, zwei lineare Terme und ein konstantes Glied. Die linearen Terme lassen sich zusammenfassen.',
        r'(x+a)(x+b)=x^2+bx+ax+ab=x^2+(a+b)x+ab',
        '(x + a)(x + b) = x² + bx + ax + ab = x² + (a + b)x + ab',
        'Multipliziere (x + 2)(x + 5) aus.',
        r'(x+2)(x+5)=x^2+5x+2x+10=x^2+7x+10',
        '(x + 2)(x + 5) = x² + 5x + 2x + 10 = x² + 7x + 10',
        'Die Zahl 7 ist die Summe von 2 und 5. Die Zahl 10 ist ihr Produkt.'),
    'dist_signs': Lesson(
        'Klammerprodukte mit Minuszeichen',
        'Bei der Multiplikation zweier Differenzen nimmt jeder Faktor sein Vorzeichen mit. Das Produkt zweier negativer Terme ist positiv.',
        r'(a-b)(c-d)=ac-ad-bc+bd',
        '(a − b)(c − d) = ac − ad − bc + bd',
        'Multipliziere (2x − 3)(x − 4) aus.',
        r'(2x-3)(x-4)=2x^2-8x-3x+12=2x^2-11x+12',
        '(2x − 3)(x − 4) = 2x² − 8x − 3x + 12 = 2x² − 11x + 12',
        'Die beiden negativen Faktoren −3 und −4 ergeben +12. Die linearen Terme −8x und −3x ergeben −11x.'),
    'dist_binom_plus': Lesson(
        'Erste binomische Formel',
        'Das Quadrat einer Summe ist das Produkt zweier gleicher Summen. Die beiden gemischten Produkte ab und ba ergeben bei reellen Zahlen zusammen 2ab.',
        r'(a+b)^2=a^2+2ab+b^2',
        '(a + b)² = a² + 2ab + b²',
        'Berechne 7² mit der Zerlegung 7 = 5 + 2.',
        r'(5+2)^2=5^2+2\cdot5\cdot2+2^2=25+20+4=49',
        '(5 + 2)² = 5² + 2 · 5 · 2 + 2² = 25 + 20 + 4 = 49',
        'Im Quadrat liegen zwei Rechtecke der Größe 5 mal 2. Zusammen liefern sie den mittleren Term 20.'),
    'dist_binom_minus': Lesson(
        'Zweite binomische Formel',
        'Beim Quadrat der Differenz a − b entstehen zweimal der Term −ab und einmal das Produkt (−b) · (−b) = b². Zusammen mit a² ergibt das die zweite binomische Formel.',
        r'(a-b)^2=a^2-2ab+b^2',
        '(a − b)² = a² − 2ab + b²',
        'Wie berechnet man 98² mithilfe von 100²?',
        r'(100-2)^2=10\,000-400+4=9\,604',
        '(100 − 2)² = 10 000 − 400 + 4 = 9 604',
        'Die beiden gemischten Produkte sind jeweils −200. Aus (−2) · (−2) entsteht der letzte Term +4.'),
    'dist_squares': Lesson(
        'Dritte binomische Formel',
        'Beim Produkt aus Summe und Differenz derselben zwei reellen Zahlen heben sich die gemischten Produkte gegenseitig auf. Übrig bleibt die Differenz der Quadrate.',
        r'(a+b)(a-b)=a^2-ab+ba-b^2=a^2-b^2',
        '(a + b)(a − b) = a² − ab + ba − b² = a² − b²',
        'Berechne 53 · 47 mit der gemeinsamen Mitte 50.',
        r'(50+3)(50-3)=50^2-3^2=2\,500-9=2\,491',
        '(50 + 3)(50 − 3) = 50² − 3² = 2 500 − 9 = 2 491',
        'Die beiden Faktoren liegen jeweils 3 von 50 entfernt. Die Produkte −150 und +150 ergeben zusammen null.'),
    'dist_poly': Lesson(
        'Polynome ausmultiplizieren',
        'Bei zwei Polynomen mit m und n Summanden entstehen vor dem Zusammenfassen m · n Teilprodukte. Ein Rechenschema mit Zeilen und Spalten hilft dabei, keinen Term auszulassen.',
        r'(a+b)(c+d+e)=ac+ad+ae+bc+bd+be',
        '(a + b)(c + d + e) = ac + ad + ae + bc + bd + be',
        'Multipliziere (x + 2)(x² + 3x + 4) aus.',
        r'\begin{aligned}(x+2)(x^2+3x+4)&=x^3+3x^2+4x+2x^2+6x+8\\&=x^3+5x^2+10x+8\end{aligned}',
        '(x + 2)(x² + 3x + 4) = x³ + 3x² + 4x + 2x² + 6x + 8 = x³ + 5x² + 10x + 8',
        'Die beiden quadratischen Terme ergeben 5x² und die beiden linearen Terme 10x. Die Tabelle enthält alle sechs Einzelprodukte.'),

    'dist_algebra': Lesson(
        'Terme und Gleichungen',
        'Das Distributivgesetz ist eine Identität. Ersetzt man einen Term durch seine ausmultiplizierte oder ausgeklammerte Form, bleibt sein Wert für jede zulässige Belegung der Variablen gleich.',
        r'k(x+a)+b=kx+ka+b',
        'k(x + a) + b = kx + ka + b',
        'Vereinfache 3(x + 4) + 2 und prüfe den Wert bei x = 5.',
        r'3(x+4)+2=3x+14,\qquad 3(5+4)+2=3\cdot5+14=29',
        '3(x + 4) + 2 = 3x + 14,  3(5 + 4) + 2 = 3 · 5 + 14 = 29',
        'Nur die Terme innerhalb der Klammer erhalten den Faktor 3. Die äußere 2 wird zu 12 addiert.'),
    'dist_like': Lesson(
        'Gleichartige Terme zusammenfassen',
        'Terme mit identischem Variablenteil können durch Ausklammern dieses Teils zusammengefasst werden. Dabei addiert oder subtrahiert man die Vorfaktoren.',
        r'ax+bx-cx=(a+b-c)x',
        'ax + bx − cx = (a + b − c)x',
        'Vereinfache 8x + 5x − 3x + 2x².',
        r'8x+5x-3x+2x^2=(8+5-3)x+2x^2=10x+2x^2',
        '8x + 5x − 3x + 2x² = (8 + 5 − 3)x + 2x² = 10x + 2x²',
        'Der Term 2x² hat eine andere Potenz. Er bleibt beim Zusammenfassen der linearen Terme getrennt.'),
    'dist_equation': Lesson(
        'Lineare Gleichungen mit Klammern',
        'Beim Lösen einer linearen Gleichung kann man eine Klammer zuerst ausmultiplizieren. Danach isoliert man die Variable, indem man auf beiden Seiten dieselbe zulässige Rechenoperation ausführt.',
        r'a(x+b)=c\ \Longleftrightarrow\ ax+ab=c\ \Longleftrightarrow\ x=\frac{c-ab}{a},\quad a\ne0',
        'a(x + b) = c ⇔ ax + ab = c ⇔ x = (c − ab)/a für a ≠ 0',
        'Löse 4(x + 3) = 32.',
        r'4x+12=32\ \Longleftrightarrow\ 4x=20\ \Longleftrightarrow\ x=5',
        '4x + 12 = 32 ⇔ 4x = 20 ⇔ x = 5',
        'Subtrahiere zuerst 12 auf beiden Seiten und teile dann durch 4. Die Probe 4 · (5 + 3) = 32 bestätigt die Lösung.'),
    'dist_both': Lesson(
        'Klammern auf beiden Seiten',
        'Enthält eine Gleichung auf beiden Seiten Klammern, kann man jede Seite zunächst für sich ausmultiplizieren. Danach bringt man alle Terme mit der Variablen auf dieselbe Seite.',
        r'a(x+b)=c(x+d)\ \Longleftrightarrow\ (a-c)x=cd-ab',
        'a(x + b) = c(x + d) ⇔ (a − c)x = cd − ab',
        'Bestimme x aus 3(x + 2) = 2(x + 5).',
        r'3x+6=2x+10\ \Longleftrightarrow\ 3x-2x=10-6\ \Longleftrightarrow\ x=4',
        '3x + 6 = 2x + 10 ⇔ 3x − 2x = 10 − 6 ⇔ x = 4',
        'Beide Seiten ergeben für x = 4 den Wert 18. Falls a = c ist, entfällt der x-Term. Dann entscheidet der Vergleich der Konstanten, ob alle Werte oder kein Wert passen.'),
    'dist_zero': Lesson(
        'Ausklammern und Nullprodukt',
        'Ein Produkt reeller Zahlen ist genau dann null, wenn mindestens ein Faktor null ist. Durch Ausklammern kann man eine Gleichung in diese Produktform bringen.',
        r'ax^2+bx=x(ax+b)=0\ \Longleftrightarrow\ x=0\ \text{oder}\ ax+b=0',
        'ax² + bx = x(ax + b) = 0 ⇔ x = 0 oder ax + b = 0',
        'Welche reellen Zahlen erfüllen 3x² − 12x = 0?',
        r'3x(x-4)=0\ \Longleftrightarrow\ x=0\ \text{oder}\ x=4',
        '3x(x − 4) = 0 ⇔ x = 0 oder x = 4',
        'Die Division durch x würde die Lösung x = 0 verlieren. Beim Ausklammern bleiben beide Lösungen sichtbar.'),
    'dist_sigma': Lesson(
        'Summenzeichen und konstante Faktoren',
        'Ein Faktor, der vom Summationsindex unabhängig ist, darf vor eine endliche Summe gezogen oder auf alle Summanden verteilt werden.',
        r'k\sum_{i=1}^{n}a_i=\sum_{i=1}^{n}ka_i',
        'k · Σ(i=1 bis n) aᵢ = Σ(i=1 bis n) k · aᵢ',
        'Addiere die ersten vier positiven Vielfachen von 5.',
        r'\sum_{i=1}^{4}5i=5\sum_{i=1}^{4}i=5(1+2+3+4)=50',
        'Σ(i=1 bis 4) 5i = 5 · Σ(i=1 bis 4) i = 5 · (1 + 2 + 3 + 4) = 50',
        'Der Faktor 5 bleibt bei jedem Index gleich. Die direkte Summe 5 + 10 + 15 + 20 liefert ebenfalls 50.'),

    'dist_applications': Lesson(
        'Vektoren, Matrizen, Mengen und Logik',
        'Allgemein verteilt sich eine Verknüpfung über eine zweite, wenn sie auf beide Teile des verknüpften Ausdrucks einzeln angewendet werden kann. Die Zeichen ⋆ und ◇ stehen für die beiden Operationen.',
        r'a\star(b\diamond c)=(a\star b)\diamond(a\star c)',
        'a ⋆ (b ◇ c) = (a ⋆ b) ◇ (a ⋆ c)',
        'Setze für ⋆ das logische UND und für ◇ das logische ODER ein. Was ergibt sich für die Eingaben 1, 0 und 1?',
        r'1\land(0\lor1)=(1\land0)\lor(1\land1)=0\lor1=1',
        '1 ∧ (0 ∨ 1) = (1 ∧ 0) ∨ (1 ∧ 1) = 0 ∨ 1 = 1',
        'Hier steht 1 für wahr und 0 für falsch. Die Seite zur Aussagenlogik überprüft die Gleichheit für alle acht möglichen Eingaben.'),
    'dist_vector': Lesson(
        'Skalarmultiplikation von Vektoren',
        'Multipliziert man eine Vektorsumme mit einem Skalar, kann man jeden Vektor einzeln skalieren und danach die Ergebnisse addieren. Auch eine Summe von Skalaren lässt sich verteilen.',
        r'k(\vec u+\vec v)=k\vec u+k\vec v,\qquad (a+b)\vec v=a\vec v+b\vec v',
        'k · (u + v) = k · u + k · v,  (a + b) · v = a · v + b · v',
        'Berechne 3(u + v) für u = (2, −1) und v = (1, 4).',
        r'3\begin{pmatrix}3\\3\end{pmatrix}=\begin{pmatrix}6\\-3\end{pmatrix}+\begin{pmatrix}3\\12\end{pmatrix}=\begin{pmatrix}9\\9\end{pmatrix}',
        '3 · (3, 3) = (6, −3) + (3, 12) = (9, 9)',
        'In der zweiten Komponente gilt 3 · (−1 + 4) = −3 + 12 = 9. In der ersten Komponente erhält man ebenfalls 9.'),
    'dist_dot': Lesson(
        'Skalarprodukt',
        'Das reelle Skalarprodukt ist in beiden Argumenten distributiv. Die beteiligten Vektoren müssen dieselbe Dimension haben. Jedes Teilprodukt ist eine Zahl.',
        r'\vec u\cdot(\vec v+\vec w)=\vec u\cdot\vec v+\vec u\cdot\vec w',
        'u · (v + w) = u · v + u · w für gleich dimensionierte reelle Vektoren',
        'Seien u = (2, 1), v = (3, 4) und w = (−1, 2). Bestimme u · (v + w).',
        r'(2,1)\cdot(2,6)=(6+4)+(-2+2)=10+0=10',
        '(2, 1) · (2, 6) = (6 + 4) + (−2 + 2) = 10 + 0 = 10',
        'Der Beitrag von w ist null, weil u und w senkrecht aufeinander stehen. Die direkte Rechnung mit v + w liefert 2 · 2 + 1 · 6 = 10.'),
    'dist_matrix': Lesson(
        'Matrixmultiplikation',
        'Bei passenden Dimensionen verteilt sich die Matrixmultiplikation von links und von rechts über die Addition. Die Seite, auf der der gemeinsame Faktor steht, muss in jedem Teilprodukt erhalten bleiben.',
        r'A(B+C)=AB+AC,\qquad (B+C)A=BA+CA',
        'A(B + C) = AB + AC,  (B + C)A = BA + CA bei jeweils passenden Dimensionen',
        'Berechne mit den Matrizen der Tabelle zuerst A(B + C) und dann AB + AC.',
        r'\begin{pmatrix}1&2\\0&1\end{pmatrix}\begin{pmatrix}3&1\\1&3\end{pmatrix}=\begin{pmatrix}4&1\\1&0\end{pmatrix}+\begin{pmatrix}1&6\\0&3\end{pmatrix}=\begin{pmatrix}5&7\\1&3\end{pmatrix}',
        '[[1, 2], [0, 1]] · [[3, 1], [1, 3]] = [[4, 1], [1, 0]] + [[1, 6], [0, 3]] = [[5, 7], [1, 3]]',
        'Links oben steht 1 · 3 + 2 · 1 = 5. Die beiden Teilprodukte liefern an derselben Stelle 4 + 1 = 5. Würde man A nach rechts stellen, ergäbe sich links oben stattdessen 3.'),
    'dist_sets': Lesson(
        'Schnitt und Vereinigung',
        'Der Schnitt mit einer Vereinigung lässt sich auf beide Mengen verteilen. Umgekehrt verteilt sich auch die Vereinigung über den Schnitt.',
        r'\begin{aligned}A\cap(B\cup C)&=(A\cap B)\cup(A\cap C)\\A\cup(B\cap C)&=(A\cup B)\cap(A\cup C)\end{aligned}',
        'A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C),  A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)',
        'Bestimme A ∩ (B ∪ C) für A = {1, 2, 3}, B = {2, 4} und C = {3, 4}.',
        r'A\cap\{2,3,4\}=\{2\}\cup\{3\}=\{2,3\}',
        'A ∩ {2, 3, 4} = {2} ∪ {3} = {2, 3}',
        'Die 4 gehört zu B und C, aber nicht zu A. Deshalb fällt sie beim Schnitt mit A weg.'),
    'dist_logic': Lesson(
        'Aussagenlogik und Wahrheitstabelle',
        'Das logische UND verteilt sich über das inklusive ODER. Ebenso verteilt sich ODER über UND. Zwei Aussagen sind logisch gleichwertig, wenn sie für jede Belegung denselben Wahrheitswert haben.',
        r'\begin{aligned}p\land(q\lor r)&=(p\land q)\lor(p\land r)\\p\lor(q\land r)&=(p\lor q)\land(p\lor r)\end{aligned}',
        'p ∧ (q ∨ r) = (p ∧ q) ∨ (p ∧ r),  p ∨ (q ∧ r) = (p ∨ q) ∧ (p ∨ r)',
        'Für p = 0 und q = r = 1 ergibt die erste Regel auf beiden Seiten den Wert 0. Welche Werte liefern die beiden Seiten der zweiten Regel?',
        r'0\lor(1\land1)=(0\lor1)\land(0\lor1)=1',
        '0 ∨ (1 ∧ 1) = (0 ∨ 1) ∧ (0 ∨ 1) = 1',
        'In der Tabelle stehen L₁ und R₁ für die linke und rechte Seite der ersten Regel, L₂ und R₂ für die der zweiten. Jedes Spaltenpaar stimmt in allen acht Zeilen überein.'),
    'dist_bits': Lesson(
        'Bitmasken in Python',
        'Bitweises UND und ODER wenden die Regeln der Aussagenlogik auf jede Bitposition einzeln an. Eine Maske kann vor oder nach dem Zusammenführen zweier Bitmuster angewendet werden.',
        r'M\land(X\lor Y)=(M\land X)\lor(M\land Y)',
        'M UND (X ODER Y) = (M UND X) ODER (M UND Y)',
        'Verwende M = 1100, X = 1010 und Y = 0110 als vierstellige Binärzahlen. Welche Bits bleiben gesetzt?',
        r'1100_2\land1110_2=1000_2\lor0100_2=1100_2',
        '1100₂ ∧ 1110₂ = 1000₂ ∨ 0100₂ = 1100₂',
        'In Python liefern M & (X | Y) und (M & X) | (M & Y) für M = 0b1100, X = 0b1010 und Y = 0b0110 jeweils den Dezimalwert 12.'),

    'dist_pitfalls': Lesson(
        'Grenzen und Fehlerquellen',
        'Distributivität ist eine Eigenschaft eines bestimmten Paars von Rechenoperationen. Selbst wenn sich die Multiplikation über die Addition verteilt, gilt die umgekehrte Verteilung im Allgemeinen nicht.',
        r'a+bc\ne(a+b)(a+c)\quad\text{im Allgemeinen}',
        'a + b · c und (a + b)(a + c) sind im Allgemeinen verschieden.',
        'Darf man bei 2 + 3 · 4 die 2 zu jedem Faktor addieren?',
        r'2+3\cdot4=14,\qquad(2+3)(2+4)=30',
        '2 + 3 · 4 = 14,  (2 + 3)(2 + 4) = 30',
        'Die unterschiedlichen Werte widerlegen die vermutete Regel. Schon ein einziges Gegenbeispiel reicht dafür aus.'),
    'dist_missing': Lesson(
        'Vergessener Faktor',
        'Der Faktor vor einer Klammer wirkt auf jeden Summanden. Wird einer ausgelassen, verändert sich im Allgemeinen der Wert des Terms.',
        r'a(b+c)=ab+ac,\qquad (ab+ac)-(ab+c)=(a-1)c',
        'a(b + c) = ab + ac,  (ab + ac) − (ab + c) = (a − 1)c',
        'Prüfe die Behauptung 3(4 + 5) = 3 · 4 + 5.',
        r'3(4+5)=12+15=27,\qquad3\cdot4+5=17',
        '3 · (4 + 5) = 12 + 15 = 27,  3 · 4 + 5 = 17',
        'Die Differenz von 10 entsteht, weil die 5 rechts nur einmal statt dreimal vorkommt.'),
    'dist_minus': Lesson(
        'Minus vor der Klammer',
        'Ein Minus unmittelbar vor einer Klammer entspricht der Multiplikation mit −1. Beim Auflösen wechselt daher jedes Vorzeichen innerhalb der Klammer.',
        r'-(a-b+c)=(-1)(a-b+c)=-a+b-c',
        '−(a − b + c) = (−1) · (a − b + c) = −a + b − c',
        'Löse die Klammer in 20 − (7 − 3 + 2) auf.',
        r'20-(7-3+2)=20-7+3-2=14',
        '20 − (7 − 3 + 2) = 20 − 7 + 3 − 2 = 14',
        'Das innere −3 wird zu +3, das innere +2 zu −2. Die Kontrolle über den Klammerwert 6 ergibt 20 − 6 = 14.'),
    'dist_denominator': Lesson(
        'Summe im Nenner',
        'Ein gemeinsamer Nenner erlaubt die Addition der Zähler. Eine Summe im Nenner darf dagegen im Allgemeinen nicht in einzelne Nenner zerlegt werden.',
        r'\frac{a}{b}+\frac{a}{c}=\frac{a(b+c)}{bc},\quad b,c\ne0',
        'a/b + a/c = a(b + c)/(bc) für b, c ≠ 0',
        'Vergleiche 12/(2 + 4) mit 12/2 + 12/4.',
        r'\frac{12}{2+4}=2,\qquad \frac{12}2+\frac{12}4=6+3=9',
        '12/(2 + 4) = 2,  12/2 + 12/4 = 6 + 3 = 9',
        'Im ersten Ausdruck ist 6 der einzige Divisor. Der zweite Ausdruck enthält zwei verschiedene Divisionen. Vor jeder Division muss der jeweilige Nenner ungleich null sein.'),
    'dist_power': Lesson(
        'Quadrat einer Summe',
        'Beim Quadrieren einer Summe wird die ganze Klammer mit sich selbst multipliziert. Wer nur die Summanden quadriert, lässt die beiden gemischten Produkte aus.',
        r'(a+b)^2-(a^2+b^2)=2ab',
        '(a + b)² − (a² + b²) = 2ab',
        'Warum ist das Quadrat von 3 + 4 größer als die Summe der beiden Quadrate?',
        r'(3+4)^2=49,\quad3^2+4^2=25,\quad49-25=2\cdot3\cdot4=24',
        '(3 + 4)² = 49,  3² + 4² = 25,  49 − 25 = 2 · 3 · 4 = 24',
        'Der fehlende Term besteht aus 3 · 4 und 4 · 3. Im Flächenmodell der ersten binomischen Formel sind das die beiden gemischten Rechtecke.'),
    'dist_root': Lesson(
        'Wurzel einer Summe',
        'Das Wurzelziehen verteilt sich im Allgemeinen nicht über eine Summe. Für positive Radikanden ist die Summe der einzelnen Quadratwurzeln größer als die Quadratwurzel der Summe.',
        r'\sqrt{a+b}<\sqrt a+\sqrt b,\qquad a,b>0',
        '√(a + b) < √a + √b für a, b > 0',
        'Vergleiche die Wurzel aus 16 + 9 mit der Summe der einzelnen Wurzeln.',
        r'\sqrt{16+9}=\sqrt{25}=5<7=4+3=\sqrt{16}+\sqrt9',
        '√(16 + 9) = √25 = 5 < 7 = 4 + 3 = √16 + √9',
        'Beim Quadrieren der rechten Seite entsteht der zusätzliche positive Term 2√(ab). Ist einer der beiden nichtnegativen Radikanden null, ergibt sich Gleichheit.'),
}

TABLES = {
    ROOT: (
        ('Rechenweg', 'Zwischenschritt', 'Gesamtzahl'),
        ('Pro Schachtel', '8 + 2 = 10', '6 · 10 = 60'),
        ('Nach Farben', '6 · 8 = 48 und 6 · 2 = 12', '48 + 12 = 60')),
    'dist_area': (
        ('Fläche', 'Höhe', 'Breite', 'Inhalt'),
        ('Links', '5 cm', '7 cm', '35 cm²'),
        ('Rechts', '5 cm', '3 cm', '15 cm²'),
        ('Gesamt', '5 cm', '10 cm', '50 cm²')),
    'dist_place': (
        ('Stelle', 'Wert', 'Teilprodukt'),
        ('Hunderter', '200', '6 · 200 = 1 200'),
        ('Zehner', '40', '6 · 40 = 240'),
        ('Einer', '3', '6 · 3 = 18')),
    'dist_products': (
        ('·', '10', '2'), ('10', '100', '20'), ('3', '30', '6')),
    'dist_binom_plus': (
        ('·', '5', '2'), ('5', '25', '10'), ('2', '10', '4')),
    'dist_poly': (
        ('·', 'x²', '3x', '4'), ('x', 'x³', '3x²', '4x'), ('2', '2x²', '6x', '8')),
    'dist_zero': (
        ('Kandidat', '3x²', '−12x', 'Summe'),
        ('0', '0', '0', '0'), ('4', '48', '−48', '0')),
    'dist_matrix': (
        ('Matrix', 'Zeile 1', 'Zeile 2'),
        ('A', '(1, 2)', '(0, 1)'), ('B', '(2, 1)', '(1, 0)'),
        ('C', '(1, 0)', '(0, 3)'), ('B + C', '(3, 1)', '(1, 3)'),
        ('AB', '(4, 1)', '(1, 0)'), ('AC', '(1, 6)', '(0, 3)'),
        ('A(B + C)', '(5, 7)', '(1, 3)')),
    'dist_logic': (
        ('p', 'q', 'r', 'L₁', 'R₁', 'L₂', 'R₂'),
        *((str(p), str(q), str(r), str(p & (q | r)), str((p & q) | (p & r)),
           str(p | (q & r)), str((p | q) & (p | r)))
          for p in (0, 1) for q in (0, 1) for r in (0, 1))),
    'dist_bits': (
        ('Ausdruck', 'Binär', 'Dezimal'),
        ('X | Y', '1110', '14'), ('M & X', '1000', '8'), ('M & Y', '0100', '4'),
        ('M & (X | Y)', '1100', '12'), ('(M & X) | (M & Y)', '1100', '12')),
}

# Zeilenhöhen und Spaltenbreiten sind proportional zu den Faktoren.
FIGURES = {
    'dist_area': ('Rechteck mit den Teilflächen 35 und 15 Quadratzentimeter', (5,), (7, 3)),
    'dist_products': ('Die vier Teilprodukte von 13 mal 12', (10, 3), (10, 2)),
    'dist_binom_plus': ('Quadrat mit zwei gleichen gemischten Rechtecken', (5, 2), (5, 2)),
}


def _figure(key):
    title, rows, columns = FIGURES[key]
    scale = min(390 / sum(columns), 185 / sum(rows))
    x0 = (480 - scale * sum(columns)) / 2
    y0 = 34
    parts = ['<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
             'viewBox="0 0 480 233" role="img" aria-labelledby="area-title" class="plots">',
             '<title id="area-title">' + escape(title) + '</title>',
             '<g fill="currentColor" font-size="16" text-anchor="middle">']
    y = y0
    for i, row in enumerate(rows):
        height = row * scale
        x = x0
        parts.append(f'<text x="{x0-20}" y="{y+height/2+5}">{row}</text>')
        for j, col in enumerate(columns):
            width = col * scale
            if i == 0:
                parts.append(f'<text x="{x+width/2}" y="22">{col}</text>')
            style = 'mixed' if (i+j) % 2 else 'main-area'
            parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
                         f'class="{style}" fill-opacity="0.18" stroke-width="1.5"/>')
            parts.append(f'<text x="{x+width/2}" y="{y+height/2+5}" font-weight="bold">{row*col}</text>')
            x += width
        y += height
    return ''.join(parts) + '</g></svg></div>'


def _table(key):
    parts = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(TABLES[key]):
        parts.append('<tr>')
        for j, text in enumerate(row):
            tag = 'th' if i == 0 or j == 0 else 'td'
            parts.append(f'<{tag}>{escape(text)}</{tag}>')
        parts.append('</tr>')
    return ''.join(parts) + '</table></div>'


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def distributive_body(key, mathjax=False):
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


def distributive_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = distributive_body(key, bool(scripts))
    bg, fg, accent, panel, line = (
        ('#151e2b', '#f0f6fc', '#ff8585', '#1d2b3d', '#516273') if dark else
        ('#f8f6f1', '#181818', '#ad2222', '#efebe3', '#b8b2a7'))
    blue = '#7dcfff' if dark else '#155f8b'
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
.plots {{ width:100%; min-width:390px; max-width:580px; display:block; margin:auto; }}
.mixed {{ fill:{accent}; stroke:{accent}; }}
.main-area {{ fill:{blue}; stroke:{blue}; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
