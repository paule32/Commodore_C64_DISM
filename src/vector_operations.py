"""Stage 813 – Rechenregeln und durchgerechnete Beispiele für reelle Vektoren."""
from typing import NamedTuple


class Formula(NamedTuple):
    tex: str
    text: str


class Operation(NamedTuple):
    title: str
    method: str
    rule: Formula
    task: str
    substitution: Formula
    result: Formula
    interpretation: str


# Die Reihenfolge entspricht der Anzeige in „Rechnen mit Vektoren“.
OPERATIONS = {
    'vector_calc_add': Operation(
        'Addition',
        'Addiere bei gleich vielen Komponenten die Einträge an derselben Position.',
        Formula(r'(\vec u+\vec v)_i=u_i+v_i', '(u + v)ᵢ = uᵢ + vᵢ'),
        'Ein Weg führt zuerst um (3, −2) und danach um (−1, 5) weiter. Bestimme die gesamte Verschiebung.',
        Formula(r'\binom{3}{-2}+\binom{-1}{5}=\binom{3+(-1)}{-2+5}',
                '(3, −2) + (−1, 5) = (3 + (−1), −2 + 5)'),
        Formula(r'\vec s=\binom{2}{3}', 's = (2, 3)ᵀ'),
        'Das Ziel liegt zwei Einheiten rechts und drei Einheiten oberhalb des Ausgangspunkts.'),
    'vector_calc_subtract': Operation(
        'Subtraktion',
        'Ziehe die Komponenten des zweiten Vektors von den entsprechenden Komponenten des ersten ab. Beide Vektoren müssen gleich viele Komponenten haben.',
        Formula(r'(\vec u-\vec v)_i=u_i-v_i', '(u − v)ᵢ = uᵢ − vᵢ'),
        'Berechne u − v für u = (4, −2) und v = (1, −5).',
        Formula(r'\binom{4}{-2}-\binom{1}{-5}=\binom{4-1}{-2-(-5)}',
                '(4, −2) − (1, −5) = (4 − 1, −2 − (−5))'),
        Formula(r'\vec u-\vec v=\binom{3}{3}', 'u − v = (3, 3)ᵀ'),
        'Bei der zweiten Komponente wird aus dem Abziehen von −5 eine Addition von 5.'),
    'vector_calc_scale': Operation(
        'Multiplikation mit einem Skalar',
        'Multipliziere jede Komponente mit derselben reellen Zahl. Die Länge wird mit dem Betrag dieses Faktors multipliziert.',
        Formula(r'(\lambda\vec v)_i=\lambda v_i,\qquad \|\lambda\vec v\|=|\lambda|\,\|\vec v\|',
                '(λv)ᵢ = λvᵢ,  ‖λv‖ = |λ| · ‖v‖'),
        'Multipliziere v = (2, −3) mit −2.',
        Formula(r'-2\binom{2}{-3}=\binom{-2\cdot 2}{(-2)\cdot(-3)}',
                '−2 · (2, −3) = (−2 · 2, (−2) · (−3))'),
        Formula(r'-2\vec v=\binom{-4}{6}', '−2v = (−4, 6)ᵀ'),
        'Der Ergebnisvektor ist doppelt so lang und zeigt in die entgegengesetzte Richtung.'),
    'vector_calc_divide': Operation(
        'Division durch einen Skalar',
        'Teile jede Komponente durch dieselbe Zahl ungleich null. Das entspricht der Multiplikation mit ihrem Kehrwert.',
        Formula(r'\frac{\vec v}{\lambda}=\frac{1}{\lambda}\vec v,\qquad \lambda\ne0',
                'v / λ = (1 / λ) · v,  λ ≠ 0'),
        'Teile den Vektor (6, −9, 3) durch 3.',
        Formula(r'\frac13\begin{pmatrix}6\\-9\\3\end{pmatrix}=\begin{pmatrix}6/3\\-9/3\\3/3\end{pmatrix}',
                '(1/3) · (6, −9, 3) = (6/3, −9/3, 3/3)'),
        Formula(r'\frac{\vec v}{3}=\begin{pmatrix}2\\-3\\1\end{pmatrix}', 'v / 3 = (2, −3, 1)ᵀ'),
        'Der Vektor behält seine Richtung und hat ein Drittel seiner ursprünglichen Länge.'),
    'vector_calc_combination': Operation(
        'Linearkombination',
        'Multipliziere die Vektoren desselben Raumes jeweils mit ihrem Koeffizienten und addiere die Produkte.',
        Formula(r'\vec w=\sum_{i=1}^{k}c_i\vec v_i', 'w = c₁v₁ + … + cₖvₖ'),
        'Berechne w = 3u − 2v für u = (1, 2) und v = (−1, 1).',
        Formula(r'3\binom12-2\binom{-1}{1}=\binom{3}{6}-\binom{-2}{2}',
                '3 · (1, 2) − 2 · (−1, 1) = (3, 6) − (−2, 2)'),
        Formula(r'\vec w=\binom{3-(-2)}{6-2}=\binom54', 'w = (3 − (−2), 6 − 2)ᵀ = (5, 4)ᵀ'),
        'Die Koeffizienten 3 und −2 legen fest, wie stark die beiden Vektoren zum Ergebnis beitragen.'),
    'vector_calc_norm': Operation(
        'Betrag und Länge',
        'Quadriere jede Komponente, addiere die Quadrate und ziehe die Quadratwurzel. Das ergibt die euklidische Norm.',
        Formula(r'\|\vec v\|=\sqrt{\sum_{i=1}^{n}v_i^2}', '‖v‖ = √(v₁² + … + vₙ²)'),
        'Bestimme die Länge des Vektors (2, −3, 6).',
        Formula(r'\|\vec v\|=\sqrt{2^2+(-3)^2+6^2}=\sqrt{4+9+36}',
                '‖v‖ = √(2² + (−3)² + 6²) = √(4 + 9 + 36)'),
        Formula(r'\|\vec v\|=\sqrt{49}=7', '‖v‖ = √49 = 7'),
        'Auch die negative Komponente trägt ein positives Quadrat zur Summe bei.'),
    'vector_calc_normalize': Operation(
        'Normierung',
        'Teile einen von null verschiedenen Vektor durch seine Länge. Dadurch erhältst du einen gleichgerichteten Einheitsvektor.',
        Formula(r'\hat v=\frac{\vec v}{\|\vec v\|},\qquad \vec v\ne\vec0',
                'v̂ = v / ‖v‖,  v ≠ 0'),
        'Normiere v = (−3, 4). Berechne zuerst die Länge.',
        Formula(r'\|\vec v\|=\sqrt{(-3)^2+4^2}=5', '‖v‖ = √((−3)² + 4²) = 5'),
        Formula(r'\hat v=\frac15\binom{-3}{4}=\begin{pmatrix}-\frac35\\[3pt]\frac45\end{pmatrix}',
                'v̂ = (1/5) · (−3, 4)ᵀ = (−3/5, 4/5)ᵀ'),
        'Die Kontrolle ergibt (−3/5)² + (4/5)² = 1. Der Nullvektor lässt sich wegen seiner Länge null nicht normieren.'),
    'vector_calc_dot': Operation(
        'Skalarprodukt',
        'Multipliziere die entsprechenden Komponenten zweier Vektoren gleicher Dimension und addiere die Produkte. Das Ergebnis ist eine Zahl.',
        Formula(r'\vec u\cdot\vec v=\sum_{i=1}^{n}u_i v_i', 'u · v = u₁v₁ + … + uₙvₙ'),
        'Berechne das Skalarprodukt von u = (2, −1, 3) und v = (4, 2, 1).',
        Formula(r'\vec u\cdot\vec v=2\cdot4+(-1)\cdot2+3\cdot1',
                'u · v = 2 · 4 + (−1) · 2 + 3 · 1'),
        Formula(r'\vec u\cdot\vec v=8-2+3=9', 'u · v = 8 − 2 + 3 = 9'),
        'Das positive Skalarprodukt zeigt, dass der Winkel zwischen diesen beiden Vektoren kleiner als 90 Grad ist.'),
    'vector_calc_angle': Operation(
        'Winkel zwischen Vektoren',
        'Teile das Skalarprodukt durch das Produkt der Längen und wende den Arkuskosinus an. Beide Vektoren müssen von null verschieden sein.',
        Formula(r'\alpha=\arccos\!\left(\frac{\vec u\cdot\vec v}{\|\vec u\|\,\|\vec v\|}\right)',
                'α = arccos((u · v) / (‖u‖ · ‖v‖))'),
        'Welchen Winkel schließen u = (1, 0) und v = (1, 1) ein?',
        Formula(r'\vec u\cdot\vec v=1,\quad \|\vec u\|=1,\quad\|\vec v\|=\sqrt2',
                'u · v = 1,  ‖u‖ = 1,  ‖v‖ = √2'),
        Formula(r'\alpha=\arccos\!\left(\frac{1}{\sqrt2}\right)=\frac{\pi}{4}=45^\circ',
                'α = arccos(1/√2) = π/4 = 45°'),
        'Der Arkuskosinus liefert den eingeschlossenen Winkel im Bereich von 0 bis 180 Grad.'),
    'vector_calc_projection': Operation(
        'Orthogonale Projektion',
        'Um v auf die Ursprungsgerade mit Richtung u zu projizieren, berechne den Projektionsfaktor und multipliziere ihn mit u. Der Richtungsvektor darf nicht null sein.',
        Formula(r'\vec p=\frac{\vec v\cdot\vec u}{\vec u\cdot\vec u}\,\vec u,\qquad \vec u\ne\vec0',
                'p = ((v · u) / (u · u)) · u,  u ≠ 0'),
        'Projiziere v = (4, 3) auf die Gerade mit Richtung u = (2, 1).',
        Formula(r'\frac{\vec v\cdot\vec u}{\vec u\cdot\vec u}=\frac{4\cdot2+3\cdot1}{2^2+1^2}=\frac{11}{5}',
                '(v · u) / (u · u) = (4 · 2 + 3 · 1) / (2² + 1²) = 11/5'),
        Formula(r'\vec p=\frac{11}{5}\binom21=\binom{22/5}{11/5}', 'p = (11/5) · (2, 1)ᵀ = (22/5, 11/5)ᵀ'),
        'Der Restvektor v − p = (−2/5, 4/5) steht senkrecht auf u. Sein Skalarprodukt mit u ist null.'),
    'vector_calc_reflection': Operation(
        'Spiegelung an einer Geraden',
        'Bestimme den Lotfuß p von v auf der Ursprungsgeraden mit Richtung u ungleich null. Beim Spiegeln wird die senkrechte Komponente umgekehrt.',
        Formula(r'\vec p=\frac{\vec v\cdot\vec u}{\vec u\cdot\vec u}\vec u,\qquad \vec v^{\,\prime}=2\vec p-\vec v',
                'p = ((v · u) / (u · u)) · u,  v′ = 2p − v'),
        'Spiegle v = (3, 1) an der Geraden mit Richtung u = (1, 1) durch den Ursprung.',
        Formula(r'\vec p=\frac{3+1}{1+1}\binom11=\binom22', 'p = ((3 + 1) / (1 + 1)) · (1, 1)ᵀ = (2, 2)ᵀ'),
        Formula(r'\vec v^{\,\prime}=2\binom22-\binom31=\binom13', 'v′ = 2 · (2, 2)ᵀ − (3, 1)ᵀ = (1, 3)ᵀ'),
        'Die Spiegelung an der Geraden y = x vertauscht die beiden Koordinaten.'),
    'vector_calc_cross': Operation(
        'Kreuzprodukt (Vektorprodukt)',
        'Das Kreuzprodukt zweier Vektoren im dreidimensionalen Raum steht senkrecht auf beiden. Seine Orientierung folgt der Rechte-Hand-Regel, sofern es von null verschieden ist.',
        Formula(r'\vec u\times\vec v=\begin{pmatrix}u_2v_3-u_3v_2\\u_3v_1-u_1v_3\\u_1v_2-u_2v_1\end{pmatrix}',
                'u × v = (u₂v₃ − u₃v₂, u₃v₁ − u₁v₃, u₁v₂ − u₂v₁)ᵀ'),
        'Berechne u × v für u = (1, 2, 3) und v = (2, 1, 0).',
        Formula(r'\vec u\times\vec v=\begin{pmatrix}2\cdot0-3\cdot1\\3\cdot2-1\cdot0\\1\cdot1-2\cdot2\end{pmatrix}',
                'u × v = (2 · 0 − 3 · 1, 3 · 2 − 1 · 0, 1 · 1 − 2 · 2)ᵀ'),
        Formula(r'\vec u\times\vec v=\begin{pmatrix}-3\\6\\-3\end{pmatrix}', 'u × v = (−3, 6, −3)ᵀ'),
        'Beide Skalarprodukte mit dem Ergebnis sind null. Beim Vertauschen der Faktoren wechselt das Vorzeichen.'),
    'vector_calc_triple': Operation(
        'Spatprodukt',
        'Bilde zuerst das Kreuzprodukt der ersten beiden Vektoren im dreidimensionalen Raum. Das Skalarprodukt mit dem dritten Vektor liefert das orientierte Volumen.',
        Formula(r'S=(\vec u\times\vec v)\cdot\vec w,\qquad V=|S|',
                'S = (u × v) · w,  V = |S|'),
        'Berechne das Volumen des Spats mit u = (2, 0, 0), v = (0, 3, 0) und w = (1, 1, −4).',
        Formula(r'\vec u\times\vec v=\begin{pmatrix}0\\0\\6\end{pmatrix},\qquad S=0+0+6\cdot(-4)=-24',
                'u × v = (0, 0, 6)ᵀ,  S = 0 + 0 + 6 · (−4) = −24'),
        Formula(r'V=|-24|=24', 'V = |−24| = 24'),
        'Das geometrische Volumen beträgt 24 Volumeneinheiten. Das Vorzeichen des Spatprodukts hängt von der Orientierung ab.'),
    'vector_calc_distance': Operation(
        'Abstand zweier Punkte',
        'Ziehe den Ortsvektor von A vom Ortsvektor von B ab und berechne die Länge des Verbindungsvektors.',
        Formula(r'd(A,B)=\|\vec b-\vec a\|=\sqrt{\sum_{i=1}^{n}(b_i-a_i)^2}',
                'd(A, B) = ‖b − a‖ = √((b₁ − a₁)² + … + (bₙ − aₙ)²)'),
        'Wie weit sind A(1 | 2 | 3) und B(3 | 5 | 9) voneinander entfernt?',
        Formula(r'\overrightarrow{AB}=\begin{pmatrix}3-1\\5-2\\9-3\end{pmatrix}=\begin{pmatrix}2\\3\\6\end{pmatrix}',
                'AB = (3 − 1, 5 − 2, 9 − 3)ᵀ = (2, 3, 6)ᵀ'),
        Formula(r'd(A,B)=\sqrt{2^2+3^2+6^2}=\sqrt{49}=7', 'd(A, B) = √(2² + 3² + 6²) = √49 = 7'),
        'Die Punkte liegen sieben Längeneinheiten auseinander. Beim Vertauschen von A und B bleibt der Abstand gleich.'),
    'vector_calc_midpoint': Operation(
        'Mittelpunkt einer Strecke',
        'Der Ortsvektor des Mittelpunkts ist das arithmetische Mittel der beiden Ortsvektoren der Endpunkte.',
        Formula(r'\vec m=\frac{\vec a+\vec b}{2}', 'm = (a + b) / 2'),
        'Berechne den Mittelpunkt der Strecke von A(−2 | 3) nach B(6 | 7).',
        Formula(r'\vec m=\frac12\binom{-2+6}{3+7}=\frac12\binom{4}{10}', 'm = (1/2) · (−2 + 6, 3 + 7)ᵀ = (1/2) · (4, 10)ᵀ'),
        Formula(r'\vec m=\binom25,\qquad M(2\mid 5)', 'm = (2, 5)ᵀ,  M(2 | 5)'),
        'Von A nach M und von M nach B ist die Verschiebung jeweils (4, 2).'),
    'vector_calc_matrix': Operation(
        'Matrix-Vektor-Multiplikation',
        'Bilde für jede Matrixzeile das Skalarprodukt mit dem Spaltenvektor. Bei einer Matrix mit m Zeilen und n Spalten hat der Eingabevektor n und der Ergebnisvektor m Komponenten.',
        Formula(r'\vec y=A\vec x,\qquad y_i=\sum_{j=1}^{n}a_{ij}x_j',
                'y = A · x,  yᵢ = aᵢ₁x₁ + … + aᵢₙxₙ'),
        'Multipliziere die folgende Matrix mit dem Spaltenvektor (2, 3, −1).',
        Formula(r'\begin{pmatrix}1&2&0\\-1&0&3\end{pmatrix}\begin{pmatrix}2\\3\\-1\end{pmatrix}'
                r'=\binom{1\cdot2+2\cdot3+0}{-1\cdot2+0+3\cdot(-1)}',
                '[[1, 2, 0], [−1, 0, 3]] · (2, 3, −1)ᵀ = (2 + 6 + 0, −2 + 0 − 3)ᵀ'),
        Formula(r'\vec y=\binom{8}{-5}', 'y = (8, −5)ᵀ'),
        'Die beiden Matrixzeilen liefern die zwei Komponenten des Ergebnisses.')
}
