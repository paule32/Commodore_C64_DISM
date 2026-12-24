"""Stage 827 – Umrechnung von Zahlen-Systemen im Mathematik-Dock."""
from number_arithmetic_fact import digits, numeral, symbol
from number_conversions_fact import SYSTEMS
from radix_arithmetic import Lesson


# Jede Zahl kommt in drei Rechenwegen vor. Die Vergleichstafel für 90
# und die interaktive Auswahl im Hauptknoten bleiben davon unabhängig.
BASES = {s.base: s.name for s in SYSTEMS if s.base != 10}
EXAMPLES = {
    2: (0b101101, 'Die Einsen stehen für 32, 8, 4 und 1.'),
    3: (65, 'Die Null an der Dreierstelle hält den Platz zwischen der 1 und der letzten 2 frei.'),
    4: (198, 'Die Ziffern 3, 0, 1, 2 entsprechen den Bitpaaren 11, 00, 01 und 10.'),
    5: (109, 'Die linke 4 zählt vier Gruppen zu 25, die rechte 4 zählt vier Einer.'),
    6: (185, 'Die mittlere Null bedeutet, dass keine Sechser hinzukommen.'),
    7: (251, 'Die letzte Ziffer 6 ist die größte Ziffer im Siebenersystem.'),
    8: (0o745, 'Als Bitgruppen ergeben die drei Oktalziffern 111, 100 und 101.'),
    9: (659, 'Die Neunerpotenz 81 trägt hier achtmal zum Wert bei.'),
    12: (int('A0B', 12), 'A steht für 10 und B für 11. Die mittlere Null belegt die Dutzenderstelle.'),
    16: (0xD020, 'D steht für 13. Die Adresse $D020 bezeichnet beim C64 das Register für die Rahmenfarbe.'),
    20: (int('1JA', 20), 'Die Ziffer J zählt 19 Zwanziger. A steht für zehn Einer.'),
    60: (4525, 'Die Doppelpunkte trennen Stellen von 0 bis 59. Als Zeitangabe sind das eine Stunde, 15 Minuten und 25 Sekunden.'),
}

# Hin- und Rückwege mit demselben Wert, beide Basen verschieden von zehn.
PAIRS = (
    (2, 3, 45), (4, 8, 198), (5, 7, 109),
    (6, 12, 185), (9, 16, 659), (20, 60, 4525),
)
ROUTES = {(a, b): x for u, v, x in PAIRS for a, b in ((u, v), (v, u))}

SUBTOPICS = {
    'radix_sum': tuple(f'conv_sum_{b}' for b in BASES) + ('conv_fraction', 'conv_invalid'),
    'radix_remainders': tuple(f'conv_rest_{b}' for b in BASES) + ('conv_zero', 'conv_exact_power'),
    'radix_horner': tuple(f'conv_horner_{b}' for b in BASES) + ('conv_horner_point', 'conv_horner_stream'),
    'radix_binary_hex': ('conv_2_16', 'conv_16_2', 'conv_hex_pad', 'conv_hex_point',
                         'conv_hex_byte', 'conv_hex_signed'),
    'radix_binary_oct': ('conv_2_8', 'conv_8_2', 'conv_oct_pad', 'conv_oct_point',
                         'conv_oct_byte', 'conv_oct_rights'),
    'radix_blocks': ('conv_8_16', 'conv_16_8', 'conv_twelve', 'conv_internal_zero',
                     'conv_regroup_point', 'conv_regroup_check'),
    'radix_between': tuple(f'conv_via_{u}_{v}' for u, v in ROUTES) + (
        'conv_direct', 'conv_mixed', 'conv_period', 'conv_round'),
}

PAGES = {}
TABLES = {}
BLOCKS = {}


def _weights(value, base):
    ds = digits(value, base)
    return [(d, len(ds)-1-i, base**(len(ds)-1-i)) for i, d in enumerate(ds)]


def _division(value, base):
    steps = []
    while value:
        q, r = divmod(value, base)
        steps.append((value, q, r, symbol(r, base)))
        value = q
    return steps


def _three_methods(b, name, x, note):
    raw, tex = numeral(x, b)
    decimal, dec_tex = numeral(x, 10)
    terms = _weights(x, b)
    expr = ' + '.join(f'{d} · {w}' for d, _, w in terms if d)
    expansion = expr.replace('·', r'\cdot')
    key = f'conv_sum_{b}'
    PAGES[key] = Lesson(
        f'{name} → Dezimalsystem',
        f'Im {name} zählt jede Stelle von rechts nach links das {b}-Fache der vorherigen Stelle. '
        'Multipliziere jeden Ziffernwert mit seinem Stellenwert und addiere die Beiträge.',
        rf'(d_n\ldots d_0)_{{{b}}}=\sum_{{i=0}}^n d_i\,{b}^i,\qquad 0\le d_i<{b}',
        f'(dₙ…d₀) zur Basis {b} = Σ(i = 0 bis n) dᵢ · {b}ⁱ mit 0 ≤ dᵢ < {b}',
        f'Welchen Dezimalwert hat {raw}? Beginne mit dem Exponenten 0 ganz rechts.',
        rf'\begin{{aligned}}{tex}&={expansion}\\&={dec_tex}\end{{aligned}}',
        f'{raw} = {expr} = {decimal}',
        note + ' Die Tabelle führt auch Stellen mit dem Beitrag null auf.')
    TABLES[key] = (('Zeichen', 'Wert', 'Exponent', 'Stellenwert', 'Beitrag'),
                   *((symbol(d, b), str(d), str(i), str(w), str(d*w)) for d, i, w in terms))

    steps = _division(x, b)
    key = f'conv_rest_{b}'
    first_q, first_r = steps[0][1:3]
    PAGES[key] = Lesson(
        f'Dezimalsystem → {name}',
        f'Bei der Umrechnung einer positiven ganzen Zahl ins {name} teilt man fortlaufend '
        f'durch {b}. Der Rest liefert die nächste Ziffer von rechts. Der Quotient wird der neue Dividend.',
        rf'n_i={b}\,n_{{i+1}}+r_i,\qquad 0\le r_i<{b},\quad n_0={x}',
        f'nᵢ = {b} · nᵢ₊₁ + rᵢ,  0 ≤ rᵢ < {b},  n₀ = {x}',
        f'Wie lautet die Darstellung von {decimal} zur Basis {b}? Dividiere, bis der Quotient null ist.',
        rf'\begin{{aligned}}{x}&={b}\cdot {first_q}+{first_r}\\{dec_tex}&={tex}\end{{aligned}}',
        f'{x} = {b} · {first_q} + {first_r},  {decimal} = {raw}',
        f'Lies die letzte Spalte von unten nach oben. Der erste Rest {first_r} gehört an die '
        f'Einerstelle. {note}')
    TABLES[key] = (('Dividend', 'Divisor', 'Quotient', 'Rest', 'Ziffer ↑'),
                   *((str(v), str(b), str(q), str(r), s) for v, q, r, s in steps))

    key = f'conv_horner_{b}'
    rows = [('Zeichen', 'Alter Wert', 'Rechnung in Basis 10', 'Neuer Wert')]
    values = []
    v = 0
    for d, _, _ in terms:
        new = b*v+d
        rows.append((symbol(d, b), str(v), f'{v} · {b} + {d}', str(new)))
        v = new
        values.append(v)
    chain = r'\to '.join(map(str, [0, *values]))
    PAGES[key] = Lesson(
        f'Horner-Schema im {name}',
        f'Lies die Ziffern von links nach rechts. Das Anhängen einer Ziffer im {name} '
        f'multipliziert den bisherigen Wert mit {b} und addiert den neuen Ziffernwert.',
        rf'v_0=0,\qquad v_{{j+1}}={b}v_j+d_j,\qquad j=0,\ldots,{len(terms)-1}',
        f'v₀ = 0,  vⱼ₊₁ = {b} · vⱼ + dⱼ für j von 0 bis {len(terms)-1}',
        f'Werte {raw} aus. Dabei ist d₀ der Wert des ersten Zeichens von links.',
        rf'\begin{{aligned}}v&:\ {chain}\\{tex}&={dec_tex}\end{{aligned}}',
        ' → '.join(map(str, [0, *values])) + f',  {raw} = {decimal}',
        f'Der letzte Schritt liefert {values[-2]} · {b} + {terms[-1][0]} = {x}. '
        'Auch für eine Null wird der bisherige Wert mit der Basis multipliziert. ' + note)
    TABLES[key] = tuple(rows)


def _between(source, target, x):
    key = f'conv_via_{source}_{target}'
    src, s = numeral(x, source)
    dst, t = numeral(x, target)
    terms = _weights(x, source)
    contributions = ' + '.join(f'{d} · {w}' for d, _, w in terms)
    tex_sum = contributions.replace('·', r'\cdot')
    steps = _division(x, target)
    sep = ':' if target == 60 else ''
    result = sep.join(row[-1] for row in reversed(steps))
    PAGES[key] = Lesson(
        f'{BASES[source]} → {BASES[target]}',
        f'Beim Basiswechsel bleibt der Zahlenwert erhalten. Ermittle ihn zuerst mit den Potenzen '
        f'von {source}. Teile ihn danach wiederholt durch {target}, um die Zielziffern zu finden.',
        rf'\sum_i d_i\,{source}^i=\sum_j e_j\,{target}^j,\quad 0\le d_i<{source},\quad 0\le e_j<{target}',
        f'Σ dᵢ · {source}ⁱ = Σ eⱼ · {target}ʲ mit 0 ≤ dᵢ < {source} und 0 ≤ eⱼ < {target}',
        f'Wandle {src} in die Basis {target} um. Die Tabelle zeigt den zweiten Schritt.',
        rf'\begin{{aligned}}{s}&={tex_sum}\\&={x}_{{10}}={t}\end{{aligned}}',
        f'{src} = {contributions} = {x}₁₀ = {dst}',
        f'Von unten nach oben gelesen ergeben die Zielziffern {result}. '
        f'Für die Rückprobe ergibt die Stellenwertsumme in Basis {target} wieder {x}.'
        + (' Die Doppelpunkte trennen die Stellen der Basis 60.' if 60 in (source, target) else ''))
    TABLES[key] = (('Dividend', 'Divisor', 'Quotient', 'Rest', 'Zielziffer ↑'),
                   *((str(v), str(target), str(q), str(r), c) for v, q, r, c in steps))


for _b, _name in BASES.items():
    _three_methods(_b, _name, *EXAMPLES[_b])
for (_from, _to), _value in ROUTES.items():
    _between(_from, _to, _value)


PAGES.update({
    'conv_fraction': Lesson(
        'Nachkommastellen auswerten',
        'Die erste Stelle rechts vom Komma hat das Gewicht 1/b. Für jede weitere Stelle wird erneut durch die Basis b geteilt.',
        r'(d_0{,}d_{-1}\ldots d_{-m})_b=d_0+\sum_{k=1}^m\frac{d_{-k}}{b^k}',
        '(d₀,d₋₁…d₋ₘ)ᵦ = d₀ + Σ(k = 1 bis m) d₋ₖ / bᵏ',
        'Wandle die Oktalzahl 3,24 ins Dezimalsystem um.',
        r'3{,}24_8=3+\frac{2}{8}+\frac{4}{64}=3+\frac5{16}=3{,}3125_{10}',
        '3,24₈ = 3 + 2/8 + 4/64 = 3 + 5/16 = 3,3125₁₀',
        'Die 2 trägt ein Viertel bei und die 4 ein Sechzehntel. Der Index 8 bestimmt auch die Gewichte der Nachkommastellen.'),
    'conv_invalid': Lesson(
        'Ziffern vor der Umrechnung prüfen',
        'Jeder Ziffernwert muss ganzzahlig, nichtnegativ und kleiner als die Basis sein. Bei einer unzulässigen Ziffer ist die Eingabe in dieser Basis ungültig.',
        r'd_i\in\{0,\ldots,b-1\},\qquad b_{\min}=\max(2,1+\max_i d_i)',
        'dᵢ ∈ {0, …, b − 1},  kleinste Basis = max(2, 1 + größter Ziffernwert)',
        'Kann die Ziffernfolge 1A5 eine Dezimalzahl sein? Welchen Wert hätte sie zur kleinsten zulässigen Basis?',
        r'\mathrm A=10,\quad b_{\min}=11,\quad\mathrm{1A5}_{11}=121+110+5=236_{10}',
        'A = 10,  kleinste Basis = 11,  1A5₁₁ = 121 + 110 + 5 = 236₁₀',
        'Die Basis 10 erlaubt nur die Ziffern 0 bis 9. Die Ziffer A mit Wert 10 darf erstmals in Basis 11 auftreten.'),
    'conv_zero': Lesson(
        'Null und führende Nullen',
        'Für den Eingabewert null ist die Ausgabe eine einzelne Null. Für ein Feld fester Breite dürfen vor einer vorzeichenlosen Zahl führende Nullen ergänzt werden.',
        r'0=\sum_{i=0}^{k-1}0\cdot b^i,\qquad k\ge1',
        '0 = Σ(i = 0 bis k − 1) 0 · bⁱ für k ≥ 1',
        'Wie lauten 0 und 5 als vorzeichenlose Binärzahlen mit acht Stellen?',
        r'0_{10}=00000000_2,\qquad 5_{10}=00000101_2',
        '0₁₀ = 00000000₂,  5₁₀ = 00000101₂',
        'Ein Umrechnungsprogramm muss für null eine Ziffer ausgeben, auch wenn die Divisionsschleife kein einziges Mal läuft.'),
    'conv_exact_power': Lesson(
        'Nullreste und Basispotenzen',
        'Die k-te Potenz der Zielbasis wird durch eine Eins und k Nullen dargestellt. Ein Rest von null ist eine vollständige Ziffer. Erst der Quotient null beendet den Vorgang.',
        r'b^k=(1\underbrace{00\ldots0}_{k\ \text{Nullen}})_b,\qquad k\ge1',
        'bᵏ = eine 1 gefolgt von k Nullen in Basis b für k ≥ 1',
        'Wandle 4096 durch Restdivision in Basis 16 um.',
        r'4096=16^3,\qquad4096_{10}=1000_{16}',
        '4096 = 16³,  4096₁₀ = 1000₁₆',
        'Die ersten drei Reste sind null. Der vierte Rest ist 1. Erst dann erreicht der Quotient null.'),
    'conv_horner_point': Lesson(
        'Horner-Schema mit Komma',
        'Für eine endliche Darstellung mit k Nachkommastellen wertet man zunächst die Ziffernfolge ohne Komma aus. Anschließend teilt man den erhaltenen Wert durch die k-te Potenz der Ausgangsbasis.',
        r'v_{j+1}=bv_j+d_j,\quad v_0=0,\quad x=\frac{v_n}{b^k}',
        'vⱼ₊₁ = b · vⱼ + dⱼ,  v₀ = 0,  x = vₙ / bᵏ',
        'Berechne den Wert von 2,A8₁₆ mit n = 3 Ziffern und k = 2 Nachkommastellen.',
        r'2{,}\mathrm{A8}_{16}=\frac{(2\cdot16+10)\cdot16+8}{16^2}=\frac{680}{256}=2{,}65625_{10}',
        '2,A8₁₆ = ((2 · 16 + 10) · 16 + 8)/16² = 680/256 = 2,65625₁₀',
        'Die Zwischenergebnisse sind 2, 42 und 680. Zwei Stellen nach dem Komma bedeuten eine Division durch 256.'),
    'conv_horner_stream': Lesson(
        'Ziffern blockweise einlesen',
        'Bei einem Block aus k Ziffern rückt der bisherige Wert um k Stellen nach links. Danach wird der Wert des neuen Blocks addiert.',
        r'v_{\mathrm{neu}}=v_{\mathrm{alt}}b^k+w,\qquad 0\le w<b^k',
        'Neuer Wert = alter Wert · bᵏ + Blockwert w mit 0 ≤ w < bᵏ',
        'Lies die Hexadezimalzahl 1203 in den Blöcken 12 und 03 von links nach rechts ein.',
        r'1203_{16}=12_{16}\cdot16^2+03_{16}=18\cdot256+3=4611_{10}',
        '1203₁₆ = 12₁₆ · 16² + 03₁₆ = 18 · 256 + 3 = 4611₁₀',
        '03 enthält zwei Stellen. Die Null trägt selbst nichts zur Summe bei, bestimmt aber die Verschiebung des ersten Blocks mit.'),


    'conv_2_16': Lesson(
        'Binär → Hexadezimal',
        'Eine Hexadezimalziffer ersetzt genau vier Bits. Teile die Binärzahl von rechts in Vierergruppen und lies jede Gruppe als Zahl von 0 bis 15.',
        r'h=8d_3+4d_2+2d_1+d_0,\qquad d_i\in\{0,1\}',
        'h = 8d₃ + 4d₂ + 2d₁ + d₀ mit dᵢ ∈ {0, 1}',
        'Schreibe 10111100₂ hexadezimal.',
        r'(1011\,1100)_2=\mathrm{BC}_{16},\qquad 11\cdot16+12=188_{10}',
        '1011 1100₂ = BC₁₆,  11 · 16 + 12 = 188₁₀',
        'Die linke Gruppe hat den Wert 8 + 2 + 1 = 11 und wird zu B. Die rechte Gruppe hat den Wert 8 + 4 = 12 und wird zu C.'),
    'conv_16_2': Lesson(
        'Hexadezimal → Binär',
        'Für jede Hexadezimalziffer werden vier Binärstellen ausgegeben. Ein Block behält seine vier Stellen, auch wenn sein Wert kleiner als acht ist.',
        r'd_i=\lfloor h/2^i\rfloor\bmod2,\qquad i=3,2,1,0',
        'dᵢ = ⌊h/2ⁱ⌋ mod 2 für i = 3, 2, 1, 0',
        'Gib die Hexadezimalzahl A07 als zwölf Bits aus.',
        r'\mathrm{A07}_{16}=(1010\,0000\,0111)_2=2567_{10}',
        'A07₁₆ = (1010 0000 0111)₂ = 2567₁₀',
        'Die mittlere Null belegt vier Bits. Lässt man diesen Block aus, erhält man A7₁₆ und damit nur 167.'),
    'conv_hex_pad': Lesson(
        'Unvollständige Vierergruppen',
        'Fehlen links Bits für eine volle Vierergruppe, ergänze dort Nullen. Bei n Bits ergibt sich die Anzahl der fehlenden Bits aus dem Rest modulo vier.',
        r'p=(-n)\bmod4,\qquad n+p=4\lceil n/4\rceil',
        'p = (−n) mod 4,  n + p = 4 · ⌈n/4⌉',
        'Wie wird die sechsstellige Binärzahl 101101₂ in zwei Hexadezimalziffern geschrieben?',
        r'101101_2=(0010\,1101)_2=\mathrm{2D}_{16}=45_{10}',
        '101101₂ = (0010 1101)₂ = 2D₁₆ = 45₁₀',
        'Zwei führende Nullen vervollständigen den linken Block. Zwei rechts angehängte Nullen würden den Wert vervierfachen.'),
    'conv_hex_point': Lesson(
        'Vierergruppen am Komma',
        'Beginne die Blockbildung am Komma. Gruppiere den ganzzahligen Anteil nach links und die Nachkommastellen nach rechts. Fehlende Bits werden an den äußeren Enden ergänzt.',
        r'2^{4j}=16^j,\qquad 2^{-4j}=16^{-j}',
        '2⁴ʲ = 16ʲ,  2⁻⁴ʲ = 16⁻ʲ',
        'Schreibe 101,10111₂ hexadezimal.',
        r'101{,}10111_2=(0101{,}1011\,1000)_2=5{,}\mathrm{B8}_{16}',
        '101,10111₂ = (0101,1011 1000)₂ = 5,B8₁₆',
        'Die Blöcke nach dem Komma ergeben B und 8. Die Probe 5 + 11/16 + 8/256 liefert 5,71875.'),
    'conv_hex_byte': Lesson(
        'Bytes und führende Nullen',
        'Ein Byte wird mit zwei Hexadezimalziffern dargestellt. Hat der Wert weniger Stellen, ergänzt man für die vereinbarte Breite führende Nullen.',
        r'8k\ \text{Bits}=2k\ \text{Hexadezimalstellen},\qquad 0\le x<256^k',
        '8k Bits entsprechen 2k Hexadezimalstellen für 0 ≤ x < 256ᵏ',
        'Schreibe die C64-Bildschirmadresse $0400 als 16-Bit-Zahl mit dem höchstwertigen Bit links.',
        r'0400_{16}=(0000\,0100\,0000\,0000)_2=1024_{10}',
        '0400₁₆ = (0000 0100 0000 0000)₂ = 1024₁₀',
        'Die Adresse hat vier Hexadezimalstellen. Nur das Bit mit Gewicht 2¹⁰ ist gesetzt. Die Reihenfolge bei der Speicherung der beiden Bytes ist eine eigene Frage.'),
    'conv_hex_signed': Lesson(
        'Negative Zahlen im Zweierkomplement',
        'Für eine negative Zahl innerhalb des darstellbaren Bereichs erhält man den vorzeichenlosen Musterwert durch Addition von 2ⁿ. Diesen Wert kann man anschließend hexadezimal schreiben.',
        r'U=2^n+x,\qquad -2^{n-1}\le x<0',
        'U = 2ⁿ + x für −2ⁿ⁻¹ ≤ x < 0',
        'Stelle −37 im Acht-Bit-Zweierkomplement als Hexadezimalzahl dar.',
        r'U=256-37=219_{10}=11011011_2=\mathrm{DB}_{16}',
        'U = 256 − 37 = 219₁₀ = 11011011₂ = DB₁₆',
        'Die Rückprobe lautet 219 − 256 = −37. Das Minuszeichen vor einem Betrag und ein Zweierkomplementmuster sind verschiedene Schreibweisen.'),

    'conv_2_8': Lesson(
        'Binär → Oktal',
        'Für das Oktalsystem werden die Binärstellen vom rechten Ende her in Dreiergruppen zerlegt. Jede Gruppe liefert eine Ziffer zwischen 0 und 7.',
        r'o=4d_2+2d_1+d_0,\qquad d_i\in\{0,1\}',
        'o = 4d₂ + 2d₁ + d₀ mit dᵢ ∈ {0, 1}',
        'Wandle 110101001₂ in die Basis 8 um.',
        r'(110\,101\,001)_2=651_8=6\cdot64+5\cdot8+1=425_{10}',
        '(110 101 001)₂ = 651₈ = 6 · 64 + 5 · 8 + 1 = 425₁₀',
        '110 liefert 4 + 2 = 6, 101 liefert 4 + 1 = 5 und 001 liefert 1.'),
    'conv_8_2': Lesson(
        'Oktal → Binär',
        'Ersetze jede Oktalziffer durch ihre dreistellige Binärdarstellung. Hänge die Blöcke in der ursprünglichen Reihenfolge aneinander.',
        r'd_i=\lfloor o/2^i\rfloor\bmod2,\qquad i=2,1,0',
        'dᵢ = ⌊o/2ⁱ⌋ mod 2 für i = 2, 1, 0',
        'Übertrage 407₈ in neun Binärstellen.',
        r'407_8=(100\,000\,111)_2=263_{10}',
        '407₈ = (100 000 111)₂ = 263₁₀',
        'Der mittlere Block 000 hält die Achterstelle frei. Links trägt die 4 genau 4 · 64 = 256 bei.'),
    'conv_oct_pad': Lesson(
        'Unvollständige Dreiergruppen',
        'Die linke Dreiergruppe einer vorzeichenlosen Binärzahl darf mit einer oder zwei führenden Nullen vervollständigt werden.',
        r'p=(-n)\bmod 3,\qquad n+p=3\lceil n/3\rceil',
        'p = (−n) mod 3,  n + p = 3 · ⌈n/3⌉',
        'Wandle 1010110₂ mit sieben Bits in die Basis 8 um.',
        r'1010110_2=(001\,010\,110)_2=126_8=86_{10}',
        '1010110₂ = (001 010 110)₂ = 126₈ = 86₁₀',
        'Die beiden zusätzlichen Nullen stehen vor dem ersten Bit. Die Probe ergibt 64 + 16 + 6 = 86.'),
    'conv_oct_point': Lesson(
        'Dreiergruppen am Komma',
        'Bei einer Binärzahl mit Nachkommastellen bildet man auf beiden Seiten des Kommas getrennte Dreiergruppen. Rechts ergänzte Nachkommanullen ändern den Bruchwert nicht.',
        r'2^{-3j}=8^{-j},\qquad j=1,2,\ldots',
        '2⁻³ʲ = 8⁻ʲ für j = 1, 2, …',
        'Wandle 11,1011₂ in eine Oktalzahl um.',
        r'11{,}1011_2=(011{,}101\,100)_2=3{,}54_8',
        '11,1011₂ = (011,101 100)₂ = 3,54₈',
        'Hinter der letzten Eins kommen zwei Nullen hinzu. Damit erhält man 3 + 5/8 + 4/64 = 3,6875.'),
    'conv_oct_byte': Lesson(
        'Ein Byte in Oktalschreibweise',
        'Für acht Bits sind drei Oktalziffern nötig. Im ersten Block stehen nur zwei Nutzbits. Deshalb kann die erste Ziffer höchstens 3 sein.',
        r'0\le U\le2^8-1=3\cdot8^2+7\cdot8+7',
        '0 ≤ U ≤ 2⁸ − 1 = 3 · 8² + 7 · 8 + 7',
        'Welche Oktalzahl entspricht dem größten vorzeichenlosen Byte?',
        r'11111111_2=(011\,111\,111)_2=377_8=255_{10}',
        '11111111₂ = (011 111 111)₂ = 377₈ = 255₁₀',
        'Die folgende Oktalzahl 400₈ hat den Wert 256. Sie benötigt bereits neun Bits.'),
    'conv_oct_rights': Lesson(
        'Oktale Bitmasken',
        'Eine Oktalziffer kann drei unabhängige Schalter codieren. Im einfachen Dateirechtemodell stehen die Gewichte 4, 2 und 1 für Lesen, Schreiben und Ausführen.',
        r'o=4r+2w+x,\qquad r,w,x\in\{0,1\}',
        'o = 4r + 2w + x mit r, w, x ∈ {0, 1}',
        'Welche neun Bits stehen für die Oktalzahl 754 mit den Gruppen Eigentümer, Gruppe und andere?',
        r'754_8=(111\,101\,100)_2',
        '754₈ = (111 101 100)₂',
        '7 setzt alle drei Bits, 5 setzt das Lese- und das Ausführungsbit und 4 setzt nur das Lesebit.'),

    'conv_8_16': Lesson(
        'Oktal → Hexadezimal',
        'Schreibe jede Oktalziffer als drei Bits und teile die vollständige Bitfolge anschließend von rechts in Vierergruppen. Die Gruppengrenzen dürfen sich dabei verschieben.',
        r'8^4=2^{12}=16^3',
        '8⁴ = 2¹² = 16³',
        'Wandle 5724₈ ohne Dezimalwert in die Basis 16 um.',
        r'5724_8=(101\,111\,010\,100)_2=(1011\,1101\,0100)_2=\mathrm{BD4}_{16}',
        '5724₈ = (101 111 010 100)₂ = (1011 1101 0100)₂ = BD4₁₆',
        'Die neuen Blöcke haben die Werte 11, 13 und 4. Für 11 und 13 schreibt man B und D.'),
    'conv_16_8': Lesson(
        'Hexadezimal → Oktal',
        'Schreibe jede Hexadezimalziffer in vier Bits. Fasse anschließend je drei Bits zu einer Oktalziffer zusammen. Beginne für eine Ganzzahl rechts.',
        r'16^3=2^{12}=8^4',
        '16³ = 2¹² = 8⁴',
        'Wandle die Hexadezimalzahl 9E3 ins Oktalsystem um.',
        r'\mathrm{9E3}_{16}=(1001\,1110\,0011)_2=(100\,111\,100\,011)_2=4743_8',
        '9E3₁₆ = (1001 1110 0011)₂ = (100 111 100 011)₂ = 4743₈',
        'Die vier Oktalziffern lauten 4, 7, 4 und 3. Die Gruppierung ändert die Bedeutung der Bitpositionen nicht.'),
    'conv_twelve': Lesson(
        'Gemeinsame Blocklänge',
        'Die kleinste Bitanzahl, die sowohl ganze Dreier- als auch ganze Vierergruppen ergibt, ist das kleinste gemeinsame Vielfache ihrer Längen.',
        r'\operatorname{kgV}(3,4)=12,\quad 12/3=4,\quad12/4=3',
        'kgV(3, 4) = 12,  12/3 = 4,  12/4 = 3',
        'Welchen Maximalwert kann ein Block mit zwölf Bits darstellen?',
        r'2^{12}-1=4095_{10}=7777_8=\mathrm{FFF}_{16}',
        '2¹² − 1 = 4095₁₀ = 7777₈ = FFF₁₆',
        'Bei längeren Ganzzahlen kannst du von rechts jeweils zwölf Bits als Einheit umrechnen. Nur der äußerste linke Block braucht eventuell Füllnullen.'),
    'conv_internal_zero': Lesson(
        'Nullblöcke erhalten',
        'Zwischen zwei besetzten Stellen müssen Nullblöcke ihre ganze Breite behalten. Nur vor der höchstwertigen Eins einer vorzeichenlosen Ganzzahl dürfen Nullen entfallen.',
        r'(a0c)_{16}=256a+c,\qquad (ac)_{16}=16a+c',
        '(a0c)₁₆ = 256a + c,  (ac)₁₆ = 16a + c',
        'Schreibe F01₁₆ in Basis 8. Was passiert, wenn man den mittleren Block weglässt?',
        r'\mathrm{F01}_{16}=(111\,100\,000\,001)_2=7401_8,\qquad\mathrm{F1}_{16}=361_8',
        'F01₁₆ = (111 100 000 001)₂ = 7401₈,  F1₁₆ = 361₈',
        'F01₁₆ ist 3841, F1₁₆ nur 241. Durch das Weglassen der Null verschiebt sich das F um eine Hexadezimalstelle nach rechts.'),
    'conv_regroup_point': Lesson(
        'Oktalbrüche in Hexadezimalbrüche',
        'Bilde die Binärgruppen beiderseits des Kommas getrennt. Ergänze im Ganzzahlteil links und im Bruchteil rechts Nullen, bis die neuen Blöcke vollständig sind.',
        r'8^{-4}=2^{-12}=16^{-3}',
        '8⁻⁴ = 2⁻¹² = 16⁻³',
        'Rechne 7,34₈ über die Binärdarstellung in Basis 16 um.',
        r'7{,}34_8=(111{,}011\,100)_2=(0111{,}0111\,0000)_2=7{,}7_{16}',
        '7,34₈ = (111,011 100)₂ = (0111,0111 0000)₂ = 7,7₁₆',
        'Der letzte Viererblock besteht nur aus Nullen. Er darf am Ende des Bruchteils entfallen. Die Probe ergibt 3/8 + 4/64 = 7/16.'),
    'conv_regroup_check': Lesson(
        'Rückprobe mit dem Dezimalwert',
        'Zwei Darstellungen bezeichnen genau dann dieselbe Zahl, wenn ihre Stellenwertsummen übereinstimmen. Das liefert eine von der Bitgruppierung unabhängige Kontrolle.',
        r'\sum_i o_i8^i=\sum_j h_j16^j',
        'Σ oᵢ · 8ⁱ = Σ hⱼ · 16ʲ',
        'Prüfe, ob 5724₈ und BD4₁₆ dieselbe Zahl darstellen.',
        r'\begin{aligned}5724_8&=5\cdot512+7\cdot64+2\cdot8+4=3028\\\mathrm{BD4}_{16}&=11\cdot256+13\cdot16+4=3028\end{aligned}',
        '5724₈ = 5 · 512 + 7 · 64 + 2 · 8 + 4 = 3028,  BD4₁₆ = 11 · 256 + 13 · 16 + 4 = 3028',
        'Beide Wege liefern 3028. Bei einer Abweichung prüfe zuerst die äußeren Füllnullen und anschließend die Gruppengrenzen.'),


    'conv_direct': Lesson(
        'Direktumrechnung bei verwandten Basen',
        'Ist die Zielbasis die k-te Potenz der Ausgangsbasis, lässt sich jede Gruppe aus k Stellen durch genau eine Zielziffer ersetzen. Bei Ganzzahlen beginnt man rechts.',
        r'c=b^k,\qquad e_j=\sum_{i=0}^{k-1}d_{kj+i}b^i',
        'c = bᵏ,  eⱼ = Σ(i = 0 bis k − 1) dₖⱼ₊ᵢ · bⁱ',
        'Wandle 210112₃ direkt in das Neunersystem um.',
        r'(21\,01\,12)_3=715_9,\qquad 21_3=7,\quad01_3=1,\quad12_3=5',
        '(21 01 12)₃ = 715₉,  21₃ = 7,  01₃ = 1,  12₃ = 5',
        '9 ist das Quadrat von 3. Je zwei ternäre Ziffern ergeben eine Ziffer im Neunersystem. Für die Rückrichtung benötigt die mittlere 1 wieder den Block 01.'),
    'conv_mixed': Lesson(
        'Ganzzahl und Bruchteil getrennt umrechnen',
        'Den ganzzahligen Anteil erhält man in der Zielbasis durch Restdivision. Für die Nachkommastellen multipliziert man den verbleibenden Bruchteil wiederholt mit der Zielbasis und liest die ganzen Anteile von oben nach unten.',
        r'x=N+r_0,\quad d_i=\lfloor b r_{i-1}\rfloor,\quad r_i=b r_{i-1}-d_i,\quad 0\le r_0<1',
        'x = N + r₀,  dᵢ = ⌊b · rᵢ₋₁⌋,  rᵢ = b · rᵢ₋₁ − dᵢ für 0 ≤ r₀ < 1',
        'Wandle 23,34₅ in das Dezimalsystem um und anschließend zurück.',
        r'23{,}34_5=2\cdot5+3+\frac35+\frac4{25}=13{,}76_{10}',
        '23,34₅ = 2 · 5 + 3 + 3/5 + 4/25 = 13,76₁₀',
        'Die Division von 13 durch 5 liefert 2 mit Rest 3. Die beiden Multiplikationen des Bruchteils ergeben zuerst 3 und dann 4. Zusammengesetzt ergibt sich wieder 23,34₅.'),
    'conv_period': Lesson(
        'Periodische Darstellung beim Basiswechsel',
        'Ein endlicher Bruch in der Ausgangsbasis kann in der Zielbasis periodisch sein. Mit dem exakten Rest lässt sich die Periode erkennen, sobald ein bereits verwendeter Rest erneut auftritt.',
        r'b r_{i-1}=d_i q+r_i,\quad 0\le r_i<q,\quad q>0',
        'b · rᵢ₋₁ = dᵢ · q + rᵢ mit 0 ≤ rᵢ < q und q > 0',
        'Wie wird 0,1₁₀ im Binärsystem dargestellt? Verwende den Nenner q = 10 und den Anfangsrest 1.',
        r'0{,}1_{10}=\frac1{10}=0{,}0\overline{0011}_{\,2}=\frac{3}{2(2^4-1)}',
        '0,1₁₀ = 1/10 = 0,000110011…₂ = 3/(2 · (2⁴ − 1))',
        'Der Rest 2 erscheint nach dem ersten und nach dem fünften Schritt. Die erste Null steht vor der Periode. Danach wiederholen sich die vier Bits 0011.'),
    'conv_round': Lesson(
        'Begrenzte Stellenzahl und Rundung',
        'Für k Nachkommastellen in Basis b skaliert man die Zahl mit b hoch k, rundet auf die nächste ganze Zahl und skaliert zurück. Bei genau gleichem Abstand wird hier aufgerundet.',
        r'\hat x=\frac{\lfloor xb^k+1/2\rfloor}{b^k},\quad |x-\hat x|\le\frac{1}{2b^k},\quad x\ge0',
        'Gerundeter Wert = ⌊x · bᵏ + 1/2⌋ / bᵏ,  Fehler höchstens 1/(2 · bᵏ) für x ≥ 0',
        'Runde 0,1₁₀ auf vier binäre Nachkommastellen. Vergleiche mit dem bloßen Abschneiden.',
        r'0{,}1\cdot16=1{,}6,\quad\hat x=\frac2{16}=0{,}0010_2,\quad |0{,}1-\hat x|=0{,}025',
        '0,1 · 16 = 1,6,  gerundet 2/16 = 0,0010₂,  Fehler = 0,025',
        'Abschneiden ergäbe 1/16 mit dem Fehler 0,0375. Die gerundete Zahl liegt näher am Ausgangswert.'),
})

TABLES.update({
    'conv_fraction': (
        ('Ziffer', 'Gewicht', 'Dezimaler Beitrag'),
        ('3', '1', '3'), ('2', '1/8', '0,25'), ('4', '1/64', '0,0625')),
    'conv_exact_power': (
        ('Dividend', 'Divisor', 'Quotient', 'Rest', 'Ziffer ↑'),
        *((str(v), '16', str(q), str(r), s) for v, q, r, s in _division(4096, 16))),
    'conv_horner_point': (
        ('Ziffer', 'Rechnung', 'Zwischenwert'),
        ('2', '0 · 16 + 2', '2'), ('A', '2 · 16 + 10', '42'), ('8', '42 · 16 + 8', '680')),
    'conv_hex_point': (
        ('Teil', 'Bits', 'Hexadezimal', 'Beitrag'),
        ('Ganzzahl', '0101', '5', '5'), ('Erste Stelle', '1011', 'B', '11/16'),
        ('Zweite Stelle', '1000', '8', '8/256')),
    'conv_oct_point': (
        ('Teil', 'Bits', 'Oktal', 'Beitrag'),
        ('Ganzzahl', '011', '3', '3'), ('Erste Stelle', '101', '5', '5/8'),
        ('Zweite Stelle', '100', '4', '4/64')),
    'conv_regroup_point': (
        ('Basis', 'Vor dem Komma', 'Nach dem Komma'),
        ('8', '7', '34'), ('2 in Dreiergruppen', '111', '011 100'),
        ('2 in Vierergruppen', '0111', '0111 0000'), ('16', '7', '70')),
    'conv_direct': (
        ('Ternärer Block', 'Stellenwerte', 'Ziffer zur Basis 9'),
        ('21', '2 · 3 + 1', '7'), ('01', '0 · 3 + 1', '1'), ('12', '1 · 3 + 2', '5')),
    'conv_mixed': (
        ('Bruchteil', 'Multiplikation', 'Ziffer ↓', 'Neuer Bruchteil'),
        ('0,76', '0,76 · 5 = 3,8', '3', '0,8'), ('0,8', '0,8 · 5 = 4', '4', '0')),
    'conv_period': (
        ('Schritt', 'Rest mal 2', 'Bit', 'Neuer Rest'),
        ('1', '2', '0', '2'), ('2', '4', '0', '4'), ('3', '8', '0', '8'),
        ('4', '16', '1', '6'), ('5', '12', '1', '2')),
    'conv_round': (
        ('Verfahren', 'Binär', 'Dezimal', 'Absoluter Fehler'),
        ('Abschneiden', '0,0001', '0,0625', '0,0375'),
        ('Runden', '0,0010', '0,125', '0,025')),
})

# Ein Block je Zielziffer. Die Bitbreite enthält auch die Füllnullen.
for _key, _labels, _width in (
        ('conv_2_16', 'BC', 4), ('conv_16_2', 'A07', 4), ('conv_hex_pad', '2D', 4),
        ('conv_hex_byte', '0400', 4), ('conv_hex_signed', 'DB', 4),
        ('conv_2_8', '651', 3), ('conv_8_2', '407', 3), ('conv_oct_pad', '126', 3),
        ('conv_oct_byte', '377', 3), ('conv_oct_rights', '754', 3),
        ('conv_8_16', 'BD4', 4), ('conv_16_8', '4743', 3),
        ('conv_twelve', 'FFF', 4), ('conv_internal_zero', '7401', 3)):
    BLOCKS[_key] = tuple((format(int(c, 2**_width), f'0{_width}b'), c) for c in _labels)
    TABLES[_key] = (('Bits', 'Ziffer'), *BLOCKS[_key])

