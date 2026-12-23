"""Lernblätter zu reellen Vektoren für das Mathematik-Dock (Stage 812)."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head

from vector_operations import Formula, OPERATIONS


class Topic(NamedTuple):
    title: str
    definition: str
    rule: Formula
    task: str
    example: Formula
    conclusion: str


# Die Reihenfolge der Gruppen und Einträge bestimmt zugleich die Baumreihenfolge.
GROUPS = {
    'Komponenten und Länge': {
        'zero': Topic(
            'Nullvektor',
            'Alle Komponenten sind null. Der Nullvektor hat die Länge null und keine bestimmte Richtung.',
            Formula(r'\vec 0=(0,\ldots,0)^{\mathsf T},\quad \|\vec 0\|=0',
                    '0⃗ = (0, …, 0)ᵀ,  ‖0⃗‖ = 0'),
            'Ein Pfeil führt vom Punkt A(2 | 5) wieder zum selben Punkt.',
            Formula(r'\overrightarrow{AA}=\binom{2-2}{5-5}=\binom{0}{0}',
                    'AA = (2 − 2, 5 − 5)ᵀ = (0, 0)ᵀ'),
            'Eine Verschiebung um den Nullvektor lässt jeden Punkt an seinem Platz.'),
        'ones': Topic(
            'Einsvektor',
            'Jede Komponente eines Einsvektors hat den Wert eins.',
            Formula(r'\mathbf 1_n=(1,\ldots,1)^{\mathsf T},\quad \|\mathbf 1_n\|=\sqrt n',
                    '1ₙ = (1, …, 1)ᵀ,  ‖1ₙ‖ = √n'),
            'Wie lang ist der Einsvektor mit drei Komponenten?',
            Formula(r'\|\mathbf 1_3\|=\sqrt{1^2+1^2+1^2}=\sqrt 3',
                    '‖1₃‖ = √(1² + 1² + 1²) = √3'),
            'Ab zwei Komponenten ist der Einsvektor länger als ein Einheitsvektor.'),
        'unit': Topic(
            'Einheitsvektor',
            'Ein Einheitsvektor hat die Länge eins. Zum Normieren teilt man einen von null verschiedenen Vektor durch seine Länge.',
            Formula(r'\hat v=\frac{\vec v}{\|\vec v\|},\quad \vec v\ne\vec 0',
                    'v̂ = v / ‖v‖,  v ≠ 0'),
            'Der Vektor (3, 4) hat die Länge 5. Seine Richtung soll erhalten bleiben.',
            Formula(r'\hat v=\frac15\binom{3}{4}=\binom{3/5}{4/5}',
                    'v̂ = (1/5) · (3, 4)ᵀ = (3/5, 4/5)ᵀ'),
            'Die Kontrolle ergibt (3/5)² + (4/5)² = 1.'),
        'row': Topic(
            'Zeilenvektor',
            'Ein Zeilenvektor ordnet seine Komponenten in einer einzigen Zeile an. Er ist eine Matrix mit einer Zeile und n Spalten.',
            Formula(r'r=\begin{pmatrix}r_1&\cdots&r_n\end{pmatrix}\in\mathbb R^{1\times n}',
                    'r = (r₁ … rₙ) ∈ ℝ¹ˣⁿ'),
            'Multipliziere die Zeile (2, −1, 3) mit einer passenden Spalte.',
            Formula(r'\begin{pmatrix}2&-1&3\end{pmatrix}\begin{pmatrix}4\\2\\1\end{pmatrix}=8-2+3=9',
                    '(2, −1, 3) · (4, 2, 1)ᵀ = 8 − 2 + 3 = 9'),
            'Das Ergebnis ist eine 1 × 1-Matrix, deren einziger Eintrag als Zahl gelesen wird.'),
        'column': Topic(
            'Spaltenvektor',
            'Ein Spaltenvektor schreibt die Komponenten untereinander. Er hat n Zeilen und eine Spalte.',
            Formula(r'v=\begin{pmatrix}v_1\\\vdots\\v_n\end{pmatrix}\in\mathbb R^{n\times 1}',
                    'v = (v₁, …, vₙ)ᵀ ∈ ℝⁿˣ¹'),
            'Transponiere die Zeile mit den Komponenten 2, −1 und 3.',
            Formula(r'\begin{pmatrix}2&-1&3\end{pmatrix}^{\mathsf T}=\begin{pmatrix}2\\-1\\3\end{pmatrix}',
                    '(2  −1  3)ᵀ = Spalte mit 2, −1 und 3'),
            'Das Transponieren vertauscht Zeilen und Spalten. Die Reihenfolge der Werte bleibt erhalten.')
    },
    'Punkte, Geraden und Kurven': {
        'position': Topic(
            'Ortsvektor',
            'Der Ortsvektor eines Punktes P beginnt im gewählten Ursprung O und endet in P.',
            Formula(r'\vec p=\overrightarrow{OP}=P-O', 'p = OP = P − O'),
            'Gegeben sind der Ursprung O(0 | 0) und der Punkt P(−2 | 3).',
            Formula(r'\vec p=\binom{-2-0}{3-0}=\binom{-2}{3}', 'p = (−2 − 0, 3 − 0)ᵀ = (−2, 3)ᵀ'),
            'Vom Ursprung aus geht es zwei Einheiten nach links und drei nach oben.'),
        'displacement': Topic(
            'Verbindungsvektor',
            'Der Verbindungsvektor von A nach B beschreibt die Verschiebung vom Startpunkt zum Zielpunkt.',
            Formula(r'\overrightarrow{AB}=\vec b-\vec a', 'AB = b − a'),
            'Wie gelangt man von A(1 | 2) nach B(5 | −1)?',
            Formula(r'\overrightarrow{AB}=\binom{5-1}{-1-2}=\binom{4}{-3}',
                    'AB = (5 − 1, −1 − 2)ᵀ = (4, −3)ᵀ'),
            'Vier Schritte nach rechts und drei nach unten führen zum Ziel. Die direkte Entfernung beträgt fünf Einheiten.'),
        'support': Topic(
            'Stützvektor',
            'Ein Stützvektor ist der Ortsvektor eines bekannten Punktes auf einer Geraden oder Ebene.',
            Formula(r'g:\ \vec x=\vec p+t\vec d,\quad t\in\mathbb R,\ \vec d\ne\vec 0',
                    'g: x = p + t · d,  t ∈ ℝ,  d ≠ 0'),
            'Eine Gerade führt durch P(1 | 2) und hat die Richtung (3, −1).',
            Formula(r'\vec x=\binom{1}{2}+t\binom{3}{-1},\quad \vec x(0)=\binom{1}{2}',
                    'x = (1, 2)ᵀ + t · (3, −1)ᵀ,  x(0) = (1, 2)ᵀ'),
            'Bei t = 0 bleibt der Stützvektor übrig. Jeder andere Punkt der Geraden liefert ebenfalls einen möglichen Stützvektor.'),
        'direction': Topic(
            'Richtungsvektor',
            'Ein Richtungsvektor legt den Verlauf einer Geraden fest. Zwei verschiedene Punkte auf der Geraden liefern einen solchen Vektor.',
            Formula(r'\vec d=\vec b-\vec a\ne\vec 0,\qquad \vec x=\vec a+t\vec d',
                    'd = b − a ≠ 0,  x = a + t · d'),
            'Die Gerade verläuft durch A(1 | 2) und B(4 | 1).',
            Formula(r'\vec d=\binom{4-1}{1-2}=\binom{3}{-1}', 'd = (4 − 1, 1 − 2)ᵀ = (3, −1)ᵀ'),
            'Jedes von null verschiedene Vielfache beschreibt dieselbe Geradenrichtung.'),
        'normal': Topic(
            'Normalenvektor',
            'Ein Normalenvektor ist von null verschieden und steht senkrecht auf allen Richtungsvektoren der betrachteten Geraden oder Ebene.',
            Formula(r'\vec n\cdot\vec d=0,\qquad \vec n\ne\vec 0', 'n · d = 0 für jede Richtung d,  n ≠ 0'),
            'Zur Geraden in der Ebene mit Richtung (3, −1) passt die Normale (1, 3).',
            Formula(r'\binom{1}{3}\cdot\binom{3}{-1}=1\cdot3+3\cdot(-1)=0',
                    '(1, 3) · (3, −1) = 1 · 3 + 3 · (−1) = 0'),
            'In der Ebene erhält man eine Normale durch eine Drehung der Richtung um 90 Grad.'),
        'tangent': Topic(
            'Tangentialvektor',
            'Die Ableitung einer parametrisierten Kurve gibt bei einer von null verschiedenen Ableitung die Richtung ihrer Tangente an.',
            Formula(r'\vec T=\vec r^{\,\prime}(t_0)\ne\vec 0', 'T = r′(t₀) ≠ 0'),
            'Für die Parabel r(t) = (t, t²) ist die Tangente bei t = 2 gesucht.',
            Formula(r"\vec r^{\,\prime}(t)=\binom{1}{2t},\qquad \vec r^{\,\prime}(2)=\binom{1}{4}",
                    'r′(t) = (1, 2t)ᵀ,  r′(2) = (1, 4)ᵀ'),
            'Die Tangente verläuft durch (2 | 4) und hat die Steigung 4.'),
        'free': Topic(
            'Freier Vektor',
            'Ein freier Vektor beschreibt eine Verschiebung unabhängig vom Startpunkt. Gleich lange und gleich gerichtete Pfeile stellen denselben freien Vektor dar.',
            Formula(r'\overrightarrow{AB}=\overrightarrow{CD}\iff \vec b-\vec a=\vec d-\vec c',
                    'AB = CD ⇔ b − a = d − c'),
            'Vergleiche A(0 | 1) → B(2 | 4) mit C(5 | 0) → D(7 | 3).',
            Formula(r'\binom{2-0}{4-1}=\binom{7-5}{3-0}=\binom{2}{3}',
                    '(2 − 0, 4 − 1)ᵀ = (7 − 5, 3 − 0)ᵀ = (2, 3)ᵀ'),
            'Beide Pfeile lassen sich durch paralleles Verschieben zur Deckung bringen.'),
        'bound': Topic(
            'Gebundener Vektor',
            'Bei einem gebundenen Vektor gehört der Anfangspunkt zur Angabe. Ein anderer Anfangspunkt ergibt einen anderen gebundenen Vektor.',
            Formula(r'(P,\vec v),\qquad \vec q=\vec p+\vec v', '(P, v),  q = p + v'),
            'Am Punkt P(2 | 1) beginnt ein Pfeil mit den Komponenten (3, 4). Wo endet er?',
            Formula(r'\vec q=\binom{2}{1}+\binom{3}{4}=\binom{5}{5}', 'q = (2, 1)ᵀ + (3, 4)ᵀ = (5, 5)ᵀ'),
            'Der Pfeil endet in Q(5 | 5). Seine Lage ist durch P und die Verschiebung eindeutig bestimmt.')
    },
    'Lage und lineare Beziehungen': {
        'opposite': Topic(
            'Gegenvektor',
            'Der Gegenvektor entsteht durch Vorzeichenwechsel aller Komponenten. Bei einem Vektor ungleich null kehrt sich die Richtung um, während die Länge erhalten bleibt.',
            Formula(r'\vec v+(-\vec v)=\vec 0', 'v + (−v) = 0'),
            'Welche Verschiebung macht den Weg (3, −2) rückgängig?',
            Formula(r'-\binom{3}{-2}=\binom{-3}{2}', '−(3, −2)ᵀ = (−3, 2)ᵀ'),
            'Drei Schritte nach links und zwei nach oben führen zum Ausgangspunkt zurück.'),
        'parallel': Topic(
            'Parallele und kollineare Vektoren',
            'Zwei von null verschiedene Vektoren sind parallel oder kollinear, wenn einer ein skalares Vielfaches des anderen ist.',
            Formula(r'\vec v=\lambda\vec u,\qquad \lambda\in\mathbb R\setminus\{0\}',
                    'v = λ · u,  λ ∈ ℝ und λ ≠ 0'),
            'Vergleiche u = (2, −1) mit v = (−6, 3).',
            Formula(r'\binom{-6}{3}=-3\binom{2}{-1}', '(−6, 3)ᵀ = −3 · (2, −1)ᵀ'),
            'Der Faktor −3 bedeutet dreifache Länge und entgegengesetzte Orientierung. Bei positivem Faktor sind die Vektoren gleichgerichtet.'),
        'orthogonal': Topic(
            'Orthogonale Vektoren',
            'Zwei reelle Vektoren sind orthogonal, wenn ihr Skalarprodukt null ist. Für zwei von null verschiedene Vektoren entspricht das einem rechten Winkel.',
            Formula(r'\vec u\perp\vec v\iff\sum_{i=1}^{n}u_i v_i=0', 'u ⟂ v ⇔ u₁v₁ + … + uₙvₙ = 0'),
            'Prüfe, ob die Vektoren (3, 4) und (−4, 3) senkrecht aufeinander stehen.',
            Formula(r'3\cdot(-4)+4\cdot3=-12+12=0', '3 · (−4) + 4 · 3 = −12 + 12 = 0'),
            'Die Vektoren stehen senkrecht aufeinander. Auch der Nullvektor ist zu jedem Vektor orthogonal, obwohl sein Winkel undefiniert ist.'),
        'coplanar': Topic(
            'Komplanare Vektoren',
            'Drei Vektoren im dreidimensionalen Raum sind komplanar, wenn sie bei gemeinsamem Anfangspunkt in einer Ebene liegen.',
            Formula(r'(\vec u\times\vec v)\cdot\vec w=0', '(u × v) · w = 0'),
            'Wähle u = (1, 0, 0), v = (0, 1, 0) und w = (2, 3, 0).',
            Formula(r'(0,0,1)\cdot(2,3,0)=0,\qquad \vec w=2\vec u+3\vec v',
                    '(0, 0, 1) · (2, 3, 0) = 0,  w = 2u + 3v'),
            'Das Spatprodukt ist null. Alle drei Vektoren liegen in der xy-Ebene.'),
        'dependent': Topic(
            'Linear abhängige Vektoren',
            'Eine Familie von Vektoren ist linear abhängig, wenn eine Linearkombination den Nullvektor ergibt und dabei mindestens ein Koeffizient ungleich null ist.',
            Formula(r'\sum_{i=1}^{k}c_i\vec v_i=\vec 0,\qquad (c_1,\ldots,c_k)\ne(0,\ldots,0)',
                    'c₁v₁ + … + cₖvₖ = 0 mit mindestens einem cᵢ ≠ 0'),
            'Betrachte u = (1, 0), v = (0, 1) und w = (2, 3).',
            Formula(r'2\binom10+3\binom01-\binom23=\binom00', '2 · (1, 0) + 3 · (0, 1) − (2, 3) = (0, 0)'),
            'Der dritte Vektor lässt sich aus den ersten beiden bilden. Die drei Vektoren sind linear abhängig.'),
        'independent': Topic(
            'Linear unabhängige Vektoren',
            'Vektoren sind linear unabhängig, wenn nur die Linearkombination mit lauter Nullkoeffizienten den Nullvektor ergibt.',
            Formula(r'\sum_{i=1}^{k}c_i\vec v_i=\vec0\ \Longrightarrow\ c_1=\cdots=c_k=0',
                    'c₁v₁ + … + cₖvₖ = 0 ⇒ c₁ = … = cₖ = 0'),
            'Prüfe die Vektoren (1, 1) und (1, −1) auf lineare Unabhängigkeit.',
            Formula(r'a\binom11+b\binom{1}{-1}=\binom{a+b}{a-b}=\binom00',
                    'a · (1, 1) + b · (1, −1) = (a + b, a − b) = (0, 0)'),
            'Addition der beiden Gleichungen liefert 2a = 0. Dann ist auch b = 0. Somit sind die Vektoren linear unabhängig.'),
        'basis': Topic(
            'Basisvektoren',
            'Basisvektoren sind linear unabhängig und spannen den gesamten betrachteten Raum auf. Jeder Vektor des Raumes besitzt eine eindeutige Darstellung in dieser Basis.',
            Formula(r'\vec v=\sum_{i=1}^{n}c_i\vec b_i', 'v = c₁b₁ + … + cₙbₙ'),
            'Stelle (5, 1) in der Basis aus (1, 1) und (1, −1) dar.',
            Formula(r'\binom51=3\binom11+2\binom{1}{-1}', '(5, 1)ᵀ = 3 · (1, 1)ᵀ + 2 · (1, −1)ᵀ'),
            'Die Koordinaten in dieser Basis sind 3 und 2. Die Komponenten in der Standardbasis sind 5 und 1.'),
        'standard': Topic(
            'Standardbasisvektoren',
            'Der i-te Standardbasisvektor hat an Position i eine Eins. Alle anderen Komponenten sind null.',
            Formula(r'(\vec e_i)_j=\begin{cases}1,&j=i\\0,&j\ne i\end{cases}',
                    '(eᵢ)ⱼ = 1 für j = i, sonst 0'),
            'Zerlege den Vektor (2, −3, 4) entlang der drei Koordinatenachsen.',
            Formula(r'\begin{pmatrix}2\\-3\\4\end{pmatrix}=2\vec e_1-3\vec e_2+4\vec e_3',
                    '(2, −3, 4)ᵀ = 2e₁ − 3e₂ + 4e₃'),
            'Die drei Standardbasisvektoren haben Länge eins und stehen paarweise senkrecht aufeinander.'),
        'orthonormal': Topic(
            'Orthonormale Vektoren',
            'Eine Familie heißt orthonormal, wenn jeder Vektor Länge eins hat und verschiedene Vektoren zueinander orthogonal sind.',
            Formula(r'\vec u_i\cdot\vec u_j=\begin{cases}1,&i=j\\0,&i\ne j\end{cases}',
                    'uᵢ · uⱼ = 1 für i = j, sonst 0'),
            'Prüfe u = (3/5, 4/5) und v = (−4/5, 3/5).',
            Formula(r'\|\vec u\|^2=\|\vec v\|^2=\frac{9+16}{25}=1,\quad \vec u\cdot\vec v=\frac{-12+12}{25}=0',
                    '‖u‖² = ‖v‖² = (9 + 16)/25 = 1,  u · v = (−12 + 12)/25 = 0'),
            'Die beiden Vektoren bilden eine Orthonormalbasis der Ebene.')
    },
    'Rechenergebnisse und Anwendungen': {
        'sum': Topic(
            'Summenvektor',
            'Der Summenvektor beschreibt das Ergebnis zweier aufeinanderfolgender Verschiebungen. Zum Addieren setzt man den Anfang des zweiten Pfeils an die Spitze des ersten.',
            Formula(r'\vec s=\vec u+\vec v,\qquad s_i=u_i+v_i', 's = u + v,  sᵢ = uᵢ + vᵢ'),
            'Gehe zuerst zwei Schritte nach rechts und drei nach oben, dann vier nach rechts und einen nach oben.',
            Formula(r'\binom23+\binom41=\binom{2+4}{3+1}=\binom64', '(2, 3) + (4, 1) = (2 + 4, 3 + 1) = (6, 4)'),
            'Der direkte Weg vom Anfang zum Ende hat die Komponenten (6, 4).'),
        'difference': Topic(
            'Differenzvektor',
            'Der Differenzvektor u − v führt bei gemeinsamem Anfangspunkt von der Spitze von v zur Spitze von u.',
            Formula(r'\vec d=\vec u-\vec v=\vec u+(-\vec v)', 'd = u − v = u + (−v)'),
            'Ziehe v = (4, 1) von u = (2, 3) ab.',
            Formula(r'\binom23-\binom41=\binom{2-4}{3-1}=\binom{-2}{2}', '(2, 3) − (4, 1) = (2 − 4, 3 − 1) = (−2, 2)'),
            'Beim Vertauschen der Reihenfolge erhält man den Gegenvektor (2, −2).'),
        'projection': Topic(
            'Projektionsvektor',
            'Die orthogonale Projektion von v auf die von u aufgespannte Gerade durch den Ursprung ist der Anteil von v in Richtung dieser Geraden.',
            Formula(r'\operatorname{proj}_{\vec u}(\vec v)=\frac{\vec v\cdot\vec u}{\vec u\cdot\vec u}\,\vec u,\quad \vec u\ne\vec 0',
                    'projᵤ(v) = ((v · u) / (u · u)) · u,  u ≠ 0'),
            'Projiziere v = (3, 1) auf die Richtung u = (1, 1).',
            Formula(r'\operatorname{proj}_{\vec u}(\vec v)=\frac{3+1}{1+1}\binom11=\binom22',
                    'projᵤ(v) = (3 + 1)/(1 + 1) · (1, 1)ᵀ = (2, 2)ᵀ'),
            'Der Restvektor (1, −1) steht senkrecht auf (1, 1).'),
        'cross': Topic(
            'Flächenvektor (Kreuzprodukt)',
            'Der orientierte Flächenvektor eines Parallelogramms ist das Kreuzprodukt der beiden aufspannenden Kantenvektoren im dreidimensionalen Raum. Er steht senkrecht auf beiden. Seine Länge ist die Fläche des aufgespannten Parallelogramms.',
            Formula(r'\vec u\times\vec v=\begin{pmatrix}u_2v_3-u_3v_2\\u_3v_1-u_1v_3\\u_1v_2-u_2v_1\end{pmatrix}',
                    'u × v = (u₂v₃ − u₃v₂, u₃v₁ − u₁v₃, u₁v₂ − u₂v₁)ᵀ'),
            'Bestimme das Kreuzprodukt der Vektoren (2, 0, 0) und (0, 3, 0).',
            Formula(r'\begin{pmatrix}2\\0\\0\end{pmatrix}\times\begin{pmatrix}0\\3\\0\end{pmatrix}=\begin{pmatrix}0\\0\\6\end{pmatrix}',
                    '(2, 0, 0) × (0, 3, 0) = (0, 0, 6)'),
            'Der Ergebnisvektor zeigt in positive z-Richtung. Die Fläche beträgt sechs Flächeneinheiten.'),
        'eigen': Topic(
            'Eigenvektor',
            'Ein Eigenvektor einer quadratischen Matrix A ist ein Vektor ungleich null, dessen Bild ein skalares Vielfaches seiner selbst ist. Der Faktor λ heißt Eigenwert.',
            Formula(r'A\vec v=\lambda\vec v,\qquad \vec v\ne\vec 0', 'A · v = λ · v,  v ≠ 0'),
            'Prüfe für die folgende Matrix, ob (1, 1) ein Eigenvektor ist.',
            Formula(r'\begin{pmatrix}2&1\\1&2\end{pmatrix}\binom11=\binom33=3\binom11',
                    '[[2, 1], [1, 2]] · (1, 1)ᵀ = (3, 3)ᵀ = 3 · (1, 1)ᵀ'),
            'Der Vektor (1, 1) ist ein Eigenvektor zum Eigenwert 3.'),
        'probability': Topic(
            'Wahrscheinlichkeitsvektor',
            'Ein Wahrscheinlichkeitsvektor enthält die Wahrscheinlichkeiten aller möglichen Ergebnisse einer endlichen Verteilung. Jeder Eintrag ist nichtnegativ und die Summe ist eins.',
            Formula(r'p_i\ge 0,\qquad \sum_{i=1}^{n}p_i=1', 'pᵢ ≥ 0,  p₁ + … + pₙ = 1'),
            'Ein Beutel enthält zwei rote, eine blaue und eine grüne Kugel. Jede Kugel wird mit gleicher Wahrscheinlichkeit gezogen.',
            Formula(r'\vec p=\begin{pmatrix}1/2\\1/4\\1/4\end{pmatrix},\qquad \frac12+\frac14+\frac14=1',
                    'p = (1/2, 1/4, 1/4)ᵀ,  1/2 + 1/4 + 1/4 = 1'),
            'Die Komponenten stehen in der Reihenfolge Rot, Blau, Grün. Rot ist doppelt so wahrscheinlich wie Blau.'),
        'velocity': Topic(
            'Geschwindigkeitsvektor',
            'Die zeitliche Ableitung des Ortsvektors ergibt die momentane Geschwindigkeit. Ihre Länge ist das Tempo.',
            Formula(r'\vec v(t)=\frac{\mathrm d\vec r}{\mathrm dt}', 'v(t) = dr/dt'),
            'Ein Körper bewegt sich entlang r(t) = (2t, t²). Die Ortskoordinaten sind in Metern angegeben, die Zeit in Sekunden.',
            Formula(r'\vec v(t)=\binom{2}{2t},\qquad \vec v(3)=\binom26\,\mathrm{m/s}',
                    'v(t) = (2, 2t)ᵀ,  v(3) = (2, 6)ᵀ m/s'),
            'Nach drei Sekunden beträgt das Tempo √40 m/s, also ungefähr 6,32 m/s.'),
        'acceleration': Topic(
            'Beschleunigungsvektor',
            'Der Beschleunigungsvektor beschreibt, wie schnell sich der Geschwindigkeitsvektor mit der Zeit ändert.',
            Formula(r'\vec a(t)=\frac{\mathrm d\vec v}{\mathrm dt}=\frac{\mathrm d^2\vec r}{\mathrm dt^2}',
                    'a(t) = dv/dt = d²r/dt²'),
            'Gegeben ist die Geschwindigkeit v(t) = (2, 2t) in Metern pro Sekunde, mit t in Sekunden.',
            Formula(r'\vec a(t)=\frac{\mathrm d}{\mathrm dt}\binom{2}{2t}=\binom02\,\mathrm{m/s^2}',
                    'a(t) = d/dt (2, 2t)ᵀ = (0, 2)ᵀ m/s²'),
            'Die x-Geschwindigkeit bleibt gleich. Die y-Geschwindigkeit nimmt pro Sekunde um 2 m/s zu.')
    }
}


VECTOR_TOPICS = {'vector_' + key: topic for group in GROUPS.values()
                 for key, topic in group.items()}


def _equation(formula, mathjax):
    expression = r'\[' + escape(formula.tex) + r'\]' if mathjax else escape(formula.text)
    return '<div class="equation" align="center">' + expression + '</div>'


VECTOR_BRANCHES = {
    'vector_types': ('Arten von Vektoren', VECTOR_TOPICS),
    'vector_calculations': ('Rechnen mit Vektoren', OPERATIONS),
}
VECTOR_TITLES = {'vectors': 'Vektoren'}
for _branch, (_title, _topics) in VECTOR_BRANCHES.items():
    VECTOR_TITLES[_branch] = _title
    VECTOR_TITLES.update((key, topic.title) for key, topic in _topics.items())


def _type_index():
    return ''.join('<p><b>' + escape(label) + '</b><br>'
                   + ' · '.join(escape(topic.title) for topic in group.values()) + '</p>'
                   for label, group in GROUPS.items())


def _calculation_index():
    return '<ol>' + ''.join('<li>' + escape(op.title) + '</li>'
                            for op in OPERATIONS.values()) + '</ol>'


def _operation_body(op, mathjax):
    return (f'<h2>Rechenregel</h2><p>{escape(op.method)}</p>'
            '<h2>Mathematische Formel</h2>' + _equation(op.rule, mathjax)
            + f'<h2>Beispiel</h2><p>{escape(op.task)}</p>'
            + _equation(op.substitution, mathjax)
            + '<h2>Ergebnis</h2>' + _equation(op.result, mathjax)
            + f'<p class="result">{escape(op.interpretation)}</p>')


def vector_body(key, mathjax=False):
    if key == 'vectors':
        sections = [
            '<p>Ein Vektor kann eine Verschiebung beschreiben. Seine Komponenten '
            'geben an, wie weit man entlang der einzelnen Koordinatenachsen geht. '
            'Hier betrachten wir reelle Vektoren mit der euklidischen Länge.</p>',
            '<h2>Komponenten und Länge</h2>',
            _equation(Formula(r'\vec v=\begin{pmatrix}v_1\\\vdots\\v_n\end{pmatrix},'
                              r'\qquad \|\vec v\|=\sqrt{\sum_{i=1}^n v_i^2}',
                              'v = (v₁, …, vₙ)ᵀ,  ‖v‖ = √(v₁² + … + vₙ²)'), mathjax),
            _equation(Formula(r'\left\|\binom34\right\|=\sqrt{3^2+4^2}=5',
                              '‖(3, 4)ᵀ‖ = √(3² + 4²) = 5'), mathjax),
            '<h2>Addition und Multiplikation mit einer Zahl</h2>',
            '<p>Bei der Addition addiert man die entsprechenden Komponenten. '
            'Bei der Skalarmultiplikation multipliziert man jede Komponente mit derselben Zahl.</p>',
            _equation(Formula(r'\binom23+\binom41=\binom64,\qquad 2\binom23=\binom46',
                              '(2, 3) + (4, 1) = (6, 4)    und    2 · (2, 3) = (4, 6)'), mathjax),
            '<h2>Arten von Vektoren</h2>', _type_index(),
            '<h2>Rechnen mit Vektoren</h2>', _calculation_index()
        ]
        return ''.join(sections)
    if key == 'vector_types':
        return ('<p>Vektoren lassen sich nach ihren Eigenschaften, ihrer Darstellung '
                'oder ihrer Aufgabe unterscheiden. Ein Standardbasisvektor ist zum '
                'Beispiel zugleich ein Einheitsvektor.</p>' + _type_index())
    if key == 'vector_calculations':
        return ('<p>Ein Skalarprodukt ergibt eine Zahl, ein Kreuzprodukt im '
                'dreidimensionalen Raum einen Vektor. Wähle eine Rechenart, um '
                'die Formel und ein durchgerechnetes Beispiel zu sehen.</p>'
                + _calculation_index())
    if key in OPERATIONS:
        return _operation_body(OPERATIONS[key], mathjax)
    topic = VECTOR_TOPICS[key]
    return (f'<h2>Definition</h2><p>{escape(topic.definition)}</p>'
            '<h2>Mathematische Formel</h2>' + _equation(topic.rule, mathjax)
            + f'<h2>Beispiel</h2><p>{escape(topic.task)}</p>'
            + _equation(topic.example, mathjax)
            + f'<p class="result">{escape(topic.conclusion)}</p>')


def vector_html(key, dark, web=True):
    title = escape(VECTOR_TITLES[key])
    scripts = mathjax_head() if web else ''
    body = vector_body(key, bool(scripts))
    bg, fg, accent, panel = (
        ('#151e2b', '#f0f6fc', '#ff8585', '#1d2b3d') if dark else
        ('#f8f6f1', '#181818', '#ad2222', '#efebe3'))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{title}</title>
{scripts}
<style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px "Segoe UI",sans-serif; line-height:1.55; }}
main {{ max-width:860px; margin:auto; }}
h1 {{ color:{accent}; font-size:26px; margin:0 0 .6em; }}
h2 {{ color:{accent}; font-size:19px; margin:1.15em 0 .4em; }}
p {{ margin:.45em 0 .8em; }}
.equation {{ background:{panel}; font-size:19px; overflow-x:auto; padding:12px;
             margin:10px 0; border-radius:5px; }}
.equation mjx-container[display="true"] {{ margin:.35em 0 !important; min-width:max-content; }}
.result {{ padding:6px 0 6px 12px; border-left:3px solid {accent}; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
