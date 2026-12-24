"""Mathematische Formelsammlung für die Übersicht und die einzelnen Lernseiten."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from formula_diagrams import diagram
from formula_facts import Formula, MATH_FORMULAS, math_formulas_html

ROOT = 'math_formulas'
_BASE = {entry.name: entry for _, entries in MATH_FORMULAS for entry in entries}


class Lesson(NamedTuple):
    row: Formula
    step: str
    step_tex: str
    explanation: str

    @property
    def title(self):
        return self.row.name


PAGES = {
    'formula_algebra': Lesson(
        Formula(
            'Algebra',
            'ax + b = c ⇔ x = (c − b)/a, a ≠ 0',
            r'ax+b=c\iff x=\frac{c-b}{a},\quad a\ne0',
            'Eine Gleichung bleibt beim Addieren oder Subtrahieren derselben Zahl auf beiden Seiten gleichwertig. Auch die Division durch dieselbe von null verschiedene Zahl erhält die Lösungsmenge.',
            'Welche Zahl ergibt nach Verdreifachen und Addieren von 7 den Wert 22?',
            'x = 15/3 = 5',
            r'x=\frac{15}3=5'),
        '3x + 7 = 22 ⇔ 3x = 15',
        r'3x+7=22\iff3x=15',
        'Setze die Lösung in die ursprüngliche Gleichung ein. Dreimal 5 plus 7 ergibt tatsächlich 22.'),
    'formula_sum2': Lesson(
        _BASE['Erste binomische Formel'],
        '(10 + 2)² = 10² + 2 · 10 · 2 + 2²',
        r'(10+2)^2=10^2+2\cdot10\cdot2+2^2',
        'Beim Ausmultiplizieren entstehen zwei Rechtecke der Größe 10 mal 2. Zusammen liefern sie den mittleren Term 40.'),
    'formula_diff2': Lesson(
        _BASE['Zweite binomische Formel'],
        '(10 − 2)² = 10² − 2 · 10 · 2 + 2²',
        r'(10-2)^2=10^2-2\cdot10\cdot2+2^2',
        'Das letzte Quadrat ist positiv, weil sich beim Produkt der beiden negativen Terme die Vorzeichen aufheben.'),
    'formula_squares': Lesson(
        _BASE['Differenz zweier Quadrate'],
        '13 · 7 = (10 + 3)(10 − 3)',
        r'13\cdot7=(10+3)(10-3)',
        'Wähle die Mitte der Faktoren als a und den Abstand zur Mitte als b. Die gemischten Produkte heben sich auf.'),
    'formula_linear': Lesson(
        _BASE['Lineare Gleichung'],
        '3x − 12 = 0 ⇔ 3x = 12',
        r'3x-12=0\iff3x=12',
        'Addiere zuerst 12 auf beiden Seiten. Anschließend darfst du durch den Koeffizienten 3 teilen, weil er von null verschieden ist.'),
    'formula_quadratic': Lesson(
        _BASE['Quadratische Gleichung'],
        'a = 1, b = −5, c = 6, D = (−5)² − 4 · 1 · 6 = 1',
        r'a=1,\quad b=-5,\quad c=6,\quad D=(-5)^2-4\cdot1\cdot6=1',
        'Die positive Diskriminante D liefert zwei verschiedene reelle Lösungen. Zur Probe lässt sich der Term als (x − 2)(x − 3) schreiben.'),
    'formula_pq': Lesson(
        Formula(
            'p-q-Formel',
            'x₁,₂ = −p/2 ± √((p/2)² − q)',
            r'x_{1,2}=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}',
            'Die p-q-Formel löst eine quadratische Gleichung der Form x² + px + q = 0. Für reelle Lösungen muss der Ausdruck unter der Wurzel nichtnegativ sein.',
            'Löse x² + 6x + 5 = 0.',
            'x₁,₂ = −3 ± 2 ∈ {−5, −1}',
            r'x_{1,2}=-3\pm2\in\{-5,-1\}'),
        'p = 6, q = 5, (p/2)² − q = 9 − 5 = 4',
        r'p=6,\quad q=5,\quad (p/2)^2-q=9-5=4',
        'Steht vor x² ein anderer Faktor als 1, teile zuerst alle Terme durch diesen Faktor. Er darf nicht null sein.'),
    'formula_vieta': Lesson(
        Formula(
            'Satz von Vieta',
            'x₁ + x₂ = −p, x₁x₂ = q',
            r'x_1+x_2=-p,\qquad x_1x_2=q',
            'Für die beiden Lösungen einer normierten quadratischen Gleichung x² + px + q = 0 bestimmt p ihre Summe und q ihr Produkt. Eine doppelte Lösung zählt zweimal.',
            'Welche Gleichung hat die Lösungen 2 und 7?',
            '(x − 2)(x − 7) = x² − 9x + 14 = 0',
            '(x-2)(x-7)=x^2-9x+14=0'),
        'p = −(2 + 7) = −9, q = 2 · 7 = 14',
        r'p=-(2+7)=-9,\qquad q=2\cdot7=14',
        'Beim Ausmultiplizieren steht die negative Summe der Lösungen vor x. Der konstante Term ist ihr Produkt.'),
    'formula_squarecomplete': Lesson(
        Formula(
            'Quadratische Ergänzung',
            'x² + px + q = (x + p/2)² + q − p²/4',
            r'x^2+px+q=\left(x+\frac p2\right)^2+q-\frac{p^2}4',
            'Durch Ergänzen und anschließendes Abziehen derselben Zahl entsteht aus einem quadratischen Term ein vollständiges Quadrat mit einem konstanten Rest.',
            'Wo liegt das Minimum von f(x) = x² − 8x + 19?',
            'f(x) = (x − 4)² + 3, f(4) = 3',
            r'f(x)=(x-4)^2+3,\qquad f(4)=3'),
        'f(x) = x² − 8x + 16 − 16 + 19',
        'f(x)=x^2-8x+16-16+19',
        'Das Quadrat ist für reelle x mindestens null. Es verschwindet genau bei x = 4, also liegt das Minimum dort.'),
    'formula_sequences': Lesson(
        Formula(
            'Prozente und Folgen',
            'q = 1 + p/100, Bₙ = B₀ · qⁿ',
            r'q=1+\frac{p}{100},\qquad B_n=B_0\cdot q^n',
            'Ein Wachstumsfaktor q beschreibt das Verhältnis eines neuen Wertes zum vorherigen positiven Wert. Eine gleichbleibende prozentuale Änderung erzeugt eine geometrische Folge.',
            'Ein Bestand von 200 wächst zweimal um jeweils 10 Prozent. Wie groß ist er danach?',
            'B₂ = 220 · 1,1 = 242',
            r'B_2=220\cdot1{,}1=242'),
        'q = 1,1, B₁ = 200 · 1,1 = 220',
        r'q=1{,}1,\qquad B_1=200\cdot1{,}1=220',
        'Im zweiten Schritt kommen 22 Einheiten hinzu. Beide Schritte zusammen ergeben einen Zuwachs von 21 Prozent.'),
    'formula_percent': Lesson(
        _BASE['Prozentwert'],
        '15 % = 15/100 = 0,15',
        r'15\,\%=\frac{15}{100}=0{,}15',
        'Multipliziere mit dem Dezimalbruch 0,15. Zur Kontrolle kannst du 10 Prozent und 5 Prozent getrennt berechnen und 24 und 12 addieren.'),
    'formula_change': Lesson(
        _BASE['Prozentuale Änderung'],
        'B − A = 20, 20/80 = 1/4',
        r'B-A=20,\quad\frac{20}{80}=\frac14',
        'Der Anstieg beträgt 25 Prozent. Beim Rückweg von 100 auf 80 ist die Bezugsgröße 100 und der Rückgang beträgt 20 Prozent.'),
    'formula_arith': Lesson(
        _BASE['Arithmetische Folge'],
        'd = 7 − 3 = 4, n − 1 = 6 − 1 = 5',
        r'd=7-3=4,\qquad n-1=6-1=5',
        'Vom ersten bis zum sechsten Glied liegen fünf gleich große Schritte. Wer sechsmal 4 addiert, erhält schon das siebte Glied.'),
    'formula_asum': Lesson(
        _BASE['Arithmetische Summe'],
        '1 + 10 = 2 + 9 = 3 + 8 = 4 + 7 = 5 + 6 = 11',
        '1+10=2+9=3+8=4+7=5+6=11',
        'Paare jeweils das kleinste mit dem größten noch übrigen Glied. Hier entstehen fünf Paare mit der Summe 11.'),
    'formula_geom': Lesson(
        _BASE['Geometrische Folge'],
        'q = 6/3 = 12/6 = 2, n − 1 = 4',
        r'q=\frac63=\frac{12}6=2,\qquad n-1=4',
        'Die vier Verdopplungen führen von 3 über 6, 12 und 24 zum fünften Glied.'),
    'formula_gsum': Lesson(
        Formula(
            'Geometrische Summe',
            'Sₙ = a₁(1 − qⁿ)/(1 − q)',
            r'S_n=a_1\frac{1-q^n}{1-q}',
            'Bei einer geometrischen Folge ist jedes Glied das q-Fache seines Vorgängers. Die Summe der ersten n Glieder lässt sich für q ≠ 1 als Bruch ausdrücken.',
            'Addiere die ersten fünf Glieder der Folge 3, 6, 12, …',
            'S₅ = 3 + 6 + 12 + 24 + 48 = 93',
            'S_5=3+6+12+24+48=93'),
        'S₅ = 3 · (1 − 2⁵)/(1 − 2)',
        r'S_5=3\cdot\frac{1-2^5}{1-2}',
        'Im Sonderfall q = 1 sind alle Glieder gleich und ihre Summe ist n mal das erste Glied.'),
    'formula_infinite': Lesson(
        Formula(
            'Unendliche geometrische Reihe',
            '∑ von k = 0 bis ∞ a₁qᵏ = a₁/(1 − q), |q| < 1',
            r'\sum_{k=0}^{\infty}a_1q^k=\frac{a_1}{1-q},\qquad |q|<1',
            'Für einen Faktor q mit Betrag kleiner als 1 nähern sich die Partialsummen einer geometrischen Reihe einem endlichen Grenzwert.',
            'Welchen Wert hat die Summe 1 + 1/2 + 1/4 + 1/8 + …?',
            'S = 1/(1 − 1/2) = 2',
            r'S=\frac1{1-\frac12}=2'),
        'a₁ = 1, q = 1/2, Sₙ = 2(1 − 2⁻ⁿ)',
        r'a_1=1,\quad q=\frac12,\quad S_n=2(1-2^{-n})',
        'Jeder weitere Summand halbiert den noch fehlenden Abstand zu 2. Keine endliche Teilsumme erreicht in diesem Beispiel den Grenzwert.'),
    'formula_compound': Lesson(
        Formula(
            'Zinseszins',
            'Kₙ = K₀(1 + p/100)ⁿ',
            r'K_n=K_0\left(1+\frac{p}{100}\right)^n',
            'Bei jährlicher Gutschrift werden die Zinsen der Vorjahre mitverzinst. Die Formel setzt einen konstanten Jahreszinssatz von p Prozent und keine weiteren Zahlungen voraus.',
            'Wie hoch ist das Endkapital bei 1 000 Euro Startkapital und 5 Prozent Jahreszins nach zwei Jahren?',
            'K₂ = 1 050 · 1,05 = 1 102,50 Euro',
            r'K_2=1\,050\cdot1{,}05=1\,102{,}50\,\mathrm{Euro}'),
        'K₁ = 1 000 · 1,05 = 1 050 Euro',
        r'K_1=1\,000\cdot1{,}05=1\,050\,\mathrm{Euro}',
        'Im zweiten Jahr kommen 52,50 Euro hinzu. Davon entfallen 2,50 Euro auf die Verzinsung der ersten Zinsgutschrift.'),
    'formula_geometry': Lesson(
        Formula(
            'Geometrie',
            'l′ = kl, A′ = k²A, V′ = k³V',
            r"\ell'=k\ell,\quad A'=k^2A,\quad V'=k^3V",
            'Bei ähnlichen Figuren beschreibt der Maßstab k das Verhältnis entsprechender Längen. Flächen ändern sich mit dem Quadrat und Volumina mit der dritten Potenz von k.',
            'Ein Würfel mit 2 cm Kantenlänge wird auf die doppelte Kantenlänge vergrößert. Wie ändern sich Grundfläche und Volumen?',
            'A′ = 4 · 4 cm² = 16 cm², V′ = 8 · 8 cm³ = 64 cm³',
            r"A'=4\cdot4\,\mathrm{cm}^2=16\,\mathrm{cm}^2,\quad V'=8\cdot8\,\mathrm{cm}^3=64\,\mathrm{cm}^3"),
        'k = 2, A = 4 cm², V = 8 cm³',
        r'k=2,\quad A=4\,\mathrm{cm}^2,\quad V=8\,\mathrm{cm}^3',
        'Auf der Grundfläche liegen vier kleine Quadrate. Zwei solche Schichten ergeben acht kleine Würfel.'),
    'formula_triangle': Lesson(
        _BASE['Dreiecksfläche'],
        'g · h = 8 cm · 5 cm = 40 cm²',
        r'g\cdot h=8\,\mathrm{cm}\cdot5\,\mathrm{cm}=40\,\mathrm{cm}^2',
        'Zwei deckungsgleiche Dreiecke lassen sich zu einem Parallelogramm zusammensetzen. Darum wird das Produkt aus Grundseite und Höhe halbiert.'),
    'formula_pyth': Lesson(
        _BASE['Satz des Pythagoras'],
        'c² = (3 cm)² + (4 cm)² = 25 cm²',
        r'c^2=(3\,\mathrm{cm})^2+(4\,\mathrm{cm})^2=25\,\mathrm{cm}^2',
        'Die Hypotenuse liegt dem rechten Winkel gegenüber. Die Länge c ist positiv. Daher nimmt man die positive Quadratwurzel.'),
    'formula_circ': Lesson(
        _BASE['Kreisumfang'],
        'd = 2r = 8 cm, U = πd',
        r'd=2r=8\,\mathrm{cm},\qquad U=\pi d',
        'Die Länge einer vollständigen Kreislinie ist das π-Fache des Durchmessers. Runde erst nach der Multiplikation.'),
    'formula_disk': Lesson(
        _BASE['Kreisfläche'],
        'r² = (3 cm)² = 9 cm²',
        r'r^2=(3\,\mathrm{cm})^2=9\,\mathrm{cm}^2',
        'Beim Quadrieren des Radius wird auch die Einheit quadriert. Eine Verdopplung des Radius vervierfacht die Fläche.'),
    'formula_ball': Lesson(
        _BASE['Kugelvolumen'],
        'r³ = 27 cm³, (4/3) · 27 = 36',
        r'r^3=27\,\mathrm{cm}^3,\quad\frac43\cdot27=36',
        'Der Rauminhalt hat die Einheit Kubikzentimeter. Der Faktor π bleibt bis zur letzten Rundung erhalten.'),
    'formula_trapezoid': Lesson(
        Formula(
            'Trapezfläche',
            'A = (a + c)h/2',
            r'A=\frac{a+c}{2}h',
            'Die Fläche eines Trapezes ist das Produkt aus dem Mittelwert der parallelen Seiten a und c und ihrem senkrechten Abstand h.',
            'Ein Trapez hat parallele Seiten von 10 cm und 6 cm. Die Höhe beträgt 4 cm. Wie groß ist die Fläche?',
            'A = 8 · 4 cm² = 32 cm²',
            r'A=8\cdot4\,\mathrm{cm}^2=32\,\mathrm{cm}^2'),
        'm = (10 + 6)/2 cm = 8 cm',
        r'm=\frac{10+6}2\,\mathrm{cm}=8\,\mathrm{cm}',
        'Die Mittellinie m verbindet die Mittelpunkte der beiden Schenkel. Ein Rechteck mit Breite m und Höhe h hat dieselbe Fläche.'),
    'formula_cylinder': Lesson(
        Formula(
            'Zylindervolumen',
            'V = πr²h',
            r'V=\pi r^2h',
            'Das Volumen eines geraden Kreiszylinders ist das Produkt aus seiner kreisförmigen Grundfläche und seiner Höhe h.',
            'Berechne den Rauminhalt eines Zylinders mit Radius 2 cm und Höhe 6 cm.',
            'V = 24π cm³ ≈ 75,40 cm³',
            r'V=24\pi\,\mathrm{cm}^3\approx75{,}40\,\mathrm{cm}^3'),
        'G = π · 2² cm² = 4π cm²',
        r'G=\pi\cdot2^2\,\mathrm{cm}^2=4\pi\,\mathrm{cm}^2',
        'Jeder Schnitt parallel zur Grundfläche liefert einen Kreis desselben Radius. Die Höhe geht deshalb als einfacher Faktor ein.'),
    'formula_cone': Lesson(
        Formula(
            'Kegelvolumen',
            'V = πr²h/3',
            r'V=\frac13\pi r^2h',
            'Ein gerader Kreiskegel hat ein Drittel des Volumens eines Zylinders mit gleicher Grundfläche und Höhe. Die Höhe ist der senkrechte Abstand der Spitze von der Grundfläche.',
            'Wie groß ist das Volumen eines Kegels mit Radius 2 cm und Höhe 6 cm?',
            'V = 8π cm³ ≈ 25,13 cm³',
            r'V=8\pi\,\mathrm{cm}^3\approx25{,}13\,\mathrm{cm}^3'),
        'V = π · 2² · 6/3 cm³',
        r'V=\frac{\pi\cdot2^2\cdot6}{3}\,\mathrm{cm}^3',
        'Vergleiche das Zylinderbeispiel mit denselben Maßen. Dreimal das ungerundete Kegelvolumen ergibt das Zylindervolumen.'),
    'formula_trig': Lesson(
        Formula(
            'Trigonometrie',
            'α = arcsin(a/c) = arccos(b/c) = arctan(a/b)',
            r'\alpha=\arcsin\frac ac=\arccos\frac bc=\arctan\frac ab',
            'Im rechtwinkligen Dreieck verknüpfen die Winkelfunktionen einen spitzen Winkel mit Seitenverhältnissen. Die Umkehrfunktionen bestimmen aus einem Verhältnis den Winkel.',
            'Die Gegenkathete misst 3 cm und die Ankathete 4 cm. Welcher Winkel gehört dazu?',
            'α = arctan(0,75) ≈ 36,87°',
            r'\alpha=\arctan(0{,}75)\approx36{,}87^\circ'),
        'tan α = 3/4 = 0,75',
        r'\tan\alpha=\frac34=0{,}75',
        'Die nächsten drei Beispiele verwenden dasselbe Dreieck. Achte beim Berechnen des Winkels auf den Gradmodus des Taschenrechners.'),
    'formula_sin': Lesson(
        _BASE['Sinus'],
        'a = 3 cm, c = 5 cm',
        r'a=3\,\mathrm{cm},\quad c=5\,\mathrm{cm}',
        'Die Gegenkathete berührt den betrachteten Winkel nicht. Der Sinus ist das Verhältnis ihrer Länge zur längsten Seite.'),
    'formula_cos': Lesson(
        _BASE['Kosinus'],
        'b = 4 cm, c = 5 cm',
        r'b=4\,\mathrm{cm},\quad c=5\,\mathrm{cm}',
        'Am Winkel liegen die Ankathete und die Hypotenuse. Beide Längen haben dieselbe Einheit, die sich beim Teilen kürzt.'),
    'formula_tan': Lesson(
        _BASE['Tangens'],
        'sin α / cos α = (3/5)/(4/5)',
        r'\frac{\sin\alpha}{\cos\alpha}=\frac{3/5}{4/5}',
        'Im Quotienten aus Sinus und Kosinus fällt die Hypotenuse heraus. Der Tangens beschreibt zugleich die Steigung.'),
    'formula_trigid': Lesson(
        _BASE['Trigonometrischer Pythagoras'],
        'sin 30° = 1/2, cos 30° = √3/2',
        r'\sin30^\circ=\frac12,\qquad\cos30^\circ=\frac{\sqrt3}2',
        'Beim Quadrieren entstehen die Brüche 1/4 und 3/4. Die Identität gilt für alle reellen Winkel.'),
    'formula_radian': Lesson(
        _BASE['Grad- und Bogenmaß'],
        '90/180 = 1/2',
        r'\frac{90}{180}=\frac12',
        'Ein rechter Winkel ist die Hälfte eines gestreckten Winkels. Der gestreckte Winkel entspricht π Radiant.'),
    'formula_sinerule': Lesson(
        Formula(
            'Sinussatz',
            'a/sin α = b/sin β = c/sin γ',
            r'\frac a{\sin\alpha}=\frac b{\sin\beta}=\frac c{\sin\gamma}',
            'In einem Dreieck ist das Verhältnis jeder Seitenlänge zum Sinus ihres Gegenwinkels gleich. Die Winkel α, β und γ liegen den Seiten a, b und c gegenüber.',
            'Gegeben sind a = 5 cm, α = 30° und β = 45°. Bestimme b.',
            'b = 5 · (√2/2)/(1/2) cm = 5√2 cm ≈ 7,07 cm',
            r'b=5\cdot\frac{\sqrt2/2}{1/2}\,\mathrm{cm}=5\sqrt2\,\mathrm{cm}\approx7{,}07\,\mathrm{cm}'),
        'b = a · sin β / sin α',
        r'b=a\cdot\frac{\sin\beta}{\sin\alpha}',
        'Der größere der beiden Winkel liegt der längeren Seite gegenüber. Das passt zum Ergebnis b > a.'),
    'formula_cosrule': Lesson(
        Formula(
            'Kosinussatz',
            'c² = a² + b² − 2ab cos γ',
            r'c^2=a^2+b^2-2ab\cos\gamma',
            'Der Kosinussatz berechnet die dritte Seite eines Dreiecks aus zwei Seiten und dem eingeschlossenen Winkel γ.',
            'Zwei Seiten messen 5 cm und 8 cm. Der eingeschlossene Winkel beträgt 60°. Bestimme c.',
            'c = √49 cm = 7 cm',
            r'c=\sqrt{49}\,\mathrm{cm}=7\,\mathrm{cm}'),
        'c² = (25 + 64 − 2 · 5 · 8 · 1/2) cm² = 49 cm²',
        r'c^2=(25+64-2\cdot5\cdot8\cdot\tfrac12)\,\mathrm{cm}^2=49\,\mathrm{cm}^2',
        'Bei einem rechten Winkel ist der Kosinus null. Dann bleibt genau der Satz des Pythagoras übrig.'),
    'formula_sumangle': Lesson(
        Formula(
            'Additionstheorem des Sinus',
            'sin(α + β) = sin α cos β + cos α sin β',
            r'\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta',
            'Der Sinus einer Winkelsumme lässt sich durch Sinus und Kosinus der beiden Einzelwinkel ausdrücken.',
            'Berechne den Sinus von 75° aus den bekannten Werten für 45° und 30°.',
            'sin 75° = (√6 + √2)/4 ≈ 0,96593',
            r'\sin75^\circ=\frac{\sqrt6+\sqrt2}{4}\approx0{,}96593'),
        'sin 75° = (√2/2)(√3/2) + (√2/2)(1/2)',
        r'\sin75^\circ=\frac{\sqrt2}2\frac{\sqrt3}2+\frac{\sqrt2}2\frac12',
        'Beide Produkte haben denselben Nenner 4. Fasse zuerst die Zähler zusammen und runde erst am Ende.'),
    'formula_analysis': Lesson(
        Formula(
            'Analysis',
            'f′(x) = lim(h → 0) (f(x + h) − f(x))/h',
            r"f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h",
            'Die Ableitung ist der Grenzwert der mittleren Änderungsrate, wenn der Abstand der beiden betrachteten Stellen gegen null geht und der Grenzwert existiert.',
            'Bestimme die Steigung von f(x) = x² bei x = 2 über den Grenzwert.',
            'f′(2) = lim(h → 0) (4 + h) = 4',
            r"f'(2)=\lim_{h\to0}(4+h)=4"),
        '((2 + h)² − 4)/h = (4h + h²)/h = 4 + h, h ≠ 0',
        r'\frac{(2+h)^2-4}h=\frac{4h+h^2}h=4+h,\quad h\ne0',
        'Kürze h vor dem Grenzübergang. Das direkte Einsetzen von null in den ursprünglichen Bruch wäre eine Division durch null.'),
    'formula_secant': Lesson(
        _BASE['Differenzenquotient'],
        'f(1) = 1, f(3) = 9, Δx = 2',
        r'f(1)=1,\quad f(3)=9,\quad\Delta x=2',
        'Die Sekante steigt um 8 Einheiten bei 2 Einheiten nach rechts. Die Reihenfolge der beiden Punkte muss in Zähler und Nenner übereinstimmen.'),
    'formula_powerdiff': Lesson(
        _BASE['Potenzregel'],
        'f(x) = x³ ⇒ f′(x) = 3x²',
        r"f(x)=x^3\implies f'(x)=3x^2",
        'Leite zuerst die Funktion ab und setze anschließend die Stelle 2 ein. Der Funktionswert selbst wäre dort 8.'),
    'formula_product': Lesson(
        _BASE['Produktregel'],
        'u = x, v = x + 1, u′ = v′ = 1',
        r"u=x,\quad v=x+1,\quad u'=v'=1",
        'Zur Gegenprobe kannst du das Produkt zuerst zu x² + x ausmultiplizieren. Die Ableitung 2x + 1 ergibt an der Stelle 3 ebenfalls 7.'),
    'formula_chain': Lesson(
        _BASE['Kettenregel'],
        'g(x) = 2x + 1, g′(x) = 2, h′(x) = 2g(x) · 2',
        r"g(x)=2x+1,\quad g'(x)=2,\quad h'(x)=2g(x)\cdot2",
        'Die äußere Funktion quadriert den inneren Wert 5. Der zweite Faktor 2 stammt von der inneren Ableitung.'),
    'formula_integral': Lesson(
        _BASE['Bestimmtes Integral'],
        'F(x) = x², F′(x) = 2x',
        r"F(x)=x^2,\quad F'(x)=2x",
        'Die Gerade begrenzt hier mit der x-Achse und der rechten Intervallgrenze ein Dreieck der Grundseite 3 und der Höhe 6. Dessen Fläche ist ebenfalls 9.'),
    'formula_quotient': Lesson(
        Formula(
            'Quotientenregel',
            '(u/v)′ = (u′v − uv′)/v²',
            r"\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}",
            'Sind u und v differenzierbar und ist der Nenner v an der betrachteten Stelle ungleich null, lässt sich die Ableitung des Quotienten aus beiden Ableitungen bilden.',
            'Bestimme die Steigung von f(x) = x/(x + 1) bei x = 2.',
            'f′(2) = 1/3² = 1/9',
            r"f'(2)=\frac1{3^2}=\frac19"),
        'f′(x) = ((x + 1) − x)/(x + 1)² = 1/(x + 1)²',
        r"f'(x)=\frac{(x+1)-x}{(x+1)^2}=\frac1{(x+1)^2}",
        'Die Stelle −1 ist aus dem Definitionsbereich ausgeschlossen. Vertauschst du die Produkte im Zähler, ändert sich das Vorzeichen.'),
    'formula_primitive': Lesson(
        Formula(
            'Stammfunktion einer Potenz',
            '∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C',
            r'\int x^n\,\mathrm dx=\frac{x^{n+1}}{n+1}+C',
            'Eine Stammfunktion F von f erfüllt F′ = f. Für ganzzahlige n ≥ 0 erhöht man den Exponenten um eins und teilt durch den neuen Exponenten.',
            'Finde alle Stammfunktionen von f(x) = 6x².',
            'F(x) = 2x³ + C, F′(x) = 6x²',
            r"F(x)=2x^3+C,\quad F'(x)=6x^2"),
        '∫ 6x² dx = 6 · x³/3 + C',
        r'\int6x^2\,\mathrm dx=6\cdot\frac{x^3}3+C',
        'Die Konstante C kann jede reelle Zahl sein, da sie beim Ableiten verschwindet.'),
    'formula_tangent': Lesson(
        Formula(
            'Tangentengleichung',
            't(x) = f(a) + f′(a)(x − a)',
            "t(x)=f(a)+f'(a)(x-a)",
            'Die Tangente an den Graphen von f an der Stelle a verläuft durch den Punkt (a | f(a)) und hat bei differenzierbarem f die Steigung f′(a).',
            'Bestimme die Tangente an f(x) = x² bei a = 2.',
            't(x) = 4 + 4(x − 2) = 4x − 4',
            't(x)=4+4(x-2)=4x-4'),
        'f(2) = 4, f′(2) = 2 · 2 = 4',
        r"f(2)=4,\qquad f'(2)=2\cdot2=4",
        'Die Tangente und die Sekante durch die Punkte (1 | 1) und (3 | 9) sind in diesem Beispiel parallel. Sie haben verschiedene Achsenabschnitte.'),
    'formula_stats': Lesson(
        Formula(
            'Statistik und Zufall',
            'h(A) = H(A)/n, n > 0',
            r'h(A)=\frac{H(A)}n,\qquad n>0',
            'Die relative Häufigkeit h eines Ereignisses A ist der Anteil seiner Treffer an n Beobachtungen. Die Wahrscheinlichkeit P(A) folgt dagegen aus einem Modell.',
            'Ein fairer Würfel zeigt bei 30 Würfen sechsmal die Sechs. Vergleiche Beobachtung und Modell.',
            'h(A) = 6/30 = 0,2 > 1/6',
            r'h(A)=\frac6{30}=0{,}2>\frac16'),
        'H(A) = 6, n = 30, P(A) = 1/6',
        r'H(A)=6,\quad n=30,\quad P(A)=\frac16',
        'Eine Abweichung in einer endlichen Stichprobe ist auch bei einem fairen Würfel möglich.'),
    'formula_mean': Lesson(
        _BASE['Arithmetisches Mittel'],
        'n = 3, 2 + 4 + 9 = 15',
        r'n=3,\quad 2+4+9=15',
        'Würde man die Summe gleichmäßig verteilen, erhielte jeder der drei Werte den Anteil 5.'),
    'formula_range': Lesson(
        _BASE['Spannweite'],
        'x_min = 4, x_max = 13',
        r'x_{\min}=4,\qquad x_{\max}=13',
        'Die inneren Werte haben keinen Einfluss auf die Spannweite. Ein einzelner weit entfernter Messwert kann sie stark vergrößern.'),
    'formula_laplace': Lesson(
        _BASE['Laplace-Wahrscheinlichkeit'],
        'Ω = {1, 2, 3, 4, 5, 6}, A = {2, 4, 6}',
        r'\Omega=\{1,2,3,4,5,6\},\quad A=\{2,4,6\}',
        'Jede Augenzahl tritt mit derselben Wahrscheinlichkeit auf. Genau drei der sechs Ergebnisse sind gerade.'),
    'formula_complement': Lesson(
        _BASE['Gegenereignis'],
        'A = {6}, Ā = {1, 2, 3, 4, 5}',
        r'A=\{6\},\quad\bar A=\{1,2,3,4,5\}',
        'In jedem Wurf tritt genau eines der beiden Ereignisse ein. Ihre Wahrscheinlichkeiten summieren sich deshalb zu 1.'),
    'formula_choose': Lesson(
        _BASE['Binomialkoeffizient'],
        '5 · 4 = 20, 2! = 2',
        r'5\cdot4=20,\quad2!=2',
        'Zählt man zuerst mit Reihenfolge, erscheint jedes Zweierteam doppelt. Teile die 20 Möglichkeiten durch 2.'),
    'formula_variance': Lesson(
        Formula(
            'Empirische Varianz',
            'v = (1/n) ∑ᵢ (xᵢ − x̄)²',
            r'v=\frac1n\sum_{i=1}^{n}(x_i-\bar x)^2',
            'Die empirische Varianz mit Divisor n ist der Mittelwert der quadrierten Abweichungen vom arithmetischen Mittel einer nichtleeren Datenreihe.',
            'Berechne die Varianz der vier Messwerte 2, 4, 4 und 6.',
            'v = ((−2)² + 0² + 0² + 2²)/4 = 2',
            r'v=\frac{(-2)^2+0^2+0^2+2^2}4=2'),
        'x̄ = (2 + 4 + 4 + 6)/4 = 4',
        r'\bar x=\frac{2+4+4+6}4=4',
        'Hier wird die vorliegende Datenreihe beschrieben. Für die korrigierte Stichprobenvarianz teilt man bei n > 1 durch n − 1.'),
    'formula_conditional': Lesson(
        Formula(
            'Bedingte Wahrscheinlichkeit',
            'P(A gegeben B) = P(A ∩ B)/P(B)',
            r'P(A\mid B)=\frac{P(A\cap B)}{P(B)}',
            'Die bedingte Wahrscheinlichkeit von A unter der Voraussetzung B betrachtet nur die Fälle, in denen B eintritt. Voraussetzung ist P(B) > 0.',
            'Ein fairer Würfel zeigt eine gerade Zahl. Wie wahrscheinlich ist eine Zahl größer als 3?',
            'P(A gegeben B) = (2/6)/(3/6) = 2/3',
            r'P(A\mid B)=\frac{2/6}{3/6}=\frac23'),
        'B = {2, 4, 6}, A ∩ B = {4, 6}',
        r'B=\{2,4,6\},\qquad A\cap B=\{4,6\}',
        'Die Information über die gerade Augenzahl verkleinert die Menge der möglichen Ergebnisse von sechs auf drei.'),
    'formula_binomial': Lesson(
        Formula(
            'Binomialverteilung',
            'P(X = k) = C(n,k)pᵏ(1 − p)ⁿ⁻ᵏ',
            r'P(X=k)=\binom nk p^k(1-p)^{n-k}',
            'Bei n unabhängigen Versuchen mit derselben Trefferwahrscheinlichkeit p beschreibt die Binomialverteilung die Anzahl X der Treffer. Hier gilt 0 < p < 1 und k ist eine ganze Zahl zwischen 0 und n.',
            'Wie wahrscheinlich ist genau zweimal Kopf bei drei unabhängigen Würfen einer fairen Münze?',
            'P(X = 2) = 3 · (1/2)² · 1/2 = 3/8',
            r'P(X=2)=3\cdot\left(\frac12\right)^2\cdot\frac12=\frac38'),
        'C(3,2) = 3, p = 1/2',
        r'\binom32=3,\qquad p=\frac12',
        'Zahl kann an erster, zweiter oder dritter Stelle stehen. Jede dieser drei Folgen hat Wahrscheinlichkeit 1/8.'),
    'formula_powers': Lesson(
        Formula(
            'Potenzen, Wurzeln und Logarithmen',
            'aⁿ = b ⇔ ⁿ√b = a ⇔ logₐ b = n',
            r'a^n=b\iff\sqrt[n]b=a\iff\log_a b=n',
            'Eine Potenz verknüpft Basis, Exponent und Wert. Die Wurzel bestimmt bei positivem Wert die positive Basis, der Logarithmus den gesuchten Exponenten. Hier sei a > 0, a ≠ 1 und n eine positive ganze Zahl.',
            'Welche drei Aussagen gehören zur dritten Potenz von 2?',
            '∛8 = 2, log₂ 8 = 3',
            r'\sqrt[3]8=2,\qquad\log_2 8=3'),
        '2³ = 2 · 2 · 2 = 8',
        r'2^3=2\cdot2\cdot2=8',
        'Die Kubikwurzel fragt nach der Zahl, die dreimal als Faktor vorkommt. Der Zweierlogarithmus fragt, wie oft die 2 als Faktor vorkommt.'),
    'formula_mul_power': Lesson(
        Formula(
            'Produkt gleicher Basen',
            'aᵐ · aⁿ = aᵐ⁺ⁿ',
            r'a^m\cdot a^n=a^{m+n}',
            'Beim Multiplizieren von Potenzen mit derselben positiven Basis werden die Exponenten addiert.',
            'Berechne 2³ · 2⁴.',
            '2⁷ = 128',
            '2^7=128'),
        '2³ · 2⁴ = 2³⁺⁴',
        r'2^3\cdot2^4=2^{3+4}',
        'Die erste Potenz liefert drei Faktoren 2 und die zweite vier weitere. Zusammen sind es sieben.'),
    'formula_div_power': Lesson(
        Formula(
            'Quotient gleicher Basen',
            'aᵐ/aⁿ = aᵐ⁻ⁿ',
            r'\frac{a^m}{a^n}=a^{m-n}',
            'Beim Dividieren von Potenzen derselben positiven Basis wird der Exponent des Nenners von dem des Zählers abgezogen.',
            'Vereinfache 3⁶/3⁴.',
            '3² = 9',
            '3^2=9'),
        '3⁶/3⁴ = 3⁶⁻⁴',
        r'\frac{3^6}{3^4}=3^{6-4}',
        'Vier der sechs Faktoren im Zähler kürzen sich gegen die vier Faktoren im Nenner.'),
    'formula_nested': Lesson(
        Formula(
            'Potenz einer Potenz',
            '(aᵐ)ⁿ = aᵐⁿ',
            '(a^m)^n=a^{mn}',
            'Wird eine Potenz mit positiver Basis erneut potenziert, multipliziert man die beiden Exponenten.',
            'Berechne (2³)².',
            '2⁶ = 64',
            '2^6=64'),
        '(2³)² = 2³ · 2³',
        r'(2^3)^2=2^3\cdot2^3',
        'Die Klammern entscheiden. Ohne diese Klammern hat 2 hoch (3 hoch 2) den Wert 512.'),
    'formula_negative': Lesson(
        Formula(
            'Negativer Exponent',
            'a⁻ⁿ = 1/aⁿ',
            r'a^{-n}=\frac1{a^n}',
            'Ein negatives Vorzeichen im ganzzahligen Exponenten bezeichnet die Kehrwertbildung. Die Basis darf nicht null sein.',
            'Schreibe 5⁻³ als Bruch und als Dezimalzahl.',
            '5⁻³ = 1/125 = 0,008',
            r'5^{-3}=\frac1{125}=0{,}008'),
        '5³ = 5 · 5 · 5 = 125',
        r'5^3=5\cdot5\cdot5=125',
        'Die Probe durch Multiplikation mit 125 ergibt 1.'),
    'formula_fractional': Lesson(
        Formula(
            'Gebrochener Exponent',
            'a^(m/n) = (ⁿ√a)ᵐ',
            r'a^{m/n}=\left(\sqrt[n]a\right)^m',
            'Für a > 0, ganzzahliges m und eine positive ganze Zahl n bestimmt der Nenner den Wurzelgrad und der Zähler die Potenz.',
            'Berechne 27 hoch zwei Drittel.',
            '27^(2/3) = 3² = 9',
            '27^{2/3}=3^2=9'),
        '∛27 = 3',
        r'\sqrt[3]{27}=3',
        'Ziehe hier zuerst die Kubikwurzel. Dann lässt sich der kleinere Wert leicht quadrieren.'),
    'formula_root_product': Lesson(
        Formula(
            'Wurzel eines Produkts',
            '√(ab) = √a · √b',
            r'\sqrt{ab}=\sqrt a\cdot\sqrt b',
            'Die Quadratwurzel eines Produkts zweier nichtnegativer reeller Zahlen ist das Produkt ihrer Quadratwurzeln.',
            'Ziehe aus √72 einen möglichst großen ganzzahligen Faktor.',
            '√72 = √36 · √2 = 6√2',
            r'\sqrt{72}=\sqrt{36}\cdot\sqrt2=6\sqrt2'),
        '72 = 36 · 2',
        r'72=36\cdot2',
        'Die größte Quadratzahl, die 72 teilt, ist 36. Bei einer Summe unter der Wurzel gilt diese Zerlegung im Allgemeinen nicht.'),
    'formula_log_product': Lesson(
        Formula(
            'Logarithmus eines Produkts',
            'logᵦ(xy) = logᵦ x + logᵦ y',
            r'\log_b(xy)=\log_b x+\log_b y',
            'Für positive Faktoren x und y verwandelt ein Logarithmus zur Basis b > 0 mit b ≠ 1 ein Produkt in eine Summe.',
            'Berechne log₂ 32 durch Zerlegen von 32 in 4 und 8.',
            'log₂(4 · 8) = 2 + 3 = 5',
            r'\log_2(4\cdot8)=2+3=5'),
        'log₂ 4 = 2, log₂ 8 = 3',
        r'\log_2 4=2,\qquad\log_2 8=3',
        'Zur Kontrolle ist 2⁵ = 32. Die Summe der Exponenten entspricht dem Produkt der Potenzen.'),
    'formula_log_base': Lesson(
        Formula(
            'Basiswechsel',
            'logᵦ x = log_c(x) / log_c(b)',
            r'\log_b x=\frac{\log_c x}{\log_c b}',
            'Für x > 0 lassen sich Logarithmen zu einer Basis b durch Logarithmen zu einer anderen Basis c berechnen. Beide Basen müssen positiv und von 1 verschieden sein.',
            'Berechne log₄ 8 mit Zweierlogarithmen.',
            'log₄ 8 = 3/2 = 1,5',
            r'\log_4 8=\frac32=1{,}5'),
        'log₂ 8 = 3, log₂ 4 = 2',
        r'\log_2 8=3,\qquad\log_2 4=2',
        'Als Probe ergibt die dritte Potenz der Quadratwurzel aus 4 den Wert 8.'),
    'formula_functions': Lesson(
        Formula(
            'Funktionen und Koordinaten',
            'G = {(x | f(x)) mit x ∈ D}',
            r'G=\{(x\mid f(x))\,:\,x\in D\}',
            'Eine Funktion ordnet jedem x ihres Definitionsbereichs genau einen Wert f(x) zu. Ihr Graph besteht aus den Punkten mit den Koordinaten x und f(x).',
            'Liegt der Punkt P(3 | 7) auf dem Graphen von f(x) = 2x + 1?',
            'P = (3 | 7) ∈ G',
            r'P=(3\mid7)\in G'),
        'f(3) = 2 · 3 + 1 = 7',
        r'f(3)=2\cdot3+1=7',
        'Die berechnete zweite Koordinate stimmt mit der gegebenen überein. Damit liegt P auf der Geraden.'),
    'formula_slope': Lesson(
        Formula(
            'Steigung einer Geraden',
            'm = (y₂ − y₁)/(x₂ − x₁)',
            r'm=\frac{y_2-y_1}{x_2-x_1}',
            'Die Steigung m ist die Änderung der y-Koordinate je Einheit in x-Richtung. Die beiden verwendeten Punkte müssen verschiedene x-Koordinaten haben.',
            'Bestimme die Steigung durch A(1 | 3) und B(3 | 7).',
            'm = 4/2 = 2',
            r'm=\frac42=2'),
        'Δy = 7 − 3 = 4, Δx = 3 − 1 = 2',
        r'\Delta y=7-3=4,\qquad\Delta x=3-1=2',
        'Pro Schritt nach rechts steigt die Gerade um zwei Einheiten.'),
    'formula_line': Lesson(
        Formula(
            'Geradengleichung',
            'y = mx + b, b = y₁ − mx₁',
            r'y=mx+b,\qquad b=y_1-mx_1',
            'Eine nicht senkrechte Gerade ist durch ihre Steigung m und ihren Schnittpunkt (0 | b) mit der y-Achse bestimmt.',
            'Eine Gerade mit Steigung 2 verläuft durch A(1 | 3). Wie lautet ihre Gleichung?',
            'y = 2x + 1',
            'y=2x+1'),
        'b = 3 − 2 · 1 = 1',
        r'b=3-2\cdot1=1',
        'Auch der Punkt B(3 | 7) erfüllt die Gleichung. Beide Punkte bestimmen dieselbe Gerade wie im Steigungsbeispiel.'),
    'formula_intersect': Lesson(
        Formula(
            'Schnittpunkt zweier Geraden',
            'm₁x + b₁ = m₂x + b₂ ⇒ x = (b₂ − b₁)/(m₁ − m₂)',
            r'm_1x+b_1=m_2x+b_2\implies x=\frac{b_2-b_1}{m_1-m_2}',
            'Im Schnittpunkt liefern beide Geraden zum selben x denselben y-Wert. Bei verschiedenen Steigungen gibt es genau eine Lösung.',
            'Wo schneiden sich y = 2x + 1 und y = −x + 7?',
            'x = 2, y = 5, S = (2 | 5)',
            r'x=2,\quad y=5,\quad S=(2\mid5)'),
        '2x + 1 = −x + 7 ⇔ 3x = 6',
        r'2x+1=-x+7\iff3x=6',
        'Setze x = 2 in beide Geradengleichungen ein. Beide liefern y = 5.'),
    'formula_distance': Lesson(
        Formula(
            'Abstand zweier Punkte',
            'd = √((x₂ − x₁)² + (y₂ − y₁)²)',
            r'd=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}',
            'Der euklidische Abstand zweier Punkte der Ebene ist die Länge ihrer direkten Verbindung.',
            'Wie weit liegen A(1 | 2) und B(4 | 6) auseinander?',
            'd = √(3² + 4²) = 5',
            r'd=\sqrt{3^2+4^2}=5'),
        'Δx = 4 − 1 = 3, Δy = 6 − 2 = 4',
        r'\Delta x=4-1=3,\qquad\Delta y=6-2=4',
        'Die beiden Koordinatendifferenzen bilden die Katheten eines rechtwinkligen Dreiecks.'),
    'formula_midpoint': Lesson(
        Formula(
            'Mittelpunkt einer Strecke',
            'M = ((x₁ + x₂)/2 | (y₁ + y₂)/2)',
            r'M=\left(\frac{x_1+x_2}2\,\middle|\,\frac{y_1+y_2}2\right)',
            'Die Koordinaten des Mittelpunkts einer Strecke sind die arithmetischen Mittel der entsprechenden Endpunktkoordinaten.',
            'Bestimme den Mittelpunkt zwischen A(1 | 2) und B(4 | 6).',
            'M = (2,5 | 4), AM = MB = 2,5',
            r'M=(2{,}5\mid 4),\qquad \overline{AM}=\overline{MB}=2{,}5'),
        'xₘ = (1 + 4)/2 = 2,5, yₘ = (2 + 6)/2 = 4',
        r'x_M=\frac{1+4}2=2{,}5,\qquad y_M=\frac{2+6}2=4',
        'Die volle Strecke ist 5 Einheiten lang. Der Mittelpunkt liegt von beiden Endpunkten gleich weit entfernt.'),
    'formula_vertex': Lesson(
        Formula(
            'Scheitelpunkt einer Parabel',
            'xₛ = −b/(2a), yₛ = f(xₛ)',
            r'x_S=-\frac b{2a},\qquad y_S=f(x_S)',
            'Für f(x) = ax² + bx + c mit a ≠ 0 ist der Scheitelpunkt bei positivem a ein Tiefpunkt und bei negativem a ein Hochpunkt.',
            'Finde den Scheitelpunkt von f(x) = x² − 4x + 5.',
            'S = (2 | 1), f(x) = (x − 2)² + 1',
            r'S=(2\mid1),\qquad f(x)=(x-2)^2+1'),
        'xₛ = 4/2 = 2, f(2) = 4 − 8 + 5 = 1',
        r'x_S=\frac42=2,\quad f(2)=4-8+5=1',
        'Die Parabel öffnet sich nach oben. Ihr kleinster Funktionswert ist 1.'),
    'formula_circle': Lesson(
        Formula(
            'Kreisgleichung',
            '(x − u)² + (y − v)² = r²',
            '(x-u)^2+(y-v)^2=r^2',
            'Alle Punkte einer Kreislinie haben denselben Abstand r > 0 vom Mittelpunkt M mit den Koordinaten u und v.',
            'Gehört P(4 | 6) zum Kreis um M(1 | 2) mit Radius 5?',
            '9 + 16 = 25 = 5²',
            '9+16=25=5^2'),
        '(4 − 1)² + (6 − 2)² = 3² + 4²',
        '(4-1)^2+(6-2)^2=3^2+4^2',
        'Der Punkt liegt genau auf der Kreislinie. Ein kleineres Abstandsquadrat würde einen Punkt im Inneren beschreiben.'),
    'formula_inverse': Lesson(
        Formula(
            'Umkehrfunktion',
            'f⁻¹(x) = (x − b)/m',
            r'f^{-1}(x)=\frac{x-b}m',
            'Die Umkehrfunktion einer bijektiven Funktion vertauscht Eingabe und Ausgabe. Für eine Gerade f(x) = mx + b auf den reellen Zahlen muss m ≠ 0 gelten.',
            'Bestimme die Umkehrfunktion von f(x) = 2x + 1 und berechne das Urbild von 7.',
            'f⁻¹(x) = (x − 1)/2, f⁻¹(7) = 3',
            r'f^{-1}(x)=\frac{x-1}2,\qquad f^{-1}(7)=3'),
        'y = 2x + 1 ⇔ x = (y − 1)/2',
        r'y=2x+1\iff x=\frac{y-1}2',
        'Die Probe f(3) = 7 führt zum Ausgangswert zurück. Das hochgestellte −1 bezeichnet hier die Umkehrfunktion.'),
    'formula_linear_algebra': Lesson(
        Formula(
            'Vektoren und Matrizen',
            'y = Ax, yᵢ = ∑ von j = 1 bis n aᵢⱼxⱼ',
            r'y=Ax,\qquad y_i=\sum_{j=1}^n a_{ij}x_j',
            'Eine reelle Matrix mit m Zeilen und n Spalten ordnet einem Vektor mit n Komponenten einen Vektor mit m Komponenten zu. Jede Ausgabe ist das Skalarprodukt einer Zeile mit dem Eingabevektor.',
            'Eine Abbildung verdoppelt die erste und verdreifacht die zweite Koordinate. Was wird aus (2, 1)?',
            'Ax = (2 · 2, 3 · 1)ᵀ = (4, 3)ᵀ',
            r'Ax=\begin{pmatrix}2\cdot2\\3\cdot1\end{pmatrix}=\begin{pmatrix}4\\3\end{pmatrix}'),
        'A = [[2, 0], [0, 3]], x = (2, 1)ᵀ',
        r'A=\begin{pmatrix}2&0\\0&3\end{pmatrix},\qquad x=\begin{pmatrix}2\\1\end{pmatrix}',
        'Die Einträge außerhalb der Diagonale sind null. Jede Koordinate wird daher unabhängig von der anderen gestreckt.'),
    'formula_vadd': Lesson(
        Formula(
            'Vektoraddition',
            '(u + v)ᵢ = uᵢ + vᵢ',
            '(u+v)_i=u_i+v_i',
            'Zwei Vektoren derselben Dimension werden addiert, indem man jeweils die Komponenten an derselben Position addiert.',
            'Addiere die Verschiebungen u = (3, 1) und v = (−1, 2).',
            'u + v = (2, 3)',
            r'u+v=\begin{pmatrix}3\\1\end{pmatrix}+\begin{pmatrix}-1\\2\end{pmatrix}=\begin{pmatrix}2\\3\end{pmatrix}'),
        '3 + (−1) = 2, 1 + 2 = 3',
        r'3+(-1)=2,\quad1+2=3',
        'Setzt man den zweiten Pfeil an die Spitze des ersten, zeigt der Summenvektor vom ursprünglichen Startpunkt zum neuen Endpunkt.'),
    'formula_norm': Lesson(
        Formula(
            'Vektorlänge',
            '‖v‖ = √(v₁² + … + vₙ²)',
            r'\lVert v\rVert=\sqrt{v_1^2+\cdots+v_n^2}',
            'Die euklidische Norm ist die Länge eines reellen Vektors. Sie ergibt sich aus der Wurzel der Summe seiner Komponentenquadrate.',
            'Wie lang ist der Vektor v = (2, −3, 6)?',
            '‖v‖ = √49 = 7',
            r'\lVert v\rVert=\sqrt{49}=7'),
        '‖v‖² = 2² + (−3)² + 6² = 49',
        r'\lVert v\rVert^2=2^2+(-3)^2+6^2=49',
        'Die negative zweite Komponente trägt nach dem Quadrieren den positiven Wert 9 bei.'),
    'formula_dot': Lesson(
        Formula(
            'Skalarprodukt',
            'u · v = ∑ von i = 1 bis n uᵢvᵢ',
            r'u\cdot v=\sum_{i=1}^{n}u_iv_i',
            'Das reelle Standardskalarprodukt zweier gleich langer Komponentenlisten ist die Summe der paarweisen Produkte. Das Ergebnis ist eine Zahl.',
            'Stehen u = (3, 4) und v = (−4, 3) senkrecht aufeinander?',
            'u · v = −12 + 12 = 0',
            r'u\cdot v=-12+12=0'),
        'u · v = 3 · (−4) + 4 · 3',
        r'u\cdot v=3\cdot(-4)+4\cdot3',
        'Beide Vektoren sind von null verschieden. Das verschwindende Skalarprodukt zeigt, dass sie einen rechten Winkel einschließen.'),
    'formula_angle': Lesson(
        Formula(
            'Winkel zwischen Vektoren',
            'α = arccos((u · v)/(‖u‖ ‖v‖))',
            r'\alpha=\arccos\left(\frac{u\cdot v}{\lVert u\rVert\lVert v\rVert}\right)',
            'Für zwei von null verschiedene reelle Vektoren liefert das normierte Skalarprodukt den Kosinus des eingeschlossenen Winkels zwischen 0 und π.',
            'Welchen Winkel schließen u = (1, 0) und v = (1, 1) ein?',
            'α = arccos(1/√2) = 45°',
            r'\alpha=\arccos\left(\frac1{\sqrt2}\right)=45^\circ'),
        'u · v = 1, ‖u‖ = 1, ‖v‖ = √2',
        r'u\cdot v=1,\quad\lVert u\rVert=1,\quad\lVert v\rVert=\sqrt2',
        'Der erste Vektor liegt auf der positiven x-Achse. Der zweite zeigt entlang der Winkelhalbierenden des ersten Quadranten.'),
    'formula_cross': Lesson(
        Formula(
            'Kreuzprodukt',
            'u × v = (u₂v₃ − u₃v₂, u₃v₁ − u₁v₃, u₁v₂ − u₂v₁)',
            r'u\times v=\begin{pmatrix}u_2v_3-u_3v_2\\u_3v_1-u_1v_3\\u_1v_2-u_2v_1\end{pmatrix}',
            'Das Kreuzprodukt zweier dreidimensionaler reeller Vektoren steht senkrecht auf beiden. Seine Länge ist die Fläche des aufgespannten Parallelogramms.',
            'Berechne das Kreuzprodukt für u = (2, 0, 0) und v = (0, 3, 0).',
            'u × v = (0, 0, 6)',
            r'u\times v=(0,0,6)'),
        'u₁v₂ − u₂v₁ = 2 · 3 − 0 · 0 = 6',
        r'u_1v_2-u_2v_1=2\cdot3-0\cdot0=6',
        'Die ersten beiden Komponenten verschwinden. Vertauscht man die Reihenfolge der Vektoren, zeigt der Pfeil in die entgegengesetzte Richtung.'),
    'formula_matrix': Lesson(
        Formula(
            'Matrixmultiplikation',
            'C = AB, cᵢⱼ = ∑ von k = 1 bis n aᵢₖbₖⱼ',
            r'C=AB,\qquad c_{ij}=\sum_{k=1}^n a_{ik}b_{kj}',
            'Eine Matrix A mit n Spalten lässt sich mit einer Matrix B mit n Zeilen multiplizieren. Für jeden Eintrag des Produkts C multipliziert man die zugehörige Zeile mit der zugehörigen Spalte.',
            'Multipliziere A = [[1, 2], [0, 1]] mit B = [[3, 1], [2, 4]].',
            'AB = [[7, 9], [2, 4]]',
            r'\begin{pmatrix}1&2\\0&1\end{pmatrix}\begin{pmatrix}3&1\\2&4\end{pmatrix}=\begin{pmatrix}7&9\\2&4\end{pmatrix}'),
        'c₁₁ = 1 · 3 + 2 · 2 = 7, c₁₂ = 1 · 1 + 2 · 4 = 9',
        r'c_{11}=1\cdot3+2\cdot2=7,\quad c_{12}=1\cdot1+2\cdot4=9',
        'Die zweite Zeile von A trägt die Gewichte 0 und 1. Deshalb übernimmt das Produkt die zweite Zeile von B unverändert.'),
    'formula_det': Lesson(
        Formula(
            'Determinante einer 2×2-Matrix',
            'det([[a, b], [c, d]]) = ad − bc',
            r'\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc',
            'Die Determinante einer ebenen linearen Abbildung ist der orientierte Flächenfaktor. Ihr Betrag gibt an, mit welchem Faktor sich Flächen ändern.',
            'Berechne die Determinante von A = [[3, 1], [2, 4]].',
            'det A = 12 − 2 = 10',
            r'\det A=12-2=10'),
        'ad = 3 · 4 = 12, bc = 1 · 2 = 2',
        r'ad=3\cdot4=12,\quad bc=1\cdot2=2',
        'Das Einheitsquadrat wird auf ein Parallelogramm mit Fläche 10 abgebildet. Das positive Vorzeichen zeigt, dass die Orientierung erhalten bleibt.'),
    'formula_inv': Lesson(
        Formula(
            'Inverse einer 2×2-Matrix',
            'A⁻¹ = [[d, −b], [−c, a]]/(ad − bc)',
            r'A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}',
            'Die Inverse macht eine lineare Abbildung rückgängig. Für A mit den Zeilen (a, b) und (c, d) existiert sie genau dann, wenn ad − bc ≠ 0 gilt.',
            'Bestimme die Inverse von A = [[3, 1], [2, 4]].',
            'A⁻¹ = (1/10) · [[4, −1], [−2, 3]]',
            r'A^{-1}=\frac1{10}\begin{pmatrix}4&-1\\-2&3\end{pmatrix}'),
        'det A = 3 · 4 − 1 · 2 = 10',
        r'\det A=3\cdot4-1\cdot2=10',
        'Vertausche die Einträge der Hauptdiagonale und wechsle die Vorzeichen der beiden anderen Einträge. Zur Probe muss das Produkt mit A die Einheitsmatrix ergeben.'),
    'formula_counting': Lesson(
        Formula(
            'Zahlentheorie und Kombinatorik',
            'N = n₁ · n₂ · … · nₖ',
            r'N=n_1\cdot n_2\cdots n_k',
            'Das Produktprinzip zählt mehrstufige Entscheidungen. Gibt es für jede bisherige Wahl jeweils gleich viele Fortsetzungen, multipliziert man die Anzahlen der Möglichkeiten.',
            'Ein Menü bietet zwei Vorspeisen, drei Hauptgerichte und zwei Nachspeisen. Wie viele Menüs mit je einem Gericht pro Gang gibt es?',
            'N = 6 · 2 = 12',
            r'N=6\cdot2=12'),
        '2 · 3 = 6',
        r'2\cdot3=6',
        'Zu jeder der sechs Kombinationen der ersten beiden Gänge stehen noch zwei Nachspeisen zur Verfügung.'),
    'formula_division': Lesson(
        Formula(
            'Division mit Rest',
            'a = bq + r, 0 ≤ r < b',
            r'a=bq+r,\quad 0\le r<b',
            'Bei der Division einer ganzen Zahl a durch eine positive ganze Zahl b sind ganzzahliger Quotient q und Rest r mit 0 ≤ r < b eindeutig bestimmt.',
            'Verteile 29 Kugeln in volle Gruppen von jeweils 6. Wie viele bleiben übrig?',
            '29 = 6 · 4 + 5, r = 5',
            r'29=6\cdot4+5,\quad r=5'),
        '4 · 6 = 24 ≤ 29 < 30 = 5 · 6',
        r'4\cdot6=24\le29<30=5\cdot6',
        'Nach vier vollen Gruppen bleiben fünf Kugeln übrig. Für eine fünfte Gruppe fehlt eine Kugel.'),
    'formula_gcd': Lesson(
        Formula(
            'Größter gemeinsamer Teiler',
            'ggT(a, b) = ggT(b, a mod b), b > 0',
            r'\operatorname{ggT}(a,b)=\operatorname{ggT}(b,a\bmod b),\quad b>0',
            'Der ggT zweier positiver ganzer Zahlen ist die größte positive ganze Zahl, die beide ohne Rest teilt. Beim euklidischen Algorithmus ersetzt man das Paar durch den Divisor und den Rest.',
            'Bestimme den größten gemeinsamen Teiler von 48 und 18.',
            '12 = 2 · 6 + 0, ggT(48, 18) = 6',
            r'12=2\cdot6+0,\quad\operatorname{ggT}(48,18)=6'),
        '48 = 2 · 18 + 12, 18 = 1 · 12 + 6',
        r'48=2\cdot18+12,\quad18=1\cdot12+6',
        'Sobald der Rest null ist, liefert der letzte Divisor den gesuchten Teiler. Hier lassen sich 48 und 18 in acht bzw. drei Sechsergruppen aufteilen.'),
    'formula_lcm': Lesson(
        Formula(
            'Kleinstes gemeinsames Vielfaches',
            'kgV(a, b) = ab/ggT(a, b)',
            r'\operatorname{kgV}(a,b)=\frac{ab}{\operatorname{ggT}(a,b)}',
            'Das kgV zweier positiver ganzer Zahlen ist ihr kleinstes gemeinsames positives Vielfaches. Das Produkt aus ggT und kgV ist gleich dem Produkt der beiden Zahlen.',
            'Zwei Lampen blinken alle 12 bzw. 18 Sekunden. Wann blinken sie nach einem gemeinsamen Start erstmals wieder gleichzeitig?',
            'kgV(12, 18) = 12 · 18/6 = 36',
            r'\operatorname{kgV}(12,18)=\frac{12\cdot18}{6}=36'),
        'ggT(12, 18) = 6',
        r'\operatorname{ggT}(12,18)=6',
        'Nach 36 Sekunden hat die erste Lampe drei volle Intervalle und die zweite zwei volle Intervalle durchlaufen.'),
    'formula_factorial': Lesson(
        Formula(
            'Fakultät',
            'n! = n · (n − 1)!, n ≥ 1',
            r'n!=n\cdot(n-1)!,\quad n\ge1',
            'Die Fakultät einer positiven ganzen Zahl n ist das Produkt der natürlichen Zahlen von 1 bis n. Sie zählt die Anordnungen von n verschiedenen Objekten. Für die leere Anordnung gilt 0! = 1.',
            'Auf wie viele Arten lassen sich fünf verschiedene Bücher nebeneinanderstellen?',
            '5! = 120',
            '5!=120'),
        '5! = 5 · 4 · 3 · 2 · 1',
        r'5!=5\cdot4\cdot3\cdot2\cdot1',
        'Nach jeder Platzierung steht ein Buch weniger zur Verfügung. Am Ende ist die Position des letzten Buchs festgelegt.'),
    'formula_variation': Lesson(
        Formula(
            'Geordnete Auswahl ohne Wiederholung',
            'N = n!/(n − k)!',
            r'N=\frac{n!}{(n-k)!}',
            'Bei einer geordneten Auswahl von k aus n verschiedenen Objekten darf jedes Objekt höchstens einmal vorkommen. Für ganze Zahlen gilt 0 ≤ k ≤ n.',
            'Acht Läufer belegen ohne Gleichstand die ersten drei Plätze. Wie viele Podien sind möglich?',
            'N = 336',
            'N=336'),
        'N = 8!/5! = 8 · 7 · 6',
        r'N=\frac{8!}{5!}=8\cdot7\cdot6',
        'Gold, Silber und Bronze sind verschiedene Plätze. Tauschen zwei Personen die Plätze, entsteht eine andere Reihenfolge.'),
    'formula_repeat': Lesson(
        Formula(
            'Geordnete Auswahl mit Wiederholung',
            'N = nᵏ',
            'N=n^k',
            'Für jede der k Stellen stehen dieselben n verschiedenen Zeichen zur Wahl. Ein Zeichen darf mehrfach vorkommen und die Reihenfolge zählt.',
            'Wie viele vierstellige Zeichenfolgen aus den Buchstaben A, B und C gibt es?',
            'N = 3⁴ = 81',
            'N=3^4=81'),
        'N = 3 · 3 · 3 · 3',
        r'N=3\cdot3\cdot3\cdot3',
        'Auch AAAA ist zulässig. Da jede Stelle unabhängig besetzt werden kann, bleibt die Zahl der Möglichkeiten pro Stelle konstant.'),
    'formula_perm': Lesson(
        Formula(
            'Permutationen mit gleichen Elementen',
            'N = n!/(n₁! · … · nₖ!)',
            r'N=\frac{n!}{n_1!\cdots n_k!}',
            'Bei n Objekten mit gleichen Exemplaren in Gruppen der Größen n₁ bis nₖ zählt man jede unterscheidbare Anordnung genau einmal. Die Gruppengrößen summieren sich zu n.',
            'Wie viele verschiedene Buchstabenfolgen lassen sich aus ANANAS bilden?',
            'N = 6!/(3! · 2! · 1!) = 720/12 = 60',
            r'N=\frac{6!}{3!\cdot2!\cdot1!}=\frac{720}{12}=60'),
        'n = 6, nₐ = 3, nₙ = 2, nₛ = 1',
        r'n=6,\quad n_A=3,\quad n_N=2,\quad n_S=1',
        'Ein Tausch zweier A oder zweier N verändert die sichtbare Buchstabenfolge nicht. Diese Mehrfachzählungen werden herausgeteilt.'),
    'formula_inclusion': Lesson(
        Formula(
            'Additionssatz für zwei Mengen',
            '|A ∪ B| = |A| + |B| − |A ∩ B|',
            r'|A\cup B|=|A|+|B|-|A\cap B|',
            'Die Anzahl der Elemente in der Vereinigung zweier endlicher Mengen ist die Summe der beiden Anzahlen abzüglich der Anzahl gemeinsamer Elemente.',
            'In einer Gruppe spielen 14 Personen Schach und 9 Personen Karten. Vier spielen beides. Wie viele spielen mindestens eines der Spiele?',
            '|A ∪ B| = 23 − 4 = 19',
            r'|A\cup B|=23-4=19'),
        '14 + 9 = 23',
        '14+9=23',
        'Die vier Personen in der Schnittmenge wurden zweimal erfasst. Nach einmaligem Abziehen zählt jede Person genau einmal.'),
}

BRANCHES = {
    'formula_algebra': (
        'formula_sum2', 'formula_diff2', 'formula_squares', 'formula_linear',
        'formula_quadratic', 'formula_pq', 'formula_vieta', 'formula_squarecomplete'),
    'formula_sequences': (
        'formula_percent', 'formula_change', 'formula_arith', 'formula_asum',
        'formula_geom', 'formula_gsum', 'formula_infinite', 'formula_compound'),
    'formula_geometry': (
        'formula_triangle', 'formula_pyth', 'formula_circ', 'formula_disk',
        'formula_ball', 'formula_trapezoid', 'formula_cylinder', 'formula_cone'),
    'formula_trig': (
        'formula_sin', 'formula_cos', 'formula_tan', 'formula_trigid',
        'formula_radian', 'formula_sinerule', 'formula_cosrule', 'formula_sumangle'),
    'formula_analysis': (
        'formula_secant', 'formula_powerdiff', 'formula_product', 'formula_chain',
        'formula_integral', 'formula_quotient', 'formula_primitive', 'formula_tangent'),
    'formula_stats': (
        'formula_mean', 'formula_range', 'formula_laplace', 'formula_complement',
        'formula_choose', 'formula_variance', 'formula_conditional', 'formula_binomial'),
    'formula_powers': (
        'formula_mul_power', 'formula_div_power', 'formula_nested', 'formula_negative',
        'formula_fractional', 'formula_root_product', 'formula_log_product', 'formula_log_base'),
    'formula_functions': (
        'formula_slope', 'formula_line', 'formula_intersect', 'formula_distance',
        'formula_midpoint', 'formula_vertex', 'formula_circle', 'formula_inverse'),
    'formula_linear_algebra': (
        'formula_vadd', 'formula_norm', 'formula_dot', 'formula_angle',
        'formula_cross', 'formula_matrix', 'formula_det', 'formula_inv'),
    'formula_counting': (
        'formula_division', 'formula_gcd', 'formula_lcm', 'formula_factorial',
        'formula_variation', 'formula_repeat', 'formula_perm', 'formula_inclusion'),
}

CATALOG = tuple((PAGES[k].title, tuple(PAGES[c].row for c in children))
                for k, children in BRANCHES.items())


def formula_overview_html(dark, web=True):
    return math_formulas_html(dark, web, groups=CATALOG)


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


def formula_body(key, mathjax=False):
    lesson = PAGES[key]
    row = lesson.row
    parts = ['<h2>Definition</h2>', '<p>'+escape(row.meaning)+'</p>',
             '<h2>Mathematische Formel</h2>', '<div class="equation" align="center">',
             _formula(row.plain, row.tex, mathjax), '</div>',
             '<h2>Beispiel</h2>', '<p>'+escape(row.context)+'</p>',
             '<div class="equation" align="center">',
             _formula(lesson.step, lesson.step_tex, mathjax), '</div>',
             '<div class="equation result" align="center">',
             _formula(row.example, row.example_tex, mathjax), '</div>']
    if mathjax:
        parts.append(diagram(key, row.name))
    parts.append('<p class="note">'+escape(lesson.explanation)+'</p>')
    if key in BRANCHES:
        parts.append('<h2>Formeln dieser Gruppe</h2>')
        rows = [('Thema', 'Formel')]
        for child in BRANCHES[key]:
            entry = PAGES[child].row
            rows.append((escape(entry.name), _formula(entry.plain, entry.tex, mathjax, False)))
        parts.append(_table(rows))
    if mathjax:
        parts.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for label, src in [('Formel', row.tex), ('Rechenweg', lesson.step_tex),
                           ('Ergebnis', row.example_tex)]:
            parts.append('<p>'+label+'</p><pre><code>'+escape(src)+'</code></pre>')
        parts.append('</details>')
    return ''.join(parts)


def formula_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = formula_body(key, bool(scripts))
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
.scroll,.equation,pre {{ overflow-x:auto; margin:10px 0; }}
.result {{ color:{accent}; }}
.equation {{ background:{panel}; font-size:clamp(16px,3vw,19px); padding:12px; border-radius:5px; }}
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
