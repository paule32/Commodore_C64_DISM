"""Stage 815 – Matrixarten. Die harmonische Matrix behält ihr eigenes Modul."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from matrix_operations import Equation, eq


class MatrixType(NamedTuple):
    title: str
    definition: str
    formula: Equation
    example: str
    check: Equation
    explanation: str

    @property
    def rows(self):
        # Dieselben Einträge für TeX, HTML-Tabelle und numerische Tests.
        return tuple(tuple(line.split()) for line in self.example.split(';'))


TYPES = {
    'matrix_row': MatrixType(
        'Zeilenmatrix',
        'Eine Zeilenmatrix besitzt genau eine Zeile und n Spalten. Sie stellt einen Zeilenvektor dar.',
        eq(r'A=\begin{pmatrix}a_{11}&\cdots&a_{1n}\end{pmatrix}\in\mathbb R^{1\times n}',
           'A = [a₁₁ … a₁ₙ] mit 1 Zeile und n Spalten'),
        '1 2 3',
        eq(r'm=1,\quad n=3,\qquad a_{12}=2', 'm = 1, n = 3, a₁₂ = 2'),
        'Die erste Indexzahl steht für die Zeile, die zweite für die Spalte. Die 2 steht in der einzigen Zeile an zweiter Stelle.'),
    'matrix_column': MatrixType(
        'Spaltenmatrix',
        'Eine Spaltenmatrix besitzt m Zeilen und genau eine Spalte. Sie stellt einen Spaltenvektor dar.',
        eq(r'A=\begin{pmatrix}a_{11}\\\vdots\\a_{m1}\end{pmatrix}\in\mathbb R^{m\times1}',
           'A = [a₁₁ … aₘ₁]ᵀ mit m Zeilen und 1 Spalte'),
        '1;2;3',
        eq(r'm=3,\quad n=1,\qquad a_{31}=3', 'm = 3, n = 1, a₃₁ = 3'),
        'Der dritte Eintrag liegt in Zeile 3 und Spalte 1. Durch Transponieren entsteht eine Zeilenmatrix.'),
    'matrix_rectangular': MatrixType(
        'Rechteckmatrix',
        'Hier heißt eine Matrix rechteckig, wenn die Anzahl m ihrer Zeilen von der Anzahl n ihrer Spalten abweicht.',
        eq(r'A=(a_{ij})\in\mathbb R^{m\times n},\qquad m\ne n', 'A hat das Format m × n mit m ≠ n'),
        '1 2 3;4 5 6',
        eq(r'2\ne3,\qquad A^{\mathsf T}=@(1 4;2 5;3 6)', '2 ≠ 3,  Aᵀ = @(1 4;2 5;3 6)'),
        'Aus zwei Zeilen und drei Spalten werden beim Transponieren drei Zeilen und zwei Spalten.'),
    'matrix_square': MatrixType(
        'Quadratische Matrix',
        'Bei einer quadratischen Matrix ist die Anzahl der Zeilen gleich der Anzahl der Spalten. Diese gemeinsame Zahl heißt Ordnung.',
        eq(r'A=(a_{ij})_{1\le i,j\le n}\in\mathbb R^{n\times n}', 'A = (aᵢⱼ) mit 1 ≤ i,j ≤ n und Format n × n'),
        '1 2;3 4',
        eq(r'm=n=2,\qquad \operatorname{tr}(A)=1+4=5', 'm = n = 2,  tr(A) = 1 + 4 = 5'),
        'Die Matrix hat Ordnung 2. Die beiden Einträge ihrer Hauptdiagonale ergeben zusammen die Spur 5.'),
    'matrix_zero': MatrixType(
        'Nullmatrix',
        'Eine Nullmatrix enthält ausschließlich Nullen. Sie kann beliebig viele Zeilen und Spalten besitzen.',
        eq(r'O_{m\times n}=(a_{ij}),\qquad a_{ij}=0\quad\text{für alle }i,j',
           'O hat das Format m × n mit aᵢⱼ = 0 für alle i, j'),
        '0 0;0 0',
        eq(r'@(3 -1;2 4)+A=@(3 -1;2 4)'),
        'Die Nullmatrix ist das neutrale Element der Addition. Die beiden Matrizen müssen dasselbe Format haben.'),
    'matrix_one': MatrixType(
        'Einsmatrix',
        'In einer Einsmatrix ist jeder Eintrag gleich eins, auch außerhalb der Hauptdiagonale.',
        eq(r'J_{m\times n}=(a_{ij}),\qquad a_{ij}=1\quad\text{für alle }i,j',
           'J hat das Format m × n mit aᵢⱼ = 1 für alle i, j'),
        '1 1;1 1',
        eq(r'A@(2;3)=@(2+3;2+3)=@(5;5)', 'A · @(2;3) = @(2+3;2+3) = @(5;5)'),
        'Jede Zeile summiert die Komponenten des Vektors. Die Einheitsmatrix würde beide Komponenten unverändert lassen.'),
    'matrix_identity': MatrixType(
        'Einheitsmatrix',
        'Die Einheitsmatrix ist quadratisch. Ihre Hauptdiagonale enthält Einsen und alle übrigen Einträge sind null.',
        eq(r'(I_n)_{ij}=\begin{cases}1,&i=j\\0,&i\ne j\end{cases}',
           '(Iₙ)ᵢⱼ = 1 für i = j, sonst 0'),
        '1 0;0 1',
        eq(r'A@(2;3)=@(2;3)', 'A · @(2;3) = @(2;3)'),
        'Die Einheitsmatrix ist das neutrale Element der Matrixmultiplikation. Ihre Größe muss zur jeweiligen Seite des Produkts passen.'),
    'matrix_diagonal': MatrixType(
        'Diagonalmatrix',
        'Eine quadratische Diagonalmatrix darf nur auf der Hauptdiagonale von null verschiedene Einträge haben. Auch dort sind Nullen erlaubt.',
        eq(r'i\ne j\ \Longrightarrow\ a_{ij}=0', 'i ≠ j ⇒ aᵢⱼ = 0'),
        '2 0;0 5',
        eq(r'A@(3;4)=@(6;20)', 'A · @(3;4) = @(6;20)'),
        'Der erste Diagonaleintrag verdoppelt die erste Komponente, der zweite verfünffacht die zweite Komponente.'),
    'matrix_scalar': MatrixType(
        'Skalarmatrix',
        'Eine Skalarmatrix ist ein skalares Vielfaches der Einheitsmatrix. Alle Einträge auf ihrer Hauptdiagonale sind gleich.',
        eq(r'A=\lambda I_n,\qquad A\vec x=\lambda\vec x', 'A = λIₙ,  A · x = λx'),
        '3 0;0 3',
        eq(r'A@(2;-1)=3@(2;-1)=@(6;-3)', 'A · @(2;-1) = 3 · @(2;-1) = @(6;-3)'),
        'Hier ist der Faktor 3. Jede Komponente wird mit demselben Faktor multipliziert.'),
    'matrix_upper_triangular': MatrixType(
        'Obere Dreiecksmatrix',
        'In einer oberen Dreiecksmatrix sind alle Einträge unterhalb der Hauptdiagonale null.',
        eq(r'i>j\ \Longrightarrow\ a_{ij}=0', 'i > j ⇒ aᵢⱼ = 0'),
        '1 2 4;0 3 5;0 0 2',
        eq(r'a_{21}=a_{31}=a_{32}=0,\qquad \det A=1\cdot3\cdot2=6',
           'a₂₁ = a₃₁ = a₃₂ = 0,  det A = 1 · 3 · 2 = 6'),
        'Bei einer quadratischen Dreiecksmatrix ist die Determinante das Produkt der Diagonaleinträge.'),
    'matrix_lower_triangular': MatrixType(
        'Untere Dreiecksmatrix',
        'In einer unteren Dreiecksmatrix sind alle Einträge oberhalb der Hauptdiagonale null.',
        eq(r'i<j\ \Longrightarrow\ a_{ij}=0', 'i < j ⇒ aᵢⱼ = 0'),
        '1 0 0;2 3 0;4 5 2',
        eq(r'a_{12}=a_{13}=a_{23}=0,\qquad \det A=1\cdot3\cdot2=6',
           'a₁₂ = a₁₃ = a₂₃ = 0,  det A = 1 · 3 · 2 = 6'),
        'Durch Transponieren entsteht die obere Dreiecksmatrix des vorherigen Beispiels.'),
    'matrix_symmetric': MatrixType(
        'Symmetrische Matrix',
        'Bei einer symmetrischen Matrix sind Einträge an der Hauptdiagonale gespiegelt gleich. Das Transponieren verändert die Matrix daher nicht.',
        eq(r'A^{\mathsf T}=A\quad\Longleftrightarrow\quad a_{ij}=a_{ji}', 'Aᵀ = A ⇔ aᵢⱼ = aⱼᵢ'),
        '1 2;2 3',
        eq(r'A^{\mathsf T}=@(1 2;2 3)=A', 'Aᵀ = @(1 2;2 3) = A'),
        'Die Einträge oben rechts und unten links haben beide den Wert 2.'),
    'matrix_skew_symmetric': MatrixType(
        'Schiefsymmetrische Matrix',
        'Bei einer reellen schiefsymmetrischen Matrix haben die an der Hauptdiagonale gespiegelten Einträge entgegengesetzte Vorzeichen. Alle Diagonaleinträge sind null.',
        eq(r'A^{\mathsf T}=-A\quad\Longleftrightarrow\quad a_{ij}=-a_{ji}', 'Aᵀ = −A ⇔ aᵢⱼ = −aⱼᵢ'),
        '0 2;-2 0',
        eq(r'A^{\mathsf T}=@(0 -2;2 0)=-A', 'Aᵀ = @(0 -2;2 0) = −A'),
        'Die Einträge 2 und −2 tauschen die Plätze. Auf der Diagonale gilt aᵢᵢ = −aᵢᵢ und damit aᵢᵢ = 0.'),
    'matrix_hermitian': MatrixType(
        'Hermitesche Matrix',
        'Eine komplexe quadratische Matrix heißt hermitesch, wenn sie ihrer konjugiert transponierten Matrix entspricht. Ihre Diagonaleinträge sind reell.',
        eq(r'A^{\mathsf H}=\overline A^{\mathsf T}=A,\qquad a_{ij}=\overline{a_{ji}}',
           'Aᴴ = konjugiert(A)ᵀ = A,  aᵢⱼ = konjugiert(aⱼᵢ)'),
        '1 i;-i 2',
        eq(r'A^{\mathsf T}=@(1 -i;i 2),\quad A^{\mathsf H}=@(1 i;-i 2)=A',
           'Aᵀ = @(1 -i;i 2),  Aᴴ = @(1 i;-i 2) = A'),
        'Hier ist i die imaginäre Einheit. Durch das Konjugieren werden i und −i nach dem Transponieren wieder vertauscht.'),
    'matrix_skew_hermitian': MatrixType(
        'Schiefhermitesche Matrix',
        'Die konjugiert transponierte Matrix einer schiefhermiteschen Matrix ist ihr Negatives. Die Diagonaleinträge haben Realteil null.',
        eq(r'A^{\mathsf H}=-A,\qquad a_{ij}=-\overline{a_{ji}}',
           'Aᴴ = −A,  aᵢⱼ = −konjugiert(aⱼᵢ)'),
        '0 i;i 0',
        eq(r'A^{\mathsf H}=@(0 -i;-i 0)=-A', 'Aᴴ = @(0 -i;-i 0) = −A'),
        'Die Matrix ist bereits symmetrisch. Das komplexe Konjugieren ersetzt beide imaginären Einträge i durch −i.'),
    'matrix_orthogonal': MatrixType(
        'Orthogonale Matrix',
        'Eine reelle quadratische Matrix ist orthogonal, wenn ihre Spalten paarweise senkrecht aufeinander stehen und jeweils die Länge eins haben.',
        eq(r'A^{\mathsf T}A=I_n\quad\Longleftrightarrow\quad A^{-1}=A^{\mathsf T}',
           'AᵀA = Iₙ ⇔ A⁻¹ = Aᵀ'),
        '0 -1;1 0',
        eq(r'A^{\mathsf T}A=@(0 1;-1 0)@(0 -1;1 0)=@(1 0;0 1)',
           'AᵀA = @(0 1;-1 0) · @(0 -1;1 0) = @(1 0;0 1)'),
        'Diese Matrix dreht Vektoren in der Ebene um 90 Grad gegen den Uhrzeigersinn. Längen und Winkel bleiben erhalten.'),
    'matrix_unitary': MatrixType(
        'Unitäre Matrix',
        'Eine komplexe quadratische Matrix ist unitär, wenn ihre Spalten bezüglich des komplexen Skalarprodukts eine Orthonormalbasis bilden.',
        eq(r'A^{\mathsf H}A=I_n\quad\Longleftrightarrow\quad A^{-1}=A^{\mathsf H}',
           'AᴴA = Iₙ ⇔ A⁻¹ = Aᴴ'),
        'i 0;0 1',
        eq(r'A^{\mathsf H}A=@(-i 0;0 1)@(i 0;0 1)=@(1 0;0 1)',
           'AᴴA = @(-i 0;0 1) · @(i 0;0 1) = @(1 0;0 1)'),
        'Für die imaginäre Einheit gilt (−i) · i = −i² = 1. Das hochgestellte H bezeichnet die konjugierte Transposition.'),
    'matrix_normal': MatrixType(
        'Normale Matrix',
        'Eine komplexe quadratische Matrix heißt normal, wenn sie mit ihrer konjugiert transponierten Matrix vertauschbar ist.',
        eq(r'A^{\mathsf H}A=AA^{\mathsf H}', 'AᴴA = AAᴴ'),
        '2 0;0 i',
        eq(r'A^{\mathsf H}=@(2 0;0 -i),\quad A^{\mathsf H}A=AA^{\mathsf H}=@(4 0;0 1)',
           'Aᴴ = @(2 0;0 -i),  AᴴA = AAᴴ = @(4 0;0 1)'),
        'Beide Reihenfolgen ergeben dieselbe Matrix. Wegen des Eintrags 4 ist das Produkt keine Einheitsmatrix. Dieses Beispiel ist normal, aber nicht unitär.'),
    'matrix_invertible': MatrixType(
        'Invertierbare Matrix',
        'Eine quadratische Matrix ist invertierbar, wenn es eine Matrix gibt, die sowohl von links als auch von rechts mit ihr multipliziert die Einheitsmatrix ergibt.',
        eq(r'AA^{-1}=A^{-1}A=I_n,\qquad \det A\ne0', 'A · A⁻¹ = A⁻¹ · A = Iₙ,  det A ≠ 0'),
        '2 1;1 1',
        eq(r'\det A=2\cdot1-1\cdot1=1,\quad A^{-1}=@(1 -1;-1 2)',
           'det A = 2 · 1 − 1 · 1 = 1,  A⁻¹ = @(1 -1;-1 2)'),
        'Das Produkt der ersten Zeile von A mit den beiden Spalten der Inversen ergibt 1 und 0. Die zweite Zeile liefert 0 und 1.'),
    'matrix_singular': MatrixType(
        'Singuläre Matrix',
        'Eine singuläre Matrix ist eine quadratische Matrix ohne Inverse. Ihre Spalten sind linear abhängig.',
        eq(r'\det A=0\quad\Longleftrightarrow\quad\operatorname{rang}(A)<n',
           'det A = 0 ⇔ rang(A) < n bei einer n × n-Matrix'),
        '1 2;2 4',
        eq(r'\det A=1\cdot4-2\cdot2=0,\qquad A@(-2;1)=@(0;0)',
           'det A = 1 · 4 − 2 · 2 = 0,  A · @(-2;1) = @(0;0)'),
        'Die zweite Spalte ist das Doppelte der ersten. Der von null verschiedene Vektor (−2, 1) wird auf den Nullvektor abgebildet.'),
    'matrix_positive_definite': MatrixType(
        'Positiv definite Matrix',
        'Eine hermitesche Matrix heißt positiv definit, wenn ihre quadratische Form für jeden von null verschiedenen Vektor strikt positiv ist. Bei reellen symmetrischen Matrizen genügt die gewöhnliche Transposition.',
        eq(r'A^{\mathsf H}=A,\qquad x^{\mathsf H}Ax>0\quad\text{für alle }x\ne0',
           'Aᴴ = A und xᴴAx > 0 für alle x ≠ 0'),
        '2 0;0 3',
        eq(r'x^{\mathsf H}Ax=2|x_1|^2+3|x_2|^2>0\quad(x\ne0)',
           'xᴴAx = 2|x₁|² + 3|x₂|² > 0 für x ≠ 0'),
        'Mindestens eine Komponente eines von null verschiedenen Vektors hat ein positives Betragsquadrat. Für x = (1, 2) ergibt die Form 2 + 12 = 14.'),
    'matrix_positive_semidefinite': MatrixType(
        'Positiv semidefinite Matrix',
        'Eine hermitesche Matrix ist positiv semidefinit, wenn ihre quadratische Form für jeden Vektor nichtnegativ ist. Der Wert null ist auch bei einem von null verschiedenen Vektor zulässig.',
        eq(r'A^{\mathsf H}=A,\qquad x^{\mathsf H}Ax\ge0\quad\text{für alle }x',
           'Aᴴ = A und xᴴAx ≥ 0 für alle x'),
        '1 0;0 0',
        eq(r'x^{\mathsf H}Ax=|x_1|^2\ge0,\quad A@(0;1)=@(0;0)',
           'xᴴAx = |x₁|² ≥ 0,  A · @(0;1) = @(0;0)'),
        'Für x = (0, 1) verschwindet die quadratische Form. Deshalb ist dieses Beispiel positiv semidefinit und nicht positiv definit.'),
    'matrix_idempotent': MatrixType(
        'Idempotente Matrix',
        'Eine quadratische Matrix ist idempotent, wenn ihre zweite Anwendung am Ergebnis der ersten nichts mehr ändert.',
        eq(r'A^2=A\quad\Longrightarrow\quad A^k=A\quad(k=1,2,\ldots)',
           'A² = A ⇒ Aᵏ = A für ganze k ≥ 1'),
        '1 0;0 0',
        eq(r'A^2=@(1 0;0 0)@(1 0;0 0)=@(1 0;0 0)=A',
           'A² = @(1 0;0 0) · @(1 0;0 0) = @(1 0;0 0) = A'),
        'Die Matrix projiziert auf die x-Achse. Der Vektor (3, 5) wird zu (3, 0) und bleibt danach unverändert.'),
    'matrix_involutory': MatrixType(
        'Involutorische Matrix',
        'Eine quadratische Matrix ist involutorisch, wenn zweimalige Anwendung die ursprüngliche Eingabe wiederherstellt. Sie ist ihre eigene Inverse.',
        eq(r'A^2=I_n\quad\Longleftrightarrow\quad A^{-1}=A', 'A² = Iₙ ⇔ A⁻¹ = A'),
        '0 1;1 0',
        eq(r'A^2=@(0 1;1 0)@(0 1;1 0)=@(1 0;0 1)',
           'A² = @(0 1;1 0) · @(0 1;1 0) = @(1 0;0 1)'),
        'Die erste Anwendung vertauscht beide Koordinaten. Die zweite bringt sie wieder in die ursprüngliche Reihenfolge.'),
    'matrix_nilpotent': MatrixType(
        'Nilpotente Matrix',
        'Eine quadratische Matrix ist nilpotent, wenn eine positive ganzzahlige Potenz die Nullmatrix ergibt. Der kleinste solche Exponent heißt Nilpotenzindex.',
        eq(r'\exists\,k\ge1:\ A^k=O,\qquad k\in\mathbb N', 'Es gibt ein ganzes k ≥ 1 mit Aᵏ = O.'),
        '0 1 0;0 0 1;0 0 0',
        eq(r'A^2=@(0 0 1;0 0 0;0 0 0)\ne O,\qquad A^3=O',
           'A² = @(0 0 1;0 0 0;0 0 0) ≠ O,  A³ = O'),
        'Bei jeder Anwendung rücken die Komponenten eines Spaltenvektors um eine Position nach oben. Nach drei Anwendungen bleibt der Nullvektor. Der Nilpotenzindex ist 3.'),
    'matrix_permutation': MatrixType(
        'Permutationsmatrix',
        'Eine Permutationsmatrix ist quadratisch und enthält in jeder Zeile und jeder Spalte genau eine Eins. Die übrigen Einträge sind null.',
        eq(r'a_{ij}\in\{0,1\},\qquad\sum_{j=1}^n a_{ij}=1,\quad\sum_{i=1}^n a_{ij}=1',
           'aᵢⱼ ∈ {0, 1}, jede Zeilensumme und jede Spaltensumme ist 1'),
        '0 1 0;0 0 1;1 0 0',
        eq(r'A@(2;5;7)=@(5;7;2)', 'A · @(2;5;7) = @(5;7;2)'),
        'Die Eins in der ersten Zeile wählt die zweite Komponente aus. Die folgenden Zeilen wählen die dritte und die erste Komponente.'),
    'matrix_binary': MatrixType(
        'Binärmatrix',
        'Eine Binärmatrix enthält ausschließlich Nullen und Einsen. Ihre Form und die Anzahl der Einsen pro Zeile sind frei wählbar.',
        eq(r'A\in\{0,1\}^{m\times n}', 'A ∈ {0, 1}ᵐˣⁿ'),
        '1 0 1;0 1 1',
        eq(r'\sum_{i=1}^{2}\sum_{j=1}^{3}a_{ij}=1+0+1+0+1+1=4',
           'Summe aller Einträge = 1 + 0 + 1 + 0 + 1 + 1 = 4'),
        'Die gewöhnliche Summe der Einträge zählt die vier Einsen. Eine Binärmatrix kann zum Beispiel die belegten Felder eines Rasters markieren.'),
    'matrix_sparse': MatrixType(
        'Dünnbesetzte Matrix',
        'Bei einer dünnbesetzten Matrix sind nur wenige Einträge ungleich null. Die Besetzungsdichte ρ ist der Anteil dieser Einträge an allen Positionen.',
        eq(r'\rho=\frac{\operatorname{nnz}(A)}{mn},\qquad \rho\ll1',
           'ρ = nnz(A) / (m · n),  ρ ≪ 1'),
        '0 0 0 0 0;0 0 7 0 0;0 0 0 0 0;0 0 0 0 0',
        eq(r'\operatorname{nnz}(A)=1,\qquad \rho=\frac{1}{4\cdot5}=\frac1{20}=5\%',
           'nnz(A) = 1,  ρ = 1 / (4 · 5) = 1/20 = 5 %'),
        'Nur die 7 ist ungleich null. Bei großen Matrizen kann es Speicher sparen, nur solche Werte und ihre Positionen abzulegen. Eine feste allgemeine Prozentgrenze gibt es nicht.'),
    'matrix_dense': MatrixType(
        'Dichtbesetzte Matrix',
        'Bei einer dichtbesetzten Matrix ist ein großer Anteil der Einträge ungleich null. Die Zahl dieser Einträge wird mit nnz bezeichnet.',
        eq(r'\rho=\frac{\operatorname{nnz}(A)}{mn},\qquad 0\le\rho\le1',
           'ρ = nnz(A) / (m · n),  0 ≤ ρ ≤ 1'),
        '1 2 3;4 5 6;7 8 9',
        eq(r'\operatorname{nnz}(A)=9,\qquad \rho=\frac{9}{3\cdot3}=1=100\%',
           'nnz(A) = 9,  ρ = 9 / (3 · 3) = 1 = 100 %'),
        'Alle neun Einträge sind ungleich null. Auch mit einzelnen Nullen kann eine Matrix dichtbesetzt sein. Die Einordnung hängt von der Anwendung ab.'),
    'matrix_band': MatrixType(
        'Bandmatrix',
        'Bei einer Bandmatrix sind alle Einträge außerhalb eines Bandes entlang der Hauptdiagonale null. Die Zahlen p und q geben die untere und obere Bandbreite an.',
        eq(r'a_{ij}=0\quad\text{falls }i-j>p\ \text{oder }j-i>q',
           'aᵢⱼ = 0, falls i − j > p oder j − i > q'),
        '1 2 3 0 0;4 5 6 7 0;0 8 9 1 2;0 0 3 4 5;0 0 0 6 7',
        eq(r'p=1,\quad q=2,\qquad p+q+1=4', 'p = 1, q = 2,  p + q + 1 = 4'),
        'Das Band umfasst eine Diagonale unterhalb und zwei oberhalb der Hauptdiagonale. Zusammen mit der Hauptdiagonale sind das vier Diagonalen.'),
    'matrix_tridiagonal': MatrixType(
        'Tridiagonalmatrix',
        'Eine Tridiagonalmatrix ist eine quadratische Bandmatrix. Nur die Hauptdiagonale und ihre beiden unmittelbaren Nachbardiagonalen dürfen von null verschiedene Einträge haben.',
        eq(r'|i-j|>1\ \Longrightarrow\ a_{ij}=0', '|i − j| > 1 ⇒ aᵢⱼ = 0'),
        '2 -1 0 0;-1 2 -1 0;0 -1 2 -1;0 0 -1 2',
        eq(r'a_{13}=a_{14}=a_{24}=a_{31}=a_{41}=a_{42}=0',
           'a₁₃ = a₁₄ = a₂₄ = a₃₁ = a₄₁ = a₄₂ = 0'),
        'Die 2 steht auf der Hauptdiagonale, die −1 auf beiden Nachbardiagonalen. Alle weiter entfernten Positionen sind null.'),
    'matrix_toeplitz': MatrixType(
        'Toeplitz-Matrix',
        'Bei einer Toeplitz-Matrix sind die Einträge auf jeder zur Hauptdiagonale parallelen Diagonale konstant. Der Wert hängt nur von der Differenz der Indizes ab.',
        eq(r'a_{ij}=t_{i-j},\qquad a_{i+1,j+1}=a_{ij}', 'aᵢⱼ = t(i − j),  a(i+1,j+1) = aᵢⱼ'),
        '1 2 3;4 1 2;5 4 1',
        eq(r'a_{11}=a_{22}=a_{33}=1,\quad a_{12}=a_{23}=2,\quad a_{21}=a_{32}=4',
           'a₁₁ = a₂₂ = a₃₃ = 1,  a₁₂ = a₂₃ = 2,  a₂₁ = a₃₂ = 4'),
        'Geht man jeweils einen Schritt nach rechts und nach unten, bleibt die Differenz der Indizes und damit der Eintrag gleich.'),
    'matrix_hankel': MatrixType(
        'Hankel-Matrix',
        'In einer Hankel-Matrix sind die Einträge auf jeder Gegendiagonale konstant. Der Wert hängt nur von der Summe der Indizes ab.',
        eq(r'a_{ij}=h_{i+j},\qquad a_{i+1,j-1}=a_{ij}', 'aᵢⱼ = h(i + j),  a(i+1,j−1) = aᵢⱼ'),
        '1 2 3;2 3 4;3 4 5',
        eq(r'1+3=2+2=3+1=4,\qquad a_{13}=a_{22}=a_{31}=3',
           '1 + 3 = 2 + 2 = 3 + 1 = 4,  a₁₃ = a₂₂ = a₃₁ = 3'),
        'Auf der Gegendiagonale von rechts oben nach links unten haben die drei Indexpaarungen jeweils die Summe 4. Der zugehörige Matrixeintrag ist jeweils 3.'),
    'matrix_vandermonde': MatrixType(
        'Vandermonde-Matrix',
        'Jede Zeile enthält die aufsteigenden Potenzen eines Stützpunkts. Die erste Spalte besteht aus Einsen. Jede weitere Spalte erhöht den Exponenten um eins.',
        eq(r'a_{ij}=x_i^{\,j-1},\qquad 1\le i\le m,\quad 1\le j\le n',
           'aᵢⱼ = xᵢ hoch (j − 1) für i = 1,…,m und j = 1,…,n'),
        '1 1 1;1 2 4;1 3 9',
        eq(r'x_3=3,\qquad (3^0,3^1,3^2)=(1,3,9)',
           'x₃ = 3,  (3⁰, 3¹, 3²) = (1, 3, 9)'),
        'Die Stützpunkte sind 1, 2 und 3. Die Multiplikation mit dem Koeffizientenvektor eines quadratischen Polynoms liefert seine Werte an diesen drei Stellen.'),
    'matrix_block': MatrixType(
        'Blockmatrix',
        'Eine Blockmatrix ist in rechteckige Teilmatrizen unterteilt. Blöcke in derselben Blockzeile haben gleich viele Zeilen, Blöcke in derselben Blockspalte gleich viele Spalten.',
        eq(r'A=\begin{pmatrix}B&C\\D&E\end{pmatrix},\qquad A\binom{x}{y}=\binom{Bx+Cy}{Dx+Ey}',
           'A = [B C | D E] in zwei Blockzeilen,  A · (x, y)ᵀ = (Bx + Cy, Dx + Ey)ᵀ'),
        '1 2 0 0;3 4 0 0;0 0 5 6;0 0 7 8',
        eq(r'B=@(1 2;3 4),\quad E=@(5 6;7 8),\quad C=D=O_{2\times2}',
           'B = @(1 2;3 4),  E = @(5 6;7 8),  C = D = Nullmatrix der Größe 2 × 2'),
        'Die Trennlinien markieren vier Blöcke der Größe 2 × 2. Weil beide Blöcke außerhalb der Blockdiagonale null sind, lassen sich Bx und Ey getrennt berechnen.'),
    'matrix_stochastic': MatrixType(
        'Stochastische Matrix',
        'Hier gilt die zeilenstochastische Konvention. Alle Einträge sind nichtnegativ und jede Zeile beschreibt eine Wahrscheinlichkeitsverteilung mit Summe eins.',
        eq(r'a_{ij}\ge0,\qquad\sum_{j=1}^n a_{ij}=1\quad\text{für jede Zeile }i',
           'aᵢⱼ ≥ 0 und aᵢ₁ + … + aᵢₙ = 1 für jede Zeile i'),
        '0,7 0,3;0,2 0,8',
        eq(r'0{,}7+0{,}3=1,\qquad 0{,}2+0{,}8=1', '0,7 + 0,3 = 1,  0,2 + 0,8 = 1'),
        'Vom ersten Zustand aus bleibt man mit 70 % Wahrscheinlichkeit dort und wechselt mit 30 % in den zweiten Zustand. Die erste Spaltensumme beträgt 0,9.'),
    'matrix_doubly_stochastic': MatrixType(
        'Doppelt stochastische Matrix',
        'Eine doppelt stochastische Matrix ist quadratisch, hat nur nichtnegative Einträge und besitzt in jeder Zeile und jeder Spalte die Summe eins.',
        eq(r'a_{ij}\ge0,\quad\sum_{j=1}^n a_{ij}=1,\quad\sum_{i=1}^n a_{ij}=1',
           'aᵢⱼ ≥ 0, jede Zeilensumme und jede Spaltensumme ist 1'),
        '0,7 0,3;0,3 0,7',
        eq(r'A@(1;1)=@(1;1),\qquad A^{\mathsf T}@(1;1)=@(1;1)',
           'A · @(1;1) = @(1;1),  Aᵀ · @(1;1) = @(1;1)'),
        'Das erste Produkt prüft die Zeilensummen, das zweite die Spaltensummen. In beiden Richtungen addieren sich 0,7 und 0,3 zu eins.'),
    'matrix_circulant': MatrixType(
        'Zirkulante Matrix',
        'Bei einer zirkulanten Matrix entsteht jede weitere Zeile durch zyklisches Verschieben der vorherigen Zeile. Hier wird um eine Position nach rechts verschoben.',
        eq(r'a_{ij}=c_{(j-i)\bmod n},\qquad (c_0,\ldots,c_{n-1})=\text{erste Zeile}',
           'aᵢⱼ = c mit Index (j − i) modulo n, erste Zeile = (c₀, …, cₙ₋₁)'),
        '1 2 3;3 1 2;2 3 1',
        eq(r'a_{21}=c_{(1-2)\bmod 3}=c_2=3,\qquad a_{31}=c_1=2',
           'a₂₁ = c mit Index (1 − 2) modulo 3 = c₂ = 3,  a₃₁ = c₁ = 2'),
        'Der letzte Wert jeder Zeile rückt an den Anfang der nächsten. Nach drei Verschiebungen erhält man wieder die erste Zeile.')
}


def _example_tex(rows, block):
    cells = [' & '.join(v.replace(',', '{,}') for v in row) for row in rows]
    if block:
        return (r'A=\left(\begin{array}{cc|cc}' + r'\\'.join(cells[:2])
                + r'\\\hline ' + r'\\'.join(cells[2:]) + r'\end{array}\right)')
    return r'A=\begin{pmatrix}' + r'\\'.join(cells) + r'\end{pmatrix}'


def _example_table(rows, block):
    # Die erste Zelle enthält die Bezeichnung, die äußeren Ränder bilden Klammern.
    parts = ['<table align="center" cellspacing="0" cellpadding="6">']
    for i, row in enumerate(rows):
        parts.append('<tr>')
        if i == 0:
            parts.append(f'<td rowspan="{len(rows)}" valign="middle">A = </td>')
        for j, value in enumerate(row):
            borders = []
            if j == 0:
                borders.append('border-left:2px solid')
            if j == len(row) - 1:
                borders.append('border-right:2px solid')
            if block and i == 2:
                borders.append('border-top:1px solid')
            if block and j == 2:
                borders.append('border-left:1px solid')
            style = ';'.join(borders)
            parts.append(f'<td align="center" style="{style}">{escape(value.replace("-", "−"))}</td>')
        parts.append('</tr>')
    return ''.join(parts) + '</table>'


def _formula(expression, mathjax):
    contents = r'\[' + escape(expression.tex) + r'\]' if mathjax else escape(expression.text)
    return '<div class="equation" align="center">' + contents + '</div>'


def type_body(key, mathjax=False):
    item = TYPES[key]
    rows = item.rows
    block = key == 'matrix_block'
    example = (_formula(Equation(_example_tex(rows, block), ''), True)
               if mathjax else _example_table(rows, block))
    return (f'<h2>Definition</h2><p>{escape(item.definition)}</p>'
            '<h2>Mathematische Formel</h2>' + _formula(item.formula, mathjax)
            + f'<h2>Beispiel für das Format {len(rows)} × {len(rows[0])}</h2>'
            + example + '<h2>Prüfung am Beispiel</h2>' + _formula(item.check, mathjax)
            + f'<p>{escape(item.explanation)}</p>')


def type_html(key, dark, web=True):
    title = escape(TYPES[key].title)
    scripts = mathjax_head() if web else ''
    body = type_body(key, bool(scripts))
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
table {{ font-size:19px; margin:8px auto; }}
td {{ padding:6px 12px; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
