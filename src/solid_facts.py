"""Stage 829 – Volumen im Mathematik-Dock."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from solid_diagrams import diagram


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


ROOT = 'solid_overview'
NATIVE = {
    'volume_cube': 'Würfel',
    'volume_rectangular': 'Rechteck',
    'volume_cylinder': 'Zylinder',
    'volume_sphere': 'Kugel',
    'volume_hemisphere': 'Kugelschnitt',
    'volume_ellipsoid': 'Ellipse',
    'volume_cone': 'Kegel',
    'volume_frustum': 'Kegelstumpf',
    'volume_square_pyramid': 'quadratische Pyramide',
    'volume_rectangular_pyramid': 'rechteckige Pyramide',
    'volume_triangular_prism': 'dreieckiges Prisma',
}
BRANCHES = {
    'volume_cube': ('solid_cube_v', 'solid_cube_o', 'solid_cube_d',
        'solid_cube_a'),
    'volume_rectangular': ('solid_box_v', 'solid_box_o', 'solid_box_d',
        'solid_box_h'),
    'volume_cylinder': ('solid_cyl_v', 'solid_cyl_o', 'solid_cyl_back',
        'solid_tube'),
    'volume_sphere': ('solid_ball_v', 'solid_ball_o', 'solid_ball_r',
        'solid_shell'),
    'volume_hemisphere': ('solid_half_v', 'solid_half_o', 'solid_cap',
        'solid_cap_o', 'solid_zone'),
    'volume_ellipsoid': ('solid_ell_v', 'solid_ell_c', 'solid_ell_o',
        'solid_ell_rot'),
    'volume_cone': ('solid_cone_v', 'solid_cone_s', 'solid_cone_o',
        'solid_cone_back'),
    'volume_frustum': ('solid_fr_v', 'solid_fr_s', 'solid_fr_o',
        'solid_fr_h'),
    'volume_square_pyramid': ('solid_sq_v', 'solid_sq_s', 'solid_sq_o',
        'solid_sq_back'),
    'volume_rectangular_pyramid': ('solid_rp_v', 'solid_rp_s', 'solid_rp_o',
        'solid_rp_back'),
    'volume_triangular_prism': ('solid_tri_v', 'solid_tri_p', 'solid_tri_o',
        'solid_tri_back'),
    'solid_prisms': ('solid_slant', 'solid_hex', 'solid_trap'),
    'solid_pyramids': ('solid_tetra', 'solid_regular_tetra', 'solid_pyr_fr'),
    'solid_rotation': ('solid_paraboloid', 'solid_torus', 'solid_washer'),
    'solid_composite': ('solid_step', 'solid_bore', 'solid_capsule',
        'solid_roof'),
    'solid_units': ('solid_liter', 'solid_tank', 'solid_displace',
        'solid_scale'),
}

PAGES = {
    'solid_overview': Lesson(
        'Volumen',
        'Das Volumen V gibt an, wie viel Raum ein Körper einnimmt. Ein Einheitswürfel mit 1 cm Kantenlänge hat das Volumen 1 cm³. Bei einem Quader lässt sich der Inhalt Schicht für Schicht zählen.',
        r"V=G\cdot h=l\cdot b\cdot h",
        'V = G · h = l · b · h',
        'Wie viele Einheitswürfel passen in eine Schachtel mit den Innenmaßen 4 cm, 3 cm und 2 cm?',
        r"V=4\cdot3\cdot2\,\mathrm{cm}^3=24\,\mathrm{cm}^3",
        'V = 4 · 3 · 2 cm³ = 24 cm³',
        'Jede Schicht enthält zwölf Würfel. Zwei Schichten ergeben 24 Würfel. Die Oberfläche O misst dagegen die Größe der äußeren Begrenzung in Quadrateinheiten.',
        'grid'),

    'solid_cube_v': Lesson(
        'Volumen des Würfels',
        'Ein Würfel hat sechs quadratische Flächen und zwölf gleich lange Kanten. Seine quadratische Grundfläche und seine Höhe hängen von derselben Kantenlänge a ab.',
        r"G=a^2,\qquad V=G\cdot a=a^3",
        'G = a²,  V = G · a = a³',
        'Wie viel Raum nimmt ein Würfel mit 4 cm Kantenlänge ein?',
        r"V=(4\,\mathrm{cm})^3=64\,\mathrm{cm}^3",
        'V = (4 cm)³ = 64 cm³',
        'Vier Schichten mit jeweils 16 Einheitswürfeln füllen den Würfel aus.',
        'cube'),
    'solid_cube_o': Lesson(
        'Mantel und Oberfläche',
        'Vier Seitenquadrate bilden den Mantel M. Mit Boden und Deckfläche besteht die Oberfläche O aus sechs gleich großen Quadraten.',
        r"M=4a^2,\qquad O=6a^2",
        'M = 4a²,  O = 6a²',
        'Wie viel Papier braucht man ohne Überlappung für einen Würfel mit a = 4 cm?',
        r"M=4\cdot16\,\mathrm{cm}^2=64\,\mathrm{cm}^2,\quad O=6\cdot16\,\mathrm{cm}^2=96\,\mathrm{cm}^2",
        'M = 4 · 16 cm² = 64 cm²,  O = 6 · 16 cm² = 96 cm²',
        'Für einen offenen Würfelkasten entfällt die Deckfläche. Dann genügen 80 cm².',
        'cube'),
    'solid_cube_d': Lesson(
        'Flächen- und Raumdiagonale',
        'Eine Flächendiagonale f verbindet gegenüberliegende Ecken einer Seitenfläche. Die Raumdiagonale d führt durch die Würfelmitte zur gegenüberliegenden Ecke.',
        r"f=a\sqrt2,\qquad d=\sqrt{f^2+a^2}=a\sqrt3",
        'f = a√2,  d = √(f² + a²) = a√3',
        'Wie lang sind die beiden Diagonalen eines Würfels mit a = 4 cm?',
        r"f=4\sqrt2\,\mathrm{cm}\approx5{,}66\,\mathrm{cm},\quad d=4\sqrt3\,\mathrm{cm}\approx6{,}93\,\mathrm{cm}",
        'f = 4√2 cm ≈ 5,66 cm,  d = 4√3 cm ≈ 6,93 cm',
        'Wende den Satz des Pythagoras zuerst in der Grundfläche und dann im Dreieck aus f, a und d an.',
        'cube_d'),
    'solid_cube_a': Lesson(
        'Kantenlänge aus Volumen oder Oberfläche',
        'Die positive Kantenlänge ist die Kubikwurzel des Volumens. Aus der Oberfläche erhält man sie über den Flächeninhalt eines einzelnen Quadrats.',
        r"a=\sqrt[3]{V}=\sqrt{\frac O6}",
        'a = ∛V = √(O/6)',
        'Passen V = 64 cm³ und O = 96 cm² zum selben Würfel?',
        r"a=\sqrt[3]{64\,\mathrm{cm}^3}=4\,\mathrm{cm},\quad \sqrt{\frac{96\,\mathrm{cm}^2}{6}}=4\,\mathrm{cm}",
        'a = ∛(64 cm³) = 4 cm,  √(96 cm²/6) = 4 cm',
        'Beide Angaben ergeben dieselbe Kantenlänge. Die Einheiten werden mit der Zahl zusammen gewurzelt.',
        'cube'),

    'solid_box_v': Lesson(
        'Quader mit rechteckiger Grundfläche',
        'Ein Rechteck ist eine ebene Figur. Ein Quader ist ein Körper mit sechs rechteckigen Flächen. Seine Länge l, Breite b und Höhe h stehen paarweise senkrecht aufeinander.',
        r"G=l\cdot b,\qquad V=l\cdot b\cdot h",
        'G = l · b,  V = l · b · h',
        'Ein Quader misst 12 cm × 4 cm × 3 cm. Wie groß ist sein Volumen?',
        r"G=12\cdot4\,\mathrm{cm}^2=48\,\mathrm{cm}^2,\quad V=48\cdot3\,\mathrm{cm}^3=144\,\mathrm{cm}^3",
        'G = 12 · 4 cm² = 48 cm²,  V = 48 · 3 cm³ = 144 cm³',
        'Die Höhe gibt an, wie viele Zentimeterschichten mit der Grundfläche G aufeinanderliegen.',
        'box'),
    'solid_box_o': Lesson(
        'Mantel und Oberfläche des Quaders',
        'Der Mantel eines geraden Quaders besteht aus zwei Paaren gegenüberliegender Rechtecke. Boden und Deckel kommen zur Oberfläche hinzu.',
        r"M=2(l+b)h,\qquad O=2(lb+lh+bh)",
        'M = 2(l + b)h,  O = 2(lb + lh + bh)',
        'Wie groß sind Mantel und Oberfläche bei l = 12 cm, b = 4 cm und h = 3 cm?',
        r"M=2\cdot16\cdot3\,\mathrm{cm}^2=96\,\mathrm{cm}^2,\quad O=(96+2\cdot48)\,\mathrm{cm}^2=192\,\mathrm{cm}^2",
        'M = 2 · 16 · 3 cm² = 96 cm²,  O = (96 + 2 · 48) cm² = 192 cm²',
        'Dreht man den Quader auf eine andere Grundfläche, kann die Mantelfläche wechseln. Die gesamte Oberfläche bleibt gleich.',
        'box'),
    'solid_box_d': Lesson(
        'Raumdiagonale des Quaders',
        'Die Raumdiagonale ist die längste gerade Strecke im Quader. Sie verbindet zwei gegenüberliegende Ecken.',
        r"d=\sqrt{l^2+b^2+h^2}",
        'd = √(l² + b² + h²)',
        'Welche Länge darf ein dünner gerader Stab in einer Schachtel mit 12 cm × 4 cm × 3 cm Innenmaß höchstens haben?',
        r"d=\sqrt{12^2+4^2+3^2}\,\mathrm{cm}=\sqrt{169}\,\mathrm{cm}=13\,\mathrm{cm}",
        'd = √(12² + 4² + 3²) cm = √169 cm = 13 cm',
        'Die Diagonale der kleinen Stirnfläche misst 5 cm. Zusammen mit der Länge 12 cm entsteht ein rechtwinkliges Dreieck mit der Hypotenuse 13 cm.',
        'box_d'),
    'solid_box_h': Lesson(
        'Fehlende Abmessung',
        'Bei gegebener Grundfläche ist die Höhe der Quotient aus Volumen und Grundfläche. Entsprechend lassen sich auch Länge oder Breite berechnen.',
        r"h=\frac{V}{lb},\qquad l=\frac{V}{bh},\qquad b=\frac{V}{lh}",
        'h = V/(lb),  l = V/(bh),  b = V/(lh)',
        'Welche Höhe hat ein Quader mit 144 cm³ Volumen auf einer 12 cm langen und 4 cm breiten Grundfläche?',
        r"h=\frac{144\,\mathrm{cm}^3}{12\,\mathrm{cm}\cdot4\,\mathrm{cm}}=\frac{144\,\mathrm{cm}^3}{48\,\mathrm{cm}^2}=3\,\mathrm{cm}",
        'h = 144 cm³ / 48 cm² = 3 cm',
        'Beim Teilen von Kubikzentimetern durch Quadratzentimeter bleibt eine Länge in Zentimetern.',
        'box'),

    'solid_cyl_v': Lesson(
        'Grundfläche und Volumen',
        'Ein gerader Kreiszylinder hat zwei deckungsgleiche, parallele Kreisflächen. Jeder Schnitt parallel zum Boden hat dieselbe Fläche G.',
        r"G=\pi r^2,\qquad V=\pi r^2h",
        'G = πr²,  V = πr²h',
        'Ein Zylinder hat den Radius 3 cm und die Höhe 8 cm. Wie groß ist sein Volumen?',
        r"V=\pi\cdot3^2\cdot8\,\mathrm{cm}^3=72\pi\,\mathrm{cm}^3\approx226{,}19\,\mathrm{cm}^3",
        'V = π · 3² · 8 cm³ = 72π cm³ ≈ 226,19 cm³',
        'Der Durchmesser beträgt 6 cm. In die Formel setzt man seinen halben Wert als Radius ein.',
        'cyl'),
    'solid_cyl_o': Lesson(
        'Mantelfläche und Oberfläche',
        'Der abgewickelte Zylindermantel ist ein Rechteck mit der Breite des Kreisumfangs und der Höhe h. Bei einem geschlossenen Zylinder kommen zwei Kreisflächen hinzu.',
        r"M=2\pi rh,\qquad O=M+2\pi r^2",
        'M = 2πrh,  O = M + 2πr²',
        'Wie viel Material braucht eine geschlossene Dose mit r = 3 cm und h = 8 cm ohne Falze?',
        r"M=48\pi\,\mathrm{cm}^2,\quad O=(48+18)\pi\,\mathrm{cm}^2=66\pi\,\mathrm{cm}^2\approx207{,}35\,\mathrm{cm}^2",
        'M = 48π cm²,  O = (48 + 18)π cm² = 66π cm² ≈ 207,35 cm²',
        'Bei einer offenen Dose zieht man die Deckfläche von 9π cm² ab.',
        'cyl_net'),
    'solid_cyl_back': Lesson(
        'Radius oder Höhe bestimmen',
        'Für einen gegebenen Radius wächst das Volumen proportional zur Höhe. Bei fester Höhe hängt es quadratisch vom Radius ab.',
        r"h=\frac{V}{\pi r^2},\qquad r=\sqrt{\frac{V}{\pi h}}",
        'h = V/(πr²),  r = √(V/(πh))',
        'Ein Behälter fasst 72π cm³ und ist 8 cm hoch. Welchen Innenradius hat er?',
        r"r=\sqrt{\frac{72\pi}{8\pi}}\,\mathrm{cm}=\sqrt9\,\mathrm{cm}=3\,\mathrm{cm}",
        'r = √(72π/(8π)) cm = √9 cm = 3 cm',
        'Zur Kontrolle ergibt die Division von 72π cm³ durch 9π cm² wieder 8 cm.',
        'cyl'),
    'solid_tube': Lesson(
        'Hohlzylinder und Rohrwand',
        'Bei einem geraden Rohr ist die Grundfläche ein Kreisring. Vom Volumen des äußeren Zylinders wird der durchgehende innere Hohlraum abgezogen.',
        r"V=\pi(R^2-r^2)h,\qquad t=R-r",
        'V = π(R² − r²)h,  t = R − r',
        'Wie viel Material enthält ein 8 cm langes Rohr mit Außenradius 4 cm und Innenradius 3 cm?',
        r"V=\pi(16-9)\cdot8\,\mathrm{cm}^3=56\pi\,\mathrm{cm}^3\approx175{,}93\,\mathrm{cm}^3",
        'V = π(16 − 9) · 8 cm³ = 56π cm³ ≈ 175,93 cm³',
        'Die Wand ist 1 cm dick. Für die Ringfläche werden die Quadrate beider Radien voneinander abgezogen.',
        'tube'),

    'solid_ball_v': Lesson(
        'Volumen der Kugel',
        'Eine Vollkugel besteht aus allen Punkten, deren Abstand vom Mittelpunkt höchstens r beträgt. Ihr Durchmesser d ist doppelt so groß wie der Radius.',
        r"V=\frac43\pi r^3=\frac{\pi d^3}{6}",
        'V = 4πr³/3 = πd³/6',
        'Welches Volumen besitzt eine Kugel mit 6 cm Durchmesser?',
        r"r=3\,\mathrm{cm},\quad V=\frac43\pi\cdot27\,\mathrm{cm}^3=36\pi\,\mathrm{cm}^3\approx113{,}10\,\mathrm{cm}^3",
        'r = 3 cm,  V = 4π · 27/3 cm³ = 36π cm³ ≈ 113,10 cm³',
        'Bei doppeltem Radius wächst der Rauminhalt auf das Achtfache.',
        'sphere'),
    'solid_ball_o': Lesson(
        'Kugeloberfläche',
        'Die Kugeloberfläche besteht aus den Punkten im Abstand r vom Mittelpunkt. Ihr Flächeninhalt ist viermal so groß wie der eines Großkreises.',
        r"O=4\pi r^2=\pi d^2",
        'O = 4πr² = πd²',
        'Wie groß ist die Oberfläche einer Kugel mit r = 3 cm?',
        r"O=4\pi\cdot9\,\mathrm{cm}^2=36\pi\,\mathrm{cm}^2\approx113{,}10\,\mathrm{cm}^2",
        'O = 4π · 9 cm² = 36π cm² ≈ 113,10 cm²',
        'Bei diesem Radius stimmen die Zahlenwerte für Fläche und Volumen in Zentimetereinheiten zufällig überein. Achte auf cm² und cm³.',
        'sphere'),
    'solid_ball_r': Lesson(
        'Radius aus Volumen oder Oberfläche',
        'Zur Rückrechnung des Radius aus dem Volumen wird die dritte Wurzel gezogen. Bei der Oberfläche genügt die Quadratwurzel.',
        r"r=\sqrt[3]{\frac{3V}{4\pi}}=\sqrt{\frac{O}{4\pi}}",
        'r = ∛(3V/(4π)) = √(O/(4π))',
        'Bestimme den Radius aus einem Volumen von 36π cm³.',
        r"r=\sqrt[3]{\frac{3\cdot36\pi}{4\pi}}\,\mathrm{cm}=\sqrt[3]{27}\,\mathrm{cm}=3\,\mathrm{cm}",
        'r = ∛(3 · 36π/(4π)) cm = ∛27 cm = 3 cm',
        'Der Durchmesser ist damit 6 cm. Runde erst nach dem Wurzelziehen.',
        'sphere'),
    'solid_shell': Lesson(
        'Hohlkugel',
        'Eine Kugelschale ist der Raum zwischen zwei konzentrischen Kugeloberflächen mit den Radien R und r. Ihre Dicke ist R − r.',
        r"V=\frac43\pi(R^3-r^3)",
        'V = 4π(R³ − r³)/3',
        'Eine Hohlkugel hat den Außenradius 5 cm und den Innenradius 4 cm. Welches Materialvolumen besitzt sie?',
        r"V=\frac{4\pi}{3}(125-64)\,\mathrm{cm}^3=\frac{244\pi}{3}\,\mathrm{cm}^3\approx255{,}52\,\mathrm{cm}^3",
        'V = 4π(125 − 64)/3 cm³ = 244π/3 cm³ ≈ 255,52 cm³',
        'Der Innenraum ist leer. Sein Volumen wird genau einmal vom äußeren Kugelvolumen abgezogen.',
        'shell'),

    'solid_half_v': Lesson(
        'Halbkugel',
        'Eine Ebene durch den Kugelmittelpunkt teilt die Kugel in zwei gleich große Halbkugeln. Diesen Sonderfall berechnet der Rechner beim Klick auf „Kugelschnitt“.',
        r"V=\frac12\cdot\frac43\pi r^3=\frac23\pi r^3",
        'V = 2πr³/3',
        'Wie viel fasst eine halbkugelförmige Schale mit Innenradius 3 cm bis zum Rand?',
        r"V=\frac23\pi\cdot27\,\mathrm{cm}^3=18\pi\,\mathrm{cm}^3\approx56{,}55\,\mathrm{cm}^3",
        'V = 2π · 27/3 cm³ = 18π cm³ ≈ 56,55 cm³',
        'Zwei solcher Schalen ergeben das Volumen einer Kugel mit Radius 3 cm.',
        'half'),
    'solid_half_o': Lesson(
        'Gewölbte Fläche und Boden',
        'Die gekrümmte Fläche M einer Halbkugel umfasst die Hälfte der Kugeloberfläche. Beim geschlossenen Körper zählt der ebene Schnittkreis als Boden G mit.',
        r"M=2\pi r^2,\qquad G=\pi r^2,\qquad O=3\pi r^2",
        'M = 2πr²,  G = πr²,  O = 3πr²',
        'Eine Kuppel hat den Radius 3 cm. Wie groß sind die Wölbung allein und die gesamte Fläche mit Boden?',
        r"M=18\pi\,\mathrm{cm}^2,\quad O=(18+9)\pi\,\mathrm{cm}^2\approx84{,}82\,\mathrm{cm}^2",
        'M = 18π cm²,  O = (18 + 9)π cm² ≈ 84,82 cm²',
        'Für den Außenanstrich der Wölbung genügt M. Ein kreisförmiger Verschluss benötigt weitere 9π cm².',
        'half'),
    'solid_cap': Lesson(
        'Kugelabschnitt und Schnittkreis',
        'Eine Ebene schneidet von einer Kugel mit Radius R einen Abschnitt der Höhe h ab. Der Abstand von der Schnittebene zum Pol ist h. Der Schnittkreis hat den Radius a.',
        r"a=\sqrt{2Rh-h^2},\qquad V=\frac{\pi h^2}{3}(3R-h)",
        'a = √(2Rh − h²),  V = πh²(3R − h)/3',
        'Eine Kugel mit R = 5 cm wird 2 cm unter dem oberen Pol geschnitten. Wie groß ist der obere Abschnitt?',
        r"a=\sqrt{20-4}\,\mathrm{cm}=4\,\mathrm{cm},\quad V=\frac{4\pi}{3}(15-2)\,\mathrm{cm}^3\approx54{,}45\,\mathrm{cm}^3",
        'a = √(20 − 4) cm = 4 cm,  V = 52π/3 cm³ ≈ 54,45 cm³',
        'Für h = R entsteht die Halbkugel. Die Formel gilt für Höhen von 0 bis 2R.',
        'cap'),
    'solid_cap_o': Lesson(
        'Oberfläche einer Kugelkappe',
        'Die Kugelkappe ist die gekrümmte Fläche eines Kugelabschnitts. Ihre Größe hängt vom Kugelradius R und der Kappenhöhe h ab. Zum Schließen dient eine Kreisscheibe mit Radius a.',
        r"M=2\pi Rh,\qquad O=2\pi Rh+\pi a^2",
        'M = 2πRh,  O = 2πRh + πa²',
        'Wie groß ist die geschlossene Oberfläche bei R = 5 cm, h = 2 cm und a = 4 cm?',
        r"M=20\pi\,\mathrm{cm}^2,\quad O=(20+16)\pi\,\mathrm{cm}^2\approx113{,}10\,\mathrm{cm}^2",
        'M = 20π cm²,  O = (20 + 16)π cm² ≈ 113,10 cm²',
        'Der Radius der Kugel beträgt 5 cm, der Radius der ebenen Schnittfläche nur 4 cm.',
        'cap'),
    'solid_zone': Lesson(
        'Kugelschicht zwischen zwei Ebenen',
        'Eine Kugelschicht liegt zwischen zwei parallelen Schnittebenen im Abstand h. Ihre Schnittkreise haben die Radien a und b.',
        r"V=\frac{\pi h}{6}(3a^2+3b^2+h^2)",
        'V = πh(3a² + 3b² + h²)/6',
        'Bei einer Kugel mit R = 5 cm liegen die Ebenen je 3 cm über und unter der Mitte. Welches Volumen liegt dazwischen?',
        r"a=b=4\,\mathrm{cm},\quad V=\frac{6\pi}{6}(48+48+36)\,\mathrm{cm}^3=132\pi\,\mathrm{cm}^3\approx414{,}69\,\mathrm{cm}^3",
        'a = b = 4 cm,  V = π(48 + 48 + 36) cm³ = 132π cm³ ≈ 414,69 cm³',
        'Die Schicht ist 6 cm hoch. Als Gegenprobe kann man vom Kugelvolumen zwei Abschnitte mit je 2 cm Höhe abziehen.',
        'zone'),

    'solid_ell_v': Lesson(
        'Ellipsoid und seine Halbachsen',
        'Eine Ellipse ist eine ebene Kurve. Das zugehörige räumliche Modell ist ein Ellipsoid. Die Halbachsen a, b und c reichen vom Mittelpunkt zu den Enden der drei senkrechten Hauptachsen.',
        r"V=\frac43\pi abc",
        'V = 4πabc/3',
        'Ein Ellipsoid ist 10 cm lang, 8 cm breit und 6 cm hoch. Wie groß ist das Volumen?',
        r"V=\frac43\pi\cdot5\cdot4\cdot3\,\mathrm{cm}^3=80\pi\,\mathrm{cm}^3\approx251{,}33\,\mathrm{cm}^3",
        'V = 4π · 5 · 4 · 3/3 cm³ = 80π cm³ ≈ 251,33 cm³',
        'Halbiere alle drei vollständigen Achsenlängen. Bei drei gleichen Halbachsen erhältst du die Kugelformel.',
        'ellipsoid'),
    'solid_ell_c': Lesson(
        'Fehlende Halbachse',
        'Bei zwei festen Halbachsen wächst das Volumen proportional zur dritten Halbachse. Man kann die Volumenformel nach jeder der drei Größen auflösen.',
        r"c=\frac{3V}{4\pi ab}",
        'c = 3V/(4πab)',
        'Ein Ellipsoid hat das Volumen 80π cm³. Die Halbachsen a und b messen 5 cm und 4 cm. Wie hoch ist der Körper?',
        r"c=\frac{3\cdot80\pi}{4\pi\cdot5\cdot4}\,\mathrm{cm}=3\,\mathrm{cm},\quad 2c=6\,\mathrm{cm}",
        'c = 3 · 80π/(4π · 5 · 4) cm = 3 cm,  2c = 6 cm',
        'Die errechnete Halbachse reicht nur bis zum Mittelpunkt. Die vollständige Höhe beträgt 6 cm.',
        'ellipsoid'),
    'solid_ell_o': Lesson(
        'Oberfläche nach Knud Thomsen',
        'Die Oberfläche eines allgemeinen Ellipsoids lässt sich mit einer Potenzmittel-Formel annähern. Der vorhandene Rechner verwendet dafür den Exponenten p = 1,6075.',
        r"O\approx4\pi\left(\frac{(ab)^p+(ac)^p+(bc)^p}{3}\right)^{1/p}",
        'O ≈ 4π · (((ab)ᵖ + (ac)ᵖ + (bc)ᵖ)/3)^(1/p)',
        'Schätze die Oberfläche für die Halbachsen 5 cm, 4 cm und 3 cm.',
        r"O\approx4\pi\left(\frac{20^p+15^p+12^p}{3}\right)^{1/p}\,\mathrm{cm}^2\approx199{,}50\,\mathrm{cm}^2",
        'O ≈ 4π · ((20ᵖ + 15ᵖ + 12ᵖ)/3)^(1/p) cm² ≈ 199,50 cm²',
        'Das Ergebnis ist eine Näherung. Im Kugelfall a = b = c = r liefert die Formel exakt 4πr².',
        'ellipsoid'),
    'solid_ell_rot': Lesson(
        'Rotationsellipsoid',
        'Ein Rotationsellipsoid entsteht durch Drehen einer Ellipse um eine ihrer Hauptachsen. Zwei Halbachsen sind gleich lang. Hier ist c die Halbachse entlang der Drehachse.',
        r"a=b,\qquad V=\frac43\pi a^2c",
        'a = b,  V = 4πa²c/3',
        'Ein abgeplattetes Ellipsoid hat den Äquatorradius 3 cm und die Polhalbachse 2 cm. Wie groß ist es?',
        r"V=\frac43\pi\cdot9\cdot2\,\mathrm{cm}^3=24\pi\,\mathrm{cm}^3\approx75{,}40\,\mathrm{cm}^3",
        'V = 4π · 9 · 2/3 cm³ = 24π cm³ ≈ 75,40 cm³',
        'Gegenüber einer Kugel mit Radius 3 cm ist die Höhe auf zwei Drittel verkürzt. Dasselbe Verhältnis gilt für das Volumen.',
        'spheroid'),

    'solid_cone_v': Lesson(
        'Grundfläche und Kegelvolumen',
        'Ein gerader Kreiskegel verbindet die kreisförmige Grundfläche mit einer Spitze über deren Mittelpunkt. Die Höhe h steht senkrecht auf der Grundfläche.',
        r"G=\pi r^2,\qquad V=\frac13 Gh",
        'G = πr²,  V = Gh/3',
        'Wie groß ist das Volumen bei r = 3 cm und h = 4 cm?',
        r"V=\frac{\pi\cdot9\cdot4}{3}\,\mathrm{cm}^3=12\pi\,\mathrm{cm}^3\approx37{,}70\,\mathrm{cm}^3",
        'V = π · 9 · 4/3 cm³ = 12π cm³ ≈ 37,70 cm³',
        'Ein Zylinder mit demselben Radius und derselben Höhe fasst drei solcher Kegelvolumina.',
        'cone'),
    'solid_cone_s': Lesson(
        'Mantellinie und Höhe',
        'Die Mantellinie s verbindet die Kegelspitze mit einem Punkt am Grundkreis. Im Achsenschnitt bildet sie mit Radius und Höhe ein rechtwinkliges Dreieck.',
        r"s=\sqrt{r^2+h^2},\qquad h=\sqrt{s^2-r^2}",
        's = √(r² + h²),  h = √(s² − r²)',
        'Wie lang ist die Mantellinie bei r = 3 cm und h = 4 cm?',
        r"s=\sqrt{3^2+4^2}\,\mathrm{cm}=\sqrt{25}\,\mathrm{cm}=5\,\mathrm{cm}",
        's = √(3² + 4²) cm = √25 cm = 5 cm',
        'Für das Volumen zählt die senkrechte Höhe 4 cm. Die schräge Strecke 5 cm wird für die Mantelfläche gebraucht.',
        'cone_cut'),
    'solid_cone_o': Lesson(
        'Mantelfläche und Oberfläche',
        'Der abgewickelte Mantel eines geraden Kreiskegels ist ein Kreissektor mit Radius s und Bogenlänge 2πr. Die Grundfläche schließt den Kegel.',
        r"M=\pi rs,\qquad O=\pi r(r+s)",
        'M = πrs,  O = πr(r + s)',
        'Wie groß ist die Oberfläche eines geschlossenen Kegels mit r = 3 cm und s = 5 cm?',
        r"M=15\pi\,\mathrm{cm}^2,\quad O=(15+9)\pi\,\mathrm{cm}^2\approx75{,}40\,\mathrm{cm}^2",
        'M = 15π cm²,  O = (15 + 9)π cm² ≈ 75,40 cm²',
        'Eine unten offene Kegelhülle benötigt nur die Mantelfläche von 15π cm².',
        'cone'),
    'solid_cone_back': Lesson(
        'Höhe oder Radius aus dem Volumen',
        'Die Höhe eines Kegels beträgt das Dreifache des Volumens geteilt durch den Grundflächeninhalt. Der Radius lässt sich bei bekannter Höhe mit der Quadratwurzel bestimmen.',
        r"h=\frac{3V}{\pi r^2},\qquad r=\sqrt{\frac{3V}{\pi h}}",
        'h = 3V/(πr²),  r = √(3V/(πh))',
        'Welche Höhe braucht ein Kegel mit r = 3 cm und V = 12π cm³?',
        r"h=\frac{3\cdot12\pi}{9\pi}\,\mathrm{cm}=4\,\mathrm{cm}",
        'h = 3 · 12π/(9π) cm = 4 cm',
        'Beim Rückwärtsrechnen gleicht der Faktor 3 das Drittel in der Volumenformel aus.',
        'cone'),

    'solid_fr_v': Lesson(
        'Volumen des Kegelstumpfs',
        'Ein Kegelstumpf bleibt übrig, wenn man einem Kegel die Spitze parallel zur Grundfläche abschneidet. Die beiden Radien heißen R und r. Der senkrechte Abstand der Kreisflächen ist h.',
        r"V=\frac{\pi h}{3}(R^2+Rr+r^2)",
        'V = πh(R² + Rr + r²)/3',
        'Ein Kegelstumpf hat R = 5 cm, r = 2 cm und h = 4 cm. Wie groß ist das Volumen?',
        r"V=\frac{4\pi}{3}(25+10+4)\,\mathrm{cm}^3=52\pi\,\mathrm{cm}^3\approx163{,}36\,\mathrm{cm}^3",
        'V = 4π(25 + 10 + 4)/3 cm³ = 52π cm³ ≈ 163,36 cm³',
        'Der mittlere Summand ist das Produkt der Radien. Für r = 0 ergibt sich der volle Kegel, für r = R ein Zylinder.',
        'frustum'),
    'solid_fr_s': Lesson(
        'Mantellinie im Achsenschnitt',
        'Im Achsenschnitt des geraden Kegelstumpfs entsteht ein gleichschenkliges Trapez. Die seitliche Verschiebung zwischen den Rändern beträgt R − r.',
        r"s=\sqrt{h^2+(R-r)^2}",
        's = √(h² + (R − r)²)',
        'Berechne die Mantellinie bei R = 5 cm, r = 2 cm und h = 4 cm.',
        r"s=\sqrt{4^2+(5-2)^2}\,\mathrm{cm}=5\,\mathrm{cm}",
        's = √(4² + (5 − 2)²) cm = 5 cm',
        'Im rechtwinkligen Teildreieck misst die waagerechte Kathete 3 cm und die senkrechte 4 cm.',
        'fr_cut'),
    'solid_fr_o': Lesson(
        'Mantel und beide Kreisflächen',
        'Der Mantel eines geraden Kegelstumpfs entspricht dem mittleren Umfang der beiden Randkreise mal der Mantellinie. Zur geschlossenen Oberfläche zählen beide Kreisscheiben.',
        r"M=\pi(R+r)s,\qquad O=M+\pi(R^2+r^2)",
        'M = π(R + r)s,  O = M + π(R² + r²)',
        'Wie groß ist die Oberfläche bei R = 5 cm, r = 2 cm und s = 5 cm?',
        r"M=35\pi\,\mathrm{cm}^2,\quad O=(35+25+4)\pi\,\mathrm{cm}^2\approx201{,}06\,\mathrm{cm}^2",
        'M = 35π cm²,  O = (35 + 25 + 4)π cm² ≈ 201,06 cm²',
        'Bei einer oben offenen Form entfällt die kleine Kreisscheibe mit 4π cm².',
        'frustum'),
    'solid_fr_h': Lesson(
        'Höhe aus dem Volumen',
        'Sind die beiden Radien festgelegt, ist das Volumen proportional zur senkrechten Höhe des Kegelstumpfs.',
        r"h=\frac{3V}{\pi(R^2+Rr+r^2)}",
        'h = 3V/(π(R² + Rr + r²))',
        'Ein Kegelstumpf hat 52π cm³ Volumen und die Radien 5 cm und 2 cm. Wie hoch ist er?',
        r"h=\frac{3\cdot52\pi}{\pi(25+10+4)}\,\mathrm{cm}=4\,\mathrm{cm}",
        'h = 3 · 52π/(39π) cm = 4 cm',
        'Mit der Radiendifferenz 3 cm folgt als Gegenprobe die Mantellinie 5 cm.',
        'frustum'),

    'solid_sq_v': Lesson(
        'Volumen mit quadratischer Grundfläche',
        'Die quadratische Pyramide besitzt eine quadratische Grundfläche und vier dreieckige Seitenflächen mit gemeinsamer Spitze. Die Höhe h ist der senkrechte Abstand der Spitze zur Grundebene.',
        r"G=a^2,\qquad V=\frac{a^2h}{3}",
        'G = a²,  V = a²h/3',
        'Wie groß ist das Volumen bei a = 6 cm und h = 4 cm?',
        r"V=\frac{6^2\cdot4}{3}\,\mathrm{cm}^3=48\,\mathrm{cm}^3",
        'V = 6² · 4/3 cm³ = 48 cm³',
        'Ein Quader auf derselben Grundfläche mit Höhe 4 cm hat 144 cm³ Volumen.',
        'square'),
    'solid_sq_s': Lesson(
        'Seitenhöhe und Seitenkante',
        'Bei einer geraden quadratischen Pyramide führt die Seitenhöhe s von der Spitze zur Mitte einer Grundkante. Die Seitenkante k endet an einer Ecke.',
        r"s=\sqrt{h^2+\frac{a^2}4},\qquad k=\sqrt{h^2+\frac{a^2}2}",
        's = √(h² + a²/4),  k = √(h² + a²/2)',
        'Wie lang sind die beiden Strecken für a = 6 cm und h = 4 cm?',
        r"s=\sqrt{16+9}\,\mathrm{cm}=5\,\mathrm{cm},\quad k=\sqrt{16+18}\,\mathrm{cm}\approx5{,}83\,\mathrm{cm}",
        's = √(16 + 9) cm = 5 cm,  k = √34 cm ≈ 5,83 cm',
        'Für s verwendet man die halbe Grundkante, für k die halbe Diagonale des Grundquadrats.',
        'sq_cut'),
    'solid_sq_o': Lesson(
        'Vier Seitendreiecke und Grundfläche',
        'Bei einer geraden quadratischen Pyramide bilden vier deckungsgleiche Dreiecke mit Grundseite a und Seitenhöhe s den Mantel.',
        r"M=4\cdot\frac{as}{2}=2as,\qquad O=a^2+M",
        'M = 4 · as/2 = 2as,  O = a² + M',
        'Wie groß ist die Oberfläche bei a = 6 cm und s = 5 cm?',
        r"M=2\cdot6\cdot5\,\mathrm{cm}^2=60\,\mathrm{cm}^2,\quad O=(36+60)\,\mathrm{cm}^2=96\,\mathrm{cm}^2",
        'M = 2 · 6 · 5 cm² = 60 cm²,  O = (36 + 60) cm² = 96 cm²',
        'Ein einzelnes Dreieck hat 15 cm² Fläche. Die vier Dreiecke zusammen ergeben 60 cm².',
        'square'),
    'solid_sq_back': Lesson(
        'Grundkante oder Höhe bestimmen',
        'Aus Volumen und Höhe erhält man zuerst die quadratische Grundfläche. Ihre positive Quadratwurzel ist die Seitenlänge.',
        r"a=\sqrt{\frac{3V}{h}},\qquad h=\frac{3V}{a^2}",
        'a = √(3V/h),  h = 3V/a²',
        'Eine Pyramide hat 48 cm³ Volumen und 4 cm Höhe. Wie lang ist die Grundkante?',
        r"a=\sqrt{\frac{3\cdot48}{4}}\,\mathrm{cm}=\sqrt{36}\,\mathrm{cm}=6\,\mathrm{cm}",
        'a = √(3 · 48/4) cm = √36 cm = 6 cm',
        'Die Grundfläche hat 36 cm². Die Grundkante ist eine Länge und wird in cm angegeben.',
        'square'),

    'solid_rp_v': Lesson(
        'Rechteckige Grundfläche und Volumen',
        'Eine rechteckige Pyramide hat eine Grundfläche mit Länge l und Breite b. Für das Volumen zählt der senkrechte Abstand h der Spitze zur Grundebene.',
        r"G=lb,\qquad V=\frac{lbh}{3}",
        'G = lb,  V = lbh/3',
        'Bestimme das Volumen für l = 18 cm, b = 10 cm und h = 12 cm.',
        r"G=180\,\mathrm{cm}^2,\quad V=\frac{180\cdot12}{3}\,\mathrm{cm}^3=720\,\mathrm{cm}^3",
        'G = 180 cm²,  V = 180 · 12/3 cm³ = 720 cm³',
        'Auch bei seitlich versetzter Spitze bleibt das Volumen für dieselbe Grundfläche und dieselbe senkrechte Höhe gleich.',
        'rect'),
    'solid_rp_s': Lesson(
        'Zwei verschiedene Seitenhöhen',
        'Liegt die Spitze über der Rechteckmitte, gehören zu den Kanten l und b jeweils zwei gleich hohe Seitendreiecke. Die Strecke zur Mitte einer langen Kante nutzt die halbe Breite.',
        r"s_l=\sqrt{h^2+(b/2)^2},\qquad s_b=\sqrt{h^2+(l/2)^2}",
        'sₗ = √(h² + (b/2)²),  sᵦ = √(h² + (l/2)²)',
        'Welche Seitenhöhen ergeben sich bei l = 18 cm, b = 10 cm und h = 12 cm?',
        r"s_l=\sqrt{144+25}\,\mathrm{cm}=13\,\mathrm{cm},\quad s_b=\sqrt{144+81}\,\mathrm{cm}=15\,\mathrm{cm}",
        'sₗ = √(144 + 25) cm = 13 cm,  sᵦ = √(144 + 81) cm = 15 cm',
        'Über der längeren Grundkante liegt hier das Dreieck mit der kürzeren Seitenhöhe.',
        'rect_cut'),
    'solid_rp_o': Lesson(
        'Mantel und Oberfläche der Pyramide',
        'Bei einer geraden rechteckigen Pyramide bilden je zwei gegenüberliegende Dreiecke ein Paar. Die Summe der beiden Dreiecksflächen eines Paars ist Grundkante mal zugehörige Seitenhöhe.',
        r"M=l\,s_l+b\,s_b,\qquad O=lb+M",
        'M = l · sₗ + b · sᵦ,  O = lb + M',
        'Berechne die Oberfläche für l = 18 cm, b = 10 cm und die Seitenhöhen 13 cm und 15 cm.',
        r"M=(18\cdot13+10\cdot15)\,\mathrm{cm}^2=384\,\mathrm{cm}^2,\quad O=(180+384)\,\mathrm{cm}^2=564\,\mathrm{cm}^2",
        'M = (18 · 13 + 10 · 15) cm² = 384 cm²,  O = 564 cm²',
        'Die beiden Flächenpaare tragen 234 cm² und 150 cm² bei. Der Boden ergänzt 180 cm².',
        'rect'),
    'solid_rp_back': Lesson(
        'Fehlende Grundkante',
        'Ist eine Grundkante unbekannt, wird das dreifache Volumen durch die bekannte Grundkante und die senkrechte Höhe geteilt.',
        r"b=\frac{3V}{lh},\qquad l=\frac{3V}{bh}",
        'b = 3V/(lh),  l = 3V/(bh)',
        'Welche Breite hat eine 12 cm hohe Pyramide mit l = 18 cm und V = 720 cm³?',
        r"b=\frac{3\cdot720}{18\cdot12}\,\mathrm{cm}=10\,\mathrm{cm}",
        'b = 3 · 720/(18 · 12) cm = 10 cm',
        'Der Boden ist 18 cm lang und 10 cm breit. Die zugehörige Grundfläche beträgt 180 cm².',
        'rect'),

    'solid_tri_v': Lesson(
        'Dreiecksfläche und Prismenlänge',
        'Ein gerades dreieckiges Prisma hat zwei parallele, deckungsgleiche Dreiecke als Grund- und Deckfläche. Die Dreieckshöhe h gehört zur Grundseite b. Die Prismenlänge l ist der Abstand der Dreiecke.',
        r"G=\frac{bh}{2},\qquad V=Gl=\frac{bhl}{2}",
        'G = bh/2,  V = Gl = bhl/2',
        'Ein Zelt ist 6 m breit, 4 m hoch und 8 m lang. Wie groß ist der Innenraum unter dem dreieckigen Giebel?',
        r"G=\frac{6\cdot4}{2}\,\mathrm{m}^2=12\,\mathrm{m}^2,\quad V=12\cdot8\,\mathrm{m}^3=96\,\mathrm{m}^3",
        'G = 6 · 4/2 m² = 12 m²,  V = 12 · 8 m³ = 96 m³',
        'Das Modell nimmt einen gleichbleibenden dreieckigen Querschnitt über die gesamte Zeltlänge an.',
        'tri'),
    'solid_tri_p': Lesson(
        'Umfang des Grunddreiecks',
        'Der Umfang p der Grundfläche ist die Summe der drei Dreiecksseiten. Beim gleichschenkligen Dreieck halbiert die Höhe die Grundseite.',
        r"s=\sqrt{h^2+(b/2)^2},\qquad p=b+2s",
        's = √(h² + (b/2)²),  p = b + 2s',
        'Der symmetrische Giebel ist 6 m breit und 4 m hoch. Wie groß ist sein Umfang?',
        r"s=\sqrt{4^2+3^2}\,\mathrm{m}=5\,\mathrm{m},\quad p=(6+2\cdot5)\,\mathrm{m}=16\,\mathrm{m}",
        's = √(4² + 3²) m = 5 m,  p = (6 + 2 · 5) m = 16 m',
        'Die beiden Dachschrägen sind je 5 m lang. Für ein beliebiges Dreieck genügen Grundseite und Höhe allein zur Bestimmung des Umfangs nicht.',
        'tri_cut'),
    'solid_tri_o': Lesson(
        'Mantel und geschlossene Oberfläche',
        'Der Mantel eines geraden dreieckigen Prismas besteht aus drei Rechtecken. Ihre gemeinsame Länge ist l. Die Breiten ergeben zusammen den Dreiecksumfang p.',
        r"M=pl,\qquad O=pl+2G",
        'M = pl,  O = pl + 2G',
        'Das Zelt hat p = 16 m, l = 8 m und G = 12 m². Wie viel Stoff braucht die geschlossene Hülle mit Boden?',
        r"M=16\cdot8\,\mathrm{m}^2=128\,\mathrm{m}^2,\quad O=(128+24)\,\mathrm{m}^2=152\,\mathrm{m}^2",
        'M = 16 · 8 m² = 128 m²,  O = (128 + 24) m² = 152 m²',
        'Ohne den 6 m × 8 m großen Boden sinkt der Bedarf auf 104 m². Nähte und Überlappungen bleiben unberücksichtigt.',
        'tri'),
    'solid_tri_back': Lesson(
        'Länge aus dem Rauminhalt',
        'Die Länge des geraden Prismas erhält man durch Division des Volumens durch die dreieckige Grundfläche.',
        r"l=\frac VG=\frac{2V}{bh}",
        'l = V/G = 2V/(bh)',
        'Welche Länge braucht das 6 m breite und 4 m hohe Zelt für 96 m³ Innenraum?',
        r"l=\frac{2\cdot96}{6\cdot4}\,\mathrm{m}=8\,\mathrm{m}",
        'l = 2 · 96/(6 · 4) m = 8 m',
        'Die 4 m sind die Höhe des Giebeldreiecks. Der Abstand zwischen den beiden Giebeln beträgt 8 m.',
        'tri'),

    'solid_prisms': Lesson(
        'Weitere Prismen',
        'Ein Prisma besitzt zwei parallele, durch Verschiebung ineinander überführbare Vielecke als Grund- und Deckfläche. Für das Volumen zählt der senkrechte Abstand H zwischen beiden Ebenen.',
        r"V=G\cdot H",
        'V = G · H',
        'Ein Prisma mit der Grundfläche 24 cm² ist senkrecht gemessen 4 cm hoch. Wie groß ist das Volumen?',
        r"V=24\,\mathrm{cm}^2\cdot4\,\mathrm{cm}=96\,\mathrm{cm}^3",
        'V = 24 cm² · 4 cm = 96 cm³',
        'Eine seitliche Verschiebung der Deckfläche lässt das Volumen unverändert, solange G und H gleich bleiben.',
        'slant'),
    'solid_slant': Lesson(
        'Schiefes Prisma',
        'Bei einem schiefen Prisma sind die Seitenkanten gegen die Grundebene geneigt. Der Höhenunterschied H ergibt sich aus der Seitenkante s und der waagerechten Verschiebung x.',
        r"H=\sqrt{s^2-x^2},\qquad V=G\cdot H",
        'H = √(s² − x²),  V = G · H',
        'Eine Seitenkante ist 5 cm lang und um 3 cm seitlich versetzt. Die Grundfläche misst 24 cm². Wie groß ist V?',
        r"H=\sqrt{25-9}\,\mathrm{cm}=4\,\mathrm{cm},\quad V=24\cdot4\,\mathrm{cm}^3=96\,\mathrm{cm}^3",
        'H = √(25 − 9) cm = 4 cm,  V = 24 · 4 cm³ = 96 cm³',
        'Das Produkt aus Grundfläche und schräger Seitenkante wäre hier zu groß.',
        'slant'),
    'solid_hex': Lesson(
        'Regelmäßiges sechseckiges Prisma',
        'Ein regelmäßiges Sechseck besteht aus sechs gleichseitigen Dreiecken mit Seitenlänge a. Multipliziert man ihre Gesamtfläche mit der Prismenhöhe H, erhält man das Volumen.',
        r"G=\frac{3\sqrt3}{2}a^2,\qquad V=GH",
        'G = 3√3 · a²/2,  V = GH',
        'Ein sechseckiger Stab hat a = 2 cm und H = 6 cm. Wie groß ist sein Volumen?',
        r"G=6\sqrt3\,\mathrm{cm}^2,\quad V=36\sqrt3\,\mathrm{cm}^3\approx62{,}35\,\mathrm{cm}^3",
        'G = 6√3 cm²,  V = 36√3 cm³ ≈ 62,35 cm³',
        'Jedes der sechs Dreiecke hat die Fläche √3 cm².',
        'hex'),
    'solid_trap': Lesson(
        'Prisma mit trapezförmiger Grundfläche',
        'Die Grundfläche eines Trapezprismas besitzt zwei parallele Seiten a und c im Abstand t. Die Prismenlänge H steht hier senkrecht auf dem Trapez.',
        r"G=\frac{(a+c)t}{2},\qquad V=GH",
        'G = (a + c)t/2,  V = GH',
        'Ein Kanal mit trapezförmigem Querschnitt ist oben 6 m und unten 4 m breit, 2 m tief und 10 m lang. Wie viel Wasser fasst er?',
        r"V=\frac{(6+4)\cdot2}{2}\cdot10\,\mathrm{m}^3=100\,\mathrm{m}^3",
        'V = (6 + 4) · 2 · 10/2 m³ = 100 m³',
        'Die mittlere Breite beträgt 5 m. Ein Meter Kanallänge fasst daher 10 m³.',
        'trap'),

    'solid_pyramids': Lesson(
        'Weitere Pyramiden und Pyramidenstümpfe',
        'Eine Pyramide verbindet alle Punkte eines Grundpolygons mit einer Spitze außerhalb der Grundebene. Bei jeder Grundform gilt derselbe Faktor von einem Drittel.',
        r"V=\frac13 GH",
        'V = GH/3',
        'Eine Pyramide hat ein Grunddreieck mit 12 cm² Fläche und eine Körperhöhe von 6 cm. Welches Volumen besitzt sie?',
        r"V=\frac{12\cdot6}{3}\,\mathrm{cm}^3=24\,\mathrm{cm}^3",
        'V = 12 · 6/3 cm³ = 24 cm³',
        'Der Abstand H wird senkrecht zur Grundebene gemessen. Die Spitze muss dafür nicht über dem Mittelpunkt liegen.',
        'tetra'),
    'solid_tetra': Lesson(
        'Dreieckspyramide und Tetraeder',
        'Ein Tetraeder ist eine Pyramide mit dreieckiger Grundfläche und hat insgesamt vier Dreiecksflächen. Die Höhe t im Grunddreieck und die Körperhöhe H haben verschiedene Aufgaben.',
        r"G=\frac{bt}{2},\qquad V=\frac{btH}{6}",
        'G = bt/2,  V = btH/6',
        'Die Grundseite b misst 6 cm, ihre Dreieckshöhe t ist 4 cm und die Körperhöhe H beträgt 6 cm. Wie groß ist das Volumen?',
        r"V=\frac{6\cdot4\cdot6}{6}\,\mathrm{cm}^3=24\,\mathrm{cm}^3",
        'V = 6 · 4 · 6/6 cm³ = 24 cm³',
        'Der Faktor 1/6 entsteht aus dem Faktor 1/2 der Dreiecksfläche und dem Faktor 1/3 der Pyramide.',
        'tetra'),
    'solid_regular_tetra': Lesson(
        'Regelmäßiges Tetraeder',
        'Bei einem regelmäßigen Tetraeder haben alle sechs Kanten dieselbe Länge a. Jede Fläche ist ein gleichseitiges Dreieck.',
        r"H=a\sqrt{\frac23},\qquad V=\frac{a^3\sqrt2}{12}",
        'H = a√(2/3),  V = a³√2/12',
        'Wie groß ist das Volumen eines regelmäßigen Tetraeders mit Kantenlänge 6 cm?',
        r"V=\frac{216\sqrt2}{12}\,\mathrm{cm}^3=18\sqrt2\,\mathrm{cm}^3\approx25{,}46\,\mathrm{cm}^3",
        'V = 216√2/12 cm³ = 18√2 cm³ ≈ 25,46 cm³',
        'Die Grundfläche hat den Inhalt 9√3 cm². Mit der Höhe 2√6 cm ergibt die allgemeine Pyramidenformel denselben Wert.',
        'regular'),
    'solid_pyr_fr': Lesson(
        'Pyramidenstumpf',
        'Ein Schnitt parallel zur Grundfläche entfernt die Spitze einer Pyramide. Der verbleibende Körper hat zwei ähnliche Endflächen mit den Flächeninhalten G₁ und G₂ im Abstand H.',
        r"V=\frac H3\left(G_1+\sqrt{G_1G_2}+G_2\right)",
        'V = H(G₁ + √(G₁G₂) + G₂)/3',
        'Die beiden Quadrate eines Pyramidenstumpfs haben die Seitenlängen 6 cm und 3 cm. Die Höhe beträgt 6 cm. Bestimme das Volumen.',
        r"V=\frac63(36+\sqrt{36\cdot9}+9)\,\mathrm{cm}^3=126\,\mathrm{cm}^3",
        'V = 6 · (36 + 18 + 9)/3 cm³ = 126 cm³',
        'Zur Kontrolle kann man von der vollständigen Pyramide mit 12 cm Höhe und 144 cm³ Volumen die kleine Spitze mit 6 cm Höhe und 18 cm³ Volumen abziehen.',
        'stump'),

    'solid_rotation': Lesson(
        'Rotationskörper',
        'Ein Rotationskörper entsteht durch Drehen einer ebenen Fläche um eine Achse. Bei vollen Kreisscheiben mit Radius f(x) summiert ein Integral die Querschnitte entlang der Achse.',
        r"V=\pi\int_a^b f(x)^2\,dx",
        'V = π ∫ von a bis b f(x)² dx',
        'Ein Rechteck mit 3 cm Höhe und 4 cm Länge rotiert um seine lange Seite. Welcher Rauminhalt entsteht? Die Koordinaten werden in cm eingesetzt.',
        r"V=\pi\left(\int_0^4 9\,dx\right)\,\mathrm{cm}^3=36\pi\,\mathrm{cm}^3\approx113{,}10\,\mathrm{cm}^3",
        'V = π ∫ von 0 bis 4 9 dx cm³ = 36π cm³ ≈ 113,10 cm³',
        'Jede Kreisscheibe hat Radius 3 cm. Man erhält genau das Zylindervolumen.',
        'disk'),
    'solid_paraboloid': Lesson(
        'Rotationsparaboloid',
        'Ein um seine Symmetrieachse gedrehter Parabelbogen begrenzt zusammen mit einer Kreisscheibe ein Paraboloid. Der quadrierte Querschnittsradius wächst linear mit dem Abstand x vom Scheitel.',
        r"r(x)^2=R^2\frac{x}{H},\qquad V=\pi\int_0^H R^2\frac{x}{H}\,dx=\frac{\pi R^2H}{2}",
        'r(x)² = R²x/H,  V = πR²H/2',
        'Eine Schale ist 8 cm tief und hat am Rand einen Innenradius von 3 cm. Wie viel fasst sie?',
        r"V=\frac{\pi\cdot9\cdot8}{2}\,\mathrm{cm}^3=36\pi\,\mathrm{cm}^3\approx113{,}10\,\mathrm{cm}^3",
        'V = π · 9 · 8/2 cm³ = 36π cm³ ≈ 113,10 cm³',
        'Das Paraboloid fasst genau die Hälfte eines Zylinders mit derselben Höhe und demselben Randradius.',
        'parabola'),
    'solid_torus': Lesson(
        'Ringtorus',
        'Ein Ringtorus entsteht, wenn eine Kreisscheibe mit Radius r um eine Achse in ihrer Ebene rotiert. Ihr Mittelpunkt hat den Abstand R von der Achse. Für einen Ring mit Loch gilt R > r.',
        r"V=(\pi r^2)(2\pi R)=2\pi^2Rr^2",
        'V = (πr²) · (2πR) = 2π²Rr²',
        'Ein Ring hat den Hauptradius 5 cm und den Querschnittsradius 2 cm. Wie groß ist sein Volumen?',
        r"V=2\pi^2\cdot5\cdot2^2\,\mathrm{cm}^3=40\pi^2\,\mathrm{cm}^3\approx394{,}78\,\mathrm{cm}^3",
        'V = 2π² · 5 · 2² cm³ = 40π² cm³ ≈ 394,78 cm³',
        'Der Kreismittelpunkt legt bei einer Umdrehung 10π cm zurück. Multipliziere diese Weglänge mit dem Querschnitt von 4π cm².',
        'torus'),
    'solid_washer': Lesson(
        'Kreisringmethode',
        'Liegt zwischen Drehachse und rotierender Fläche eine Lücke, entsteht ein Körper mit Hohlraum. Jede Querschnittsfläche ist ein Kreisring mit Außenradius R(x) und Innenradius r(x).',
        r"V=\pi\int_a^b\left(R(x)^2-r(x)^2\right)\,dx",
        'V = π ∫ von a bis b (R(x)² − r(x)²) dx',
        'Die Radien eines 8 cm langen Rohres sind konstant 4 cm und 3 cm. Berechne das Materialvolumen mit x in cm.',
        r"V=\pi\left(\int_0^8(16-9)\,dx\right)\,\mathrm{cm}^3=56\pi\,\mathrm{cm}^3\approx175{,}93\,\mathrm{cm}^3",
        'V = π ∫ von 0 bis 8 (16 − 9) dx cm³ = 56π cm³ ≈ 175,93 cm³',
        'Die Kreisringmethode ergibt hier dieselbe Formel wie die Differenz zweier Zylindervolumina.',
        'tube'),

    'solid_composite': Lesson(
        'Zusammengesetzte Körper',
        'Ein zusammengesetzter Körper lässt sich in einfachere Teile zerlegen. Haben die Teile nur gemeinsame Grenzflächen, addiert man ihre Volumina. Aussparungen zieht man ab.',
        r"V=V_1+V_2-V_{\text{Aussparung}}",
        'V = V₁ + V₂ − Vₐ',
        'Auf einem Quader mit 8 cm × 4 cm × 3 cm steht ein zweiter mit 5 cm × 4 cm × 2 cm. Wie groß ist das Gesamtvolumen?',
        r"V=(8\cdot4\cdot3+5\cdot4\cdot2)\,\mathrm{cm}^3=136\,\mathrm{cm}^3",
        'V = (8 · 4 · 3 + 5 · 4 · 2) cm³ = 136 cm³',
        'Die Kontaktfläche hat keine Dicke. Ihr Volumen ist null, deshalb darf man beide Rauminhalte direkt addieren.',
        'step'),
    'solid_step': Lesson(
        'Stufenkörper durch Ergänzen',
        'Ein Stufenkörper lässt sich zu einem umschließenden Quader ergänzen. Das fehlende Stück zieht man vom ganzen Quader ab.',
        r"V=V_{\text{gesamt}}-V_{\text{fehlend}}",
        'V = V₍gesamt₎ − V₍fehlend₎',
        'Ein 8 cm langer, 4 cm tiefer und 5 cm hoher Block hat oben eine rechteckige Aussparung von 3 cm × 4 cm × 2 cm. Wie viel bleibt übrig?',
        r"V=(8\cdot4\cdot5-3\cdot4\cdot2)\,\mathrm{cm}^3=136\,\mathrm{cm}^3",
        'V = (8 · 4 · 5 − 3 · 4 · 2) cm³ = 136 cm³',
        'Ein Ergänzungsquader mit 24 cm³ füllt die Stufe auf. Die Addition der beiden verbleibenden Quader liefert dasselbe Ergebnis.',
        'step'),
    'solid_bore': Lesson(
        'Quader mit Durchgangsbohrung',
        'Eine zylindrische Bohrung entfernt Material aus einem Quader. Verläuft sie senkrecht durch den gesamten Block, entspricht ihre Länge der Blockhöhe.',
        r"V=lbh-\pi r^2h",
        'V = lbh − πr²h',
        'In einen Block mit l = 8 cm, b = 6 cm und h = 4 cm wird mittig ein Loch von 2 cm Durchmesser gebohrt. Wie viel Material bleibt?',
        r"V=(8\cdot6\cdot4-\pi\cdot1^2\cdot4)\,\mathrm{cm}^3\approx179{,}43\,\mathrm{cm}^3",
        'V = (192 − 4π) cm³ ≈ 179,43 cm³',
        'Der Bohrungsradius beträgt 1 cm. Bei einer Sackbohrung würde nur die tatsächliche Bohrtiefe in das abzuziehende Volumen eingehen.',
        'bore'),
    'solid_capsule': Lesson(
        'Zylinder mit zwei Halbkugeln',
        'Bei einer Kapsel sitzen an einem geraden Kreiszylinder zwei Halbkugeln desselben Radius. Die Gesamtlänge L enthält den Zylinderabschnitt h und die beiden Radien.',
        r"h=L-2r,\qquad V=\pi r^2h+\frac43\pi r^3",
        'h = L − 2r,  V = πr²h + 4πr³/3',
        'Eine Kapsel ist 12 cm lang und hat den Radius 3 cm. Wie groß ist ihr Volumen?',
        r"h=(12-6)\,\mathrm{cm}=6\,\mathrm{cm},\quad V=(54+36)\pi\,\mathrm{cm}^3=90\pi\,\mathrm{cm}^3\approx282{,}74\,\mathrm{cm}^3",
        'h = 6 cm,  V = (54 + 36)π cm³ = 90π cm³ ≈ 282,74 cm³',
        'Die beiden Enden bilden rechnerisch eine ganze Kugel. Nur die mittleren 6 cm gehören zum Zylinder.',
        'capsule'),
    'solid_roof': Lesson(
        'Haus mit Satteldach',
        'Ein Haus mit gleichbleibendem Giebelquerschnitt lässt sich als Quader mit aufgesetztem Dreiecksprisma modellieren. Die Dachhöhe t beginnt an der Oberkante der Wände.',
        r"V=lbh+\frac{lbt}{2}",
        'V = lbh + lbt/2',
        'Ein Haus ist 10 m lang und 6 m breit. Die Wände sind 4 m hoch, der First liegt weitere 2 m darüber. Was ist der umbaute Raum ohne Dachüberstand?',
        r"V=\left(10\cdot6\cdot4+\frac{10\cdot6\cdot2}{2}\right)\,\mathrm{m}^3=300\,\mathrm{m}^3",
        'V = (10 · 6 · 4 + 10 · 6 · 2/2) m³ = 300 m³',
        'Die Wände umschließen 240 m³. Das Dach ergänzt 60 m³. Wandstärken bleiben im Modell unberücksichtigt.',
        'roof'),

    'solid_units': Lesson(
        'Volumeneinheiten und Maßstab',
        'Ein Kubikmeter ist der Raum eines Würfels mit der Kantenlänge 1 m. Bei der Umrechnung von Volumeneinheiten wirkt der Längenfaktor in allen drei Richtungen.',
        r"1\,\mathrm{m}^3=(10\,\mathrm{dm})^3=1\,000\,\mathrm{dm}^3=1\,000\,000\,\mathrm{cm}^3",
        '1 m³ = (10 dm)³ = 1 000 dm³ = 1 000 000 cm³',
        'Wie viele Kubikdezimeter und Liter sind 0,24 m³?',
        r"0{,}24\,\mathrm{m}^3=0{,}24\cdot1\,000\,\mathrm{dm}^3=240\,\mathrm{dm}^3=240\,\mathrm{l}",
        '0,24 m³ = 0,24 · 1 000 dm³ = 240 dm³ = 240 l',
        'Zwischen m³ und dm³ liegt der Faktor 1 000. Zwischen dm³ und cm³ gilt wieder derselbe Faktor.',
        'units'),
    'solid_liter': Lesson(
        'Liter und Milliliter',
        'Ein Liter ist das Volumen eines Würfels mit 1 dm Kantenlänge. Ein Milliliter entspricht einem Kubikzentimeter.',
        r"1\,\mathrm{l}=1\,\mathrm{dm}^3=1\,000\,\mathrm{cm}^3=1\,000\,\mathrm{ml}",
        '1 l = 1 dm³ = 1 000 cm³ = 1 000 ml',
        'Eine Flasche enthält 750 cm³ Saft. Wie viel ist das in Millilitern und Litern?',
        r"750\,\mathrm{cm}^3=750\,\mathrm{ml}=\frac{750}{1\,000}\,\mathrm{l}=0{,}75\,\mathrm{l}",
        '750 cm³ = 750 ml = 0,75 l',
        'Die Flasche enthält drei Viertel eines Liters. Bis zu einem Liter fehlen 250 ml.',
        'liter'),
    'solid_tank': Lesson(
        'Füllhöhe und Fassungsvermögen',
        'In einem quaderförmigen Behälter ist der horizontale Querschnitt konstant. Aus dem eingefüllten Volumen und den Innenmaßen der Grundfläche folgt die Füllhöhe.',
        r"h=\frac{V}{lb},\qquad V_{\max}=lbH",
        'h = V/(lb),  Vₘₐₓ = lbH',
        'Ein Aquarium misst innen 80 cm × 40 cm × 50 cm. Wie hoch stehen 96 Liter Wasser darin?',
        r"h=\frac{96\,000\,\mathrm{cm}^3}{3\,200\,\mathrm{cm}^2}=30\,\mathrm{cm},\quad V_{\max}=160\,\mathrm{l}",
        'h = 96 000 cm³ / 3 200 cm² = 30 cm,  Vₘₐₓ = 160 l',
        'Bis zum Rand bleiben noch 20 cm oder 64 Liter. Die Rechnung setzt ein leeres Aquarium ohne Bodengrund voraus.',
        'tank'),
    'solid_displace': Lesson(
        'Wasserverdrängung',
        'Ein vollständig eingetauchter Körper verdrängt sein eigenes Volumen an Wasser. Bei einem undurchlässigen Körper ohne anhaftende Luftblasen ergibt die Differenz der Messstände sein Volumen.',
        r"V=V_2-V_1",
        'V = V₂ − V₁',
        'Nach dem vollständigen Eintauchen eines Steins steigt der Messstand von 120 ml auf 165 ml. Wie groß ist der Stein?',
        r"V=(165-120)\,\mathrm{ml}=45\,\mathrm{ml}=45\,\mathrm{cm}^3",
        'V = (165 − 120) ml = 45 ml = 45 cm³',
        'Die Methode funktioniert auch bei unregelmäßigen Körpern. Beim Eintauchen darf kein Wasser verloren gehen.',
        'displace'),
    'solid_scale': Lesson(
        'Maßstab eines Modells',
        'Bei ähnlichen Körpern verändern sich alle Längen um denselben Faktor k. Die Flächen ändern sich mit k², die Volumina mit k³.',
        r"V_2=k^3V_1,\qquad k=\frac{l_2}{l_1}",
        'V₂ = k³V₁,  k = l₂/l₁',
        'Ein Modell im Maßstab 1 zu 10 hat ein Volumen von 24 cm³. Welches Volumen besitzt das Original?',
        r"V=10^3\cdot24\,\mathrm{cm}^3=24\,000\,\mathrm{cm}^3=24\,\mathrm{l}",
        'V = 10³ · 24 cm³ = 24 000 cm³ = 24 l',
        'Vom Modell zum Original wird jede Kante zehnmal so lang. Der Rauminhalt wird dadurch tausendmal so groß.',
        'scale'),
}

TABLES = {
    ROOT: (
        ('Körper', 'Volumen', 'Maße'),
        ('Würfel', 'a³', 'Kantenlänge a'),
        ('Quader', 'lbh', 'Länge, Breite, Höhe'),
        ('Zylinder', 'πr²h', 'Radius und Höhe'),
        ('Kugel', '4πr³/3', 'Radius r'),
        ('Halbkugel', '2πr³/3', 'Radius r'),
        ('Ellipsoid', '4πabc/3', 'Halbachsen a, b, c'),
        ('Kegel', 'πr²h/3', 'Radius und Höhe'),
        ('Kegelstumpf', 'πh(R² + Rr + r²)/3', 'Radien R und r, Höhe h'),
        ('Pyramide', 'Gh/3', 'Grundfläche G und Höhe h'),
        ('Prisma', 'Gh', 'Grundfläche G und Höhe h')),
    'solid_units': (
        ('Einheit', 'Kubikzentimeter', 'Liter'),
        ('1 mm³', '0,001 cm³', '0,000001 l'),
        ('1 cm³', '1 cm³', '0,001 l'),
        ('1 dm³', '1 000 cm³', '1 l'),
        ('1 m³', '1 000 000 cm³', '1 000 l')),
    'solid_scale': (
        ('Längenfaktor', 'Flächenfaktor', 'Volumenfaktor'),
        ('1/2', '1/4', '1/8'), ('2', '4', '8'),
        ('3', '9', '27'), ('10', '100', '1 000')),
    'solid_tank': (
        ('Füllhöhe', 'Wasservolumen', 'Anteil'),
        ('0 cm', '0 l', '0 %'), ('25 cm', '80 l', '50 %'),
        ('30 cm', '96 l', '60 %'), ('50 cm', '160 l', '100 %')),
    'solid_rotation': (
        ('Körper mit gleichem R und H', 'Volumen', 'Anteil am Zylinder'),
        ('Kegel', 'πR²H/3', '1/3'), ('Paraboloid', 'πR²H/2', '1/2'),
        ('Zylinder', 'πR²H', '1')),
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


def solid_body(key, mathjax=False):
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


def solid_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = solid_body(key, bool(scripts))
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
.water {{ fill:{blue}; fill-opacity:0.34; stroke:none; }}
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
