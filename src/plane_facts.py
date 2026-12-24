"""Stage 828 – Flächen im Mathematik-Dock."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from plane_diagrams import diagram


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


ROOT = 'plane_overview'
NATIVE = {
    'area_rectangle': 'Rechteck',
    'area_square': 'Quadrat',
    'area_triangle': 'Dreieck',
    'area_circle': 'Kreis',
    'area_semicircle': 'Halbkreis',
    'area_ellipse': 'Ellipse',
    'area_rhombus': 'Rhombus',
    'area_trapezoid': 'Trapez',
}
BRANCHES = {
    'area_rectangle': ('plane_rect_area', 'plane_rect_per', 'plane_rect_diag',
        'plane_rect_back'),
    'area_square': ('plane_square_area', 'plane_square_per', 'plane_square_diag',
        'plane_square_back'),
    'area_triangle': ('plane_tri_area', 'plane_tri_per', 'plane_tri_height',
        'plane_tri_right', 'plane_tri_iso', 'plane_tri_equal', 'plane_tri_heron', 'plane_tri_sine'),
    'area_circle': ('plane_circle_area', 'plane_circle_per', 'plane_circle_back',
        'plane_sector', 'plane_segment', 'plane_ring', 'plane_quarter'),
    'area_semicircle': ('plane_half_area', 'plane_half_per', 'plane_half_back'),
    'area_ellipse': ('plane_ellipse_area', 'plane_ellipse_per', 'plane_ellipse_back',
        'plane_ellipse_focus'),
    'area_rhombus': ('plane_rhombus_area', 'plane_rhombus_side', 'plane_rhombus_height',
        'plane_rhombus_back'),
    'area_trapezoid': ('plane_trap_area', 'plane_trap_mid', 'plane_trap_per',
        'plane_trap_back'),
    'plane_para': ('plane_para_cut', 'plane_para_per', 'plane_para_angle'),
    'plane_kite': ('plane_kite_parts', 'plane_kite_per'),
    'plane_regular': ('plane_pentagon', 'plane_hexagon', 'plane_octagon',
        'plane_polygon_radius'),
    'plane_composite': ('plane_lshape', 'plane_hole', 'plane_stadium',
        'plane_frame', 'plane_overlap'),
    'plane_coords': ('plane_coords_tri', 'plane_coords_para', 'plane_coords_poly'),
    'plane_units': ('plane_mixed', 'plane_hectare', 'plane_scale',
        'plane_similar'),
}

PAGES = {
    'plane_overview': Lesson(
        'Flächen',
        'Der Flächeninhalt A misst, wie viele Einheitsquadrate eine ebene Figur bedeckt. Der Umfang U misst die Länge ihres Randes. Flächen werden in Quadrateinheiten angegeben, Randlängen in Längeneinheiten.',
        r"A_{\text{Rechteck}}=a\cdot b,\qquad U_{\text{Rechteck}}=2(a+b)",
        'A = a · b,  U = 2(a + b)',
        'Ein Rechteck ist 6 cm lang und 4 cm breit. Wie viele Quadrate mit 1 cm Seitenlänge passen hinein? Wie lang ist der Rand?',
        r"A=6\cdot4\,\mathrm{cm}^2=24\,\mathrm{cm}^2,\quad U=2(6+4)\,\mathrm{cm}=20\,\mathrm{cm}",
        'A = 6 · 4 cm² = 24 cm²,  U = 2 · (6 + 4) cm = 20 cm',
        'Vier Reihen mit je sechs Quadraten ergeben 24 Quadrate. Am Rand liegen zweimal sechs und zweimal vier Zentimeter. Öffne eine Figur im Baum, um ihre Rechenwege auszuwählen.',
        'grid'),

    'plane_rect_area': Lesson(
        'Flächeninhalt des Rechtecks',
        'Ein Rechteck ist ein Viereck mit vier rechten Winkeln. Gegenüberliegende Seiten sind gleich lang. Der Flächeninhalt ist das Produkt der beiden benachbarten Seitenlängen a und b.',
        r"A=a\cdot b",
        'A = a · b',
        'Eine Karte ist 8 cm lang und 6 cm breit. Welche Fläche bedeckt sie?',
        r"A=8\,\mathrm{cm}\cdot6\,\mathrm{cm}=48\,\mathrm{cm}^2",
        'A = 8 · 6 cm² = 48 cm²',
        'Sechs Reihen mit jeweils acht Einheitsquadraten füllen die Karte. Durch die Multiplikation der Längen entsteht die Einheit cm².',
        'rect'),
    'plane_rect_per': Lesson(
        'Umfang des Rechtecks',
        'Der Umfang eines Rechtecks ist die Summe seiner vier Seitenlängen. Länge und Breite gehen jeweils zweimal ein.',
        r"U=2a+2b=2(a+b)",
        'U = 2a + 2b = 2(a + b)',
        'Wie lang muss ein Band sein, das eine Karte mit den Seiten 8 cm und 6 cm einmal umschließt?',
        r"U=2(8+6)\,\mathrm{cm}=28\,\mathrm{cm}",
        'U = 2 · (8 + 6) cm = 28 cm',
        'Die beiden langen Kanten ergeben zusammen 16 cm, die beiden kurzen 12 cm. Für eine Überlappung müsste man zusätzliches Band einplanen.',
        'rect'),
    'plane_rect_diag': Lesson(
        'Diagonale des Rechtecks',
        'Eine Diagonale verbindet zwei gegenüberliegende Ecken. Sie ist die Hypotenuse eines rechtwinkligen Dreiecks mit den Katheten a und b.',
        r"d=\sqrt{a^2+b^2}",
        'd = √(a² + b²)',
        'Wie weit liegen zwei gegenüberliegende Ecken des 8 cm mal 6 cm großen Rechtecks auseinander?',
        r"d=\sqrt{8^2+6^2}\,\mathrm{cm}=\sqrt{100}\,\mathrm{cm}=10\,\mathrm{cm}",
        'd = √(8² + 6²) cm = √100 cm = 10 cm',
        'Die Diagonale ist länger als jede der beiden Seiten. Sie zerlegt das Rechteck in zwei gleich große Dreiecke mit je 24 cm².',
        'rect'),
    'plane_rect_back': Lesson(
        'Fehlende Seite berechnen',
        'Sind der Flächeninhalt und eine positive Seitenlänge bekannt, erhält man die andere Seite durch Division. Bei bekanntem Umfang zieht man die bekannte Seite vom halben Umfang ab.',
        r"b=\frac{A}{a},\qquad b=\frac{U}{2}-a",
        'b = A/a,  b = U/2 − a',
        'Bestimme die Breite aus A = 48 cm² und a = 8 cm. Prüfe mit U = 28 cm.',
        r"b=\frac{48\,\mathrm{cm}^2}{8\,\mathrm{cm}}=6\,\mathrm{cm},\qquad\frac{28}2-8=6",
        'b = 48 cm² / 8 cm = 6 cm,  28 cm / 2 − 8 cm = 6 cm',
        'Beide Verfahren liefern dieselbe Breite. Beim Teilen eines Flächeninhalts durch eine Länge bleibt eine Länge übrig.',
        'rect'),

    'plane_square_area': Lesson(
        'Flächeninhalt des Quadrats',
        'Ein Quadrat ist ein Rechteck mit vier gleich langen Seiten. Länge und Breite haben daher denselben Wert a.',
        r"A=a\cdot a=a^2",
        'A = a · a = a²',
        'Eine quadratische Fliese hat die Seitenlänge 5 cm. Wie groß ist ihre Fläche?',
        r"A=(5\,\mathrm{cm})^2=25\,\mathrm{cm}^2",
        'A = (5 cm)² = 25 cm²',
        'Fünf Reihen mit je fünf Einheitsquadraten liefern 25 cm². Beim Quadrieren wird auch die Einheit quadriert.',
        'square'),
    'plane_square_per': Lesson(
        'Umfang und Seitenlänge',
        'Der Umfang eines Quadrats setzt sich aus vier gleich langen Seiten zusammen. Ein Viertel des Umfangs ist die Seitenlänge.',
        r"U=4a,\qquad a=\frac U4",
        'U = 4a,  a = U/4',
        'Ein quadratischer Rahmen hat einen Umfang von 20 cm. Wie lang ist eine Kante?',
        r"a=\frac{20\,\mathrm{cm}}4=5\,\mathrm{cm},\quad U=4\cdot5\,\mathrm{cm}=20\,\mathrm{cm}",
        'a = 20 cm / 4 = 5 cm,  U = 4 · 5 cm = 20 cm',
        'Schon eine einzige Seitenlänge legt die gesamte Größe eines Quadrats fest.',
        'square'),
    'plane_square_diag': Lesson(
        'Diagonale und Flächeninhalt',
        'Die Diagonale des Quadrats ist die Hypotenuse eines rechtwinkligen Dreiecks mit zwei gleich langen Katheten. Ihr Quadrat ist doppelt so groß wie der Flächeninhalt.',
        r"d=a\sqrt2,\qquad A=\frac{d^2}{2}",
        'd = a√2,  A = d²/2',
        'Berechne die Diagonale für a = 5 cm und daraus wieder die Fläche.',
        r"d=5\sqrt2\,\mathrm{cm}\approx7{,}07\,\mathrm{cm},\quad A=\frac{(5\sqrt2)^2}{2}\,\mathrm{cm}^2=25\,\mathrm{cm}^2",
        'd = 5√2 cm ≈ 7,07 cm,  A = (5√2)²/2 cm² = 25 cm²',
        'Verwende für die Rückrechnung den exakten Wurzelwert. Das vermeidet einen Rundungsfehler.',
        'square'),
    'plane_square_back': Lesson(
        'Seitenlänge aus der Fläche',
        'Die Seitenlänge eines Quadrats ist die positive Quadratwurzel seines Flächeninhalts.',
        r"a=\sqrt A,\qquad U=4\sqrt A",
        'a = √A,  U = 4√A',
        'Eine quadratische Fläche misst 25 cm². Bestimme Seitenlänge und Umfang.',
        r"a=\sqrt{25\,\mathrm{cm}^2}=5\,\mathrm{cm},\qquad U=4\cdot5\,\mathrm{cm}=20\,\mathrm{cm}",
        'a = √(25 cm²) = 5 cm,  U = 4 · 5 cm = 20 cm',
        'Auch −5 hat das Quadrat 25. Als geometrische Länge kommt nur der positive Wert infrage.',
        'square'),

    'plane_tri_area': Lesson(
        'Grundseite und Höhe',
        'Ein Dreieck wird von drei Strecken begrenzt. Die Höhe h ist der senkrechte Abstand der gegenüberliegenden Ecke von der Geraden durch die Grundseite g.',
        r"A=\frac{g\cdot h}{2}",
        'A = g · h / 2',
        'Die Grundseite ist 6 cm lang und die zugehörige Höhe beträgt 4 cm. Welchen Flächeninhalt hat das Dreieck?',
        r"A=\frac{6\cdot4}{2}\,\mathrm{cm}^2=12\,\mathrm{cm}^2",
        'A = (6 · 4)/2 cm² = 12 cm²',
        'Zwei gleiche Dreiecke lassen sich zu einem Parallelogramm mit Grundseite g und Höhe h zusammensetzen. Ein Dreieck beansprucht die halbe Fläche.',
        'tri'),
    'plane_tri_per': Lesson(
        'Umfang und Dreiecksungleichung',
        'Der Umfang ist die Summe der drei Seitenlängen. Bei positiven Seitenlängen muss die längste Seite kürzer als die Summe der beiden anderen sein.',
        r"U=a+b+c,\qquad a+b>c\quad(c=\max\{a,b,c\})",
        'U = a + b + c,  a + b > c für c als längste Seite',
        'Können 5 cm, 5 cm und 6 cm ein Dreieck bilden? Bestimme den Umfang.',
        r"5+5>6,\qquad U=(5+5+6)\,\mathrm{cm}=16\,\mathrm{cm}",
        '5 + 5 > 6,  U = (5 + 5 + 6) cm = 16 cm',
        'Die beiden kürzeren Seiten reichen zusammen über die längste hinaus. Bei Gleichheit entstünde eine gestreckte Figur ohne Flächeninhalt.',
        'tri'),
    'plane_tri_height': Lesson(
        'Grundseite oder Höhe bestimmen',
        'Aus Fläche und Grundseite folgt die zugehörige Höhe. Umgekehrt lässt sich bei bekannter Höhe die Grundseite bestimmen.',
        r"h=\frac{2A}{g},\qquad g=\frac{2A}{h}",
        'h = 2A/g,  g = 2A/h',
        'Wie hoch ist das Dreieck bei A = 12 cm² und g = 6 cm?',
        r"h=\frac{2\cdot12\,\mathrm{cm}^2}{6\,\mathrm{cm}}=4\,\mathrm{cm}",
        'h = 2 · 12 cm² / 6 cm = 4 cm',
        'Die Höhe steht senkrecht auf der Grundlinie. Bei einem stumpfwinkligen Dreieck kann ihr Fußpunkt auch außerhalb der Grundseite liegen.',
        'tri'),
    'plane_tri_right': Lesson(
        'Rechtwinkliges Dreieck',
        'In einem rechtwinkligen Dreieck stehen die beiden Katheten a und b senkrecht aufeinander. Jede kann die Grundseite sein, die andere ist dann die Höhe.',
        r"A=\frac{ab}{2},\qquad c=\sqrt{a^2+b^2}",
        'A = ab/2,  c = √(a² + b²)',
        'Gegeben sind Katheten mit 3 cm und 4 cm. Bestimme Fläche und Hypotenuse.',
        r"A=\frac{3\cdot4}2\,\mathrm{cm}^2=6\,\mathrm{cm}^2,\quad c=\sqrt{3^2+4^2}\,\mathrm{cm}=5\,\mathrm{cm}",
        'A = (3 · 4)/2 cm² = 6 cm²,  c = √(3² + 4²) cm = 5 cm',
        'Das Dreieck ist die Hälfte eines Rechtecks mit den Seiten 3 cm und 4 cm. Die Hypotenuse liegt dem rechten Winkel gegenüber.',
        'right'),
    'plane_tri_iso': Lesson(
        'Gleichschenkliges Dreieck',
        'Bei einem gleichschenkligen Dreieck sind zwei Seiten gleich lang. Die Höhe auf die Basis halbiert diese und bildet zwei kongruente rechtwinklige Dreiecke.',
        r"h=\sqrt{a^2-\left(\frac g2\right)^2},\qquad A=\frac{gh}2",
        'h = √(a² − (g/2)²),  A = gh/2',
        'Die Schenkel sind jeweils 5 cm lang und die Basis misst 6 cm. Berechne die Höhe und die Fläche.',
        r"h=\sqrt{5^2-3^2}\,\mathrm{cm}=4\,\mathrm{cm},\quad A=\frac{6\cdot4}2\,\mathrm{cm}^2=12\,\mathrm{cm}^2",
        'h = √(5² − 3²) cm = 4 cm,  A = (6 · 4)/2 cm² = 12 cm²',
        'Im halben Dreieck hat die Grundseite nur noch die Länge 3 cm. Der Schenkel von 5 cm ist die Hypotenuse.',
        'tri'),
    'plane_tri_equal': Lesson(
        'Gleichseitiges Dreieck',
        'Ein gleichseitiges Dreieck hat drei gleich lange Seiten und drei Winkel von je 60°. Seine Höhe lässt sich aus der Seitenlänge a bestimmen.',
        r"h=\frac{\sqrt3}{2}a,\qquad A=\frac{\sqrt3}{4}a^2",
        'h = a√3/2,  A = a²√3/4',
        'Berechne die Fläche für eine Seitenlänge von 6 cm.',
        r"A=\frac{\sqrt3}{4}\cdot6^2\,\mathrm{cm}^2=9\sqrt3\,\mathrm{cm}^2\approx15{,}59\,\mathrm{cm}^2",
        'A = (√3/4) · 6² cm² = 9√3 cm² ≈ 15,59 cm²',
        'Die Höhe beträgt 3√3 cm. Mit der halben Grundseite 3 cm erhältst du wieder 9√3 cm².',
        'equilateral'),
    'plane_tri_heron': Lesson(
        'Satz des Heron',
        'Sind die drei Seiten eines Dreiecks bekannt, liefert der Satz des Heron die Fläche ohne separate Höhenmessung. Dabei ist s der halbe Umfang.',
        r"s=\frac{a+b+c}2,\quad A=\sqrt{s(s-a)(s-b)(s-c)}",
        's = (a + b + c)/2,  A = √(s(s − a)(s − b)(s − c))',
        'Berechne die Fläche des Dreiecks mit den Seitenlängen 5 cm, 5 cm und 6 cm.',
        r"s=8\,\mathrm{cm},\quad A=\sqrt{8\cdot3\cdot3\cdot2}\,\mathrm{cm}^2=12\,\mathrm{cm}^2",
        's = 8 cm,  A = √(8 · 3 · 3 · 2) cm² = 12 cm²',
        'Die Faktoren unter der Wurzel ergeben 144. Die Grundseite 6 cm und die Höhe 4 cm führen zum selben Ergebnis.',
        'tri'),
    'plane_tri_sine': Lesson(
        'Zwei Seiten und eingeschlossener Winkel',
        'Ist γ der Winkel zwischen den beiden bekannten Seiten a und b, kann die Höhe zur Seite a durch b · sin(γ) ersetzt werden.',
        r"A=\frac12 ab\sin(\gamma)",
        'A = ab · sin(γ)/2',
        'Zwei jeweils 6 cm lange Seiten schließen einen Winkel von 60° ein. Wie groß ist die Fläche?',
        r"A=18\sin(60^\circ)\,\mathrm{cm}^2=9\sqrt3\,\mathrm{cm}^2\approx15{,}59\,\mathrm{cm}^2",
        'A = 18 · sin(60°) cm² = 9√3 cm² ≈ 15,59 cm²',
        'Für 60° ist der Sinus gleich √3/2. Bei 90° wäre er eins und die Formel würde zum halben Produkt der Kathetenlängen.',
        'equilateral'),

    'plane_circle_area': Lesson(
        'Flächeninhalt des Kreises',
        'Eine Kreisscheibe enthält alle Punkte, deren Abstand vom Mittelpunkt höchstens r beträgt. Der Durchmesser d ist doppelt so groß wie der Radius r.',
        r"A=\pi r^2=\frac{\pi d^2}{4}",
        'A = πr² = πd²/4',
        'Eine runde Scheibe hat einen Radius von 4 cm. Welchen Flächeninhalt hat sie?',
        r"A=\pi\cdot4^2\,\mathrm{cm}^2=16\pi\,\mathrm{cm}^2\approx50{,}27\,\mathrm{cm}^2",
        'A = π · 4² cm² = 16π cm² ≈ 50,27 cm²',
        'Der Durchmesser beträgt 8 cm. Setzt man ihn in die zweite Formel ein, muss sein Quadrat durch vier geteilt werden.',
        'circle'),
    'plane_circle_per': Lesson(
        'Kreisumfang und Durchmesser',
        'Der Umfang ist die Länge der Kreislinie. Das Verhältnis von Umfang zu Durchmesser ist für jeden Kreis gleich der Zahl π.',
        r"U=2\pi r=\pi d,\qquad d=2r",
        'U = 2πr = πd,  d = 2r',
        'Wie lang ist der Rand einer Scheibe mit dem Radius 4 cm?',
        r"U=2\pi\cdot4\,\mathrm{cm}=8\pi\,\mathrm{cm}\approx25{,}13\,\mathrm{cm}",
        'U = 2π · 4 cm = 8π cm ≈ 25,13 cm',
        'Ein Rad mit diesem Radius legt beim Abrollen ohne Schlupf pro Umdrehung etwa 25,13 cm zurück.',
        'circle'),
    'plane_circle_back': Lesson(
        'Radius aus Fläche oder Umfang',
        'Der Radius lässt sich aus dem Flächeninhalt durch Wurzelziehen oder aus dem Umfang durch Division bestimmen.',
        r"r=\sqrt{\frac A\pi}=\frac{U}{2\pi}",
        'r = √(A/π) = U/(2π)',
        'Berechne den Radius für A = 16π cm² und prüfe das Ergebnis mit U = 8π cm.',
        r"r=\sqrt{\frac{16\pi}{\pi}}\,\mathrm{cm}=4\,\mathrm{cm},\qquad r=\frac{8\pi}{2\pi}\,\mathrm{cm}=4\,\mathrm{cm}",
        'r = √(16π/π) cm = 4 cm,  r = 8π/(2π) cm = 4 cm',
        'Der Faktor π kürzt sich jeweils heraus. Erst bei einem gerundeten Ausgangswert ist das Ergebnis selbst eine Näherung.',
        'circle'),
    'plane_sector': Lesson(
        'Kreissektor und Kreisbogen',
        'Zwei Radien und der dazwischenliegende Kreisbogen begrenzen einen Kreissektor. Bei einem Mittelpunktswinkel α in Grad entspricht sein Anteil am Kreis dem Verhältnis α zu 360°.',
        r"A=\frac{\alpha}{360^\circ}\pi r^2,\qquad b=\frac{\alpha}{360^\circ}2\pi r",
        'A = (α/360°)πr²,  b = (α/360°)2πr',
        'Bestimme Fläche und Bogenlänge eines Kreissektors mit r = 6 cm und α = 60°.',
        r"A=\frac{36\pi}{6}\,\mathrm{cm}^2=6\pi\,\mathrm{cm}^2\approx18{,}85\,\mathrm{cm}^2,\quad b=2\pi\,\mathrm{cm}",
        'A = 36π/6 cm² = 6π cm² ≈ 18,85 cm²,  b = 2π cm',
        'Der Sektor umfasst ein Sechstel des Kreises. Für den gesamten Umfang des Sektors kommen zur Bogenlänge die beiden Radien hinzu.',
        'sector'),
    'plane_segment': Lesson(
        'Kreissegment',
        'Ein Kreissegment ist der Bereich zwischen Kreisbogen und Sehne. Für einen Mittelpunktswinkel bis 180° zieht man vom zugehörigen Sektor das Dreieck zwischen den Radien ab.',
        r"A=\frac{\alpha}{360^\circ}\pi r^2-\frac{r^2}{2}\sin(\alpha)",
        'A = (α/360°)πr² − (r²/2)sin(α)',
        'Berechne das kleinere Segment bei r = 4 cm und α = 90°.',
        r"A=\left(\frac{16\pi}{4}-\frac{16}{2}\right)\mathrm{cm}^2=(4\pi-8)\,\mathrm{cm}^2\approx4{,}57\,\mathrm{cm}^2",
        'A = (4π − 8) cm² ≈ 4,57 cm²',
        'Vom Viertelkreis mit 4π cm² wird das rechtwinklige Dreieck mit 8 cm² abgezogen. Übrig bleibt der gekrümmte Abschnitt.',
        'segment'),
    'plane_ring': Lesson(
        'Kreisring',
        'Ein Kreisring ist die Fläche zwischen zwei konzentrischen Kreisen. Der äußere Radius R ist größer als der innere Radius r.',
        r"A=\pi(R^2-r^2),\qquad U=2\pi(R+r)",
        'A = π(R² − r²),  U = 2π(R + r)',
        'Eine Unterlegscheibe hat die Radien 5 cm und 3 cm. Wie groß ist ihre Materialfläche?',
        r"A=\pi(5^2-3^2)\,\mathrm{cm}^2=16\pi\,\mathrm{cm}^2\approx50{,}27\,\mathrm{cm}^2",
        'A = π(5² − 3²) cm² = 16π cm² ≈ 50,27 cm²',
        'Ziehe die beiden Kreisflächen voneinander ab. Der Rand besteht dagegen aus beiden Kreislinien, deren Längen addiert werden.',
        'ring'),
    'plane_quarter': Lesson(
        'Viertelkreis',
        'Ein Viertelkreis ist ein Kreissektor mit einem Mittelpunktswinkel von 90°. Zum Rand gehören ein Viertel der Kreislinie und zwei Radien.',
        r"A=\frac{\pi r^2}{4},\qquad U=\frac{\pi r}{2}+2r",
        'A = πr²/4,  U = πr/2 + 2r',
        'Wie groß sind Fläche und Umfang bei r = 4 cm?',
        r"A=4\pi\,\mathrm{cm}^2\approx12{,}57\,\mathrm{cm}^2,\quad U=(2\pi+8)\,\mathrm{cm}\approx14{,}28\,\mathrm{cm}",
        'A = 4π cm² ≈ 12,57 cm²,  U = (2π + 8) cm ≈ 14,28 cm',
        'Vier solche Sektoren ergeben einen ganzen Kreis. Die geraden Randstücke liegen nach dem Zusammensetzen im Inneren.',
        'quarter'),

    'plane_half_area': Lesson(
        'Flächeninhalt des Halbkreises',
        'Ein Durchmesser teilt eine Kreisscheibe in zwei gleich große Halbkreise. Jede Hälfte besitzt die halbe Kreisfläche.',
        r"A=\frac{\pi r^2}{2}=\frac{\pi d^2}{8}",
        'A = πr²/2 = πd²/8',
        'Ein halbkreisförmiges Fenster ist an der geraden Kante 8 dm breit. Wie groß ist seine Glasfläche?',
        r"r=\frac82\,\mathrm{dm}=4\,\mathrm{dm},\quad A=\frac{16\pi}2\,\mathrm{dm}^2\approx25{,}13\,\mathrm{dm}^2",
        'r = 4 dm,  A = 8π dm² ≈ 25,13 dm²',
        'Die gerade Kante ist der Durchmesser. Halbiere zunächst die Breite, um den Radius zu erhalten.',
        'half'),
    'plane_half_per': Lesson(
        'Bogenlänge und Umfang',
        'Der Halbkreisbogen ist die Hälfte einer Kreislinie. Für den Umfang der gesamten Figur muss zusätzlich der Durchmesser berücksichtigt werden.',
        r"b=\pi r,\qquad U=(\pi+2)r",
        'b = πr,  U = πr + 2r',
        'Wie viel Rahmen benötigt das halbkreisförmige Fenster mit einem Radius von 4 dm?',
        r"b=4\pi\,\mathrm{dm},\quad U=(4\pi+8)\,\mathrm{dm}\approx20{,}57\,\mathrm{dm}",
        'b = 4π dm,  U = (4π + 8) dm ≈ 20,57 dm',
        'Nur der gebogene Teil misst etwa 12,57 dm. Die gerade Unterkante fügt weitere 8 dm hinzu.',
        'half'),
    'plane_half_back': Lesson(
        'Radius und Durchmesser',
        'Zur Berechnung des Radius aus der Halbkreisfläche verdoppelt man den Flächeninhalt und verwendet die Umkehrformel des Kreises.',
        r"r=\sqrt{\frac{2A}{\pi}},\qquad d=2r",
        'r = √(2A/π),  d = 2r',
        'Bestimme die Breite eines Halbkreises mit A = 8π dm².',
        r"r=\sqrt{\frac{2\cdot8\pi}{\pi}}\,\mathrm{dm}=4\,\mathrm{dm},\quad d=8\,\mathrm{dm}",
        'r = √16 dm = 4 dm,  d = 8 dm',
        'Die Breite entlang der geraden Kante entspricht dem Durchmesser. Die maximale Höhe des Bogens darüber ist der Radius.',
        'half'),

    'plane_ellipse_area': Lesson(
        'Halbachsen und Flächeninhalt',
        'Eine Ellipse ist die Ortslinie aller Punkte mit gleicher Abstandssumme zu zwei festen Brennpunkten. Die eingeschlossene Fläche hat die Halbachsen a und b mit a ≥ b > 0.',
        r"A=\pi ab",
        'A = πab',
        'Eine Ellipse ist 10 cm breit und 6 cm hoch. Wie groß ist ihre Fläche?',
        r"a=5\,\mathrm{cm},\quad b=3\,\mathrm{cm},\quad A=15\pi\,\mathrm{cm}^2\approx47{,}12\,\mathrm{cm}^2",
        'a = 5 cm,  b = 3 cm,  A = 15π cm² ≈ 47,12 cm²',
        'Die angegebenen Längen sind die ganzen Achsen. Durch die Halbierung beider Maße vermeidet man eine vierfach zu große Fläche.',
        'ellipse'),
    'plane_ellipse_per': Lesson(
        'Umfang nach Ramanujan',
        'Für den Ellipsenumfang liefert die erste Näherungsformel von Ramanujan einen Schätzwert. Bei zwei gleich langen Halbachsen ergibt sie den exakten Kreisumfang.',
        r"U\approx\pi\left[3(a+b)-\sqrt{(3a+b)(a+3b)}\right]",
        'U ≈ π[3(a + b) − √((3a + b)(a + 3b))]',
        'Schätze den Umfang der Ellipse mit a = 5 cm und b = 3 cm.',
        r"U\approx\pi(24-\sqrt{18\cdot14})\,\mathrm{cm}\approx25{,}53\,\mathrm{cm}",
        'U ≈ π(24 − √252) cm ≈ 25,53 cm',
        'Der vorhandene Flächenrechner verwendet dieselbe Näherung. Bei stark gestreckten Ellipsen nimmt ihre Genauigkeit ab.',
        'ellipse'),
    'plane_ellipse_back': Lesson(
        'Fehlende Halbachse',
        'Sind eine Halbachse und der Flächeninhalt gegeben, erhält man die zweite Halbachse durch Division durch π und die bekannte Halbachse.',
        r"a=\frac A{\pi b},\qquad b=\frac A{\pi a}",
        'a = A/(πb),  b = A/(πa)',
        'Bestimme die Höhe einer Ellipse mit A = 15π cm² und a = 5 cm.',
        r"b=\frac{15\pi}{5\pi}\,\mathrm{cm}=3\,\mathrm{cm},\quad 2b=6\,\mathrm{cm}",
        'b = 15π/(5π) cm = 3 cm,  2b = 6 cm',
        'Die berechneten 3 cm reichen nur vom Mittelpunkt bis zum Rand. Die gesamte kleine Achse ist doppelt so lang.',
        'ellipse'),
    'plane_ellipse_focus': Lesson(
        'Brennpunkte und Exzentrizität',
        'Die Brennpunkte liegen auf der großen Achse im Abstand c vom Mittelpunkt. Die numerische Exzentrizität ε beschreibt, wie stark die Ellipse vom Kreis abweicht.',
        r"c=\sqrt{a^2-b^2},\qquad \varepsilon=\frac ca",
        'c = √(a² − b²),  ε = c/a',
        'Wo liegen die Brennpunkte bei a = 5 cm und b = 3 cm?',
        r"c=\sqrt{25-9}\,\mathrm{cm}=4\,\mathrm{cm},\qquad\varepsilon=\frac45=0{,}8",
        'c = √(25 − 9) cm = 4 cm,  ε = 4/5 = 0,8',
        'Die beiden Brennpunkte sind 8 cm voneinander entfernt. Die Abstandssumme von einem Randpunkt zu beiden Brennpunkten ist immer 2a = 10 cm.',
        'focus'),

    'plane_rhombus_area': Lesson(
        'Raute und Diagonalen',
        'Ein Rhombus, auch Raute genannt, besitzt vier gleich lange Seiten. Seine Diagonalen e und f halbieren sich und stehen senkrecht aufeinander.',
        r"A=\frac{ef}{2}",
        'A = ef/2',
        'Berechne die Fläche einer Raute mit e = 8 cm und f = 6 cm.',
        r"A=\frac{8\cdot6}{2}\,\mathrm{cm}^2=24\,\mathrm{cm}^2",
        'A = (8 · 6)/2 cm² = 24 cm²',
        'Die Diagonalen zerlegen die Raute in vier rechtwinklige Dreiecke. Jede Teilfläche misst 4 · 3 / 2 = 6 cm².',
        'rhombus'),
    'plane_rhombus_side': Lesson(
        'Seite und Umfang',
        'Eine Seite der Raute bildet mit zwei halben Diagonalen ein rechtwinkliges Dreieck. Aus der Seitenlänge folgt der Umfang.',
        r"a=\sqrt{(e/2)^2+(f/2)^2},\qquad U=4a",
        'a = √((e/2)² + (f/2)²),  U = 4a',
        'Bestimme Seite und Umfang bei e = 8 cm und f = 6 cm.',
        r"a=\sqrt{4^2+3^2}\,\mathrm{cm}=5\,\mathrm{cm},\quad U=4\cdot5\,\mathrm{cm}=20\,\mathrm{cm}",
        'a = √(4² + 3²) cm = 5 cm,  U = 20 cm',
        'Die Diagonalen sind im Allgemeinen verschieden lang. Alle vier Randseiten messen hier jeweils 5 cm.',
        'rhombus'),
    'plane_rhombus_height': Lesson(
        'Grundseite und Höhe',
        'Die Raute ist ein Parallelogramm mit gleich langen Seiten. Die Höhe h ist der senkrechte Abstand zweier gegenüberliegender Seiten.',
        r"A=ah,\qquad h=\frac Aa",
        'A = ah,  h = A/a',
        'Berechne die Höhe aus A = 24 cm² und a = 5 cm.',
        r"h=\frac{24\,\mathrm{cm}^2}{5\,\mathrm{cm}}=4{,}8\,\mathrm{cm}",
        'h = 24 cm² / 5 cm = 4,8 cm',
        'Die Höhe ist hier kürzer als die Seitenlänge. Die Diagonale von 6 cm ist keine Höhe zur Seite a.',
        'rhombus'),
    'plane_rhombus_back': Lesson(
        'Fehlende Diagonale',
        'Bei bekannter Fläche und einer Diagonale lässt sich die zweite Diagonale aus der doppelten Fläche berechnen.',
        r"e=\frac{2A}f,\qquad f=\frac{2A}e",
        'e = 2A/f,  f = 2A/e',
        'Eine Raute hat A = 24 cm² und e = 8 cm. Wie lang ist die zweite Diagonale?',
        r"f=\frac{2\cdot24}{8}\,\mathrm{cm}=6\,\mathrm{cm}",
        'f = (2 · 24)/8 cm = 6 cm',
        'Setzt man die 6 cm wieder ein, erhält man aus 8 · 6 / 2 den vorgegebenen Wert 24.',
        'rhombus'),

    'plane_trap_area': Lesson(
        'Parallele Seiten und Höhe',
        'Ein Trapez ist ein Viereck mit mindestens einem Paar paralleler Seiten. Die parallelen Seiten a und c heißen Grundseiten. Ihr senkrechter Abstand ist die Höhe h.',
        r"A=\frac{a+c}{2}\cdot h",
        'A = (a + c)h/2',
        'Berechne die Fläche für a = 10 cm, c = 4 cm und h = 4 cm.',
        r"A=\frac{10+4}2\cdot4\,\mathrm{cm}^2=28\,\mathrm{cm}^2",
        'A = ((10 + 4)/2) · 4 cm² = 28 cm²',
        'Zwei gleiche Trapeze lassen sich zu einem Parallelogramm mit der Grundseite a + c und der Höhe h zusammenlegen. Das erklärt die Division durch zwei.',
        'trap'),
    'plane_trap_mid': Lesson(
        'Mittellinie',
        'Die Mittellinie verbindet die Mittelpunkte der beiden Schenkel. Sie verläuft parallel zu den Grundseiten und ist so lang wie deren arithmetisches Mittel.',
        r"m=\frac{a+c}2,\qquad A=mh",
        'm = (a + c)/2,  A = mh',
        'Wie lang ist die Mittellinie für a = 10 cm und c = 4 cm? Die Höhe ist 4 cm.',
        r"m=\frac{10+4}2\,\mathrm{cm}=7\,\mathrm{cm},\quad A=7\cdot4\,\mathrm{cm}^2=28\,\mathrm{cm}^2",
        'm = 7 cm,  A = 7 · 4 cm² = 28 cm²',
        'Ein Rechteck mit der Breite m und der Höhe h hat denselben Flächeninhalt wie das Trapez.',
        'trap'),
    'plane_trap_per': Lesson(
        'Umfang und Schenkellänge',
        'Für den Umfang werden alle vier Seiten addiert. Beim gleichschenkligen Trapez verteilt sich die Differenz der Grundseiten gleichmäßig auf beide Seiten.',
        r"U=a+b+c+d,\quad b=d=\sqrt{h^2+\left(\frac{a-c}2\right)^2}",
        'U = a + b + c + d,  b = d = √(h² + ((a − c)/2)²)',
        'Das gleichschenklige Trapez hat a = 10 cm, c = 4 cm und h = 4 cm. Wie lang ist der Rand?',
        r"b=d=\sqrt{4^2+3^2}\,\mathrm{cm}=5\,\mathrm{cm},\quad U=(10+5+4+5)\,\mathrm{cm}=24\,\mathrm{cm}",
        'b = d = √(4² + 3²) cm = 5 cm,  U = 24 cm',
        'Die beiden seitlichen rechtwinkligen Dreiecke haben eine Breite von jeweils 3 cm. Bei einem unsymmetrischen Trapez können die Schenkel verschieden lang sein.',
        'trap'),
    'plane_trap_back': Lesson(
        'Höhe oder Grundseite bestimmen',
        'Die Flächenformel des Trapezes lässt sich nach der Höhe oder einer der parallelen Seiten auflösen.',
        r"h=\frac{2A}{a+c},\qquad c=\frac{2A}{h}-a",
        'h = 2A/(a + c),  c = 2A/h − a',
        'Bestimme die zweite Grundseite für A = 28 cm², a = 10 cm und h = 4 cm.',
        r"c=\left(\frac{2\cdot28}4-10\right)\mathrm{cm}=4\,\mathrm{cm}",
        'c = (2 · 28/4 − 10) cm = 4 cm',
        'Die Summe beider Grundseiten ist 14 cm. Nach Abzug der längeren Seite bleiben 4 cm.',
        'trap'),

    'plane_para': Lesson(
        'Parallelogramm',
        'Ein Parallelogramm ist ein Viereck mit paarweise parallelen gegenüberliegenden Seiten. Der Flächeninhalt ist das Produkt aus Grundseite und zugehöriger senkrechter Höhe.',
        r"A=a h_a=b h_b",
        'A = a · hₐ = b · hᵦ',
        'Ein Parallelogramm hat a = 7 cm, b = 5 cm und hₐ = 4 cm. Welche Fläche hat es?',
        r"A=7\cdot4\,\mathrm{cm}^2=28\,\mathrm{cm}^2",
        'A = 7 · 4 cm² = 28 cm²',
        'Die schräge Seite b ist länger als die senkrechte Höhe zur Grundseite a. Multipliziere die Grundseite mit 4 cm.',
        'para'),
    'plane_para_cut': Lesson(
        'Zerlegen und Verschieben',
        'Schneidet man entlang einer Höhe ein Randdreieck ab und setzt es auf der anderen Seite an, entsteht bei der gezeigten Figur ein flächengleiches Rechteck.',
        r"A=(a-x)h+2\cdot\frac{xh}{2}=ah",
        'A = (a − x)h + 2 · xh/2 = ah',
        'Die Grundseite misst 7 cm, die Höhe 4 cm und der seitliche Versatz 3 cm. Addiere die Teilflächen.',
        r"A=\left(4\cdot4+2\cdot\frac{3\cdot4}2\right)\mathrm{cm}^2=28\,\mathrm{cm}^2",
        'A = (4 · 4 + 2 · 3 · 4/2) cm² = 28 cm²',
        'Das mittlere Rechteck misst 16 cm². Die beiden Randdreiecke mit je 6 cm² ergeben zusammen die fehlenden 12 cm².',
        'para'),
    'plane_para_per': Lesson(
        'Umfang und zweite Höhe',
        'Die gegenüberliegenden Seiten sind jeweils gleich lang. Aus dem Flächeninhalt ergibt sich durch Division durch b die zu b gehörende Höhe.',
        r"U=2(a+b),\qquad h_b=\frac Ab",
        'U = 2(a + b),  hᵦ = A/b',
        'Gegeben sind a = 7 cm, b = 5 cm und A = 28 cm². Bestimme Umfang und Höhe zur Seite b.',
        r"U=2(7+5)\,\mathrm{cm}=24\,\mathrm{cm},\quad h_b=\frac{28}5\,\mathrm{cm}=5{,}6\,\mathrm{cm}",
        'U = 24 cm,  hᵦ = 28/5 cm = 5,6 cm',
        'Die zweite Höhe ist größer als die erste. Sie gehört zur kürzeren der beiden Seiten.',
        'para'),
    'plane_para_angle': Lesson(
        'Fläche aus zwei Seiten und Winkel',
        'Für zwei benachbarte Seiten a und b mit eingeschlossenem Winkel α ist die zur Grundseite a gehörende Höhe gleich b · sin(α).',
        r"A=ab\sin(\alpha)",
        'A = ab · sin(α)',
        'Berechne die Fläche für a = 8 cm, b = 6 cm und α = 30°.',
        r"A=8\cdot6\cdot\sin(30^\circ)\,\mathrm{cm}^2=24\,\mathrm{cm}^2",
        'A = 8 · 6 · sin(30°) cm² = 24 cm²',
        'Der Sinus von 30° ist 1/2. Daher beträgt die Höhe 3 cm. Mit dem Ergänzungswinkel 150° wäre die Fläche genauso groß.',
        'angle'),

    'plane_kite': Lesson(
        'Drachenviereck',
        'Ein konvexes Drachenviereck besitzt zwei Paare gleich langer benachbarter Seiten. Die Symmetriediagonale e steht senkrecht auf der anderen Diagonale f und halbiert sie.',
        r"A=\frac{ef}2",
        'A = ef/2',
        'Ein Drachenviereck hat die Diagonalen e = 9 cm und f = 8 cm. Bestimme die Fläche.',
        r"A=\frac{9\cdot8}2\,\mathrm{cm}^2=36\,\mathrm{cm}^2",
        'A = (9 · 8)/2 cm² = 36 cm²',
        'Die andere Diagonale muss die Symmetriediagonale nicht halbieren. Hier teilt sie e in 3 cm und 6 cm.',
        'kite'),
    'plane_kite_parts': Lesson(
        'Zwei Teildreiecke',
        'Die Diagonale f zerlegt den Drachen in zwei gleichschenklige Dreiecke mit gemeinsamer Basis f und den Höhen p und q.',
        r"A=\frac{fp}2+\frac{fq}2=\frac{f(p+q)}2",
        'A = fp/2 + fq/2 = f(p + q)/2',
        'Berechne beide Teilflächen für f = 8 cm, p = 3 cm und q = 6 cm.',
        r"A_1=12\,\mathrm{cm}^2,\quad A_2=24\,\mathrm{cm}^2,\quad A=36\,\mathrm{cm}^2",
        'A₁ = 12 cm²,  A₂ = 24 cm²,  A = 36 cm²',
        'Das untere Dreieck ist doppelt so hoch wie das obere. Bei gleicher Basis hat es daher den doppelten Flächeninhalt.',
        'kite'),
    'plane_kite_per': Lesson(
        'Seitenlängen und Umfang',
        'Die halbe Querdiagonale bildet mit den Abschnitten p und q der Symmetriediagonale die Katheten zweier rechtwinkliger Dreiecke.',
        r"U=2\left(\sqrt{p^2+(f/2)^2}+\sqrt{q^2+(f/2)^2}\right)",
        'U = 2(√(p² + (f/2)²) + √(q² + (f/2)²))',
        'Wie lang ist der Rand für p = 3 cm, q = 6 cm und f = 8 cm?',
        r"U=2(5+\sqrt{52})\,\mathrm{cm}\approx24{,}42\,\mathrm{cm}",
        'U = 2(5 + √52) cm ≈ 24,42 cm',
        'Zwei Seiten messen je 5 cm, die beiden anderen je √52 cm. Runde erst nach dem Addieren.',
        'kite'),

    'plane_regular': Lesson(
        'Regelmäßige Vielecke',
        'Bei einem regelmäßigen n-Eck sind alle Seiten gleich lang und alle Innenwinkel gleich groß. Die Verbindung des Mittelpunktes mit den Ecken zerlegt die Figur in n gleich große Dreiecke. Deren Höhe ist der Inkreisradius ρ.',
        r"U=na,\qquad A=\frac{U\rho}{2}=\frac{na^2}{4\tan(\pi/n)}",
        'U = na,  A = Uρ/2 = na²/(4 tan(π/n))',
        'Ein regelmäßiges Sechseck hat a = 4 cm und ρ = 2√3 cm. Berechne die Fläche.',
        r"A=\frac{6\cdot4\cdot2\sqrt3}{2}\,\mathrm{cm}^2=24\sqrt3\,\mathrm{cm}^2\approx41{,}57\,\mathrm{cm}^2",
        'A = 24√3 cm² ≈ 41,57 cm²',
        'Die Strecke vom Mittelpunkt zum Berührpunkt steht senkrecht auf einer Seite. Er ist kürzer als der Abstand vom Mittelpunkt zur Ecke. Der Winkel π/n ist im Bogenmaß angegeben.',
        'hex'),
    'plane_pentagon': Lesson(
        'Regelmäßiges Fünfeck',
        'Ein regelmäßiges Fünfeck besteht aus fünf kongruenten Mittelpunktsdreiecken. Jedes besitzt am Mittelpunkt einen Winkel von 72°.',
        r"A=\frac{5a^2}{4\tan(36^\circ)},\qquad U=5a",
        'A = 5a²/(4 tan(36°)),  U = 5a',
        'Bestimme Fläche und Umfang bei a = 4 cm.',
        r"A=\frac{20}{\tan(36^\circ)}\,\mathrm{cm}^2\approx27{,}53\,\mathrm{cm}^2,\quad U=20\,\mathrm{cm}",
        'A = 20/tan(36°) cm² ≈ 27,53 cm²,  U = 20 cm',
        'Die Höhe eines Mittelpunktsdreiecks halbiert den Winkel 72°. Deshalb steht 36° in der Formel.',
        'pent'),
    'plane_hexagon': Lesson(
        'Regelmäßiges Sechseck',
        'Beim regelmäßigen Sechseck sind die sechs Mittelpunktsdreiecke gleichseitig. Der Umkreisradius hat dieselbe Länge wie eine Seite.',
        r"A=\frac{3\sqrt3}{2}a^2,\qquad U=6a",
        'A = 3√3 · a²/2,  U = 6a',
        'Wie groß sind die sechs Teildreiecke und ihre Gesamtfläche bei a = 4 cm?',
        r"A_1=4\sqrt3\,\mathrm{cm}^2,\quad A=6A_1=24\sqrt3\,\mathrm{cm}^2\approx41{,}57\,\mathrm{cm}^2",
        'A₁ = 4√3 cm²,  A = 24√3 cm² ≈ 41,57 cm²',
        'Sechs Winkel zu 60° füllen den Vollwinkel am Mittelpunkt aus. Der Umfang beträgt 24 cm.',
        'hex'),
    'plane_octagon': Lesson(
        'Regelmäßiges Achteck',
        'Ein regelmäßiges Achteck hat acht gleich lange Seiten. Es lässt sich aus einem Quadrat durch Abschneiden von vier gleich großen rechtwinklig-gleichschenkligen Dreiecken gewinnen.',
        r"A=2(1+\sqrt2)a^2,\qquad U=8a",
        'A = 2(1 + √2)a²,  U = 8a',
        'Bestimme die Fläche eines regelmäßigen Achtecks mit a = 3 cm.',
        r"A=18(1+\sqrt2)\,\mathrm{cm}^2\approx43{,}46\,\mathrm{cm}^2",
        'A = 18(1 + √2) cm² ≈ 43,46 cm²',
        'Der Umfang beträgt 24 cm. Das regelmäßige Sechseck mit 4 cm Seitenlänge hat denselben Umfang und eine kleinere Fläche.',
        'oct'),
    'plane_polygon_radius': Lesson(
        'Inkreis und Umkreis',
        'Der Inkreis berührt jede Seite in deren Mitte. Der Umkreis verläuft durch alle Eckpunkte. Bei einem regelmäßigen Vieleck haben beide Kreise denselben Mittelpunkt.',
        r"\rho=\frac a{2\tan(\pi/n)},\qquad R=\frac a{2\sin(\pi/n)}",
        'ρ = a/(2 tan(π/n)),  R = a/(2 sin(π/n))',
        'Bestimme beide Radien eines regelmäßigen Sechsecks mit a = 4 cm.',
        r"\rho=\frac{4}{2\tan(30^\circ)}\,\mathrm{cm}=2\sqrt3\,\mathrm{cm}\approx3{,}46\,\mathrm{cm},\quad R=4\,\mathrm{cm}",
        'ρ = 2√3 cm ≈ 3,46 cm,  R = 4 cm',
        'Die halbe Seite, der Inkreisradius und der Umkreisradius bilden ein rechtwinkliges Dreieck. Die Probe ergibt 2² + (2√3)² = 4².',
        'hex'),

    'plane_composite': Lesson(
        'Zusammengesetzte Flächen',
        'Eine zusammengesetzte Figur lässt sich in einfache Teilflächen zerlegen. Haben diese nur Randstücke gemeinsam, addiert man die Flächeninhalte. Aussparungen werden abgezogen.',
        r"A=\sum_i A_i-\sum_j B_j",
        'A = Σ Aᵢ − Σ Bⱼ',
        'Von einem 8 cm mal 6 cm großen Rechteck wird rechts oben eine Ecke von 3 cm mal 2 cm entfernt. Welche Fläche bleibt?',
        r"A=(8\cdot6-3\cdot2)\,\mathrm{cm}^2=42\,\mathrm{cm}^2",
        'A = (8 · 6 − 3 · 2) cm² = 42 cm²',
        'Die ausgeschnittene Ecke hat 6 cm². Die verbleibende L-Form lässt sich zur Kontrolle auch in zwei Rechtecke zerlegen.',
        'lshape'),
    'plane_lshape': Lesson(
        'L-Form zerlegen',
        'Bei der Zerlegung einer L-Form in zwei Rechtecke wählt man die Trennlinie so, dass keine Teilfläche doppelt gezählt wird.',
        r"A=a(H-h)+(a-b)h",
        'A = a(H − h) + (a − b)h',
        'Das äußere Rechteck misst 8 cm mal 6 cm, das fehlende Eckstück 3 cm mal 2 cm. Zerlege die Restfläche waagerecht.',
        r"A=(8\cdot4+5\cdot2)\,\mathrm{cm}^2=42\,\mathrm{cm}^2",
        'A = (8 · 4 + 5 · 2) cm² = 42 cm²',
        'Unten liegt ein Rechteck mit 32 cm², oben links eines mit 10 cm². Die gemeinsame Kante gehört nicht zum äußeren Umfang.',
        'lshape'),
    'plane_hole': Lesson(
        'Rechteck mit Kreisloch',
        'Ein vollständig innen liegender kreisförmiger Ausschnitt verkleinert die Materialfläche. Die gesamte Schnittkantenlänge umfasst sowohl Außenrand als auch Lochrand.',
        r"A=ab-\pi r^2,\qquad U=2(a+b)+2\pi r",
        'A = ab − πr²,  U = 2(a + b) + 2πr',
        'Aus einer 10 cm mal 6 cm großen Platte wird ein Loch mit Radius 2 cm geschnitten. Wie groß ist die Restfläche?',
        r"A=(60-4\pi)\,\mathrm{cm}^2\approx47{,}43\,\mathrm{cm}^2",
        'A = (60 − 4π) cm² ≈ 47,43 cm²',
        'Der Außenrand misst 32 cm. Mit dem Lochrand von 4π cm ergeben sich etwa 44,57 cm Schnittkanten.',
        'hole'),
    'plane_stadium': Lesson(
        'Rechteck mit zwei Halbkreisen',
        'Eine Stadionform besteht aus einem Rechteck der Länge l und Breite 2r sowie zwei Halbkreisen. Die beiden Bögen ergeben zusammen einen Vollkreis.',
        r"A=2rl+\pi r^2,\qquad U=2l+2\pi r",
        'A = 2rl + πr²,  U = 2l + 2πr',
        'Die geraden Seiten sind je 8 m lang, der Radius der Rundungen beträgt 2 m. Berechne Fläche und Umfang.',
        r"A=(32+4\pi)\,\mathrm{m}^2\approx44{,}57\,\mathrm{m}^2,\quad U=(16+4\pi)\,\mathrm m\approx28{,}57\,\mathrm m",
        'A = (32 + 4π) m² ≈ 44,57 m²,  U = (16 + 4π) m ≈ 28,57 m',
        'Die beiden Durchmesser liegen innerhalb der Figur. Für den Umfang zählen nur die geraden Längsseiten und die zwei Bögen.',
        'stadium'),
    'plane_frame': Lesson(
        'Rechteckiger Rahmen',
        'Die Materialfläche eines gleichmäßig breiten Rahmens ist die Differenz zwischen äußerem und innerem Rechteck. Die Rahmenbreite t wird an jeder Seite abgezogen.',
        r"A=ab-(a-2t)(b-2t)",
        'A = ab − (a − 2t)(b − 2t)',
        'Ein Rahmen hat die Außenmaße 12 cm und 8 cm. Der Rand ist ringsum 1 cm breit. Wie viel Fläche nimmt er ein?',
        r"A=(12\cdot8-10\cdot6)\,\mathrm{cm}^2=36\,\mathrm{cm}^2",
        'A = (12 · 8 − 10 · 6) cm² = 36 cm²',
        'Das Innenmaß verkleinert sich in jeder Richtung um 2 cm. Die Eckstücke werden bei der Differenzmethode genau einmal erfasst.',
        'frame'),
    'plane_overlap': Lesson(
        'Überlappende Flächen',
        'Bei überlappenden Figuren enthält die Summe der beiden Flächeninhalte den gemeinsamen Bereich doppelt. Für die Vereinigungsfläche zieht man den Schnitt einmal ab.',
        r"A(F\cup G)=A(F)+A(G)-A(F\cap G)",
        'A(F ∪ G) = A(F) + A(G) − A(F ∩ G)',
        'Zwei je 6 cm mal 4 cm große Rechtecke überlappen sich auf 2 cm mal 3 cm. Wie groß ist die bedeckte Fläche?',
        r"A=(24+24-6)\,\mathrm{cm}^2=42\,\mathrm{cm}^2",
        'A = (24 + 24 − 6) cm² = 42 cm²',
        'Die gemeinsame Fläche von 6 cm² gehört zu beiden Rechtecken. Sie soll im Ergebnis nur einmal vorkommen.',
        'overlap'),

    'plane_coords': Lesson(
        'Flächen im Koordinatensystem',
        'Die Eckpunkte einer Figur lassen sich durch Koordinaten angeben. Bei einem achsenparallelen Rechteck erhält man die Seitenlängen aus den absoluten Koordinatendifferenzen zweier gegenüberliegender Ecken.',
        r"A=|x_2-x_1|\cdot|y_2-y_1|",
        'A = |x₂ − x₁| · |y₂ − y₁|',
        'Die gegenüberliegenden Ecken sind P(1|1) und R(7|5). Wie groß ist das Rechteck in Flächeneinheiten (FE)?',
        r"A=|7-1|\cdot|5-1|\,\mathrm{FE}=24\,\mathrm{FE}",
        'A = |7 − 1| · |5 − 1| FE = 24 FE',
        'Auf der x-Achse liegen sechs Schritte zwischen den Eckpunkten, auf der y-Achse vier. Eine FE entspricht einem Quadrat mit der Seitenlänge einer Koordinateneinheit.',
        'coords'),
    'plane_coords_tri': Lesson(
        'Dreieck aus drei Punkten',
        'Zwei vom selben Eckpunkt ausgehende Vektoren spannen ein Parallelogramm auf. Das zugehörige Dreieck besitzt die Hälfte seines Flächeninhalts.',
        r"A=\frac12\left|(x_2-x_1)(y_3-y_1)-(x_3-x_1)(y_2-y_1)\right|",
        'A = |(x₂ − x₁)(y₃ − y₁) − (x₃ − x₁)(y₂ − y₁)|/2',
        'Bestimme die Fläche für P(1|1), Q(7|1) und R(4|5).',
        r"A=\frac12|6\cdot4-3\cdot0|\,\mathrm{FE}=12\,\mathrm{FE}",
        'A = |6 · 4 − 3 · 0|/2 FE = 12 FE',
        'Die Grundseite PQ liegt waagerecht. Mit der Länge 6 und der Höhe 4 ergibt sich zur Kontrolle ebenfalls 12 FE.',
        'coords_tri'),
    'plane_coords_para': Lesson(
        'Parallelogramm aus Vektoren',
        'Der Betrag der Determinante zweier ebener Vektoren ist die Fläche des aufgespannten Parallelogramms. Die Reihenfolge der beiden Vektoren beeinflusst nur das Vorzeichen der Determinante.',
        r"A=\left|\det\begin{pmatrix}u_1&v_1\\u_2&v_2\end{pmatrix}\right|=|u_1v_2-u_2v_1|",
        'A = |u₁v₂ − u₂v₁|',
        'Die beiden Seitenvektoren lauten u = (4, 1) und v = (2, 3). Welche Fläche spannen sie auf?',
        r"A=|4\cdot3-1\cdot2|\,\mathrm{FE}=10\,\mathrm{FE}",
        'A = |4 · 3 − 1 · 2| FE = 10 FE',
        'Bei parallelen Vektoren wäre die Determinante null. Die beiden gegebenen Richtungen spannen eine echte Fläche auf.',
        'coords_para'),
    'plane_coords_poly': Lesson(
        'Gaußsche Trapezformel',
        'Die Gaußsche Trapezformel berechnet die Fläche eines einfachen Vielecks aus seinen aufeinanderfolgenden Eckpunkten. Nach dem letzten Punkt wird der erste Punkt erneut verwendet.',
        r"A=\frac12\left|\sum_{i=1}^{n}(x_i y_{i+1}-y_i x_{i+1})\right|,\quad P_{n+1}=P_1",
        'A = |Σ(xᵢyᵢ₊₁ − yᵢxᵢ₊₁)|/2',
        'Gehe den Rand in der Reihenfolge P(1|1), Q(7|1), R(5|4), S(1|4) ab.',
        r"A=\frac{|50-20|}{2}\,\mathrm{FE}=15\,\mathrm{FE}",
        'A = |50 − 20|/2 FE = 15 FE',
        'Die Tabelle zeigt beide Produktsummen. Zur Kontrolle hat das Trapez parallele Seiten der Längen 6 und 4 bei einer Höhe von 3.',
        'coords_poly'),

    'plane_units': Lesson(
        'Flächeneinheiten und Maßstab',
        'Ein Flächenmaß bezieht sich auf ein Einheitsquadrat. Beim Wechsel der Längeneinheit gilt derselbe Umrechnungsfaktor für beide Richtungen. Der Flächenfaktor ist daher sein Quadrat.',
        r"1\,\mathrm m=100\,\mathrm{cm},\qquad1\,\mathrm m^2=100^2\,\mathrm{cm}^2",
        '1 m = 100 cm,  1 m² = 100² cm²',
        'Wie viele Quadratzentimeter sind 2,5 m²?',
        r"2{,}5\,\mathrm m^2=2{,}5\cdot10\,000\,\mathrm{cm}^2=25\,000\,\mathrm{cm}^2",
        '2,5 m² = 2,5 · 10 000 cm² = 25 000 cm²',
        'Ein Quadratmeter enthält hundert Reihen zu jeweils hundert Quadratzentimetern. Das ergibt den Faktor 10 000.',
        'units'),
    'plane_mixed': Lesson(
        'Gemischte Längeneinheiten',
        'Vor der Multiplikation bringt man die Seitenlängen auf dieselbe Einheit. Das Ergebnis hat dann die zugehörige Quadrateinheit.',
        r"A=a\cdot b,\qquad 1\,\mathrm{cm}=0{,}01\,\mathrm m",
        'A = a · b,  1 cm = 0,01 m',
        'Eine Tischplatte ist 1,2 m lang und 75 cm breit. Wie groß ist sie in Quadratmetern?',
        r"A=1{,}2\,\mathrm m\cdot0{,}75\,\mathrm m=0{,}9\,\mathrm m^2",
        'A = 1,2 m · 0,75 m = 0,9 m²',
        'Die Gegenprobe in Zentimetern liefert 120 · 75 = 9 000 cm². Durch 10 000 geteilt ergibt das ebenfalls 0,9 m².',
        'mixed'),
    'plane_hectare': Lesson(
        'Ar, Hektar und Quadratkilometer',
        'Ein Ar entspricht einem Quadrat mit 10 m Seitenlänge. Ein Hektar ist die Fläche eines Quadrats mit 100 m Seitenlänge.',
        r"1\,\mathrm{ha}=100\,\mathrm a=10\,000\,\mathrm m^2,\qquad1\,\mathrm{km}^2=100\,\mathrm{ha}",
        '1 ha = 100 a = 10 000 m²,  1 km² = 100 ha',
        'Ein Feld ist 250 m lang und 120 m breit. Wie viele Hektar sind das?',
        r"A=250\cdot120\,\mathrm m^2=30\,000\,\mathrm m^2=3\,\mathrm{ha}",
        'A = 250 · 120 m² = 30 000 m² = 3 ha',
        'Drei Hektar entsprechen 300 Ar oder 0,03 km². Das Einheitenzeichen a steht hier für Ar.',
        'field'),
    'plane_scale': Lesson(
        'Maßstab einer Zeichnung',
        'Beim Maßstab 1 zu n entspricht eine gezeichnete Längeneinheit n gleichen Einheiten in Wirklichkeit. Das Verhältnis der Flächen beträgt daher 1 zu n².',
        r"A_{\mathrm{real}}=n^2\cdot A_{\mathrm{Plan}}",
        'Aᵣₑₐₗ = n² · Aₚₗₐₙ',
        'Ein Zimmer misst auf einem Plan im Maßstab 1 zu 100 genau 6 cm mal 4 cm. Wie groß ist es in Wirklichkeit?',
        r"A=100^2\cdot24\,\mathrm{cm}^2=240\,000\,\mathrm{cm}^2=24\,\mathrm m^2",
        'A = 100² · 24 cm² = 240 000 cm² = 24 m²',
        'Die reale Länge beträgt 6 m und die Breite 4 m. Ihr Produkt bestätigt die Rechnung mit dem quadrierten Maßstabsfaktor.',
        'scale'),
    'plane_similar': Lesson(
        'Ähnliche Figuren vergrößern',
        'Werden alle Längen einer Figur mit einem positiven Faktor k multipliziert, wächst der Umfang mit k und die Fläche mit k².',
        r"U'=kU,\qquad A'=k^2A",
        'U′ = kU,  A′ = k²A',
        'Ein Rechteck hat A = 24 cm² und U = 20 cm. Wie ändern sich beide Größen, wenn alle Seiten verdoppelt werden?',
        r"U'=2\cdot20\,\mathrm{cm}=40\,\mathrm{cm},\quad A'=2^2\cdot24\,\mathrm{cm}^2=96\,\mathrm{cm}^2",
        'U′ = 40 cm,  A′ = 96 cm²',
        'Der Umfang verdoppelt sich. In die vergrößerte Fläche passen dagegen vier Kopien der ursprünglichen Figur.',
        'similar'),
}

TABLES = {
    ROOT: (
        ('Figur', 'Flächeninhalt', 'Maße'),
        ('Rechteck', 'a · b', 'Länge und Breite'),
        ('Quadrat', 'a²', 'Seite'),
        ('Dreieck', 'g · h / 2', 'Grundseite und Höhe'),
        ('Kreis', 'π · r²', 'Radius'),
        ('Halbkreis', 'π · r² / 2', 'Radius'),
        ('Ellipse', 'π · a · b', 'Halbachsen'),
        ('Rhombus', 'e · f / 2', 'Diagonalen'),
        ('Trapez', '(a + c) · h / 2', 'Grundseiten und Höhe'),
        ('Parallelogramm', 'a · hₐ', 'Grundseite und Höhe'),
        ('Drachenviereck', 'e · f / 2', 'Diagonalen'),
        ('Regelmäßiges Vieleck', 'U · ρ / 2', 'Umfang und Inkreisradius')),
    'plane_coords_poly': (
        ('Kante', 'xᵢ · yᵢ₊₁', 'yᵢ · xᵢ₊₁'),
        ('P → Q', '1 · 1 = 1', '1 · 7 = 7'),
        ('Q → R', '7 · 4 = 28', '1 · 5 = 5'),
        ('R → S', '5 · 4 = 20', '4 · 1 = 4'),
        ('S → P', '1 · 1 = 1', '4 · 1 = 4'),
        ('Summe', '50', '20')),
    'plane_units': (
        ('Einheit', 'Entsprechung', 'In Quadratmetern'),
        ('1 mm²', '0,01 cm²', '0,000001 m²'),
        ('1 cm²', '100 mm²', '0,0001 m²'),
        ('1 dm²', '100 cm²', '0,01 m²'),
        ('1 m²', '100 dm²', '1 m²'),
        ('1 a', '100 m²', '100 m²'),
        ('1 ha', '100 a', '10 000 m²'),
        ('1 km²', '100 ha', '1 000 000 m²')),
    'plane_regular': (
        ('Figur', 'Seitenzahl', 'Mittelpunktswinkel', 'Innenwinkel'),
        ('Fünfeck', '5', '72°', '108°'),
        ('Sechseck', '6', '60°', '120°'),
        ('Achteck', '8', '45°', '135°')),
    'plane_similar': (
        ('Längenfaktor', 'Umfangsfaktor', 'Flächenfaktor'),
        ('1/2', '1/2', '1/4'), ('2', '2', '4'), ('3', '3', '9'), ('10', '10', '100')),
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


def plane_body(key, mathjax=False):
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


def plane_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = plane_body(key, bool(scripts))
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
.plots {{ width:100%; min-width:330px; max-width:520px; display:block; margin:auto; }}
.shape {{ fill:{blue}; fill-opacity:0.19; stroke:{blue}; stroke-width:2.2; }}
.guide {{ fill:none; stroke:currentColor; stroke-width:1.4; stroke-dasharray:6 4; }}
.measure {{ fill:none; stroke:{accent}; stroke-width:2; }}
.axis {{ fill:none; stroke:currentColor; stroke-width:1.5; }}
.grid {{ fill:none; stroke:{line}; stroke-width:1; }}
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
