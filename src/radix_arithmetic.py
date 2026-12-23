"""Stage 826 – Schriftliches Rechnen in den Basen des Mathematik-Docks."""
from typing import NamedTuple

from number_arithmetic_fact import SYSTEMS, columns, digits, division, numeral, products, symbol


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: str
    plain: str
    question: str
    example: str
    result: str
    explanation: str


# Die Umkehrrechnung nimmt dieselben Werte wieder auf. Bei der Division
# kommt zum Produkt ein Rest hinzu. Alle Eingaben sind hier dezimal.
class Exercise(NamedTuple):
    a: int
    b: int
    multiplicand: int
    multiplier: int
    remainder: int


EXERCISES = {
    2: Exercise(13, 7, 11, 5, 2),
    3: Exercise(23, 8, 7, 5, 1),
    4: Exercise(47, 21, 11, 6, 3),
    5: Exercise(48, 14, 14, 7, 4),
    6: Exercise(65, 16, 17, 8, 5),
    7: Exercise(96, 25, 20, 10, 6),
    8: Exercise(0o657, 0o145, 0o27, 0o13, 0o5),
    9: Exercise(152, 28, 26, 13, 7),
    10: Exercise(687, 458, 37, 24, 11),
    12: Exercise(139, 31, 35, 15, 8),
    16: Exercise(0xAF, 0x7D, 0x2B, 0x13, 0xA),
    20: Exercise(399, 47, 59, 25, 12),
    60: Exercise(105, 35, 75, 62, 15),
}

OPERATIONS = {
    'radix_add': 'Addition',
    'radix_sub': 'Subtraktion',
    'radix_mul': 'Multiplikation',
    'radix_div': 'Division',
}
EXTRA = {
    'radix_add': ('calc_chain', 'calc_many', 'calc_add_point', 'calc_add_bases'),
    'radix_sub': ('calc_borrow', 'calc_negative', 'calc_sub_point', 'calc_complement'),
    'radix_mul': ('calc_partial', 'calc_mul_point', 'calc_mul_bases', 'calc_square'),
    'radix_div': ('calc_exact', 'calc_mod', 'calc_div_point', 'calc_period'),
    'radix_shift': ('calc_left', 'calc_right', 'calc_comma', 'calc_logical',
                    'calc_arithmetic', 'calc_shift_add'),
    'radix_hexadd': ('calc_hex_carry', 'calc_hex_sub', 'calc_hex_mul', 'calc_hex_div',
                     'calc_hex_offset', 'calc_hex_word'),
}
SUBTOPICS = {
    parent: (tuple(f'{parent}_base_{s.base}' for s in SYSTEMS)
             if parent in OPERATIONS else ()) + extra
    for parent, extra in EXTRA.items()
}


def _column_page(system, ex, subtract):
    base = system.base
    x, y = (ex.a + ex.b, ex.b) if subtract else (ex.a, ex.b)
    z = x-y if subtract else x+y
    lhs, rhs, output = (numeral(n, base) for n in (x, y, z))
    name, op, tex_op = ('Subtraktion', '−', '-') if subtract else ('Addition', '+', '+')
    rows = [('Stelle i', 'Rechnung (dezimal)', 'Ziffer', 'Ausleihe' if subtract else 'Übertrag')]
    for i, row in enumerate(columns(x, y, base, subtract)):
        rows.append((str(i), row.calculation, symbol(row.digit, base), str(row.carry)))
    if subtract:
        definition = (f'Bei der Subtraktion im {system.name} wird jede Ausleihe in der nächsten Spalte '
                      f'abgezogen. Ist die Differenz negativ, kommen {base} Einheiten hinzu. '
                      'Die Spalte links davon liefert dafür eine Einheit.')
        formula = (rf't_i=x_i-y_i-c_i,\quad c_{{i+1}}=\begin{{cases}}1&t_i<0\\0&t_i\ge0\end{{cases}},'
                   rf'\quad z_i=t_i+{base}c_{{i+1}}')
        plain = f'tᵢ = xᵢ − yᵢ − cᵢ,  cᵢ₊₁ = 1 bei tᵢ < 0, sonst 0,  zᵢ = tᵢ + {base} · cᵢ₊₁'
        proof = f'Addiert man zur Differenz {z} den abgezogenen Wert {y}, erhält man wieder {x}.'
    else:
        definition = (f'Bei der Addition im {system.name} werden gleichwertige Stellen zusammengezählt. '
                      f'Je {base} Einheiten ergeben eine Einheit der nächsten Stelle. Die übrig '
                      'bleibenden Einheiten bestimmen die Ergebnisziffer.')
        formula = (rf's_i=x_i+y_i+c_i,\quad z_i=s_i\bmod {base},'
                   rf'\quad c_{{i+1}}=\left\lfloor\frac{{s_i}}{{{base}}}\right\rfloor')
        plain = f'sᵢ = xᵢ + yᵢ + cᵢ,  zᵢ = sᵢ mod {base},  cᵢ₊₁ = ⌊sᵢ/{base}⌋'
        proof = f'Zieht man {y} von der Summe {z} ab, bleibt der erste Summand {x}.'
    page = Lesson(
        f'{name} im {system.name}', definition, formula, plain,
        f'Berechne {lhs[0]} {op} {rhs[0]}. Beginne rechts mit c₀ = 0. Die Tabelle zeigt zuerst die Einerstelle.',
        rf'{lhs[1]}{tex_op}{rhs[1]}={output[1]},\qquad {x}{tex_op}{y}={z}',
        f'{lhs[0]} {op} {rhs[0]} = {output[0]},  {x} {op} {y} = {z}',
        'Lies die Ziffern von unten nach oben. Führende Nullen entfallen. ' + proof)
    return page, tuple(rows)


def _product_page(system, ex):
    base = system.base
    x, y = ex.multiplicand, ex.multiplier
    lhs, rhs, output = (numeral(n, base) for n in (x, y, x*y))
    partials = []
    rows = [('Faktorstelle j', 'Ziffer', 'Produkt vor Verschiebung', 'Teilprodukt')]
    for shift, factor, _, partial in products(x, y, base):
        value = numeral(partial, base)
        partials.append(value)
        rows.append((str(shift), symbol(factor, base), numeral(x*factor, base)[0], value[0]))
    terms = ' + '.join(p[0] for p in partials)
    tex_terms = '+'.join(p[1] for p in partials)
    page = Lesson(
        f'Multiplikation im {system.name}',
        f'Im {system.name} gehört zur Ziffer an der Stelle j das Gewicht {base} hoch j. '
        'Multipliziere zuerst mit dem Ziffernwert und verschiebe das Teilprodukt um j Stellen nach links.',
        rf'y=\sum_j y_j\,{base}^j,\qquad xy=\sum_j(x y_j)\,{base}^j',
        f'y = Σ yⱼ · {base}ʲ,  x · y = Σ (x · yⱼ) · {base}ʲ',
        f'Berechne das Produkt aus {lhs[0]} und {rhs[0]}. Welche Teilprodukte liefert der zweite Faktor?',
        rf'\begin{{aligned}}{lhs[1]}\cdot {rhs[1]}&={tex_terms}\\&={output[1]}\end{{aligned}}',
        f'{lhs[0]} · {rhs[0]} = {terms} = {output[0]}',
        f'Für die Stelle 0 bleibt das Produkt unverändert. An der Stelle 1 wird es mit {base} '
        f'multipliziert. Die Dezimalprobe ergibt {x} · {y} = {x*y}.')
    return page, tuple(rows)


def _division_page(system, ex):
    base = system.base
    q, d, r = ex.multiplicand, ex.multiplier, ex.remainder
    x = q*d+r
    dividend, divisor, quotient, rest = (numeral(n, base) for n in (x, d, q, r))
    rows = [('Nächste Ziffer', 'Teildividend (dezimal)', 'Quotientenziffer', 'Rest (dezimal)')]
    for digit, row in zip(digits(x, base), division(x, d, base)):
        rows.append((symbol(digit, base), row.calculation, symbol(row.digit, base), str(row.carry)))
    page = Lesson(
        f'Division im {system.name}',
        f'Beim schriftlichen Teilen im {system.name} wird der Rest mit {base} multipliziert. '
        'Die nächste Ziffer kommt hinzu. Aus diesem Teildividenden entstehen eine Quotientenziffer und der nächste Rest.',
        rf't={base}r_{{\mathrm{{alt}}}}+a,\quad q_i=\lfloor t/d\rfloor,\quad r_{{\mathrm{{neu}}}}=t-q_i d,\quad 0\le r_{{\mathrm{{neu}}}}<d',
        f't = {base} · alter Rest + Ziffer a,  qᵢ = ⌊t/d⌋,  neuer Rest = t − qᵢ · d mit 0 ≤ Rest < d',
        f'Teile {dividend[0]} durch {divisor[0]}. Beginne links mit dem Rest null. Der Divisor d hat den Dezimalwert {d}.',
        rf'\begin{{aligned}}{dividend[1]}&={quotient[1]}\cdot {divisor[1]}+{rest[1]}\\{x}&={q}\cdot {d}+{r}\end{{aligned}}',
        f'{dividend[0]} = {quotient[0]} · {divisor[0]} + {rest[0]},  {x} = {q} · {d} + {r}',
        f'Lies die Quotientenziffern von oben nach unten und lass führende Nullen weg. '
        f'Der Quotient ist {quotient[0]}. Der Rest {rest[0]} ist kleiner als der Divisor {divisor[0]}.')
    return page, tuple(rows)


PAGES = {}
TABLES = {}
for _system in SYSTEMS:
    _base = _system.base
    _ex = EXERCISES[_base]
    for _parent, (_lesson, _rows) in (
            ('radix_add', _column_page(_system, _ex, False)),
            ('radix_sub', _column_page(_system, _ex, True)),
            ('radix_mul', _product_page(_system, _ex)),
            ('radix_div', _division_page(_system, _ex))):
        _key = f'{_parent}_base_{_base}'
        if _base == 60:
            _lesson = _lesson._replace(explanation=_lesson.explanation +
                                       ' Doppelpunkte trennen die Stellen mit den Werten 0 bis 59.')
        PAGES[_key], TABLES[_key] = _lesson, _rows


PAGES.update({
    'calc_chain': Lesson(
        'Übertrag über mehrere Stellen',
        'Sind alle Ziffern einer n-stelligen Zahl maximal, pflanzt sich beim Addieren von eins der Übertrag bis in eine neue Stelle fort.',
        r'\sum_{i=0}^{n-1}(b-1)b^i+1=(b^n-1)+1=b^n',
        'Σ(i = 0 bis n − 1) (b − 1) · bⁱ + 1 = (bⁿ − 1) + 1 = bⁿ',
        'Erhöhe die vierstellige Binärzahl 1111 um eins.',
        r'1111_2+1_2=10000_2,\qquad 15+1=16',
        '1111₂ + 1₂ = 10000₂,  15 + 1 = 16',
        'Jede Eins wird durch den Übertrag zur Null. Für das vollständige Ergebnis wird eine fünfte Stelle benötigt.'),
    'calc_many': Lesson(
        'Mehrere Summanden',
        'Bei mehr als zwei Summanden kann der Übertrag größer als eins sein. Er ist der ganzzahlige Quotient aus der gesamten Spaltensumme und der Basis.',
        r's_i=c_i+\sum_{j=1}^m d_{j,i},\quad c_{i+1}=\lfloor s_i/b\rfloor,\quad z_i=s_i\bmod b',
        'sᵢ = cᵢ + Summe der Spaltenziffern,  cᵢ₊₁ = ⌊sᵢ/b⌋,  zᵢ = sᵢ mod b',
        'Addiere im Binärsystem viermal die Zahl 11.',
        r'11_2+11_2+11_2+11_2=1100_2=12_{10}',
        '11₂ + 11₂ + 11₂ + 11₂ = 1100₂ = 12₁₀',
        'Die Einer ergeben 4, also Ziffer 0 und Übertrag 2. Die Zweier ergeben 4 + 2 = 6. Der neue Übertrag 3 entspricht den beiden führenden Einsen.'),
    'calc_add_point': Lesson(
        'Addition mit Nachkommastellen',
        'Richte die Kommas untereinander aus. Ergänze rechts Nullen, bis beide Zahlen gleich viele Nachkommastellen besitzen. Die Überträge laufen auch über die Kommagrenze hinweg.',
        r'\frac{X}{b^k}+\frac{Y}{b^k}=\frac{X+Y}{b^k}',
        'X/bᵏ + Y/bᵏ = (X + Y)/bᵏ',
        'Addiere 10,11₂ und 1,1₂. Rechne in Vierteln.',
        r'10{,}11_2+1{,}10_2=\frac{11+6}{4}=\frac{17}4=100{,}01_2',
        '10,11₂ + 1,10₂ = (11 + 6)/4 = 17/4 = 100,01₂',
        'Zwei Halbe ergeben einen Übertrag zur Einerstelle. Die Dezimalprobe lautet 2,75 + 1,5 = 4,25.'),
    'calc_add_bases': Lesson(
        'Addition mit verschiedenen Basen',
        'Vor dem spaltenweisen Addieren müssen die Stellen beider Zahlen dieselben Gewichte haben. Wandle beide Summanden in eine gemeinsame Basis um.',
        r'X+Y=\sum_i x_i b^i+\sum_j y_j c^j',
        'X + Y = Σ xᵢ · bⁱ + Σ yⱼ · cʲ',
        'Addiere 1011₂ und 17₈. Gib das Ergebnis hexadezimal an.',
        r'1011_2+17_8=11_{10}+15_{10}=26_{10}=\mathrm{1A}_{16}',
        '1011₂ + 17₈ = 11₁₀ + 15₁₀ = 26₁₀ = 1A₁₆',
        'Die Oktalzahl 17 steht für 8 + 7. Die Summe 26 enthält einen Sechzehner und zehn Einer. Für zehn steht die Ziffer A.'),

    'calc_borrow': Lesson(
        'Ausleihe über mehrere Nullen',
        'Bei einer Ausleihe über leere Stellen wird eine Einheit der nächsten besetzten Stelle schrittweise in kleinere Einheiten getauscht. Nach dem Weiterreichen bleibt an jeder Zwischenstelle die größte Ziffer zurück.',
        r'b^n-1=(b-1)\sum_{j=0}^{n-1}b^j',
        'bⁿ − 1 = (b − 1) · Σ(j = 0 bis n − 1) bʲ',
        'Ziehe im Oktalsystem eins von 1000 ab.',
        r'1000_8-1_8=777_8=7\cdot64+7\cdot8+7=511_{10}',
        '1000₈ − 1₈ = 777₈ = 7 · 64 + 7 · 8 + 7 = 511₁₀',
        'Ein Block zu 512 wird in acht Blöcke zu 64 getauscht. Einer davon liefert acht Achter. Ein Achter wird in acht Einer zerlegt, von denen sieben übrig bleiben.'),
    'calc_negative': Lesson(
        'Negative Differenzen',
        'Ist der Minuend kleiner als der Subtrahend, kann man die Beträge in umgekehrter Reihenfolge subtrahieren und das Ergebnis mit einem Minuszeichen versehen.',
        r'x-y=-(y-x),\qquad 0\le x<y',
        'x − y = −(y − x) für 0 ≤ x < y',
        'Berechne 101₂ − 1100₂ ohne feste Wortbreite.',
        r'101_2-1100_2=-(1100_2-0101_2)=-111_2=-7_{10}',
        '101₂ − 1100₂ = −(1100₂ − 0101₂) = −111₂ = −7₁₀',
        'Die Probe ergibt −7 + 12 = 5. Für die Speicherung als Zweierkomplement müsste man zusätzlich die Anzahl der Bits festlegen.'),
    'calc_sub_point': Lesson(
        'Subtraktion mit Nachkommastellen',
        'Beim Subtrahieren von Brüchen derselben Basis entspricht eine Einheit links vom Komma genau b Einheiten der ersten Nachkommastelle.',
        r'\frac{X}{b^k}-\frac{Y}{b^k}=\frac{X-Y}{b^k}',
        'X/bᵏ − Y/bᵏ = (X − Y)/bᵏ',
        'Ziehe 0,11₂ von 10₂ ab und stelle beide Zahlen mit zwei Nachkommastellen dar.',
        r'10{,}00_2-0{,}11_2=\frac{8-3}{4}=\frac54=1{,}01_2',
        '10,00₂ − 0,11₂ = (8 − 3)/4 = 5/4 = 1,01₂',
        'Aus acht Vierteln werden nach Abzug von drei Vierteln fünf Viertel. Das entspricht einem Ganzen und einem Viertel.'),
    'calc_complement': Lesson(
        'Subtraktion durch Zweierkomplement',
        'Bei n Bits lässt sich die Subtraktion durch Addition des Zweierkomplements des Subtrahenden ausführen. Für das Bitmuster behält man die unteren n Bits.',
        r'(x-y)\bmod 2^n=\bigl(x+(2^n-1-y)+1\bigr)\bmod 2^n',
        '(x − y) mod 2ⁿ = (x + (2ⁿ − 1 − y) + 1) mod 2ⁿ',
        'Berechne 6 − 3 mit vier Bits. Bilde zunächst das Zweierkomplement von 0011.',
        r'1100_2+1_2=1101_2,\qquad 0110_2+1101_2=1\,0011_2',
        '1100₂ + 1₂ = 1101₂,  0110₂ + 1101₂ = 1 0011₂',
        'Die vier unteren Bits 0011 ergeben 3. Das fünfte Bit ist der ausgehende Übertrag. Die vorzeichenbehaftete Differenz liegt im Bereich von −8 bis 7.'),

    'calc_partial': Lesson(
        'Teilprodukte mit Nullstellen',
        'Eine Null im Multiplikator liefert ein Teilprodukt vom Wert null. Die Stellen rechts und links davon behalten ihre ursprünglichen Gewichte.',
        r'x(d_2 b^2+0\cdot b+d_0)=xd_2 b^2+xd_0',
        'x · (d₂ · b² + 0 · b + d₀) = x · d₂ · b² + x · d₀',
        'Multipliziere 110₂ mit 101₂.',
        r'110_2\cdot101_2=11000_2+0_2+110_2=11110_2=30_{10}',
        '110₂ · 101₂ = 11000₂ + 0₂ + 110₂ = 11110₂ = 30₁₀',
        'Die linke Eins steht für vier. Das zugehörige Teilprodukt wird deshalb um zwei Stellen nach links verschoben. Die Probe ergibt 6 · 5 = 30.'),
    'calc_mul_point': Lesson(
        'Multiplikation mit Nachkommastellen',
        'Multipliziere zunächst die Ziffernfolgen ohne Komma. Die Anzahl der Nachkommastellen beider Faktoren wird für das ungekürzte Produkt addiert.',
        r'\frac X{b^m}\cdot\frac Y{b^n}=\frac{XY}{b^{m+n}}',
        'X/bᵐ · Y/bⁿ = (X · Y)/bᵐ⁺ⁿ',
        'Multipliziere 1,1₂ mit 0,11₂.',
        r'1{,}1_2\cdot0{,}11_2=\frac32\cdot\frac34=\frac98=1{,}001_2',
        '1,1₂ · 0,11₂ = 3/2 · 3/4 = 9/8 = 1,001₂',
        'Ohne Kommas ergibt 11₂ · 11₂ die Ziffernfolge 1001. Rechts vom Komma müssen insgesamt drei Stellen stehen.'),
    'calc_mul_bases': Lesson(
        'Multiplikation mit verschiedenen Basen',
        'Für das schriftliche Multiplizieren werden die beiden Faktoren in eine gemeinsame Basis übertragen. Den Wert des Produkts kann man danach in jeder gewünschten Basis darstellen.',
        r'XY=\left(\sum_i x_i b^i\right)\left(\sum_j y_j c^j\right)',
        'X · Y = (Σ xᵢ · bⁱ) · (Σ yⱼ · cʲ)',
        'Multipliziere 12₃ mit 11₄ und gib das Ergebnis im Fünfersystem an.',
        r'12_3\cdot11_4=(3+2)(4+1)=5\cdot5=25_{10}=100_5',
        '12₃ · 11₄ = (3 + 2)(4 + 1) = 5 · 5 = 25₁₀ = 100₅',
        'Beide Faktoren haben trotz verschiedener Ziffernfolgen den Wert 5. Im Fünfersystem ergibt sich direkt 10₅ · 10₅ = 100₅.'),
    'calc_square': Lesson(
        'Quadrieren nahe einer Basispotenz',
        'Liegt ein Faktor nahe einer Basispotenz, zerlegt man ihn zum Quadrieren in diese Potenz und eine kleine Differenz. Die zweite binomische Formel liefert die Teilprodukte.',
        r'(b^k-d)^2=b^{2k}-2db^k+d^2',
        '(bᵏ − d)² = b²ᵏ − 2 · d · bᵏ + d²',
        'Quadriere die Binärzahl 1111 mit der nächsthöheren Zweierpotenz.',
        r'(1111_2)^2=(16-1)^2=256-32+1=225_{10}=11100001_2',
        '(1111₂)² = (16 − 1)² = 256 − 32 + 1 = 225₁₀ = 11100001₂',
        'Das Ergebnis besteht aus 128 + 64 + 32 + 1. Diese vier gesetzten Bits ergeben zusammen 225.'),

    'calc_exact': Lesson(
        'Division ohne Rest',
        'Eine ganze Zahl ist durch eine positive ganze Zahl genau dann teilbar, wenn der Rest null ist. Durch Rückmultiplikation erhält man den ursprünglichen Dividenden.',
        r'd\mid x\iff x\bmod d=0\iff\exists q\in\mathbb Z:\ x=qd',
        'd teilt x ⇔ x mod d = 0 ⇔ x = q · d für eine ganze Zahl q',
        'Teile 110110₂ durch 110₂.',
        r'110110_2\div110_2=1001_2,\qquad 9\cdot6=54',
        '110110₂ ÷ 110₂ = 1001₂,  9 · 6 = 54',
        'Die Multiplikation 1001₂ · 110₂ ergibt wieder 110110₂. Durch null ist die Division nicht definiert.'),
    'calc_mod': Lesson(
        'Modulo und letzte Stellen',
        'Die letzten k Ziffern einer nichtnegativen Ganzzahl in Basis b geben den Rest bei Division durch b hoch k an. Bei Bedarf werden führende Nullen ergänzt.',
        r'x=q b^k+r,\quad 0\le r<b^k,\quad r=x\bmod b^k',
        'x = q · bᵏ + r,  0 ≤ r < bᵏ,  r = x mod bᵏ',
        'Bestimme den Rest von 110101₂ bei Division durch 1000₂.',
        r'110101_2=110_2\cdot1000_2+101_2,\qquad 53\bmod 8=5',
        '110101₂ = 110₂ · 1000₂ + 101₂,  53 mod 8 = 5',
        '8 ist die dritte Potenz von 2. Die letzten drei Bits 101 stellen daher den Rest 5 dar.'),
    'calc_div_point': Lesson(
        'Division mit Komma',
        'Verschiebt man das Komma in Dividend und Divisor gleich weit, bleibt der Quotient unverändert. So kann man einen gebrochenen Divisor in eine ganze Zahl verwandeln.',
        r'\frac xy=\frac{xb^k}{yb^k},\quad y\ne0',
        'x/y = (x · bᵏ)/(y · bᵏ) für y ≠ 0',
        'Teile 10,01₂ durch 1,1₂. Verschiebe beide Kommas um zwei Stellen nach rechts.',
        r'\frac{10{,}01_2}{1{,}1_2}=\frac{1001_2}{110_2}=\frac96=\frac32=1{,}1_2',
        '10,01₂ ÷ 1,1₂ = 1001₂ ÷ 110₂ = 9/6 = 3/2 = 1,1₂',
        'Aus 1,1₂ wird zunächst 1,10₂ und nach der Verschiebung 110₂. Die Probe ergibt 1,1₂ · 1,1₂ = 10,01₂.'),
    'calc_period': Lesson(
        'Nachkommastellen und wiederkehrende Reste',
        'Nach dem ganzzahligen Teil hängt man für jede weitere Nachkommastelle eine Null an den Rest. Sobald derselbe Rest wiederkehrt, wiederholt sich auch die folgende Ziffernfolge.',
        r'd_i=\lfloor b r_{i-1}/D\rfloor,\quad r_i=b r_{i-1}-d_i D,\quad D>0',
        'dᵢ = ⌊b · rᵢ₋₁ / D⌋,  rᵢ = b · rᵢ₋₁ − dᵢ · D für D > 0',
        'Teile 1₂ durch 101₂. Beginne mit dem Rest 1 und dem dezimalen Divisor D = 5.',
        r'\frac{1_2}{101_2}=0{,}\overline{0011}_{\,2}=\frac3{2^4-1}=\frac15',
        '1₂ ÷ 101₂ = 0,00110011…₂ = 3/(2⁴ − 1) = 1/5',
        'Die Reste lauten 2, 4, 3 und wieder 1. Der vierte Schritt führt zum Anfangszustand zurück. Die Periode enthält die vier Bits 0011.'),

    'calc_left': Lesson(
        'Linksverschiebung und Stellenbreite',
        'Eine Linksverschiebung um k Stellen multipliziert eine nichtnegative Ganzzahl mit der k-ten Basispotenz. Bei fester Breite n bleiben nur die unteren n Stellen erhalten.',
        r'y=xb^k,\qquad y_n=(xb^k)\bmod b^n',
        'y = x · bᵏ,  yₙ = (x · bᵏ) mod bⁿ',
        'Verschiebe 10110110₂ um eine Stelle nach links. Vergleiche das vollständige Ergebnis mit einem Byte.',
        r'10110110_2\cdot2=101101100_2,\qquad 364\bmod256=108=01101100_2',
        '10110110₂ · 2 = 101101100₂,  364 mod 256 = 108 = 01101100₂',
        'Die höchstwertige Eins verlässt das Byte. Sie hat im vollständigen Ergebnis das Gewicht 256. Die übrigen acht Bits ergeben 108.'),
    'calc_right': Lesson(
        'Rechtsverschiebung und Rest',
        'Entfernt man die letzten k Stellen einer nichtnegativen Ganzzahl, bleibt der ganzzahlige Quotient bei der Division durch die k-te Basispotenz.',
        r'q=\left\lfloor\frac{x}{b^k}\right\rfloor,\quad r=x-qb^k',
        'q = ⌊x/bᵏ⌋,  r = x − q · bᵏ',
        'Verschiebe 735₈ um eine Oktalstelle nach rechts.',
        r'735_8=73_8\cdot10_8+5_8,\qquad477=59\cdot8+5',
        '735₈ = 73₈ · 10₈ + 5₈,  477 = 59 · 8 + 5',
        'Die abgetrennte Oktalziffer 5 ist der Rest. Eine Oktalstelle entspricht drei Binärstellen.'),
    'calc_comma': Lesson(
        'Komma verschieben',
        'Die Multiplikation mit einer Basispotenz verschiebt das Komma nach rechts. Bei der Division verschiebt es sich nach links. Fehlende Stellen füllt man mit Nullen auf.',
        r'x b^k=\sum_i d_i b^{i+k},\qquad x/b^k=\sum_i d_i b^{i-k}',
        'x · bᵏ = Σ dᵢ · bⁱ⁺ᵏ,  x/bᵏ = Σ dᵢ · bⁱ⁻ᵏ',
        'Multipliziere 1,011₂ mit vier und teile denselben Ausgangswert durch vier.',
        r'1{,}011_2\cdot2^2=101{,}1_2,\qquad 1{,}011_2/2^2=0{,}01011_2',
        '1,011₂ · 2² = 101,1₂,  1,011₂ / 2² = 0,01011₂',
        'Der Ausgangswert ist 11/8. Die beiden Ergebnisse sind 11/2 und 11/32. Bei exakter Kommaverschiebung gehen keine Bits verloren.'),
    'calc_logical': Lesson(
        'Logische Rechtsverschiebung',
        'Beim logischen Rechtsschieben werden links Nullen eingefügt. Die Bitfolge wird als vorzeichenloser Wert U interpretiert.',
        r'U_{\mathrm{neu}}=\left\lfloor U/2^k\right\rfloor',
        'Neuer Wert = ⌊U/2ᵏ⌋',
        'Verschiebe das Byte 11110011 logisch um zwei Stellen nach rechts.',
        r'11110011_2\ \longrightarrow\ 00111100_2,\qquad\lfloor243/4\rfloor=60',
        '11110011₂ → 00111100₂,  ⌊243/4⌋ = 60',
        'Links stehen zwei neue Nullen. Die beiden entfernten Einsen entsprechen dem Rest 3.'),
    'calc_arithmetic': Lesson(
        'Arithmetische Rechtsverschiebung',
        'Beim arithmetischen Rechtsschieben einer Zweierkomplementzahl wird das Vorzeichenbit links wiederholt. Der Quotient wird auf die nächstkleinere oder gleiche ganze Zahl abgerundet.',
        r'S_{\mathrm{neu}}=\left\lfloor S/2^k\right\rfloor',
        'Neuer Wert = ⌊S/2ᵏ⌋',
        'Interpretiere 11110011 als Acht-Bit-Zweierkomplement und schiebe um zwei Stellen nach rechts.',
        r'11110011\ \longrightarrow\ 11111100,\qquad\lfloor-13/4\rfloor=-4',
        '11110011 → 11111100,  ⌊−13/4⌋ = −4',
        'Das Ausgangsbyte steht für 243 − 256 = −13. Links bleiben Einsen erhalten. Das Ergebnisbyte steht für 252 − 256 = −4. Abschneiden in Richtung null hätte −3 geliefert.'),
    'calc_shift_add': Lesson(
        'Multiplizieren durch Schieben und Addieren',
        'Jede gesetzte Stelle eines positiven Binärmultiplikators liefert eine um ihren Stellenindex verschobene Kopie des ersten Faktors. Ihre Summe ergibt das Produkt.',
        r'xy=\sum_{i:\,y_i=1}x\,2^i',
        'x · y = Summe aller x · 2ⁱ für gesetzte Bits yᵢ',
        'Berechne 13 · 10 durch Verschiebungen und eine Addition.',
        r'13\cdot10=13(2^3+2^1)=104+26=130=10000010_2',
        '13 · 10 = 13 · (2³ + 2¹) = 104 + 26 = 130 = 10000010₂',
        '10 hat die Binärdarstellung 1010. In Python ergibt (13 << 3) + (13 << 1) den Wert 130. Die Zwischenwerte benötigen ausreichend viele Bits.'),

    'calc_hex_carry': Lesson(
        'Übertrag ins nächste Byte',
        'Ein vorzeichenloses Byte umfasst zwei Hexadezimalstellen. Ab der Summe 100₁₆ entsteht ein Übertrag in das nächsthöhere Byte.',
        r'S=256c+L,\quad c=\lfloor S/256\rfloor,\quad L=S\bmod256',
        'S = 256 · c + L,  c = ⌊S/256⌋,  L = S mod 256',
        'Addiere die Bytes F8 und 2D.',
        r'\mathrm{F8}_{16}+\mathrm{2D}_{16}=125_{16}=256+37=293_{10}',
        'F8₁₆ + 2D₁₆ = 125₁₆ = 256 + 37 = 293₁₀',
        '8 + D ergibt 15₁₆. Die nächste Spalte liefert F + 2 + 1 = 12₁₆. Im Byte bleibt 25₁₆, der Übertrag ist 1.'),
    'calc_hex_sub': Lesson(
        'Ausleihe zwischen Hexadezimalstellen',
        'Reicht die untere Hexadezimalziffer für eine Subtraktion nicht aus, wird die nächsthöhere Stelle um eins vermindert. Die untere Ziffer gewinnt den Wert 16.',
        r'16H+L=16(H-1)+(L+16),\quad H\ge1',
        '16 · H + L = 16 · (H − 1) + (L + 16) für H ≥ 1',
        'Berechne 93₁₆ − 4E₁₆.',
        r'93_{16}-\mathrm{4E}_{16}=(8-4)\cdot16+(19-14)=69_{10}=45_{16}',
        '93₁₆ − 4E₁₆ = (8 − 4) · 16 + (19 − 14) = 69₁₀ = 45₁₆',
        'Aus 3 werden durch die Ausleihe 19 Einer. Nach dem Abziehen von E bleiben 5. Die obere Stelle ergibt 8 − 4 = 4.'),
    'calc_hex_mul': Lesson(
        'Hexadezimale Teilprodukte',
        'Bei einem zweistelligen hexadezimalen Faktor wird das Produkt mit der oberen Ziffer um eine Hexadezimalstelle nach links verschoben.',
        r'X(16H+L)=16(XH)+XL',
        'X · (16H + L) = 16 · (X · H) + X · L',
        'Multipliziere 1C₁₆ mit 12₁₆.',
        r'\mathrm{1C}_{16}\cdot12_{16}=\mathrm{1C0}_{16}+38_{16}=\mathrm{1F8}_{16}=504_{10}',
        '1C₁₆ · 12₁₆ = 1C0₁₆ + 38₁₆ = 1F8₁₆ = 504₁₀',
        'Die rechte 2 liefert 28 · 2 = 56. Die linke 1 steht für 16 und liefert 28 · 16 = 448.'),
    'calc_hex_div': Lesson(
        'Hexadezimale Division',
        'Für jede Quotientenziffer wird der bisherige Rest mit 16 multipliziert und die nächste Hexadezimalziffer addiert. Die größte passende Anzahl von Divisoren ist die neue Quotientenziffer.',
        r't=16r+a,\qquad q_i=\lfloor t/d\rfloor,\qquad r_{\mathrm{neu}}=t-q_i d',
        't = 16 · r + a,  qᵢ = ⌊t/d⌋,  neuer Rest = t − qᵢ · d',
        'Bestimme Quotient und Rest von 2AF₁₆ geteilt durch C₁₆.',
        r'\mathrm{2AF}_{16}=39_{16}\cdot\mathrm C_{16}+3_{16},\qquad687=57\cdot12+3',
        '2AF₁₆ = 39₁₆ · C₁₆ + 3₁₆,  687 = 57 · 12 + 3',
        '2A₁₆ hat den Wert 42. Nach dreimal 12 bleibt 6. Mit der nächsten Ziffer F entsteht 6 · 16 + 15 = 111. Das ergibt 9 mit Rest 3.'),
    'calc_hex_offset': Lesson(
        'Adressrechnung und Seitengrenzen',
        'Bei einer Seitengröße von 256 Bytes ist das obere Adressbyte die Seitennummer und das untere der Abstand zum Seitenanfang. Ein Übertrag aus dem unteren Byte erhöht die Seitennummer.',
        r'A=256P+L,\qquad P_{\mathrm{neu}}=P+\lfloor(L+d)/256\rfloor',
        'A = 256 · P + L,  neue Seite = P + ⌊(L + d)/256⌋',
        'Addiere zum Start des C64-Bildschirmspeichers $0400 den Abstand von 7 Zeilen zu 40 Zeichen und 12 weiteren Spalten.',
        r'7\cdot40+12=292=124_{16},\quad0400_{16}+0124_{16}=0524_{16}',
        '7 · 40 + 12 = 292 = 124₁₆,  0400₁₆ + 0124₁₆ = 0524₁₆',
        'Die Koordinaten beginnen bei null. Die Adresse liegt auf Seite $05 beim Abstand $24. Vom Beginn des Farbspeichers $D800 führt derselbe Abstand zur Adresse $D924.'),
    'calc_hex_word': Lesson(
        '16-Bit-Addition in zwei Bytes',
        'Bei der byteweisen Addition zweier 16-Bit-Wörter berechnet man zuerst die Summe der unteren Bytes. Deren Übertrag wird zu den oberen Bytes addiert.',
        r't=L_1+L_2,\quad L=t\bmod256,\quad H=(H_1+H_2+\lfloor t/256\rfloor)\bmod256',
        't = L₁ + L₂,  L = t mod 256,  H = (H₁ + H₂ + ⌊t/256⌋) mod 256',
        'Addiere $12F0 und $031B in zwei Schritten.',
        r'\mathrm{F0}_{16}+\mathrm{1B}_{16}=\mathrm{10B}_{16},\quad 12_{16}+03_{16}+1=16_{16}',
        'F0₁₆ + 1B₁₆ = 10B₁₆,  12₁₆ + 03₁₆ + 1 = 16₁₆',
        'Unten bleiben $0B und ein Übertrag. Das obere Byte wird dadurch $16. Zusammengesetzt ergibt sich $160B. Ohne den Übertrag erhielte man fälschlich $150B.'),
})


TABLES.update({
    'calc_chain': (
        ('Stelle', 'Summe', 'Ziffer', 'Übertrag'),
        ('0', '1 + 1 = 2', '0', '1'), ('1', '1 + 1 = 2', '0', '1'),
        ('2', '1 + 1 = 2', '0', '1'), ('3', '1 + 1 = 2', '0', '1'),
        ('4', '0 + 1 = 1', '1', '0')),
    'calc_many': (
        ('Stelle', 'Summe (dezimal)', 'Ziffer', 'Übertrag (dezimal)'),
        ('0', '1 + 1 + 1 + 1 = 4', '0', '2'),
        ('1', '1 + 1 + 1 + 1 + 2 = 6', '0', '3'),
        ('2', '3', '1', '1'), ('3', '1', '1', '0')),
    'calc_add_bases': (
        ('Wert', 'Binär', 'Oktal', 'Dezimal', 'Hexadezimal'),
        ('Erster Summand', '1011', '13', '11', 'B'),
        ('Zweiter Summand', '1111', '17', '15', 'F'),
        ('Summe', '11010', '32', '26', '1A')),
    'calc_period': (
        ('Schritt', 'Rest mal 2', 'Binärziffer', 'Neuer Rest'),
        ('1', '2', '0', '2'), ('2', '4', '0', '4'),
        ('3', '8', '1', '3'), ('4', '6', '1', '1')),
    'calc_partial': (
        ('Stelle', 'Ziffer', 'Teilprodukt in Basis 2'),
        ('0', '1', '00110'), ('1', '0', '00000'), ('2', '1', '11000')),
    'calc_shift_add': (
        ('Beitrag', 'Binär', 'Dezimal'),
        ('Um 3 Stellen verschoben', '01101000', '104'),
        ('Um 1 Stelle verschoben', '00011010', '26'),
        ('Summe', '10000010', '130')),
    'calc_hex_word': (
        ('Byte', 'Hexadezimale Rechnung', 'Speicherwert', 'Übertrag'),
        ('Unteres Byte', 'F0 + 1B = 10B', '0B', '1'),
        ('Oberes Byte', '12 + 03 + 1 = 16', '16', '0')),
})

# Bitgruppen für die bestehende SVG-Darstellung und den Textmodus.
BLOCKS = {
    'calc_complement': (('1', 'Bit 4'), ('0011', 'Ergebnis 3')),
    'calc_mod': (('110', 'Quotient 6'), ('101', 'Rest 5')),
    'calc_left': (('1', 'Bit 8'), ('01101100', 'Byte 108')),
    'calc_logical': (('00', 'Neu'), ('111100', 'Behalten')),
    'calc_arithmetic': (('11', 'Neu'), ('111100', 'Behalten')),
    'calc_right': (('111011', 'Quotient 59'), ('101', 'Rest 5')),
}
for _key, _groups in BLOCKS.items():
    TABLES[_key] = (('Bits', 'Bedeutung'), *_groups)

