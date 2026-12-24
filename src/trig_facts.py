"""Stage 830 – Trigonometrie im Mathematik-Dock."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from trig_diagrams import diagram


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: str
    plain: str
    question: str
    example: str
    result: str
    explanation: str
    sketch: str


ROOT = 'trig_overview'
NATIVE = {
    'trigonometry_right_triangle': 'rechtwinkliges Dreieck',
}
BRANCHES = {
    'trigonometry_right_triangle': ('trig_sides', 'trig_pyth', 'trig_sin',
        'trig_cos', 'trig_tan', 'trig_cot', 'trig_complement', 'trig_missing', 'trig_angle'),
    'trig_measure': ('trig_deg', 'trig_rad', 'trig_dms',
        'trig_turn', 'trig_arc'),
    'trig_circle': ('trig_quadrants', 'trig_values', 'trig_reference',
        'trig_axes', 'trig_reciprocal'),
    'trig_graphs': ('trig_sine', 'trig_cosine', 'trig_tangent',
        'trig_cotangent', 'trig_symmetry', 'trig_zeros'),
    'trig_inverse': ('trig_asin', 'trig_acos', 'trig_atan',
        'trig_principal'),
    'trig_identities': ('trig_pyth_id', 'trig_quotient', 'trig_sin_sum',
        'trig_cos_sum', 'trig_tan_sum', 'trig_double', 'trig_half', 'trig_product', 'trig_sum'),
    'trig_equations': ('trig_eq_sin', 'trig_eq_cos', 'trig_eq_tan',
        'trig_eq_shift', 'trig_eq_factor'),
    'trig_triangles': ('trig_sine_rule', 'trig_cos_rule', 'trig_sss',
        'trig_area', 'trig_ssa', 'trig_circum'),
    'trig_osc': ('trig_amplitude', 'trig_period', 'trig_phase',
        'trig_wavelength', 'trig_super'),
    'trig_coordinates': ('trig_polar', 'trig_atan2', 'trig_rotate',
        'trig_dot'),
    'trig_practice': ('trig_tower', 'trig_depression', 'trig_slope',
        'trig_shadow', 'trig_bearing'),
}

PAGES = {
    'trig_overview': Lesson(
        'Trigonometrie',
        'Die Trigonometrie beschreibt, wie Winkel und Seitenlängen zusammenhängen. In rechtwinkligen Dreiecken mit demselben spitzen Winkel α bleiben die Seitenverhältnisse gleich.',
        r"\sin \alpha = \frac{a}{c},\quad \cos \alpha = \frac{b}{c},\quad \tan \alpha = \frac{a}{b}",
        'sin α = a/c,  cos α = b/c,  tan α = a/b',
        'Die Gegenkathete a misst 3 cm, die Ankathete b misst 4 cm und die Hypotenuse c misst 5 cm. Welche drei Verhältnisse gehören zu α?',
        r"\sin \alpha = \frac{3}{5} = 0{,}6,\quad \cos \alpha = \frac{4}{5} = 0{,}8,\quad \tan \alpha = \frac{3}{4} = 0{,}75",
        'sin α = 3/5 = 0,6,  cos α = 4/5 = 0,8,  tan α = 3/4 = 0,75',
        'Markiere zuerst den Bezugswinkel. Wähle dann das Verhältnis, in dem die bekannte und die gesuchte Seite vorkommen. Für Winkel mit ° stelle den Taschenrechner auf DEG, für Bogenmaß auf RAD.',
        'right'),

    'trig_sides': Lesson(
        'Katheten und Hypotenuse',
        'Die Hypotenuse c liegt gegenüber dem rechten Winkel. Von α aus betrachtet liegt die Gegenkathete a gegenüber und die Ankathete b am Winkel. Beim Wechsel zu β tauschen die Katheten ihre Rollen.',
        r"\sin \alpha = \frac{a}{c},\quad \sin \beta = \frac{b}{c},\quad \alpha + \beta = 90^\circ",
        'sin α = a/c,  sin β = b/c,  α + β = 90°',
        'Welche Seiten stehen im Zähler, wenn man für beide spitzen Winkel den Sinus bildet?',
        r"\sin \alpha = \frac{3}{5} = 0{,}6,\quad \sin \beta = \frac{4}{5} = 0{,}8",
        'sin α = 3/5 = 0,6,  sin β = 4/5 = 0,8',
        'Die Hypotenuse bleibt für beide Winkel dieselbe. Sie ist die längste Seite.',
        'right'),
    'trig_pyth': Lesson(
        'Satz des Pythagoras',
        'In einem rechtwinkligen Dreieck ist die Summe der Kathetenquadrate gleich dem Quadrat der Hypotenuse.',
        r"a^2 + b^2 = c^2,\quad c = \sqrt{a^2 + b^2}",
        'a² + b² = c²,  c = √(a² + b²)',
        'Die Katheten sind 3 cm und 4 cm lang. Bestimme die Hypotenuse.',
        r"c = \sqrt{3^2 + 4^2}\,\mathrm{cm} = \sqrt{25}\,\mathrm{cm} = 5\,\mathrm{cm}",
        'c = √(3² + 4²) cm = √(25) cm = 5 cm',
        'Als Gegenprobe folgt für die erste Kathete aus 25 − 16 = 9 wieder die Länge 3 cm.',
        'right'),
    'trig_sin': Lesson(
        'Sinus',
        'Der Sinus eines spitzen Winkels ist die Länge der Gegenkathete geteilt durch die Länge der Hypotenuse.',
        r"\sin \alpha = \frac{a}{c},\quad a = c \cdot \sin \alpha",
        'sin α = a/c,  a = c · sin α',
        'Ein 5 cm langer schräger Abschnitt überwindet 3 cm Höhe. Wie groß ist der Sinus seines Neigungswinkels?',
        r"\sin \alpha = \frac{3\,\mathrm{cm}}{5\,\mathrm{cm}} = 0{,}6",
        'sin α = 3 cm/5 cm = 0,6',
        'Die Längeneinheiten kürzen sich. Der Sinus ist eine Zahl ohne Einheit.',
        'side_a'),
    'trig_cos': Lesson(
        'Kosinus (Cosinus)',
        'Der Kosinus eines spitzen Winkels ist das Verhältnis der Ankathete zur Hypotenuse. Er beschreibt den waagerechten Anteil einer schrägen Strecke, wenn der Winkel zur Waagerechten gemessen wird.',
        r"\cos \alpha = \frac{b}{c},\quad b = c \cdot \cos \alpha",
        'cos α = b/c,  b = c · cos α',
        'Welche waagerechte Strecke gehört zu einer Länge von 5 cm bei cos α = 0,8?',
        r"b = 5\,\mathrm{cm} \cdot 0{,}8 = 4\,\mathrm{cm}",
        'b = 5 cm · 0,8 = 4 cm',
        'Die schräge Strecke ist länger als ihre waagerechte Projektion.',
        'side_b'),
    'trig_tan': Lesson(
        'Tangens',
        'Der Tangens ist das Verhältnis von Gegenkathete zu Ankathete. Für eine Gerade gibt er den Höhenunterschied je waagerechter Längeneinheit an.',
        r"\tan \alpha = \frac{a}{b} = \frac{\sin \alpha }{\cos \alpha }",
        'tan α = a/b = (sin α)/(cos α)',
        'Auf 4 cm waagerechter Strecke steigt eine Linie um 3 cm. Bestimme den Tangens.',
        r"\tan \alpha = \frac{3}{4} = \frac{0{,}6}{0{,}8} = 0{,}75",
        'tan α = 3/4 = 0,6/0,8 = 0,75',
        'Für diese Rechnung genügen beide Katheten. Der Winkel selbst ist etwa 36,87°.',
        'legs'),
    'trig_cot': Lesson(
        'Kotangens',
        'Der Kotangens eines spitzen Winkels setzt die Ankathete zur Gegenkathete ins Verhältnis. Er ist der Kehrwert des Tangens.',
        r"\cot \alpha = \frac{b}{a} = \frac{\cos \alpha }{\sin \alpha }",
        'cot α = b/a = (cos α)/(sin α)',
        'Wie viel waagerechte Strecke entfällt bei 4 cm Breite und 3 cm Höhe auf einen Zentimeter Höhe?',
        r"\cot \alpha = \frac{4}{3} \approx 1{,}33,\quad \tan \alpha \cdot \cot \alpha = \frac{3}{4} \cdot \frac{4}{3} = 1",
        'cot α = 4/3 ≈ 1,33,  tan α · cot α = 3/4 · 4/3 = 1',
        'Zur genauen Kontrolle multipliziert man die ungerundeten Brüche.',
        'legs'),
    'trig_complement': Lesson(
        'Komplementärwinkel',
        'Zwei Winkel mit der Summe 90° heißen Komplementärwinkel. Was für den einen Winkel Gegenkathete ist, ist für den anderen Ankathete.',
        r"\beta = 90^\circ - \alpha ,\quad \sin \beta = \cos \alpha ,\quad \cos \beta = \sin \alpha",
        'β = 90° − α,  sin β = cos α,  cos β = sin α',
        'Wie groß sind β und sein Sinus, wenn α ungefähr 36,87° und cos α genau 0,8 ist?',
        r"\beta \approx 90^\circ - 36{,}87^\circ = 53{,}13^\circ ,\quad \sin \beta = \frac{4}{5} = 0{,}8",
        'β ≈ 90° − 36,87° = 53,13°,  sin β = 4/5 = 0,8',
        'Die beiden spitzen Winkel ergänzen den rechten Winkel zur Dreieckssumme von 180°.',
        'right'),
    'trig_missing': Lesson(
        'Fehlende Seiten berechnen',
        'Ein spitzer Winkel und eine bekannte Seite bestimmen ein rechtwinkliges Dreieck eindeutig. Mit der Hypotenuse c berechnet man beide Katheten direkt.',
        r"a = c \cdot \sin \alpha ,\quad b = c \cdot \cos \alpha",
        'a = c · sin α,  b = c · cos α',
        'Berechne die Katheten bei α = 30° und c = 10 cm.',
        r"a = 10 \cdot \frac{1}{2}\,\mathrm{cm} = 5\,\mathrm{cm},\quad b = 10 \cdot \frac{\sqrt{3}}{2}\,\mathrm{cm} \approx 8{,}66\,\mathrm{cm}",
        'a = 10 · 1/2 cm = 5 cm,  b = 10 · √(3)/2 cm ≈ 8,66 cm',
        'Die Quadrate der exakten Seitenlängen ergeben 25 + 75 = 100. So lässt sich das Ergebnis ohne Rundungsfehler prüfen.',
        'thirty'),
    'trig_angle': Lesson(
        'Winkel aus zwei Seiten',
        'Sind zwei Seiten bekannt, liefert die Umkehrfunktion des passenden Seitenverhältnisses den gesuchten spitzen Winkel.',
        r"\alpha = \arcsin \left(\frac{a}{c}\right) = \arccos \left(\frac{b}{c}\right) = \arctan \left(\frac{a}{b}\right)",
        'α = arcsin(a/c) = arccos(b/c) = arctan(a/b)',
        'Berechne α und β aus den Katheten 3 cm und 4 cm.',
        r"\alpha = \arctan \left(\frac{3}{4}\right) \approx 36{,}87^\circ ,\quad \beta = 90^\circ - \alpha \approx 53{,}13^\circ",
        'α = arctan(3/4) ≈ 36,87°,  β = 90° − α ≈ 53,13°',
        'Für ein Ergebnis in Grad muss der Rechner im Gradmodus stehen. Im Bogenmaß erhält man für α etwa 0,644.',
        'right'),

    'trig_measure': Lesson(
        'Winkel und Winkelmaße',
        'Ein gerichteter Winkel beschreibt die Drehung eines Anfangsstrahls bis zu einem Endstrahl. Gegen den Uhrzeigersinn zählt positiv. Ein Vollwinkel misst 360° oder 2π Radiant.',
        r"360^\circ = 2\pi \,\mathrm{rad},\quad 180^\circ = \pi \,\mathrm{rad}",
        '360° = 2π rad,  180° = π rad',
        'Welchem Bogenmaß entspricht eine Vierteldrehung?',
        r"\frac{360^\circ }{4} = 90^\circ ,\quad \frac{2\pi }{4}\,\mathrm{rad} = \frac{\pi }{2}\,\mathrm{rad}",
        '360°/4 = 90°,  2π/4 rad = π/2 rad',
        'Das Gradzeichen kennzeichnet das Gradmaß. In Formeln ohne ausdrückliche Winkeleinheit wird gewöhnlich das Bogenmaß verwendet.',
        'u90'),
    'trig_deg': Lesson(
        'Grad in Bogenmaß',
        'Das Bogenmaß x ist das Verhältnis der zugehörigen Bogenlänge zum Radius. Der Zahlenwert d in Grad lässt sich mit π/180 umrechnen.',
        r"x = d \cdot \frac{\pi }{180}",
        'x = d · π/180',
        'Wie groß ist der Winkel 150° im Bogenmaß?',
        r"x = 150 \cdot \frac{\pi }{180} = \frac{5\pi }{6} \approx 2{,}618",
        'x = 150 · π/180 = 5π/6 ≈ 2,618',
        'Kürze den Bruch, bevor du π durch einen Näherungswert ersetzt.',
        'u150'),
    'trig_rad': Lesson(
        'Bogenmaß in Grad',
        'Im Bogenmaß steht π für eine halbe Umdrehung. Zur Umrechnung des Zahlenwerts x in die Gradzahl d multipliziert man mit 180/π.',
        r"d = x \cdot \frac{180}{\pi }",
        'd = x · 180/π',
        'Gib 5π/4 Radiant in Grad an.',
        r"d = \frac{5\pi }{4} \cdot \frac{180}{\pi } = 225",
        'd = 5π/4 · 180/π = 225',
        'Der Winkel beträgt 225°. Sein Endstrahl liegt im dritten Quadranten.',
        'u225'),
    'trig_dms': Lesson(
        'Grad, Minuten und Sekunden',
        'Eine Winkelminute ist ein Sechzigstel eines Grads, eine Winkelsekunde ein Sechzigstel einer Winkelminute. Für positive Winkel addiert man die drei Anteile.',
        r"d = D + \frac{M}{60} + \frac{S}{3600}",
        'd = D + M/60 + S/3600',
        'Wie viele Dezimalgrad sind 37° 30′ 00″?',
        r"d = 37 + \frac{30}{60} + \frac{0}{3600} = 37{,}5",
        'd = 37 + 30/60 + 0/3600 = 37,5',
        '30 Winkelminuten entsprechen einem halben Grad. Bei negativen Winkeln gilt das Vorzeichen für den gesamten Betrag.',
        'u37.5'),
    'trig_turn': Lesson(
        'Negative Winkel und volle Umläufe',
        'Winkel, deren Differenz ein ganzzahliges Vielfaches von 360° ist, haben denselben Endstrahl. Ein negativer Winkel wird im Uhrzeigersinn gemessen.',
        r"\alpha ' = \alpha + k \cdot 360^\circ ,\quad k \in \mathbb{Z}",
        "α' = α + k · 360°,  k ∈ ℤ",
        'Welcher Winkel zwischen 0° einschließlich und 360° ausschließlich gehört zu −60°?',
        r"-60^\circ + 360^\circ = 300^\circ ,\quad \sin \left(-60^\circ \right) = \sin 300^\circ = -\frac{\sqrt{3}}{2}",
        '−60° + 360° = 300°,  sin(−60°) = sin 300° = −√(3)/2',
        'Am Einheitskreis liegt der Endpunkt rechts unterhalb der waagerechten Achse.',
        'u-60'),
    'trig_arc': Lesson(
        'Kreisbogen und Kreissektor',
        'Die Bogenlänge s eines Kreissektors ist das Produkt aus Radius r und positivem Winkel x im Bogenmaß. Die Sektorfläche A ist die Hälfte von Radius mal Bogenlänge.',
        r"s = r x,\quad A = \frac{r^2x}{2} = \frac{rs}{2}",
        's = r x,  A = r²x/2 = rs/2',
        'Ein Kreissektor hat r = 6 cm und einen Winkel von 60°. Bestimme Bogenlänge und Fläche.',
        r"x = \frac{\pi }{3},\quad s = 6 \cdot \frac{\pi }{3}\,\mathrm{cm} = 2\pi \,\mathrm{cm},\quad A = \frac{36\pi }{6}\,\mathrm{cm}^2 = 6\pi \,\mathrm{cm}^2",
        'x = π/3,  s = 6 · π/3 cm = 2π cm,  A = 36π/6 cm² = 6π cm²',
        'Der Sektor umfasst ein Sechstel des ganzen Kreises. Setze in die Bogenformel π/3 und keinesfalls die Gradzahl 60 ein.',
        'sector'),

    'trig_circle': Lesson(
        'Einheitskreis',
        'Der Einheitskreis hat Radius 1 und Mittelpunkt im Ursprung. Der Endpunkt P zum Winkel α hat als x-Koordinate den Kosinus und als y-Koordinate den Sinus.',
        r"P = \left(\cos \alpha , \sin \alpha \right),\quad x^2 + y^2 = 1",
        'P = (cos α, sin α),  x² + y² = 1',
        'Wo endet der Radius nach einer Drehung um 60°?',
        r"P = \left(\cos 60^\circ , \sin 60^\circ \right) = \left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)",
        'P = (cos 60°, sin 60°) = (1/2, √(3)/2)',
        'Lies zuerst die waagerechte, dann die senkrechte Koordinate ab. Die Summe ihrer Quadrate beträgt 1.',
        'u60'),
    'trig_quadrants': Lesson(
        'Vorzeichen in den vier Quadranten',
        'Die Koordinatenzeichen des Kreispunkts bestimmen die Vorzeichen der Winkelfunktionen. Der Tangens ist der Quotient aus y und x, sofern x ungleich null ist.',
        r"\cos \alpha = x,\quad \sin \alpha = y,\quad \tan \alpha = \frac{y}{x}",
        'cos α = x,  sin α = y,  tan α = y/x',
        'Welche Vorzeichen haben die Funktionen bei 210°?',
        r"\cos 210^\circ = -\frac{\sqrt{3}}{2},\quad \sin 210^\circ = -\frac{1}{2},\quad \tan 210^\circ = \frac{\sqrt{3}}{3}",
        'cos 210° = −√(3)/2,  sin 210° = −1/2,  tan 210° = √(3)/3',
        'Im dritten Quadranten sind beide Koordinaten negativ. Ihr Quotient ist positiv.',
        'u210'),
    'trig_values': Lesson(
        'Besondere Winkel und exakte Werte',
        'Für 30°, 45° und 60° lassen sich die Werte aus halben gleichseitigen Dreiecken und aus gleichschenkligen rechtwinkligen Dreiecken exakt gewinnen.',
        r"\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}",
        'sin 45° = cos 45° = 1/√(2) = √(2)/2',
        'Ein rechtwinkliges Dreieck hat zwei Katheten der Länge 1. Wie groß sind Hypotenuse und Tangens von 45°?',
        r"c = \sqrt{1^2 + 1^2} = \sqrt{2},\quad \tan 45^\circ = \frac{1}{1} = 1",
        'c = √(1² + 1²) = √(2),  tan 45° = 1/1 = 1',
        'Die Tabelle enthält auch die Achsenwinkel. Bei 90° ist der Tangens nicht definiert, weil der Kosinus im Nenner null ist.',
        'fortyfive'),
    'trig_reference': Lesson(
        'Bezugswinkel',
        'Der Bezugswinkel ist der kleinste Winkel zur waagerechten Achse. Im zweiten Quadranten erhält man ihn, indem man α von 180° abzieht.',
        r"\delta = 180^\circ - \alpha ,\quad \sin \alpha = \sin \delta ,\quad \cos \alpha = -\cos \delta",
        'δ = 180° − α,  sin α = sin δ,  cos α = −cos δ',
        'Bestimme die Werte für 150° über den Bezugswinkel.',
        r"\delta = 180^\circ - 150^\circ = 30^\circ ,\quad \sin 150^\circ = \frac{1}{2},\quad \cos 150^\circ = -\frac{\sqrt{3}}{2}",
        'δ = 180° − 150° = 30°,  sin 150° = 1/2,  cos 150° = −√(3)/2',
        'Gegenüber dem Punkt bei 30° ist nur das Vorzeichen der x-Koordinate vertauscht.',
        'u150'),
    'trig_axes': Lesson(
        'Achsenwinkel und Definitionslücken',
        'Bei Vierteldrehungen liegt der Endpunkt auf einer Achse. Der Tangens ist genau dort nicht definiert, wo der Kosinus verschwindet.',
        r"\cos \alpha = 0 \iff \alpha = 90^\circ + k \cdot 180^\circ ,\quad k \in \mathbb{Z}",
        'cos α = 0 ⇔ α = 90° + k · 180°,  k ∈ ℤ',
        'Warum gibt es bei 90° keinen reellen Tangenswert?',
        r"P = \left(0, 1\right),\quad \cos 90^\circ = 0,\quad \sin 90^\circ = 1",
        'P = (0, 1),  cos 90° = 0,  sin 90° = 1',
        'Der Quotient hätte den Nenner null. Ein sehr großer angezeigter Rechnerwert kann durch eine ungenaue Eingabe von π/2 entstehen.',
        'u90'),
    'trig_reciprocal': Lesson(
        'Sekans und Kosekans',
        'Der Sekans ist der Kehrwert des Kosinus und der Kosekans der Kehrwert des Sinus. Jeder ist nur bei einem von null verschiedenen Nenner definiert.',
        r"\sec x = \frac{1}{\cos x},\quad \csc x = \frac{1}{\sin x}",
        'sec x = 1/(cos x),  csc x = 1/(sin x)',
        'Bestimme die beiden Kehrwerte für 60°.',
        r"\sec 60^\circ = \frac{1}{1/2} = 2,\quad \csc 60^\circ = \frac{2}{\sqrt{3}} = \frac{2\sqrt{3}}{3}",
        'sec 60° = 1/(1/2) = 2,  csc 60° = 2/√(3) = 2√(3)/3',
        'Kehrwerte liefern Zahlenverhältnisse. Um aus einem Funktionswert wieder einen Winkel zu bestimmen, verwendet man die Arkusfunktionen.',
        'u60'),

    'trig_graphs': Lesson(
        'Winkelfunktionen und Graphen',
        'Ein Funktionsgraph ordnet jedem zulässigen Winkel x den zugehörigen Funktionswert auf der senkrechten Achse zu. Bei den folgenden Kurven ist x im Bogenmaß angegeben.',
        r"f\left(x\right) = \sin x,\quad g\left(x\right) = \cos x",
        'f(x) = sin x,  g(x) = cos x',
        'Wie unterscheiden sich die Startwerte beider Kurven bei x = 0?',
        r"f\left(0\right) = \sin 0 = 0,\quad g\left(0\right) = \cos 0 = 1",
        'f(0) = sin 0 = 0,  g(0) = cos 0 = 1',
        'Der Sinus beginnt im Ursprung und steigt. Der Kosinus startet im Hochpunkt. Beide Kurven erreichen dieselben Werte zu unterschiedlichen Zeitpunkten.',
        'both'),
    'trig_sine': Lesson(
        'Sinusfunktion',
        'Die Sinusfunktion gibt die y-Koordinate auf dem Einheitskreis an. Sie nimmt Werte von −1 bis 1 an und wiederholt sich nach 2π.',
        r"f\left(x\right) = \sin x,\quad f\left(x + 2\pi \right) = f\left(x\right)",
        'f(x) = sin x,  f(x + 2π) = f(x)',
        'Wo liegen Hochpunkt und Tiefpunkt im ersten Umlauf?',
        r"\sin \left(\frac{\pi }{2}\right) = 1,\quad \sin \left(\frac{3\pi }{2}\right) = -1",
        'sin(π/2) = 1,  sin(3π/2) = −1',
        'Die Kurve schneidet die waagerechte Achse bei 0, π und 2π. Zwischen 0 und π liegt sie darüber.',
        'sin'),
    'trig_cosine': Lesson(
        'Kosinusfunktion',
        'Die Kosinusfunktion beschreibt die x-Koordinate auf dem Einheitskreis. Ihre kleinste positive Periode ist 2π und ihre Werte liegen zwischen −1 und 1.',
        r"g\left(x\right) = \cos x = \sin \left(x + \frac{\pi }{2}\right)",
        'g(x) = cos x = sin(x + π/2)',
        'Welchen Wert hat der Kosinus nach einer halben Umdrehung?',
        r"\cos \pi = \sin \left(\frac{3\pi }{2}\right) = -1",
        'cos π = sin(3π/2) = −1',
        'Die Kosinuskurve entsteht durch Verschieben der Sinuskurve um π/2 nach links.',
        'cos'),
    'trig_tangent': Lesson(
        'Tangensfunktion und Polstellen',
        'Die Tangensfunktion nimmt zwischen zwei aufeinanderfolgenden Polstellen alle reellen Werte an. Ihre kleinste positive Periode ist π. Die Polstellen liegen bei π/2 + kπ mit ganzzahligem k.',
        r"\tan x = \frac{\sin x}{\cos x},\quad \tan \left(x + \pi \right) = \tan x",
        'tan x = (sin x)/(cos x),  tan(x + π) = tan x',
        'Bestimme den Wert bei 5π/4, ohne die Funktionswerte einzeln zu berechnen.',
        r"\tan \left(\frac{5\pi }{4}\right) = \tan \left(\frac{\pi }{4} + \pi \right) = \tan \left(\frac{\pi }{4}\right) = 1",
        'tan(5π/4) = tan(π/4 + π) = tan(π/4) = 1',
        'An einer senkrechten Asymptote bricht der Graph ab. Die beiden Äste sind dort nicht verbunden.',
        'tan'),
    'trig_cotangent': Lesson(
        'Kotangensfunktion',
        'Der Kotangens ist für alle Winkel mit sin x ungleich null definiert. Zwischen zwei Polstellen bei ganzzahligen Vielfachen von π fällt er streng monoton.',
        r"\cot x = \frac{\cos x}{\sin x},\quad \cot \left(x + \pi \right) = \cot x",
        'cot x = (cos x)/(sin x),  cot(x + π) = cot x',
        'Welche Werte nimmt die Kurve bei π/4 und π/2 an?',
        r"\cot \left(\frac{\pi }{4}\right) = 1,\quad \cot \left(\frac{\pi }{2}\right) = \frac{0}{1} = 0",
        'cot(π/4) = 1,  cot(π/2) = 0/1 = 0',
        'Bei π/2 ist der Kotangens definiert, obwohl der Tangens dort eine Polstelle hat.',
        'cot'),
    'trig_symmetry': Lesson(
        'Gerade und ungerade Funktionen',
        'Eine gerade Funktion ist achsensymmetrisch zur y-Achse, eine ungerade punktsymmetrisch zum Ursprung. Der Kosinus ist gerade, Sinus und Tangens sind ungerade.',
        r"\cos \left(-x\right) = \cos x,\quad \sin \left(-x\right) = -\sin x,\quad \tan \left(-x\right) = -\tan x",
        'cos(−x) = cos x,  sin(−x) = −sin x,  tan(−x) = −tan x',
        'Vergleiche die Werte bei −π/6 und π/6.',
        r"\cos \left(-\frac{\pi }{6}\right) = \frac{\sqrt{3}}{2},\quad \sin \left(-\frac{\pi }{6}\right) = -\frac{1}{2}",
        'cos(−π/6) = √(3)/2,  sin(−π/6) = −1/2',
        'Eine Spiegelung des Kreispunkts an der x-Achse erhält seine x-Koordinate und wechselt das Vorzeichen der y-Koordinate. Beim Tangens gilt die Regel nur, wenn der Kosinus ungleich null ist.',
        'symmetry'),
    'trig_zeros': Lesson(
        'Nullstellen und Extremwerte',
        'Nullstellen sind Stellen mit Funktionswert null. Beim Sinus liegen die Maxima jeweils eine Viertelperiode hinter einem ansteigenden Nulldurchgang.',
        r"x_0 = k\pi ,\quad x_{\max} = \frac{\pi }{2} + 2k\pi ,\quad x_{\min} = \frac{3\pi }{2} + 2k\pi",
        'x₀ = kπ,  xₘₐₓ = π/2 + 2kπ,  xₘᵢₙ = 3π/2 + 2kπ',
        'Bestimme für ganzzahliges k die Nullstellen und den Hochpunkt im abgeschlossenen Intervall von 0 bis 2π.',
        r"x_0 \in \{0, \pi , 2\pi \},\quad H = \left(\frac{\pi }{2}, 1\right)",
        'x₀ ∈ {0, π, 2π},  H = (π/2, 1)',
        'An den beiden Intervallgrenzen hat der Sinus denselben Wert. Da das Intervall geschlossen ist, zählen beide Grenzen zu den Nullstellen.',
        'extrema'),

    'trig_inverse': Lesson(
        'Umkehrfunktionen (Arkusfunktionen)',
        'Eine Arkusfunktion liefert zu einem Funktionswert einen eindeutig festgelegten Winkel, den Hauptwert. Dafür wird die ursprüngliche Winkelfunktion auf einen geeigneten Bereich beschränkt.',
        r"y = \arcsin x \iff \sin y = x,\quad -\frac{\pi }{2} \le y \le \frac{\pi }{2}",
        'y = arcsin x ⇔ sin y = x,  −π/2 ≤ y ≤ π/2',
        'Welchen Hauptwert liefert der Arkussinus für 0,5?',
        r"\arcsin \left(0{,}5\right) = \frac{\pi }{6} = 30^\circ",
        'arcsin(0,5) = π/6 = 30°',
        'Auch 150° hat den Sinus 0,5. Dieser Winkel liegt außerhalb des Hauptwertbereichs. Für alle Lösungen benötigt man eine Winkelgleichung.',
        'asin'),
    'trig_asin': Lesson(
        'Arkussinus',
        'Der Arkussinus ist die Umkehrfunktion des Sinus zwischen −π/2 und π/2. Reelle Eingabewerte müssen zwischen −1 und 1 liegen.',
        r"\sin \left(\arcsin x\right) = x,\quad -1 \le x \le 1",
        'sin(arcsin x) = x,  −1 ≤ x ≤ 1',
        'Gesucht ist der Hauptwert zu einem Sinus von −0,5.',
        r"\arcsin \left(-0{,}5\right) = -\frac{\pi }{6} = -30^\circ",
        'arcsin(−0,5) = −π/6 = −30°',
        'Das Minuszeichen bleibt erhalten. Der Arkussinus ist eine ungerade Funktion.',
        'asin'),
    'trig_acos': Lesson(
        'Arkuskosinus',
        'Der Arkuskosinus liefert für Eingaben zwischen −1 und 1 einen Winkel von 0 bis π. In diesem Bereich fällt der Kosinus streng monoton.',
        r"y = \arccos x \iff \cos y = x,\quad 0 \le y \le \pi",
        'y = arccos x ⇔ cos y = x,  0 ≤ y ≤ π',
        'Welcher Winkel zwischen 0° und 180° besitzt den Kosinus −0,5?',
        r"\arccos \left(-0{,}5\right) = \frac{2\pi }{3} = 120^\circ",
        'arccos(−0,5) = 2π/3 = 120°',
        'Der Kosinus ist negativ. Der gesuchte Winkel liegt deshalb im zweiten Quadranten.',
        'acos'),
    'trig_atan': Lesson(
        'Arkustangens',
        'Der Arkustangens ordnet jeder reellen Zahl genau einen Winkel zwischen −π/2 und π/2 zu. Die beiden Grenzen selbst werden nie erreicht.',
        r"y = \arctan x \iff \tan y = x,\quad -\frac{\pi }{2} < y < \frac{\pi }{2}",
        'y = arctan x ⇔ tan y = x,  −π/2 < y < π/2',
        'Welchen Winkel bildet eine Gerade mit der Steigung 1 zur positiven x-Achse?',
        r"\arctan \left(1\right) = \frac{\pi }{4} = 45^\circ",
        'arctan(1) = π/4 = 45°',
        'Im Steigungsdreieck sind Höhenunterschied und waagerechter Abstand gleich lang.',
        'atan'),
    'trig_principal': Lesson(
        'Hauptwert und ursprünglicher Winkel',
        'Beim Hintereinanderausführen einer Winkelfunktion und ihrer Umkehrfunktion erhält man den ursprünglichen Winkel nur im jeweiligen Hauptwertbereich zurück.',
        r"\arcsin \left(\sin x\right) = x,\quad -\frac{\pi }{2} \le x \le \frac{\pi }{2}",
        'arcsin(sin x) = x,  −π/2 ≤ x ≤ π/2',
        'Was ergibt die Verkettung für 150° außerhalb dieses Bereichs?',
        r"\arcsin \left(\sin 150^\circ \right) = \arcsin \left(\frac{1}{2}\right) = 30^\circ",
        'arcsin(sin 150°) = arcsin(1/2) = 30°',
        'Die beiden Winkel liegen spiegelbildlich zur senkrechten Achse des Einheitskreises und besitzen denselben Sinus.',
        'u150'),

    'trig_identities': Lesson(
        'Trigonometrische Identitäten',
        'Eine Identität ist eine Gleichung, die für alle zulässigen Werte gilt. Der trigonometrische Pythagoras folgt aus der Kreisgleichung für einen Radius von 1.',
        r"\sin ^2 x + \cos ^2 x = 1",
        'sin² x + cos² x = 1',
        'Prüfe die Identität für 60°.',
        r"\left(\frac{\sqrt{3}}{2}\right)^2 + \left(\frac{1}{2}\right)^2 = \frac{3}{4} + \frac{1}{4} = 1",
        '(√(3)/2)² + (1/2)² = 3/4 + 1/4 = 1',
        'Die Schreibweise sin² x meint das Quadrat des Sinuswerts. Der Winkel wird dabei nicht quadriert.',
        'u60'),
    'trig_pyth_id': Lesson(
        'Fehlenden Funktionswert bestimmen',
        'Aus der Summe der beiden Quadrate erhält man zuerst den Betrag des fehlenden Werts. Sein Vorzeichen folgt aus dem Quadranten.',
        r"\cos x = \pm \sqrt{1 - \sin ^2 x}",
        'cos x = ±√(1 − sin² x)',
        'Im zweiten Quadranten gilt sin x = 1/2. Berechne cos x.',
        r"\cos x = -\sqrt{1 - 1/4} = -\frac{\sqrt{3}}{2}",
        'cos x = −√(1 − 1/4) = −√(3)/2',
        'Die negative Wurzel gehört zur linken Hälfte des Einheitskreises. Ohne die Angabe des Quadranten wären zwei Vorzeichen möglich.',
        'u150'),
    'trig_quotient': Lesson(
        'Quadratische Identitäten',
        'Teilt man den trigonometrischen Pythagoras durch cos² x oder sin² x, entstehen zwei Identitäten für die Quotientenfunktionen. Der jeweilige Nenner muss ungleich null sein.',
        r"1 + \tan ^2 x = \frac{1}{\cos ^2 x},\quad 1 + \cot ^2 x = \frac{1}{\sin ^2 x}",
        '1 + tan² x = 1/(cos² x),  1 + cot² x = 1/(sin² x)',
        'Kontrolliere die erste Gleichung bei 45°.',
        r"1 + \tan ^2 45^\circ = 1 + 1^2 = 2 = \frac{1}{1/2}",
        '1 + tan² 45° = 1 + 1² = 2 = 1/(1/2)',
        'Der Kehrwert des quadrierten Kosinus ist genau das Quadrat des Sekans.',
        'fortyfive'),
    'trig_sin_sum': Lesson(
        'Additionstheorem des Sinus',
        'Das Additionstheorem drückt den Sinus einer Summe oder Differenz durch die Einzelwerte aus. Die oberen Zeichen gehören zusammen, ebenso die unteren.',
        r"\sin \left(\alpha \pm \beta \right) = \sin \alpha \cos \beta \pm \cos \alpha \sin \beta",
        'sin(α ± β) = sin α cos β ± cos α sin β',
        'Bestimme sin 75° aus 45° und 30°.',
        r"\sin 75^\circ = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}9659",
        'sin 75° = √(2)/2 · √(3)/2 + √(2)/2 · 1/2 = (√(6) + √(2))/4 ≈ 0,9659',
        'Die Zerlegung in zwei Standardwinkel liefert einen exakten Wert, bevor gerundet wird.',
        'u75'),
    'trig_cos_sum': Lesson(
        'Additionstheorem des Kosinus',
        'Beim Kosinus einer Winkelsumme wird das Produkt der Sinuswerte abgezogen. Bei einer Winkeldifferenz wird es addiert.',
        r"\cos \left(\alpha \pm \beta \right) = \cos \alpha \cos \beta \mp \sin \alpha \sin \beta",
        'cos(α ± β) = cos α cos β ∓ sin α sin β',
        'Berechne cos 15° mithilfe der Differenz 45° − 30°.',
        r"\cos 15^\circ = \cos 45^\circ \cos 30^\circ + \sin 45^\circ \sin 30^\circ = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}9659",
        'cos 15° = cos 45° cos 30° + sin 45° sin 30° = (√(6) + √(2))/4 ≈ 0,9659',
        'Die Gegenprobe gelingt mit dem Komplementärwinkel. Kosinus von 15° und Sinus von 75° sind gleich.',
        'u15'),
    'trig_tan_sum': Lesson(
        'Additionstheorem des Tangens',
        'Der Tangens einer Summe oder Differenz lässt sich aus den Tangenswerten der Einzelwinkel berechnen, wenn beide definiert sind und der Nenner nicht null ist.',
        r"\tan \left(\alpha \pm \beta \right) = \frac{\tan \alpha \pm \tan \beta }{1 \mp \tan \alpha \tan \beta }",
        'tan(α ± β) = (tan α ± tan β)/(1 ∓ tan α tan β)',
        'Berechne tan 15° aus der Differenz 45° − 30°.',
        r"\tan 15^\circ = \frac{1 - 1/\sqrt{3}}{1 + 1/\sqrt{3}} = 2 - \sqrt{3} \approx 0{,}2679",
        'tan 15° = (1 − 1/√(3))/(1 + 1/√(3)) = 2 − √(3) ≈ 0,2679',
        'Im Zähler steht die Differenz. Im Nenner wird das Produkt deshalb addiert.',
        'u15'),
    'trig_double': Lesson(
        'Doppelwinkel',
        'Setzt man in den Additionstheoremen beide Winkel gleich, entstehen die Doppelwinkelformeln.',
        r"\sin \left(2x\right) = 2 \sin x \cos x,\quad \cos \left(2x\right) = \cos ^2 x - \sin ^2 x",
        'sin(2x) = 2 sin x cos x,  cos(2x) = cos² x − sin² x',
        'Bestimme Sinus und Kosinus von 60° aus den Werten für 30°.',
        r"\sin 60^\circ = 2 \cdot \frac{1}{2} \cdot \frac{\sqrt{3}}{2} = \frac{\sqrt{3}}{2},\quad \cos 60^\circ = \frac{3}{4} - \frac{1}{4} = \frac{1}{2}",
        'sin 60° = 2 · 1/2 · √(3)/2 = √(3)/2,  cos 60° = 3/4 − 1/4 = 1/2',
        'Für den Kosinus kann man außerdem 1 − 2 sin² x oder 2 cos² x − 1 verwenden.',
        'u60'),
    'trig_half': Lesson(
        'Halbwinkel',
        'Die Halbwinkelformeln liefern die Quadrate von Sinus und Kosinus des halben Winkels. Beim Wurzelziehen legt der Quadrant des halben Winkels das Vorzeichen fest.',
        r"\sin ^2\left(x/2\right) = \frac{1 - \cos x}{2},\quad \cos ^2\left(x/2\right) = \frac{1 + \cos x}{2}",
        'sin²(x/2) = (1 − cos x)/2,  cos²(x/2) = (1 + cos x)/2',
        'Bestimme sin 15° aus cos 30°.',
        r"\sin 15^\circ = \sqrt{\frac{1-\sqrt{3}/2}{2}} = \frac{\sqrt{2 - \sqrt{3}}}{2} \approx 0{,}2588",
        'sin 15° = √((1 − √(3)/2)/2) = (√(2 − √(3)))/2 ≈ 0,2588',
        'Der halbe Winkel liegt im ersten Quadranten. Deshalb wird die positive Wurzel verwendet.',
        'u15'),
    'trig_product': Lesson(
        'Produkte in Summen umformen',
        'Ein Produkt aus Sinus und Kosinus lässt sich durch Addieren zweier Sinus-Additionstheoreme in eine Summe umformen.',
        r"\sin \alpha \cos \beta = \frac{\sin \left(\alpha + \beta \right) + \sin \left(\alpha - \beta \right)}{2}",
        'sin α cos β = (sin(α + β) + sin(α − β))/2',
        'Berechne sin 45° · cos 30° über die Winkel 75° und 15°.',
        r"\sin 45^\circ \cos 30^\circ = \frac{\sin 75^\circ + \sin 15^\circ }{2} = \frac{\sqrt{6}}{4} \approx 0{,}6124",
        'sin 45° cos 30° = (sin 75° + sin 15°)/2 = √(6)/4 ≈ 0,6124',
        'Bei der Addition der beiden exakten Sinuswerte heben sich die Terme mit der Wurzel aus 2 auf.',
        'u75'),
    'trig_sum': Lesson(
        'Summen in Produkte umformen',
        'Eine Summe zweier Sinuswerte lässt sich als Produkt mit dem mittleren Winkel und der halben Winkeldifferenz schreiben.',
        r"\sin \alpha + \sin \beta = 2 \sin \left(\frac{\alpha + \beta }{2}\right) \cos \left(\frac{\alpha - \beta }{2}\right)",
        'sin α + sin β = 2 sin((α + β)/2) cos((α − β)/2)',
        'Vereinfache sin 75° + sin 15°.',
        r"\sin 75^\circ + \sin 15^\circ = 2 \sin 45^\circ \cos 30^\circ = \frac{\sqrt{6}}{2} \approx 1{,}2247",
        'sin 75° + sin 15° = 2 sin 45° cos 30° = √(6)/2 ≈ 1,2247',
        'Ein einzelner Sinuswert ist höchstens 1. Die Summe zweier Sinuswerte kann darüber liegen.',
        'u45'),

    'trig_equations': Lesson(
        'Trigonometrische Gleichungen',
        'Eine trigonometrische Gleichung sucht alle Winkel, für die ein bestimmter Funktionswert erreicht wird. Wegen der Periodizität wiederholen sich Lösungen. In diesem Abschnitt ist k stets eine ganze Zahl.',
        r"\sin \left(x + 2k\pi \right) = \sin x,\quad \cos \left(x + 2k\pi \right) = \cos x",
        'sin(x + 2kπ) = sin x,  cos(x + 2kπ) = cos x',
        'Welche Winkel lösen sin x = 1/2 im Bereich 0° ≤ x < 360°?',
        r"x_1 = 30^\circ ,\quad x_2 = 180^\circ - 30^\circ = 150^\circ",
        'x₁ = 30°,  x₂ = 180° − 30° = 150°',
        'Die waagerechte Linie auf Höhe 0,5 schneidet die Sinuskurve zweimal. Für weitere Umläufe addiert man zu beiden Winkeln ganze Vielfache von 360°.',
        'eqsin'),
    'trig_eq_sin': Lesson(
        'Sinusgleichungen',
        'Für sin x = a mit −1 ≤ a ≤ 1 liefert der Arkussinus einen Hauptwert u. Spiegelung an der senkrechten Achse des Einheitskreises liefert die zweite Lösungsfamilie.',
        r"u = \arcsin a,\quad x = u + 2k\pi \quad \text{oder}\quad x = \pi - u + 2k\pi",
        'u = arcsin a,  x = u + 2kπ  oder  x = π − u + 2kπ',
        'Bestimme alle Lösungen von sin x = 1/2 im Bogenmaß.',
        r"x = \frac{\pi }{6} + 2k\pi \quad \text{oder}\quad x = \frac{5\pi }{6} + 2k\pi ,\quad k \in \mathbb{Z}",
        'x = π/6 + 2kπ  oder  x = 5π/6 + 2kπ,  k ∈ ℤ',
        'Bei a = 1 oder a = −1 fallen beide Familien zusammen. Für Beträge größer als 1 gibt es keine reelle Lösung.',
        'eqsin'),
    'trig_eq_cos': Lesson(
        'Kosinusgleichungen',
        'Der Kosinus hat für entgegengesetzte Winkel denselben Wert. Für cos x = a mit −1 ≤ a ≤ 1 erhält man deshalb die Lösungen aus dem positiven und negativen Hauptwert.',
        r"x = \pm \arccos a + 2k\pi ,\quad k \in \mathbb{Z}",
        'x = ± arccos a + 2kπ,  k ∈ ℤ',
        'Löse cos x = −1/2 zwischen 0° einschließlich und 360° ausschließlich.',
        r"x_1 = 120^\circ ,\quad x_2 = 360^\circ - 120^\circ = 240^\circ",
        'x₁ = 120°,  x₂ = 360° − 120° = 240°',
        'Die zwei Punkte haben dieselbe x-Koordinate auf dem Einheitskreis. Für a = 1 oder −1 genügt eine Familie.',
        'eqcos'),
    'trig_eq_tan': Lesson(
        'Tangensgleichungen',
        'Da die kleinste positive Periode des Tangens π beträgt, genügt für tan x = a eine Lösungsfamilie. Die Zahl a darf jeden reellen Wert annehmen.',
        r"x = \arctan a + k\pi ,\quad k \in \mathbb{Z}",
        'x = arctan a + kπ,  k ∈ ℤ',
        'Löse tan x = 1 im Bereich 0 ≤ x < 2π.',
        r"x = \frac{\pi }{4} + k\pi ,\quad x_1 = \frac{\pi }{4},\quad x_2 = \frac{5\pi }{4}",
        'x = π/4 + kπ,  x₁ = π/4,  x₂ = 5π/4',
        'Die beiden Winkel liegen genau π auseinander. Keine der Polstellen gehört zur Lösungsmenge.',
        'eqtan'),
    'trig_eq_shift': Lesson(
        'Verschobenes und gestrecktes Argument',
        'Bei sin(bx + c) = a ersetzt man zunächst das ganze Argument durch u. Nach dem Lösen für u stellt man jede Familie nach x um. Dabei ist b ungleich null.',
        r"u = b x + c,\quad x = \frac{u - c}{b}",
        'u = b x + c,  x = (u − c)/b',
        'Löse sin(2x − π/2) = 0 für 0 ≤ x < 2π.',
        r"2x - \frac{\pi }{2} = k\pi ,\quad x = \frac{\pi }{4} + \frac{k\pi }{2},\quad k \in \{0, 1, 2, 3\}",
        '2x − π/2 = kπ,  x = π/4 + (kπ)/2,  k ∈ {0, 1, 2, 3}',
        'Die vier Lösungen sind π/4, 3π/4, 5π/4 und 7π/4. Die Division durch 2 betrifft auch den wiederkehrenden Anteil kπ.',
        'eqshift'),
    'trig_eq_factor': Lesson(
        'Faktorisieren ohne Lösungsverlust',
        'Ist ein Produkt null, muss mindestens ein Faktor null sein. Durch Division durch einen möglicherweise verschwindenden Faktor könnte man Lösungen verlieren.',
        r"\sin x \cdot \left(2 \cos x - 1\right) = 0 \iff \sin x = 0\quad \text{oder}\quad \cos x = \frac{1}{2}",
        'sin x · (2 cos x − 1) = 0 ⇔ sin x = 0  oder  cos x = 1/2',
        'Welche Nullstellen hat das Produkt im Bereich 0 ≤ x < 2π?',
        r"x \in \{0, \frac{\pi }{3}, \pi , \frac{5\pi }{3}\}",
        'x ∈ {0, π/3, π, 5π/3}',
        'Der erste Faktor liefert 0 und π. Der zweite liefert π/3 und 5π/3. Der rechte Rand 2π liegt außerhalb des Intervalls.',
        'eqfactor'),

    'trig_triangles': Lesson(
        'Allgemeine Dreiecke',
        'In einem beliebigen ebenen Dreieck liegt a gegenüber α, b gegenüber β und c gegenüber γ. Die drei Innenwinkel ergänzen sich zu 180°.',
        r"\alpha + \beta + \gamma = 180^\circ",
        'α + β + γ = 180°',
        'Zwei Winkel betragen 45° und 60°. Bestimme den dritten Winkel.',
        r"\gamma = 180^\circ - 45^\circ - 60^\circ = 75^\circ",
        'γ = 180° − 45° − 60° = 75°',
        'Die längste Seite liegt gegenüber dem größten Winkel. In diesem Dreieck ist das die Seite c.',
        'general'),
    'trig_sine_rule': Lesson(
        'Sinussatz',
        'In jedem nicht entarteten Dreieck ist das Verhältnis jeder Seitenlänge zum Sinus des gegenüberliegenden Winkels gleich dem Durchmesser des Umkreises mit Radius R.',
        r"\frac{a}{\sin \alpha } = \frac{b}{\sin \beta } = \frac{c}{\sin \gamma } = 2R",
        'a/(sin α) = b/(sin β) = c/(sin γ) = 2R',
        'Gegeben sind a = 6 cm, α = 45° und β = 60°. Berechne b.',
        r"b = \frac{6 \sin 60^\circ }{\sin 45^\circ }\,\mathrm{cm} = 3\sqrt{6}\,\mathrm{cm} \approx 7{,}35\,\mathrm{cm}",
        'b = (6 sin 60°)/(sin 45°) cm = 3√(6) cm ≈ 7,35 cm',
        'Für den Sinussatz braucht man hier das bekannte Paar aus a und α. Die größere Seite b passt zum größeren Winkel β.',
        'general'),
    'trig_cos_rule': Lesson(
        'Kosinussatz',
        'Der Kosinussatz bestimmt eine Seite aus den beiden anderen Seiten und ihrem eingeschlossenen Winkel. Bei einem rechten Winkel entfällt der letzte Term.',
        r"c^2 = a^2 + b^2 - 2ab \cos \gamma",
        'c² = a² + b² − 2ab cos γ',
        'Die Seiten a = 5 cm und b = 8 cm schließen den Winkel γ = 60° ein. Wie lang ist c?',
        r"c = \sqrt{5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot 0{,}5}\,\mathrm{cm} = \sqrt{49}\,\mathrm{cm} = 7\,\mathrm{cm}",
        'c = √(5² + 8² − 2 · 5 · 8 · 0,5) cm = √(49) cm = 7 cm',
        'Der Winkel liegt zwischen a und b. Die berechnete Seite c liegt ihm gegenüber.',
        'sas'),
    'trig_sss': Lesson(
        'Winkel aus drei Seiten (SSS)',
        'Sind alle drei Seiten gegeben und gilt die Dreiecksungleichung, lässt sich jeder Innenwinkel mit dem umgestellten Kosinussatz bestimmen.',
        r"\gamma = \arccos \left(\frac{a^2 + b^2 - c^2}{2ab}\right)",
        'γ = arccos((a² + b² − c²)/(2ab))',
        'Bestimme γ aus a = 5 cm, b = 8 cm und c = 7 cm.',
        r"\gamma = \arccos \left(\frac{25 + 64 - 49}{2 \cdot 5 \cdot 8}\right) = \arccos \left(\frac{1}{2}\right) = 60^\circ",
        'γ = arccos((25 + 64 − 49)/(2 · 5 · 8)) = arccos(1/2) = 60°',
        'Der Arkuskosinus liefert den Innenwinkel auch dann eindeutig, wenn er stumpf ist.',
        'sas'),
    'trig_area': Lesson(
        'Flächeninhalt mit dem Sinus',
        'Die Höhe auf einer Grundseite ist die senkrechte Komponente der angrenzenden Seite. Daraus folgt die Flächenformel mit zwei Seiten und dem eingeschlossenen Winkel.',
        r"h = b \sin \gamma ,\quad A = \frac{ab \sin \gamma }{2}",
        'h = b sin γ,  A = (ab sin γ)/2',
        'Wie groß ist die Fläche bei a = 5 cm, b = 8 cm und γ = 60°?',
        r"A = \frac{5 \cdot 8 \sin 60^\circ }{2}\,\mathrm{cm}^2 = 10\sqrt{3}\,\mathrm{cm}^2 \approx 17{,}32\,\mathrm{cm}^2",
        'A = (5 · 8 sin 60°)/2 cm² = 10√(3) cm² ≈ 17,32 cm²',
        'Die Höhe über der Seite a ist 4√3 cm. Multipliziert man sie mit der halben Grundseite, erhält man dieselbe Fläche.',
        'height'),
    'trig_ssa': Lesson(
        'Zwei mögliche Dreiecke (SSW)',
        'Bei zwei gegebenen Seiten und einem Winkel gegenüber der kürzeren Seite können zwei verschiedene Dreiecke entstehen. Beide Kandidaten müssen die Winkelsumme erfüllen.',
        r"\sin \beta = \frac{b \sin \alpha }{a},\quad \beta _2 = 180^\circ - \beta _1",
        'sin β = (b sin α)/a,  β₂ = 180° − β₁',
        'Gegeben sind α = 30°, a = 5 cm und b = 8 cm. Welche Winkel β sind möglich?',
        r"\sin \beta = \frac{8 \cdot 0{,}5}{5} = 0{,}8,\quad \beta _1 \approx 53{,}13^\circ ,\quad \beta _2 \approx 126{,}87^\circ",
        'sin β = (8 · 0,5)/5 = 0,8,  β₁ ≈ 53,13°,  β₂ ≈ 126,87°',
        'Für den dritten Winkel bleiben etwa 96,87° oder 23,13°. Beide Werte sind positiv. Die Skizze zeigt zwei mögliche Positionen von B.',
        'ssa'),
    'trig_circum': Lesson(
        'Umkreisradius',
        'Der Umkreis geht durch alle drei Ecken eines Dreiecks. Aus dem erweiterten Sinussatz erhält man seinen Radius R aus einer Seite und dem gegenüberliegenden Winkel.',
        r"R = \frac{a}{2 \sin \alpha }",
        'R = a/(2 sin α)',
        'Wie groß ist der Umkreisradius eines gleichseitigen Dreiecks mit a = 6 cm?',
        r"R = \frac{6}{2 \sin 60^\circ }\,\mathrm{cm} = 2\sqrt{3}\,\mathrm{cm} \approx 3{,}46\,\mathrm{cm}",
        'R = 6/(2 sin 60°) cm = 2√(3) cm ≈ 3,46 cm',
        'Jeder Innenwinkel beträgt 60°. Daher liefert jede der drei Seiten dieselbe Rechnung.',
        'equi'),

    'trig_osc': Lesson(
        'Schwingungen und Wellen',
        'Eine harmonische Schwingung verläuft sinusförmig um einen Mittelwert d. Die Amplitude A ist die maximale Abweichung davon. Die Kreisfrequenz ω bestimmt das Tempo und φ die Anfangsphase.',
        r"y\left(t\right) = d + A \sin \left(\omega t + \varphi \right)",
        'y(t) = d + A sin(ωt + φ)',
        'Ein Punkt schwingt nach y(t) = 1 + 2 sin(πt). Wie hoch steht er bei t = 0,5 s, wenn y in cm gemessen wird?',
        r"y\left(0{,}5\right) = 1 + 2 \sin \left(\frac{\pi }{2}\right) = 3",
        'y(0,5) = 1 + 2 sin(π/2) = 3',
        'Der Punkt steht 3 cm hoch. Die Mittellage beträgt 1 cm, die Amplitude 2 cm und eine Periode dauert 2 s.',
        'wave'),
    'trig_amplitude': Lesson(
        'Amplitude und Mittellage',
        'Der Abstand zwischen Höchst- und Tiefstwert entspricht der doppelten Amplitude. Der arithmetische Mittelwert der beiden Extremwerte ist die Mittellage.',
        r"A = \frac{y_{\max} - y_{\min}}{2},\quad d = \frac{y_{\max} + y_{\min}}{2}",
        'A = (yₘₐₓ − yₘᵢₙ)/2,  d = (yₘₐₓ + yₘᵢₙ)/2',
        'Eine Schwingung reicht von −1 cm bis 3 cm. Bestimme A und d.',
        r"A = \frac{3 - \left(-1\right)}{2}\,\mathrm{cm} = 2\,\mathrm{cm},\quad d = \frac{3 + \left(-1\right)}{2}\,\mathrm{cm} = 1\,\mathrm{cm}",
        'A = (3 − (−1))/2 cm = 2 cm,  d = (3 + (−1))/2 cm = 1 cm',
        'Der Abstand von der Mitte zu beiden Extremwerten beträgt jeweils 2 cm.',
        'wave'),
    'trig_period': Lesson(
        'Periodendauer und Frequenz',
        'Die Periodendauer T ist die Zeit für einen vollen Umlauf. Die Frequenz f zählt die Umläufe pro Sekunde. Die Kreisfrequenz ω wird in Radiant pro Sekunde angegeben.',
        r"f = \frac{1}{T},\quad \omega = 2\pi f,\quad T = \frac{2\pi }{\omega }",
        'f = 1/T,  ω = 2πf,  T = 2π/ω',
        'Eine Schwingung benötigt für einen Umlauf 0,25 s. Welche Frequenz und Kreisfrequenz hat sie?',
        r"f = \frac{1}{0{,}25\,\mathrm{s}} = 4\,\mathrm{Hz},\quad \omega = 2\pi \cdot 4\,\mathrm{rad/s} = 8\pi \,\mathrm{rad/s}",
        'f = 1/(0,25 s) = 4 Hz,  ω = 2π · 4 rad/s = 8π rad/s',
        'In einer halben Sekunde durchläuft die Kurve zwei volle Perioden. Das Diagramm zeigt diesen Zeitraum.',
        'fast'),
    'trig_phase': Lesson(
        'Phasenverschiebung',
        'Eine Verschiebung um t₀ nach rechts ersetzt t durch t − t₀. Bei positiver Kreisfrequenz entspricht dies einer Anfangsphase von −ωt₀.',
        r"\sin \left(\omega \left(t - t_0\right)\right) = \sin \left(\omega t + \varphi \right),\quad \varphi = -\omega t_0",
        'sin(ω(t − t₀)) = sin(ωt + φ),  φ = −ωt₀',
        'Die Schwingung sin(πt) wird um 0,5 s nach rechts verschoben. Wie lautet das neue Argument mit t in Sekunden?',
        r"\varphi = -\pi \cdot 0{,}5 = -\frac{\pi }{2},\quad y\left(t\right) = \sin \left(\pi t - \frac{\pi }{2}\right)",
        'φ = −π · 0,5 = −π/2,  y(t) = sin(πt − π/2)',
        'Der erste ansteigende Nulldurchgang ab dem Zeitpunkt null liegt jetzt bei 0,5 s.',
        'phase'),
    'trig_wavelength': Lesson(
        'Wellenlänge und Ausbreitung',
        'Die Wellenlänge λ ist der räumliche Abstand zweier benachbarter Punkte gleicher Phase. In einer Periodendauer wandert die Welle um eine Wellenlänge weiter.',
        r"v = \lambda f,\quad \lambda = \frac{v}{f}",
        'v = λ f,  λ = v/f',
        'Eine Welle bewegt sich mit 12 m/s und schwingt mit 3 Hz. Wie weit liegen zwei benachbarte Wellenberge auseinander?',
        r"\lambda = \frac{12\,\mathrm{m/s}}{3\,\mathrm{Hz}} = 4\,\mathrm{m}",
        'λ = (12 m/s)/(3 Hz) = 4 m',
        'Das Diagramm zeigt eine Momentaufnahme im Raum. Der waagerechte Abstand ist hier eine Strecke und keine Zeit.',
        'wavelength'),
    'trig_super': Lesson(
        'Summe gleicher Frequenzen',
        'Überlagern sich Sinus und Kosinus derselben Frequenz, ergibt sich wieder eine harmonische Schwingung. Ihre Amplitude folgt aus den beiden Koeffizienten.',
        r"a \sin x + b \cos x = A \sin \left(x + \varphi \right),\quad A = \sqrt{a^2 + b^2}",
        'a sin x + b cos x = A sin(x + φ),  A = √(a² + b²)',
        'Bestimme die Amplitude und Phase von 3 sin x + 4 cos x.',
        r"A = \sqrt{3^2 + 4^2} = 5,\quad \varphi = \arctan \left(\frac{4}{3}\right) \approx 53{,}13^\circ",
        'A = √(3² + 4²) = 5,  φ = arctan(4/3) ≈ 53,13°',
        'Für diese positiven Koeffizienten liegt die Phase im ersten Quadranten. Allgemein wählt man bei A > 0 die Phase so, dass A cos φ = a und A sin φ = b gilt.',
        'super'),

    'trig_coordinates': Lesson(
        'Koordinaten und Drehungen',
        'Ein Punkt in der Ebene kann durch seine Koordinaten x und y oder durch seinen Abstand r vom Ursprung und einen Richtungswinkel φ beschrieben werden. Der Winkel beginnt an der positiven x-Achse.',
        r"x = r \cos \varphi ,\quad y = r \sin \varphi",
        'x = r cos φ,  y = r sin φ',
        'Ein Punkt ist 5 Einheiten vom Ursprung entfernt. Für seine Richtung gelten cos φ = 0,8 und sin φ = 0,6. Wo liegt er?',
        r"x = 5 \cdot 0{,}8 = 4,\quad y = 5 \cdot 0{,}6 = 3,\quad P = \left(4, 3\right)",
        'x = 5 · 0,8 = 4,  y = 5 · 0,6 = 3,  P = (4, 3)',
        'In der Zeichnung bilden die beiden Koordinaten die Katheten. Der Abstand r ist die Hypotenuse.',
        'vector'),
    'trig_polar': Lesson(
        'Polarkoordinaten bestimmen',
        'Der Polarradius ist die Länge des Ortsvektors. Für x > 0 liefert der Arkustangens von y/x einen Winkel zwischen −90° und 90°.',
        r"r = \sqrt{x^2 + y^2},\quad \varphi = \arctan \left(\frac{y}{x}\right)\quad \text{für}\quad x > 0",
        'r = √(x² + y²),  φ = arctan(y/x)  für  x > 0',
        'Berechne die Polarkoordinaten von P = (4, 3).',
        r"r = \sqrt{4^2 + 3^2} = 5,\quad \varphi = \arctan \left(\frac{3}{4}\right) \approx 36{,}87^\circ",
        'r = √(4² + 3²) = 5,  φ = arctan(3/4) ≈ 36,87°',
        'Für andere Quadranten helfen die Vorzeichen beider Koordinaten. Am Ursprung ist der Richtungswinkel nicht eindeutig.',
        'vector'),
    'trig_atan2': Lesson(
        'Richtungswinkel mit atan2',
        'Die Funktion atan2(y, x) berücksichtigt die Vorzeichen beider Koordinaten eines von null verschiedenen Vektors. Sie liefert hier einen Winkel zwischen −180° und 180°.',
        r"\varphi = \operatorname{atan2}\left(y, x\right),\quad \left(x, y\right) \ne \left(0, 0\right)",
        'φ = atan2(y, x),  (x, y) ≠ (0, 0)',
        'Bestimme die Richtung des Vektors (−4, 3).',
        r"\varphi = \operatorname{atan2}\left(3, -4\right) = 180^\circ - \arctan \left(\frac{3}{4}\right) \approx 143{,}13^\circ",
        'φ = atan2(3, −4) = 180° − arctan(3/4) ≈ 143,13°',
        'Der Punkt liegt links oben im zweiten Quadranten. Der Quotient allein würde als Arkustangens etwa −36,87° ergeben. Achte beim Programmieren auf die Reihenfolge y, x.',
        'q2'),
    'trig_rotate': Lesson(
        'Drehung um den Ursprung',
        'Bei einer Drehung um den Ursprung bleibt die Länge des Ortsvektors gleich. Ein positiver Winkel dreht den Punkt gegen den Uhrzeigersinn.',
        r"x' = x \cos \alpha - y \sin \alpha ,\quad y' = x \sin \alpha + y \cos \alpha",
        "x' = x cos α − y sin α,  y' = x sin α + y cos α",
        'Drehe den Punkt (4, 3) um 90° gegen den Uhrzeigersinn.',
        r"x' = 4 \cdot 0 - 3 \cdot 1 = -3,\quad y' = 4 \cdot 1 + 3 \cdot 0 = 4",
        "x' = 4 · 0 − 3 · 1 = −3,  y' = 4 · 1 + 3 · 0 = 4",
        'Der neue Punkt liegt bei (−3, 4). Beide Punkte sind genau 5 Einheiten vom Ursprung entfernt.',
        'rotate'),
    'trig_dot': Lesson(
        'Winkel zwischen Vektoren',
        'Das Skalarprodukt zweier von null verschiedener Vektoren ist das Produkt ihrer Längen und des Kosinus ihres eingeschlossenen Winkels. Der Winkel liegt zwischen 0° und 180°.',
        r"\cos \alpha = \frac{u \cdot v}{\Vert u\Vert \cdot \Vert v\Vert }",
        'cos α = (u · v)/(‖u‖ · ‖v‖)',
        'Bestimme den Winkel zwischen u = (4, 0) und v = (4, 3).',
        r"\cos \alpha = \frac{4 \cdot 4 + 0 \cdot 3}{4 \cdot 5} = 0{,}8,\quad \alpha = \arccos \left(0{,}8\right) \approx 36{,}87^\circ",
        'cos α = (4 · 4 + 0 · 3)/(4 · 5) = 0,8,  α = arccos(0,8) ≈ 36,87°',
        'Für senkrechte Vektoren ist das Skalarprodukt null. Hier ist es positiv, daher ist der Winkel spitz.',
        'dot'),

    'trig_practice': Lesson(
        'Praktische Anwendungen',
        'Viele Messaufgaben lassen sich als rechtwinklige Dreiecke zeichnen. Bei einem Neigungswinkel α zur Waagerechten ergeben sich Höhe h und Bodenabstand d aus der schrägen Länge l.',
        r"h = l \sin \alpha ,\quad d = l \cos \alpha",
        'h = l sin α,  d = l cos α',
        'Eine 4 m lange Leiter bildet mit dem Boden einen Winkel von 60°. Wie hoch reicht sie an einer senkrechten Wand?',
        r"h = 4\,\mathrm{m} \cdot \sin 60^\circ = 2\sqrt{3}\,\mathrm{m} \approx 3{,}46\,\mathrm{m},\quad d = 4\,\mathrm{m} \cdot \cos 60^\circ = 2\,\mathrm{m}",
        'h = 4 m · sin 60° = 2√(3) m ≈ 3,46 m,  d = 4 m · cos 60° = 2 m',
        'Die Leiter bildet die Hypotenuse. Der Winkel am Boden bestimmt, welcher Anteil der Länge zur Höhe beiträgt.',
        'ladder'),
    'trig_tower': Lesson(
        'Höhenwinkel und Augenhöhe',
        'Der Höhenwinkel wird von der Waagerechten am Auge bis zur Sichtlinie nach oben gemessen. Auf ebenem Boden addiert man zur ermittelten Höhendifferenz die Augenhöhe e.',
        r"H = e + d \tan \alpha",
        'H = e + d tan α',
        'Ein Turm ist 20 m entfernt. Die Spitze erscheint unter 35° über der Waagerechten. Die Augenhöhe beträgt 1,60 m. Wie hoch ist der Turm?',
        r"H = \left(1{,}60 + 20 \tan 35^\circ \right)\,\mathrm{m} \approx 15{,}60\,\mathrm{m}",
        'H = (1,60 + 20 tan 35°) m ≈ 15,60 m',
        'Der Tangens liefert zunächst rund 14,00 m Höhendifferenz. Erst die Augenhöhe ergänzt den Abstand bis zum Boden.',
        'tower'),
    'trig_depression': Lesson(
        'Tiefenwinkel und Entfernung',
        'Der Tiefenwinkel wird von der Waagerechten nach unten gemessen. Wegen der parallelen Waagerechten ist er gleich dem Höhenwinkel am Ziel.',
        r"\tan \alpha = \frac{h}{d},\quad d = \frac{h}{\tan \alpha }",
        'tan α = h/d,  d = h/(tan α)',
        'Von einem 30 m hohen Aussichtspunkt sieht man ein Boot unter einem Tiefenwinkel von 30°. Wie weit ist es horizontal vom Fußpunkt entfernt?',
        r"d = \frac{30}{\tan 30^\circ }\,\mathrm{m} = 30\sqrt{3}\,\mathrm{m} \approx 51{,}96\,\mathrm{m}",
        'd = 30/(tan 30°) m = 30√(3) m ≈ 51,96 m',
        'Die gesuchte Strecke liegt waagerecht auf der Wasseroberfläche. Die schräge Sichtlinie wäre 60 m lang.',
        'depression'),
    'trig_slope': Lesson(
        'Steigung in Prozent und Grad',
        'Die Steigung in Prozent gibt den Höhengewinn bezogen auf die waagerechte Strecke an. Die Prozentzahl p ist der hundertfache Tangens des Neigungswinkels.',
        r"p = 100 \cdot \frac{h}{d} = 100 \tan \alpha ,\quad \alpha = \arctan \left(\frac{p}{100}\right)",
        'p = 100 · h/d = 100 tan α,  α = arctan(p/100)',
        'Eine Straße gewinnt auf 100 m waagerechter Strecke 12 m Höhe. Welcher Winkel gehört zur Steigung von 12 Prozent?',
        r"p = 100 \cdot \frac{12}{100} = 12,\quad \alpha = \arctan \left(0{,}12\right) \approx 6{,}84^\circ",
        'p = 100 · 12/100 = 12,  α = arctan(0,12) ≈ 6,84°',
        'Eine Steigung von 100 Prozent entspricht 45°. Als Bezugsstrecke verwendet man die waagerechte Projektion.',
        'slope'),
    'trig_shadow': Lesson(
        'Schattenlänge',
        'Ein senkrechter Gegenstand, sein Schatten auf ebenem Boden und der Sonnenstrahl durch die Spitze bilden ein rechtwinkliges Dreieck. Der Sonnenhöhenwinkel liegt an der Schattenspitze.',
        r"h = s \tan \alpha ,\quad s = \frac{h}{\tan \alpha }",
        'h = s tan α,  s = h/(tan α)',
        'Ein Mast ist 6 m hoch. Die Sonne steht 45° über dem Horizont. Wie lang ist der Schatten?',
        r"s = \frac{6}{\tan 45^\circ }\,\mathrm{m} = \frac{6}{1}\,\mathrm{m} = 6\,\mathrm{m}",
        's = 6/(tan 45°) m = 6/1 m = 6 m',
        'Bei 45° sind beide Katheten gleich lang. Steigt die Sonne höher, verkürzt sich der Schatten.',
        'shadow'),
    'trig_bearing': Lesson(
        'Kurswinkel und Weganteile',
        'Ein Kurswinkel K wird im Uhrzeigersinn von Norden aus gemessen. Darum gehört der Kosinus zum Nordanteil und der Sinus zum Ostanteil.',
        r"\Delta E = s \sin K,\quad \Delta N = s \cos K",
        'ΔE = s sin K,  ΔN = s cos K',
        'Ein Boot fährt 10 km auf Kurs 30° östlich von Norden. Wie weit gelangt es nach Osten und Norden?',
        r"\Delta E = 10\,\mathrm{km} \cdot \sin 30^\circ = 5\,\mathrm{km},\quad \Delta N = 10\,\mathrm{km} \cdot \cos 30^\circ \approx 8{,}66\,\mathrm{km}",
        'ΔE = 10 km · sin 30° = 5 km,  ΔN = 10 km · cos 30° ≈ 8,66 km',
        'Die beiden Weganteile stehen senkrecht aufeinander. Ihre Quadrate ergeben zusammen das Quadrat der gefahrenen Strecke.',
        'bearing'),
}

TABLES = {
    ROOT: (
        ('Gegebene Seiten zu α', 'Funktion', 'Winkel'),
        ('Gegenkathete a und Hypotenuse c', 'sin α = a/c', 'α = arcsin(a/c)'),
        ('Ankathete b und Hypotenuse c', 'cos α = b/c', 'α = arccos(b/c)'),
        ('Gegenkathete a und Ankathete b', 'tan α = a/b', 'α = arctan(a/b)')),
    'trig_measure': (
        ('Umdrehung', 'Gradmaß', 'Bogenmaß'),
        ('1/12', '30°', 'π/6'), ('1/8', '45°', 'π/4'), ('1/6', '60°', 'π/3'),
        ('1/4', '90°', 'π/2'), ('1/2', '180°', 'π'),
        ('3/4', '270°', '3π/2'), ('1', '360°', '2π')),
    'trig_values': (
        ('Grad', 'Radiant', 'Sinus', 'Kosinus', 'Tangens'),
        ('0°', '0', '0', '1', '0'),
        ('30°', 'π/6', '1/2', '√3/2', '√3/3'),
        ('45°', 'π/4', '√2/2', '√2/2', '1'),
        ('60°', 'π/3', '√3/2', '1/2', '√3'),
        ('90°', 'π/2', '1', '0', 'nicht definiert')),
    'trig_quadrants': (
        ('Quadrant', 'Winkelbereich', 'Sinus', 'Kosinus', 'Tangens'),
        ('I', '0° < α < 90°', '+', '+', '+'),
        ('II', '90° < α < 180°', '+', '−', '−'),
        ('III', '180° < α < 270°', '−', '−', '+'),
        ('IV', '270° < α < 360°', '−', '+', '−')),
    'trig_graphs': (
        ('Funktion', 'Periode', 'Wertebereich', 'Definitionslücken für k ∈ ℤ'),
        ('Sinus', '2π', '[−1, 1]', 'keine'),
        ('Kosinus', '2π', '[−1, 1]', 'keine'),
        ('Tangens', 'π', 'ℝ', 'π/2 + kπ'),
        ('Kotangens', 'π', 'ℝ', 'kπ')),
    'trig_inverse': (
        ('Funktion', 'Zulässige Eingaben', 'Hauptwerte in Grad', 'Hauptwerte in Radiant'),
        ('arcsin', '−1 ≤ x ≤ 1', '−90° ≤ y ≤ 90°', '−π/2 ≤ y ≤ π/2'),
        ('arccos', '−1 ≤ x ≤ 1', '0° ≤ y ≤ 180°', '0 ≤ y ≤ π'),
        ('arctan', 'alle reellen Zahlen', '−90° < y < 90°', '−π/2 < y < π/2')),
    'trig_triangles': (
        ('Gegeben', 'Erster Schritt', 'Anschließend'),
        ('Zwei Winkel und eine Seite', 'Winkelsumme', 'Sinussatz'),
        ('Zwei Seiten und Zwischenwinkel', 'Kosinussatz', 'Winkel bestimmen'),
        ('Drei Seiten', 'Dreiecksungleichung', 'Kosinussatz'),
        ('Zwei Seiten und Gegenwinkel', 'Sinussatz', 'Beide Winkel prüfen')),
    'trig_slope': (
        ('Steigung', 'Höhengewinn je 100 m horizontal', 'Neigungswinkel'),
        ('5 %', '5 m', '2,86°'), ('10 %', '10 m', '5,71°'),
        ('12 %', '12 m', '6,84°'), ('50 %', '50 m', '26,57°'),
        ('100 %', '100 m', '45,00°')),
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


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def trig_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if mathjax and page.sketch:
        parts.append(diagram(page.sketch, page.title))
    parts.append('<p class="note">' + escape(page.explanation) + '</p>')
    if key in TABLES:
        parts.append(_table(key))
    children = tuple(BRANCHES) if key == ROOT else BRANCHES.get(key, ())
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(NATIVE.get(k) or PAGES[k].title) + '</li>'
            for k in children) + '</ul>')
    return ''.join(parts)


def trig_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = trig_body(key, bool(scripts))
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
.plots {{ width:100%; min-width:330px; max-width:580px; display:block; margin:auto; }}
.shape {{ fill:{blue}; fill-opacity:0.19; stroke:{blue}; stroke-width:2.2; }}
.guide {{ fill:none; stroke:currentColor; stroke-width:1.4; stroke-dasharray:6 4; }}
.measure {{ fill:none; stroke:{accent}; stroke-width:2; }}
.axis {{ fill:none; stroke:currentColor; stroke-width:1.5; }}
.grid {{ fill:none; stroke:{line}; stroke-width:1; }}
.curve {{ fill:none; stroke:{blue}; stroke-width:2.6; }}
.point {{ fill:{accent}; }}
.caption {{ text-align:center; font-size:14px; margin:.1em 0 .75em; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
