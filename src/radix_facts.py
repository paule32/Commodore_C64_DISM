"""Stage 825 – Zahlensysteme, Rechenverfahren und digitale Darstellungen."""
from html import escape
from radix_arithmetic import (Lesson, SUBTOPICS as ARITHMETIC_TOPICS, PAGES as ARITHMETIC_PAGES,
                              TABLES as ARITHMETIC_TABLES, BLOCKS as ARITHMETIC_BLOCKS)

from radix_conversions import (SUBTOPICS as CONVERSION_TOPICS, PAGES as CONVERSION_PAGES,
                               TABLES as CONVERSION_TABLES, BLOCKS as CONVERSION_BLOCKS)

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from number_arithmetic_fact import columns, digits, division, numeral, symbol
from number_systems_fact import SYSTEM_GROUPS


# Die drei bestehenden Übersichtsseiten behalten ihre eigenen Renderer.
SYSTEMS = {s.base: s for _, group in SYSTEM_GROUPS for s in group}
BRANCHES = {
    'radix_basics': ('radix_digits', 'radix_place', 'radix_zero', 'radix_count',
                     'radix_length', 'radix_invalid'),
    'radix_systems': tuple(f'radix_base_{b}' for b in SYSTEMS),
    'number_arithmetic': ('radix_add', 'radix_sub', 'radix_mul', 'radix_div',
                          'radix_shift', 'radix_hexadd'),
    'number_conversions': ('radix_sum', 'radix_remainders', 'radix_horner',
                           'radix_binary_hex', 'radix_binary_oct', 'radix_blocks',
                           'radix_between'),
    'radix_fractions': ('radix_negative_power', 'radix_fraction_mul', 'radix_finite',
                        'radix_repeating', 'radix_round'),
    'radix_signed': ('radix_unsigned', 'radix_sign', 'radix_ones', 'radix_twos',
                     'radix_extend', 'radix_overflow'),
    'radix_computing': ('radix_nibble', 'radix_endian', 'radix_bcd', 'radix_fixed',
                        'radix_address'),
    'radix_other': ('radix_unary', 'radix_roman', 'radix_balanced', 'radix_factorial'),
}

PAGES = {
    'radix_basics': Lesson(
        'Grundlagen der Stellenschreibweise',
        'Ein Zahlensystem legt fest, wie Zahlen durch Zeichen dargestellt werden. In einem Stellenwertsystem hängt der Beitrag jeder Ziffer von ihrem Wert und ihrer Position ab.',
        r'(d_n\ldots d_0)_b=\sum_{i=0}^{n}d_i b^i,\qquad b\in\mathbb Z,\ b\ge2,\ 0\le d_i<b',
        '(dₙ…d₀)ᵦ = Σ(i = 0 bis n) dᵢ · bⁱ mit ganzzahliger Basis b ≥ 2 und 0 ≤ dᵢ < b',
        'Warum steht die Ziffernfolge 101 je nach Basis für verschiedene Zahlen?',
        r'101_2=1\cdot 2^2+1=5_{10},\qquad 101_{10}=1\cdot10^2+1=101_{10}',
        '101₂ = 1 · 2² + 1 = 5₁₀,  101₁₀ = 1 · 10² + 1 = 101₁₀',
        'Der Index rechts unten nennt die Basis. Rechts steht in beiden Fällen eine Eins. Die linke Eins zählt im Binärsystem Vierer und im Dezimalsystem Hunderter.'),
    'radix_digits': Lesson(
        'Basis und Ziffernvorrat',
        'Für eine ganzzahlige Basis b ab 2 gibt es in der üblichen Stellenschreibweise genau b Ziffernwerte. Der größte Wert liegt um eins unter der Basis.',
        r'D_b=\{0,1,\ldots,b-1\},\qquad |D_b|=b',
        'Dᵦ = {0, 1, …, b − 1},  |Dᵦ| = b',
        'Was folgt im Hexadezimalsystem auf die Ziffer F?',
        r'\mathrm{F}_{16}+1_{16}=15_{10}+1_{10}=16_{10}=10_{16}',
        'F₁₆ + 1₁₆ = 15₁₀ + 1₁₀ = 16₁₀ = 10₁₆',
        'A bis F stehen für 10 bis 15. Bei 16 beginnt eine neue Stelle. Die Darstellung 10 hat in jedem üblichen Stellenwertsystem den Wert seiner Basis.'),
    'radix_place': Lesson(
        'Stellenwert und Ziffernwert',
        'Die Position i wird von rechts ab null gezählt. Der Stellenwert ist die Potenz der Basis. Erst die Multiplikation mit dem Ziffernwert ergibt den Beitrag zur Zahl.',
        r'w_i=b^i,\qquad v_i=d_i\cdot w_i',
        'wᵢ = bⁱ,  vᵢ = dᵢ · wᵢ',
        'Welchen Beitrag leistet die Ziffer 3 an jeder Stelle von 333 im Vierersystem?',
        r'333_4=3\cdot16+3\cdot4+3\cdot1=48+12+3=63_{10}',
        '333₄ = 3 · 16 + 3 · 4 + 3 · 1 = 48 + 12 + 3 = 63₁₀',
        'Jeder Schritt nach links vervierfacht den Stellenwert. Die Ziffer bleibt gleich.'),
    'radix_zero': Lesson(
        'Null als Platzhalter',
        'Eine führende Null lässt den Wert einer vorzeichenlosen Ganzzahl unverändert. Eine Null zwischen anderen Ziffern hält dagegen eine Stelle frei.',
        r'(0d_nd_{n-1}\ldots d_0)_b=(d_nd_{n-1}\ldots d_0)_b',
        '(0dₙdₙ₋₁…d₀)ᵦ = (dₙdₙ₋₁…d₀)ᵦ',
        'Vergleiche die Binärfolgen 0101, 101 und 11.',
        r'0101_2=101_2=4+1=5_{10},\qquad 11_2=2+1=3_{10}',
        '0101₂ = 101₂ = 4 + 1 = 5₁₀,  11₂ = 2 + 1 = 3₁₀',
        'Entfernt man die innere Null aus 101, rückt die linke Eins von der Vierer- auf die Zweierstelle.'),
    'radix_count': Lesson(
        'Anzahl der Darstellungen',
        'Bei n festen Stellen stehen für jede Position b Ziffern zur Verfügung. Mit führenden Nullen lassen sich damit alle nichtnegativen ganzen Zahlen bis zum größten darstellbaren Wert erfassen.',
        r'N=b^n,\qquad x_{\min}=0,\qquad x_{\max}=b^n-1',
        'N = bⁿ,  Minimum = 0,  Maximum = bⁿ − 1',
        'Wie viele Werte passen in drei Oktalstellen?',
        r'8^3=512,\qquad 777_8=7\cdot64+7\cdot8+7=511_{10}',
        '8³ = 512,  777₈ = 7 · 64 + 7 · 8 + 7 = 511₁₀',
        'Die kleinste Darstellung ist 000. Deshalb endet der Bereich bei 511, obwohl er 512 Werte umfasst.'),
    'radix_length': Lesson(
        'Benötigte Stellenzahl',
        'Die Stellenzahl einer positiven ganzen Zahl ist die Länge ihrer Darstellung ohne führende Nullen. Sie lässt sich durch zwei aufeinanderfolgende Basispotenzen eingrenzen.',
        r'b^{n-1}\le x<b^n\iff n=\lfloor\log_b x\rfloor+1,\quad x\ge1,\ n\in\mathbb N',
        'bⁿ⁻¹ ≤ x < bⁿ ⇔ n = ⌊logᵦ(x)⌋ + 1 für x ≥ 1 und n ∈ ℕ',
        'Wie viele Binärstellen benötigt die Dezimalzahl 90?',
        r'2^6=64\le90<128=2^7,\qquad 90_{10}=1011010_2',
        '2⁶ = 64 ≤ 90 < 128 = 2⁷,  90₁₀ = 1011010₂',
        'Die höchste Stelle hat den Index 6. Zusammen mit der Einerstelle ergeben sich sieben Stellen. Für die Zahl null verwendet man eine einzelne 0.'),
    'radix_invalid': Lesson(
        'Zulässige und unzulässige Ziffern',
        'Eine Ziffernfolge lässt sich in einer Basis lesen, wenn jeder ihrer Ziffernwerte kleiner als die Basis ist. Dabei gilt die übliche Zuordnung der Zeichen ab A zum Wert 10.',
        r'b_{\min}=\max\{2,1+\max_i d_i\}',
        'bₘᵢₙ = max(2, 1 + größter Ziffernwert)',
        'Kann 208 eine Oktalzahl sein? Welches ist die kleinste zulässige Basis?',
        r'b_{\min}=1+8=9,\qquad 208_9=2\cdot81+8=170_{10}',
        'Kleinste Basis = 1 + 8 = 9,  208₉ = 2 · 81 + 8 = 170₁₀',
        'Im Oktalsystem reichen die Ziffern von 0 bis 7. Die 8 wird erst im Neunersystem zu einer zulässigen Ziffer.'),

    'radix_systems': Lesson(
        'Stellenwertsysteme im Vergleich',
        'Die Basis gibt an, wie viele Einheiten einer Stelle zu einer Einheit der nächsthöheren Stelle gebündelt werden. Ein Wechsel der Basis ändert die Schreibweise einer Zahl.',
        r'(10)_b=b,\qquad (100)_b=b^2',
        '(10)ᵦ = b,  (100)ᵦ = b²',
        'Wie schreibt man die Zahl 90 in den vier häufig verwendeten Basen 2, 8, 10 und 16?',
        r'1011010_2=132_8=90_{10}=\mathrm{5A}_{16}',
        '1011010₂ = 132₈ = 90₁₀ = 5A₁₆',
        'Die Tabelle vergleicht dieselbe Zahl in allen 13 Basen der Übersicht. Die einzelnen Unterseiten zeigen jeweils ein weiteres Beispiel mit den Beiträgen aller Stellen.'),

    'radix_add': Lesson(
        'Addition mit Übertrag',
        'Addiere die beiden Ziffern und den eingehenden Übertrag von rechts nach links. Die Division der Summe durch die Basis liefert den nächsten Übertrag und die Ergebnisziffer.',
        r's_i=x_i+y_i+c_i,\quad z_i=s_i\bmod b,\quad c_{i+1}=\lfloor s_i/b\rfloor,\quad c_0=0',
        'sᵢ = xᵢ + yᵢ + cᵢ,  zᵢ = sᵢ mod b,  cᵢ₊₁ = ⌊sᵢ/b⌋,  c₀ = 0',
        'Addiere 1011 und 0110 im Binärsystem.',
        r'1011_2+0110_2=10001_2,\qquad 11+6=17',
        '1011₂ + 0110₂ = 10001₂,  11 + 6 = 17',
        'An der Zweierstelle ergibt 1 + 1 die Binärzahl 10. Der Übertrag wandert über die beiden folgenden Stellen bis zur neuen Sechzehnerstelle.'),
    'radix_sub': Lesson(
        'Subtraktion mit Ausleihe',
        'Ist die Differenz einer Spalte negativ, leiht man eine Einheit der nächsthöheren Stelle aus. Sie entspricht b Einheiten der aktuellen Stelle. Die Ausleihe wird in der nächsten Spalte abgezogen.',
        r't_i=x_i-y_i-c_i,\quad c_{i+1}=\begin{cases}1&t_i<0\\0&t_i\ge0\end{cases},\quad z_i=t_i+b c_{i+1}',
        'tᵢ = xᵢ − yᵢ − cᵢ,  cᵢ₊₁ = 1 bei tᵢ < 0, sonst 0,  zᵢ = tᵢ + b · cᵢ₊₁',
        'Subtrahiere 0011 von 1000 im Binärsystem. Beginne mit c₀ = 0.',
        r'1000_2-0011_2=0101_2,\qquad 8-3=5',
        '1000₂ − 0011₂ = 0101₂,  8 − 3 = 5',
        'Die Ausleihe läuft durch die beiden Nullen bis zur Achterstelle. Lies die Ergebnisziffern der Tabelle von unten nach oben.'),
    'radix_mul': Lesson(
        'Multiplikation mit Teilprodukten',
        'Jede Ziffer des zweiten Faktors erzeugt ein Teilprodukt. Die Position der Ziffer bestimmt die Verschiebung dieses Teilprodukts nach links.',
        r'x\cdot y=\sum_{i=0}^{n} x\cdot y_i\cdot b^i',
        'x · y = Σ(i = 0 bis n) x · yᵢ · bⁱ',
        'Multipliziere 101 mit 11 im Binärsystem.',
        r'101_2\cdot11_2=101_2+1010_2=1111_2=15_{10}',
        '101₂ · 11₂ = 101₂ + 1010₂ = 1111₂ = 15₁₀',
        'Die rechte Eins liefert 5, die linke Eins liefert 5 · 2 = 10. Addiert ergeben diese Teilprodukte 15.'),
    'radix_div': Lesson(
        'Division mit Rest',
        'Bei der ganzzahligen Division einer nichtnegativen Zahl durch einen positiven Divisor ist der Rest kleiner als der Divisor. Beim schriftlichen Teilen wird die nächste Ziffer rechts an den Rest angefügt.',
        r'x=q d+r,\quad 0\le r<d,\qquad t_{\mathrm{neu}}=b r+d_i',
        'x = q · d + r,  0 ≤ r < d,  neuer Teildividend = b · r + nächste Ziffer dᵢ',
        'Teile die Binärzahl 1101 durch 11. Bestimme Quotient und Rest.',
        r'1101_2=100_2\cdot11_2+1_2,\qquad 13=4\cdot3+1',
        '1101₂ = 100₂ · 11₂ + 1₂,  13 = 4 · 3 + 1',
        'Die Quotientenziffern lauten 0, 1, 0, 0. Nach dem Weglassen der führenden Null bleibt 100₂. Der Rest ist 1.'),
    'radix_shift': Lesson(
        'Stellen verschieben',
        'Ohne Begrenzung der Stellenzahl multipliziert das Anhängen von k Nullen eine Ganzzahl mit der k-ten Basispotenz. Beim Entfernen der letzten k Stellen einer nichtnegativen Ganzzahl bleibt der ganzzahlige Quotient.',
        r'y=x b^k,\qquad q=\left\lfloor\frac{x}{b^k}\right\rfloor,\quad r=x\bmod b^k',
        'y = x · bᵏ,  q = ⌊x/bᵏ⌋,  r = x mod bᵏ',
        'Verschiebe die Binärzahl 1011 um zwei Stellen nach links und separat nach rechts.',
        r'1011_2\cdot 2^2=101100_2,\qquad 1011_2=10_2\cdot2^2+11_2',
        '1011₂ · 2² = 101100₂,  1011₂ = 10₂ · 2² + 11₂',
        'Links erhält man 44. Rechts bleibt der Quotient 2, die entfernten Bits 11 entsprechen dem Rest 3.'),
    'radix_hexadd': Lesson(
        'Hexadezimal rechnen',
        'Im Hexadezimalsystem entsteht ein Übertrag bei 16. Beim Ausleihen einer Stelle kommen entsprechend 16 Einheiten hinzu.',
        r'16q+r=s,\qquad 0\le r<16',
        '16 · q + r = s,  0 ≤ r < 16',
        'Addiere 2F und 1B und kontrolliere das Ergebnis durch Subtraktion.',
        r'\mathrm{2F}_{16}+\mathrm{1B}_{16}=\mathrm{4A}_{16},\qquad\mathrm{4A}_{16}-\mathrm{1B}_{16}=\mathrm{2F}_{16}',
        '2F₁₆ + 1B₁₆ = 4A₁₆,  4A₁₆ − 1B₁₆ = 2F₁₆',
        'F + B ergibt dezimal 26, also 16 + 10. Schreibe A und übertrage 1. Die höhere Stelle ergibt 2 + 1 + 1 = 4.'),

    'radix_sum': Lesson(
        'Stellenwertsumme bilden',
        'Zur Umrechnung ins Dezimalsystem multipliziert man jeden Ziffernwert mit der zugehörigen Potenz der Ausgangsbasis und addiert die Beiträge.',
        r'x=\sum_{i=0}^n d_i b^i',
        'x = Σ(i = 0 bis n) dᵢ · bⁱ',
        'Welchen Dezimalwert hat die Hexadezimalzahl 2A7?',
        r'\mathrm{2A7}_{16}=2\cdot256+10\cdot16+7=512+160+7=679_{10}',
        '2A7₁₆ = 2 · 256 + 10 · 16 + 7 = 512 + 160 + 7 = 679₁₀',
        'Die mittlere Ziffer A steht für 10. An der Sechzehnerstelle trägt sie 160 bei.'),
    'radix_remainders': Lesson(
        'Wiederholte Division mit Rest',
        'Teile die positive ganze Zahl fortlaufend durch die Zielbasis, bis der Quotient null ist. Die Reste liefern die Ziffern von rechts nach links.',
        r'n_i=b\,n_{i+1}+r_i,\qquad 0\le r_i<b',
        'nᵢ = b · nᵢ₊₁ + rᵢ,  0 ≤ rᵢ < b',
        'Wandle die Dezimalzahl 679 in die Basis 16 um.',
        r'679=42\cdot16+7,\quad42=2\cdot16+10,\quad679_{10}=\mathrm{2A7}_{16}',
        '679 = 42 · 16 + 7,  42 = 2 · 16 + 10,  679₁₀ = 2A7₁₆',
        'Der erste Rest 7 wird zur letzten Ziffer. Lies die Reste der Tabelle von unten nach oben und ersetze 10 durch A. Für den Ausgangswert null genügt die Ziffer 0.'),
    'radix_horner': Lesson(
        'Horner-Schema',
        'Das Horner-Schema wertet eine Ziffernfolge von links nach rechts aus. Multipliziere bei jeder neuen Ziffer den bisherigen Wert mit der Basis und addiere die Ziffer.',
        r'v_0=0,\qquad v_{k+1}=b\,v_k+d_k\quad\text{(von links gelesen)}',
        'v₀ = 0,  vₖ₊₁ = b · vₖ + dₖ mit Ziffern von links nach rechts',
        'Berechne den Wert von 2A7 zur Basis 16 ohne einzelne Potenzen.',
        r'((0\cdot16+2)\cdot16+10)\cdot16+7=42\cdot16+7=679',
        '((0 · 16 + 2) · 16 + 10) · 16 + 7 = 42 · 16 + 7 = 679',
        'Die Zwischenwerte sind 2, 42 und 679. Anders als bei der Stellenwertsumme muss man die Länge der Eingabe vorher nicht kennen.'),
    'radix_binary_hex': Lesson(
        'Binär und hexadezimal',
        'Vier Bits ergeben genau eine Hexadezimalziffer. Gruppiere den ganzzahligen Anteil von rechts in Viererblöcke. Links darf mit Nullen aufgefüllt werden.',
        r'16=2^4,\qquad h=8d_3+4d_2+2d_1+d_0',
        '16 = 2⁴,  h = 8d₃ + 4d₂ + 2d₁ + d₀',
        'Wandle 11010110 in eine Hexadezimalzahl um.',
        r'\underbrace{1101}_{13}\,\underbrace{0110}_{6}\ \Longrightarrow\ 11010110_2=\mathrm{D6}_{16}=214_{10}',
        '1101 → 13 → D,  0110 → 6,  11010110₂ = D6₁₆ = 214₁₀',
        'Beim Rückweg liefert D die Bits 1101. Für 6 werden alle vier Bits 0110 benötigt, damit die Zifferngrenze erhalten bleibt.'),
    'radix_binary_oct': Lesson(
        'Binär und oktal',
        'Eine Oktalziffer fasst drei Binärstellen zusammen. Das höchstwertige Bit eines solchen Blocks hat das Gewicht 4.',
        r'8=2^3,\qquad o=4d_2+2d_1+d_0',
        '8 = 2³,  o = 4d₂ + 2d₁ + d₀',
        'Gruppiere dieselbe Binärzahl 11010110 für das Oktalsystem.',
        r'11010110_2=(011\,010\,110)_2=326_8=214_{10}',
        '11010110₂ = (011 010 110)₂ = 326₈ = 214₁₀',
        'Die zusätzliche Null steht ganz links. Von dort gelesen haben die Blöcke die Werte 3, 2 und 6. Die Probe ergibt 3 · 64 + 2 · 8 + 6 = 214.'),
    'radix_blocks': Lesson(
        'Oktal und hexadezimal über Binär',
        'Sind zwei Basen Potenzen derselben Grundbasis, kann man die Ziffern in Blöcke dieser Grundbasis zerlegen und anschließend neu gruppieren.',
        r'b_1=2^3,\qquad b_2=2^4,\qquad 8^4=2^{12}=16^3',
        'b₁ = 2³,  b₂ = 2⁴,  8⁴ = 2¹² = 16³',
        'Wandle die Oktalzahl 753 ohne dezimalen Zwischenschritt ins Hexadezimalsystem um.',
        r'753_8=(111\,101\,011)_2=(0001\,1110\,1011)_2=\mathrm{1EB}_{16}',
        '753₈ = (111 101 011)₂ = (0001 1110 1011)₂ = 1EB₁₆',
        'Drei führende Nullen vervollständigen den linken Viererblock. Die letzten beiden Blöcke liefern E und B.'),
    'radix_between': Lesson(
        'Wechsel zwischen beliebigen Basen',
        'Bei einem allgemeinen Basiswechsel bestimmt man zuerst den Wert der Ausgangszahl und stellt ihn anschließend durch wiederholte Division in der Zielbasis dar.',
        r'\sum_i d_i b^i=\sum_j e_j c^j,\qquad b,c\ge2',
        'Σ dᵢ · bⁱ = Σ eⱼ · cʲ,  b und c mindestens 2',
        'Übertrage die Zahl 2101 aus dem Dreiersystem in das Fünfersystem.',
        r'2101_3=2\cdot27+9+1=64_{10}=2\cdot25+2\cdot5+4=224_5',
        '2101₃ = 2 · 27 + 9 + 1 = 64₁₀ = 2 · 25 + 2 · 5 + 4 = 224₅',
        'Bei der Division durch 5 erhält man nacheinander die Reste 4, 2 und 2. In umgekehrter Reihenfolge ergeben sie 224.'),

    'radix_fractions': Lesson(
        'Brüche und Nachkommastellen',
        'Im Stellenwertsystem trennt das Komma den ganzzahligen Anteil vom Bruchteil. Rechts vom Komma folgen negative Exponenten der Basis.',
        r'x=\sum_{i=-m}^{n}d_i b^i,\qquad b^{-k}=\frac1{b^k}',
        'x = Σ(i = −m bis n) dᵢ · bⁱ,  b⁻ᵏ = 1/bᵏ',
        'Welchen Wert hat die Binärzahl 101,101?',
        r'101{,}101_2=4+1+\frac12+\frac18=5{,}625_{10}',
        '101,101₂ = 4 + 1 + 1/2 + 1/8 = 5,625₁₀',
        'Die Null an der zweiten Nachkommastelle steht für null Viertel. Die letzte Eins liefert ein Achtel.'),
    'radix_negative_power': Lesson(
        'Negative Stellenexponenten',
        'Die k-te Nachkommastelle hat das Gewicht 1 geteilt durch die k-te Potenz der Basis. Eine Stelle weiter rechts wird ihr Wert durch die Basis geteilt.',
        r'd_{-k}b^{-k}=\frac{d_{-k}}{b^k},\quad k\ge1',
        'd₋ₖ · b⁻ᵏ = d₋ₖ / bᵏ für k ≥ 1',
        'Bestimme den Dezimalwert von 0,A8 im Hexadezimalsystem.',
        r'0{,}\mathrm{A8}_{16}=\frac{10}{16}+\frac8{256}=\frac{21}{32}=0{,}65625_{10}',
        '0,A8₁₆ = 10/16 + 8/256 = 21/32 = 0,65625₁₀',
        'Die Ziffer A liefert zehn Sechzehntel. Dazu kommen acht Zweihundertsechsundfünfzigstel, also ein Zweiunddreißigstel.'),
    'radix_fraction_mul': Lesson(
        'Nachkommastellen durch Multiplikation',
        'Multipliziere einen Bruchteil zwischen 0 und 1 mit der Zielbasis. Der ganzzahlige Anteil ist die nächste Ziffer. Mit dem verbleibenden Bruchteil wird weitergerechnet.',
        r'd_k=\lfloor b r_{k-1}\rfloor,\quad r_k=b r_{k-1}-d_k,\quad 0\le r_0<1',
        'dₖ = ⌊b · rₖ₋₁⌋,  rₖ = b · rₖ₋₁ − dₖ,  0 ≤ r₀ < 1',
        'Schreibe 0,625 als Binärbruch.',
        r'0{,}625_{10}=\frac58=\frac12+0\cdot\frac14+\frac18=0{,}101_2',
        '0,625₁₀ = 5/8 = 1/2 + 0 · 1/4 + 1/8 = 0,101₂',
        'Lies die Ziffern in der Reihenfolge ihrer Entstehung von oben nach unten. Sobald der Rest null ist, endet die Rechnung.'),
    'radix_finite': Lesson(
        'Endliche Bruchdarstellung',
        'Ein vollständig gekürzter Bruch mit positivem Nenner q hat genau dann eine endliche Darstellung zur Basis b, wenn q eine Potenz der Basis teilt. Alle Primfaktoren des Nenners müssen also in b vorkommen.',
        r'\frac pq=\frac{m}{b^k}\ \text{für ein }m\in\mathbb Z,\ k\ge0\quad\Longleftrightarrow\quad\exists k\in\mathbb N_0:\ q\mid b^k',
        'p/q = m/bᵏ für geeignete ganze m und k ≥ 0 ⇔ q teilt eine Potenz von b',
        'Warum endet die Darstellung von 1/10 im Dezimalsystem, aber nicht im Binärsystem?',
        r'10=2\cdot5,\quad10\mid10^1,\quad 10\nmid2^k\quad(k\in\mathbb N_0)',
        '10 = 2 · 5,  10 teilt 10¹,  10 teilt keine Potenz 2ᵏ',
        'Die Basis 2 enthält keinen Faktor 5. Der Bruch 1/10 hat daher in Basis 2 unendlich viele periodisch wiederkehrende Nachkommastellen.'),
    'radix_repeating': Lesson(
        'Periodische Brüche',
        'Wiederholt sich bei der Umrechnung eines Bruchs ein Rest, wiederholen sich auch die folgenden Ziffern. Ein Überstrich kennzeichnet die Periode.',
        r'0{,}\overline{d_1\ldots d_k}_{\,b}=\frac{(d_1\ldots d_k)_b}{b^k-1}',
        '0,(d₁…dₖ) periodisch zur Basis b = (d₁…dₖ)ᵦ / (bᵏ − 1)',
        'Stelle ein Drittel als periodischen Binärbruch dar.',
        r'\frac13=0{,}\overline{01}_{\,2}=\frac{(01)_2}{2^2-1}=\frac1{4-1}',
        '1/3 = 0,010101…₂ = (01)₂ / (2² − 1) = 1/(4 − 1)',
        'Nach zwei Multiplikationen mit 2 ist der Ausgangsrest 1/3 wieder erreicht. Die Formel gilt für eine Periode, die direkt nach dem Komma beginnt.'),
    'radix_round': Lesson(
        'Runden und Darstellungsfehler',
        'Bei k Nachkommastellen beträgt der Abstand zweier benachbarter Werte b⁻ᵏ. Rundet man auf den nächsten darstellbaren Wert, ist der absolute Fehler höchstens halb so groß wie dieser Abstand.',
        r'\Delta=b^{-k},\qquad |x-\hat x|\le\frac{\Delta}{2}',
        'Δ = b⁻ᵏ,  |x − x̂| ≤ Δ/2',
        'Runde 1/3 auf vier binäre Nachkommastellen.',
        r'\hat x=0{,}0101_2=\frac5{16},\qquad\left|\frac13-\frac5{16}\right|=\frac1{48}<\frac1{32}',
        'Gerundet ergibt sich 0,0101₂ = 5/16,  |1/3 − 5/16| = 1/48 < 1/32',
        'Der andere Nachbar 0,0110₂ entspricht 6/16 und liegt um 1/24 entfernt. Der kleinere Abstand ist 1/48.'),

    'radix_signed': Lesson(
        'Vorzeichen und Wertebereiche',
        'Eine Bitfolge erhält ihren Zahlenwert durch die vereinbarte Darstellung. Bei vorzeichenlosen Zahlen hat das höchste Bit ein positives Gewicht, im Zweierkomplement ein negatives.',
        r'S=\begin{cases}U&U<2^{n-1}\\U-2^n&U\ge2^{n-1}\end{cases}',
        'S = U für U < 2ⁿ⁻¹,  sonst S = U − 2ⁿ',
        'Interpretiere 11111011 einmal vorzeichenlos als U und einmal als Acht-Bit-Zweierkomplement S.',
        r'U=251,\qquad S=251-256=-5',
        'U = 251,  S = 251 − 256 = −5',
        'Die Bits bleiben gleich. Die Tabelle vergleicht vier Möglichkeiten, dieselben acht Stellen zu lesen.'),
    'radix_unsigned': Lesson(
        'Vorzeichenlose Ganzzahlen',
        'Bei einer vorzeichenlosen Ganzzahl trägt jedes gesetzte Bit eine positive Zweierpotenz zum Wert bei.',
        r'U=\sum_{i=0}^{n-1}d_i2^i,\qquad 0\le U\le2^n-1',
        'U = Σ(i = 0 bis n − 1) dᵢ · 2ⁱ,  0 ≤ U ≤ 2ⁿ − 1',
        'Welchen größten Wert kann ein vorzeichenloses Byte enthalten?',
        r'11111111_2=128+64+32+16+8+4+2+1=255_{10}',
        '11111111₂ = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255₁₀',
        'Acht Bits ergeben 256 Muster. Die Null gehört dazu, deshalb ist der größte Wert 255.'),
    'radix_sign': Lesson(
        'Vorzeichen und Betrag',
        'Das höchste Bit s gibt das Vorzeichen an. Die restlichen n − 1 Bits werden als vorzeichenloser Betrag M gelesen.',
        r'x=(-1)^s M,\qquad 0\le M<2^{n-1}',
        'x = (−1)ˢ · M,  0 ≤ M < 2ⁿ⁻¹',
        'Wie codiert man −5 mit acht Bits in der Vorzeichen-Betrag-Darstellung?',
        r'\underbrace{1}_{s}\,\underbrace{0000101}_{M}\ \Longrightarrow\ (-1)^1\cdot5=-5',
        '1 | 0000101 → (−1)¹ · 5 = −5',
        'Das Muster 10000101 enthält eine 1 für das Minuszeichen und sieben Betragsbits. Für die Null existieren die Muster 00000000 und 10000000.'),
    'radix_ones': Lesson(
        'Einerkomplement',
        'Im Einerkomplement erhält man die negative Darstellung einer positiven Zahl, indem man jedes Bit der festgelegten Wortbreite umkehrt.',
        r'C_1(x)=2^n-1-x,\qquad 1\le x<2^{n-1}',
        'C₁(x) = 2ⁿ − 1 − x für 1 ≤ x < 2ⁿ⁻¹',
        'Bilde das Acht-Bit-Einerkomplement der Zahl 5.',
        r'00000101\xrightarrow{\text{Bits umkehren}}11111010,\qquad 255-5=250',
        '00000101 → 11111010,  255 − 5 = 250',
        'Der vorzeichenlose Musterwert 250 codiert hier −5. Auch das Einerkomplement kennt zwei Nullen, nämlich 00000000 und 11111111.'),
    'radix_twos': Lesson(
        'Zweierkomplement',
        'Das höchste Bit besitzt im Zweierkomplement das Gewicht −2ⁿ⁻¹. Um aus einer darstellbaren positiven Zahl die negative zu bilden, invertiert man alle Bits und addiert eins.',
        r'S=-d_{n-1}2^{n-1}+\sum_{i=0}^{n-2}d_i2^i,\qquad -2^{n-1}\le S<2^{n-1}',
        'S = −dₙ₋₁ · 2ⁿ⁻¹ + Σ(i = 0 bis n − 2) dᵢ · 2ⁱ,  −2ⁿ⁻¹ ≤ S < 2ⁿ⁻¹',
        'Codiere −5 mit acht Bits und prüfe das Ergebnis über die Stellenwerte.',
        r'11111010_2+1_2=11111011_2,\qquad -128+64+32+16+8+2+1=-5',
        '11111010₂ + 1₂ = 11111011₂,  −128 + 64 + 32 + 16 + 8 + 2 + 1 = −5',
        'Aus 00000101 wird durch Invertieren 11111010. Nach der Addition von eins entsteht das Byte FB in Hexadezimalschreibweise. Der Bereich reicht von −128 bis 127.'),
    'radix_extend': Lesson(
        'Vorzeichenerweiterung',
        'Erweitert man eine Zweierkomplementzahl auf mehr Bits, kopiert man das höchste Bit nach links. Dadurch bleibt der vorzeichenbehaftete Wert erhalten.',
        r'U_m=U_n+s(2^m-2^n),\quad m>n,\quad s\in\{0,1\}',
        'Uₘ = Uₙ + s · (2ᵐ − 2ⁿ) für m > n und Vorzeichenbit s',
        'Erweitere −5 von acht auf sechzehn Bits. U bezeichnet jeweils den vorzeichenlosen Musterwert.',
        r'\mathrm{FB}_{16}\ \longrightarrow\ \mathrm{FFFB}_{16},\qquad 65531-65536=-5',
        'FB₁₆ → FFFB₁₆,  65531 − 65536 = −5',
        'Weil das erste Bit 1 ist, kommt links ein ganzes Byte aus Einsen hinzu. Eine Erweiterung mit Nullen hätte stattdessen den Wert +251 ergeben.'),
    'radix_overflow': Lesson(
        'Überlauf und Übertrag',
        'Bei fester Breite bleiben von einer binären Summe die unteren n Bits. Ein vorzeichenloser Übertrag und ein Überlauf im Zweierkomplement werden nach unterschiedlichen Kriterien erkannt.',
        r'\begin{aligned}U&=(x+y)\bmod 2^n\\\text{Kein vorzeichenbehafteter Überlauf}&\iff -2^{n-1}\le x+y\le2^{n-1}-1\end{aligned}',
        'U = (x + y) mod 2ⁿ,  darstellbare vorzeichenbehaftete Summe von −2ⁿ⁻¹ bis 2ⁿ⁻¹ − 1',
        'Was geschieht bei 127 + 1 in einem Acht-Bit-Register?',
        r'01111111_2+00000001_2=10000000_2,\qquad U=128,\quad S=128-256=-128',
        '01111111₂ + 00000001₂ = 10000000₂,  U = 128,  S = 128 − 256 = −128',
        'Es entsteht kein neuntes Bit. Die mathematische Summe +128 liegt aber außerhalb des vorzeichenbehafteten Bereichs. Umgekehrt erzeugt FF + 01 einen Übertrag, während −1 + 1 genau null ist.'),

    'radix_computing': Lesson(
        'Zahlendarstellungen in der Informatik',
        'Eine Bytefolge kann eine Zahl, eine Adresse oder codierte Ziffern darstellen. Für die Interpretation müssen die Stellengewichte und die Reihenfolge der Bytes bekannt sein.',
        r'1\ \text{Byte}=8\ \text{Bit},\qquad 2^8=16^2=256',
        '1 Byte = 8 Bit,  2⁸ = 16² = 256',
        'Wie kann man dasselbe Byte in Binär-, Dezimal- und Hexadezimalschreibweise angeben?',
        r'01011010_2=5\cdot16+10=90_{10}=\mathrm{5A}_{16}',
        '01011010₂ = 5 · 16 + 10 = 90₁₀ = 5A₁₆',
        'Im C64-Assembler ist $5A eine übliche Schreibweise. Python verwendet dafür 0x5A und für das Binärmuster 0b01011010.'),
    'radix_nibble': Lesson(
        'Halbbytes und Hexadezimalziffern',
        'Ein Nibble ist eine Gruppe aus vier Bits. Das obere Halbbyte H und das untere Halbbyte L eines Bytes entsprechen je einer Hexadezimalziffer.',
        r'H=\lfloor U/16\rfloor,\quad L=U\bmod16,\quad U=16H+L',
        'H = ⌊U/16⌋,  L = U mod 16,  U = 16H + L',
        'Zerlege das Byte B7 in zwei Halbbytes.',
        r'\mathrm{B7}_{16}=(1011\,0111)_2=16\cdot11+7=183_{10}',
        'B7₁₆ = (1011 0111)₂ = 16 · 11 + 7 = 183₁₀',
        'In Python liefern bei U = 0xB7 die Ausdrücke U >> 4 und U & 0x0F die Werte 11 und 7.'),
    'radix_endian': Lesson(
        'Byte-Reihenfolge',
        'Little Endian speichert das niederwertigste Byte an der kleinsten Adresse. Big Endian speichert dort das höchstwertige Byte. Die Reihenfolge der Bits innerhalb eines Bytes bleibt unverändert.',
        r'W=256H+L,\qquad H=\lfloor W/256\rfloor,\quad L=W\bmod256',
        'W = 256 · H + L,  H = ⌊W/256⌋,  L = W mod 256',
        'Welche beiden Bytes enthält das 16-Bit-Wort $1234 in aufsteigender Adressfolge?',
        r'1234_{16}=18\cdot256+52=4660_{10}',
        '1234₁₆ = 18 · 256 + 52 = 4660₁₀',
        'Das höherwertige Byte ist $12, das niederwertige $34. Auf dem C64 steht bei einem 16-Bit-Adressoperanden das Byte $34 zuerst.'),
    'radix_bcd': Lesson(
        'Binär codierte Dezimalzahlen (BCD)',
        'In der gepackten 8421-BCD-Darstellung wird jede Dezimalziffer in vier Bits codiert. Pro Halbbyte sind nur die Werte 0 bis 9 als Ziffer zulässig.',
        r'x=10a+b,\qquad U_{\mathrm{BCD}}=16a+b,\quad 0\le a,b\le9',
        'x = 10a + b,  BCD-Musterwert = 16a + b mit 0 ≤ a, b ≤ 9',
        'Vergleiche die Dezimalzahl 45 als gepackte BCD-Zahl und als gewöhnliche Binärzahl.',
        r'45_{10}\xrightarrow{\mathrm{BCD}}0100\,0101,\qquad45_{10}=0010\,1101_2',
        '45₁₀ → BCD 0100 0101,  45₁₀ = 0010 1101₂',
        'Die beiden BCD-Halbbytes stehen einzeln für 4 und 5. Liest man das gesamte Muster 01000101 vorzeichenlos binär, erhält man 69.'),
    'radix_fixed': Lesson(
        'Festkommazahlen',
        'Bei der Festkommadarstellung ist die Anzahl f der binären Nachkommastellen fest vorgegeben. Der gespeicherte ganzzahlige Wert I wird mit dem Faktor 2⁻ᶠ skaliert.',
        r'x=I\cdot 2^{-f}=\frac{I}{2^f},\qquad \Delta=2^{-f}',
        'x = I · 2⁻ᶠ = I / 2ᶠ,  Δ = 2⁻ᶠ',
        'Lies das vorzeichenlose Byte 00110100 mit vier binären Nachkommastellen.',
        r'0011{,}0100_2=\frac{52}{16}=3{,}25_{10},\qquad \Delta=\frac1{16}',
        '0011,0100₂ = 52/16 = 3,25₁₀,  Δ = 1/16',
        'Der Speicher enthält kein Komma. Die vereinbarte Skalierung macht aus dem ganzzahligen Musterwert 52 die Zahl 3,25.'),
    'radix_address': Lesson(
        'Speicheradressen am C64',
        'In einem linear gespeicherten Textbildschirm ergibt sich der Abstand zur Startadresse aus Zeilennummer mal Zeilenbreite plus Spaltennummer. Hier beginnen beide Koordinaten bei null.',
        r'A=A_0+40y+x,\qquad 0\le x<40,\quad 0\le y<25',
        'A = A₀ + 40 · y + x,  0 ≤ x < 40,  0 ≤ y < 25',
        'Der Bildschirmspeicher beginnt bei $0400. Wo liegt das Zeichen mit x = 5 und y = 3?',
        r'0400_{16}+3\cdot40+5=1024+125=1149_{10}=\mathrm{047D}_{16}',
        '0400₁₆ + 3 · 40 + 5 = 1024 + 125 = 1149₁₀ = 047D₁₆',
        'Das ist die sechste Spalte in der vierten Zeile. Mit demselben Abstand von 125 liegt der zugehörige Farbwert bei $D800 + $007D = $D87D.'),

    'radix_other': Lesson(
        'Weitere Zahlendarstellungen',
        'Zahlendarstellungen können Einheiten zählen, Zeichenwerte kombinieren oder besondere Stellengewichte verwenden. Bei einer reinen Additionsdarstellung ist der Gesamtwert die Summe der Zeichenwerte.',
        r'W(s_1\ldots s_n)=\sum_{i=1}^{n}w(s_i)\quad\text{bei rein additiver Schreibweise}',
        'W(s₁…sₙ) = Σ(i = 1 bis n) w(sᵢ) bei rein additiver Schreibweise',
        'Wie entsteht die Zahl 8 in der römischen Schreibweise VIII?',
        r'W(\mathrm{VIII})=5+1+1+1=8',
        'W(VIII) = 5 + 1 + 1 + 1 = 8',
        'Das V zählt fünf Einheiten, jedes I eine weitere. Andere römische Zahlen wie IX verwenden zusätzlich eine Subtraktionsregel.'),
    'radix_unary': Lesson(
        'Unärsystem und Strichliste',
        'Eine unäre Darstellung verwendet für jede Einheit genau ein gleichartiges Zeichen. Für die Null vereinbaren wir die leere Zeichenfolge.',
        r'W(\underbrace{\vert\cdots\vert}_{n\ \text{Striche}})=n',
        'W einer Folge von n Strichen = n',
        'Füge einer Strichliste mit drei Strichen zwei weitere hinzu.',
        r'\underbrace{\vert\vert\vert}_{3}\ \underbrace{\vert\vert}_{2}\quad\Longrightarrow\quad 3+2=5',
        '||| und || ergeben |||||,  3 + 2 = 5',
        'Die Länge wächst direkt mit der Zahl. Jeder Strich zählt eine Einheit, unabhängig von seiner Position.'),
    'radix_roman': Lesson(
        'Römische Zahlzeichen',
        'Bei der römischen Schreibweise werden Zeichenwerte addiert. Die zugelassenen Paare IV, IX, XL, XC, CD und CM werden jeweils als Differenz gelesen.',
        r'W(\mathrm{IV})=5-1,\qquad W(\mathrm{XL})=50-10,\qquad W(\mathrm{CM})=1000-100',
        'W(IV) = 5 − 1,  W(XL) = 50 − 10,  W(CM) = 1000 − 100',
        'Lies die römische Zahl MCMXCIV.',
        r'\mathrm{MCMXCIV}=1000+(1000-100)+(100-10)+(5-1)=1994',
        'MCMXCIV = 1000 + (1000 − 100) + (100 − 10) + (5 − 1) = 1994',
        'Zerlege die Zeichenfolge in M, CM, XC und IV. Die vier Beiträge sind 1000, 900, 90 und 4.'),
    'radix_balanced': Lesson(
        'Balanciertes Ternärsystem',
        'Die Stellen haben die Gewichte der Dreierpotenzen. Als Ziffernwerte verwendet man −1, 0 und 1. Eine überstrichene Eins steht für −1.',
        r'x=\sum_i d_i3^i,\qquad d_i\in\{-1,0,1\},\quad\overline{1}=-1',
        'x = Σ dᵢ · 3ⁱ mit dᵢ ∈ {−1, 0, 1},  1̅ bezeichnet −1',
        'Wie lässt sich die Zahl 8 als Differenz zweier Dreierpotenzen darstellen?',
        r'(1\,0\,\overline{1})_{\mathrm{bal},3}=1\cdot9+0\cdot3-1\cdot1=8',
        '(1 0 1̅) balanciert zur Basis 3 = 1 · 9 + 0 · 3 − 1 · 1 = 8',
        'Vertauscht man die Ziffernwerte 1 und −1, erhält man die Darstellung von −8. Ein separates Vorzeichen wird dabei nicht benötigt.'),
    'radix_factorial': Lesson(
        'Fakultätensystem',
        'Im Fakultätensystem wiegen die Stellen von rechts nach links 1!, 2!, 3! und so weiter. Die Stelle mit Gewicht i! erlaubt die Ziffernwerte von 0 bis i. Hier entfällt die stets nullwertige Zusatzstelle für 0!.',
        r'x=\sum_{i=1}^{n}d_i\,i!,\qquad 0\le d_i\le i',
        'x = Σ(i = 1 bis n) dᵢ · i! mit 0 ≤ dᵢ ≤ i',
        'Berechne den Wert der Ziffernfolge 1201 mit den Gewichten 4!, 3!, 2! und 1!.',
        r'1\cdot4!+2\cdot3!+0\cdot2!+1\cdot1!=24+12+0+1=37',
        '1 · 4! + 2 · 3! + 0 · 2! + 1 · 1! = 24 + 12 + 0 + 1 = 37',
        'Die Gewichte lauten 24, 6, 2 und 1. Der Faktor zwischen zwei benachbarten Stellen wächst mit der Position.'),
}


# Die vorhandene Vergleichstafel nutzt stets 90. Die Detailseiten zeigen
# je ein weiteres Beispiel, unter anderem mit Nullen und Buchstabenziffern.
EXAMPLES = {
    2: (45, 'Die gesetzten Bits stehen für 32, 8, 4 und 1. Die beiden Nullen überspringen 16 und 2.'),
    8: (493, 'Die drei Oktalziffern 7, 5 und 5 entsprechen den Bitgruppen 111, 101 und 101.'),
    10: (2048, 'Die Null hält die Hunderterstelle frei. Die 2 ganz links zählt zwei Tausender.'),
    16: (53280, 'In $D020 hat D den Wert 13. Die 2 zählt zwei Sechzehner. Der C64 verwendet diese Adresse für die Rahmenfarbe.'),
    3: (23, 'Die linke 2 liefert zwei Neuner. Hinzu kommen ein Dreier und zwei Einer.'),
    4: (57, 'Die Ziffern 3, 2 und 1 lassen sich durch 11, 10 und 01 ersetzen. Zusammen ergibt das die Binärzahl 111001.'),
    5: (104, 'Vier Gruppen zu 25 und vier Einer ergeben 104. Die mittlere Null hält die Fünferstelle frei.'),
    6: (83, 'Die höchste Ziffer zählt zwei Gruppen zu 36. Hinzu kommen eine Sechsergruppe und fünf Einer.'),
    7: (100, 'Zwei Gruppen zu 49 ergeben 98. Für den Rest genügen zwei Einer.'),
    9: (80, 'Die beiden Ziffern 8 sind die größten zulässigen Ziffern. Eine Einheit mehr ergibt 100 zur Basis 9.'),
    12: (143, 'B ist die Ziffer für 11. Elf Dutzend und elf Einer sind um eins kleiner als zwölf Dutzend.'),
    20: (399, 'J hat den Wert 19. Die nächste Zahl ist 100 zur Basis 20 und hat den Dezimalwert 400.'),
    60: (4530, 'Als Zeitdauer gelesen ergeben eine Stunde, 15 Minuten und 30 Sekunden zusammen 4530 Sekunden.'),
}


def _base_page(system):
    b = system.base
    n, note = EXAMPLES[b]
    ds = digits(n, b)
    text, tex = numeral(n, b)
    rows = [('Stelle i', 'Zeichen', 'Ziffernwert', 'Stellenwert', 'Beitrag')]
    terms = []
    for i, d in zip(range(len(ds)-1, -1, -1), ds):
        w = b**i
        rows.append((str(i), symbol(d, b), str(d), str(w), str(d*w)))
        terms.append(f'{d} · {w}')
    total = ' + '.join(terms)
    # Bei langen Summen steht die Auswertung in einer eigenen Zeile.
    expansion = total.replace('·', r'\cdot')
    line_break = r'\\&' if len(ds) > 4 else ''
    page = Lesson(
        f'{system.name} (Basis {b})',
        f'Das {system.name} verwendet die Basis {b}. Von rechts gezählt beginnt der Stellenindex i bei null. Das Gewicht der Stelle ist {b} hoch i. '
        f'{system.digit_range} sind zulässig. {system.meaning}',
        rf'x=\sum_{{i=0}}^n d_i\,{b}^i,\qquad d_i\in\{{0,\ldots,{b-1}\}}',
        f'x = Σ(i = 0 bis n) dᵢ · {b}ⁱ mit dᵢ von 0 bis {b-1}',
        f'Wie setzt sich der Dezimalwert von {text} aus den einzelnen Stellen zusammen?',
        rf'\begin{{aligned}}{tex}&={expansion}{line_break}={n}_{{10}}\end{{aligned}}',
        f'{text} = {total} = {n}₁₀', note)
    return page, tuple(rows)


def _remainders(n, b):
    rows = [('Zahl', 'Basis', 'Quotient', 'Rest', 'Ziffer')]
    while n:
        q, r = divmod(n, b)
        rows.append((str(n), str(b), str(q), str(r), symbol(r, b)))
        n = q
    return tuple(rows)


def _work(a, b, subtract=False):
    heading = 'Ausleihe' if subtract else 'Übertrag'
    rows = [('Stelle i', 'Rechnung', 'Ziffer', heading)]
    for i, row in enumerate(columns(a, b, 2, subtract)):
        rows.append((str(i), row.calculation, str(row.digit), str(row.carry)))
    return tuple(rows)


TABLES = {
    'radix_basics': (
        ('Basis', 'Schreibweise', 'Linke Eins', 'Dezimalwert'),
        ('2', '101₂', '2² = 4', '5'), ('8', '101₈', '8² = 64', '65'),
        ('10', '101₁₀', '10² = 100', '101'), ('16', '101₁₆', '16² = 256', '257')),
    'radix_systems': (
        ('System', 'Basis', 'Darstellung von 90', 'Stellenwerte'),
        *((s.name, str(b), s.numeral[0], s.example) for b, s in SYSTEMS.items())),
    'radix_add': _work(11, 6),
    'radix_sub': _work(8, 3, True),
    'radix_div': (
        ('Teildividend (dezimal)', 'Quotientenziffer', 'Rest (dezimal)'),
        *((row.calculation, str(row.digit), str(row.carry)) for row in division(13, 3, 2))),
    'radix_remainders': _remainders(679, 16),
    'radix_between': _remainders(64, 5),
    'radix_horner': (
        ('Ziffer', 'Bisheriger Wert', 'Rechnung', 'Neuer Wert'),
        ('2', '0', '0 · 16 + 2', '2'), ('A', '2', '2 · 16 + 10', '42'),
        ('7', '42', '42 · 16 + 7', '679')),
    'radix_fractions': (
        ('Stelle', '2²', '2¹', '2⁰', '2⁻¹', '2⁻²', '2⁻³'),
        ('Bit', '1', '0', '1', '1', '0', '1'),
        ('Beitrag', '4', '0', '1', '1/2', '0', '1/8')),
    'radix_fraction_mul': (
        ('Schritt', 'Rechnung', 'Ziffer', 'Rest'),
        ('1', '0,625 · 2 = 1,25', '1', '0,25'),
        ('2', '0,25 · 2 = 0,5', '0', '0,5'), ('3', '0,5 · 2 = 1', '1', '0')),
    'radix_repeating': (
        ('Schritt', 'Rechnung', 'Ziffer', 'Rest'),
        ('1', '1/3 · 2 = 2/3', '0', '2/3'), ('2', '2/3 · 2 = 4/3', '1', '1/3')),
    'radix_signed': (
        ('Darstellung', 'Muster', 'Wert'),
        ('Vorzeichenlos', '11111011', '251'), ('Vorzeichen und Betrag', '11111011', '−123'),
        ('Einerkomplement', '11111011', '−4'), ('Zweierkomplement', '11111011', '−5')),
    'radix_overflow': (
        ('Hexadezimale Summe', 'Unteres Byte', 'Übertrag', 'Überlauf im Zweierkomplement'),
        ('7F + 01', '80', 'Nein', 'Ja'), ('FF + 01', '00', 'Ja', 'Nein')),
    'radix_computing': (
        ('Basis', 'Python', 'Wert in Dezimalschreibweise'),
        ('2', '0b01011010', '90'), ('8', '0o132', '90'), ('10', '90', '90'), ('16', '0x5A', '90')),
    'radix_endian': (
        ('Reihenfolge', 'Adresse A', 'Adresse A + 1'),
        ('Little Endian', '$34', '$12'), ('Big Endian', '$12', '$34')),
    'radix_address': (
        ('Speicher', 'Beginn', 'Abstand', 'Zieladresse'),
        ('Zeichen', '$0400', '$007D', '$047D'), ('Farbe', '$D800', '$007D', '$D87D')),
    'radix_roman': (
        ('Zeichen', 'I', 'V', 'X', 'L', 'C', 'D', 'M'),
        ('Wert', '1', '5', '10', '50', '100', '500', '1000')),
}

for _base, _system in SYSTEMS.items():
    _key = f'radix_base_{_base}'
    PAGES[_key], TABLES[_key] = _base_page(_system)


# Je Zeile dieselben Bits mit einer anderen Gruppierung bzw. Interpretation.
# Die Gruppen bleiben auch ohne SVG als Tabelle im QTextBrowser lesbar.
BLOCKS = {
    'radix_binary_hex': (('1101', 'D'), ('0110', '6')),
    'radix_binary_oct': (('011', '3'), ('010', '2'), ('110', '6')),
    'radix_blocks': (('0001', '1'), ('1110', 'E'), ('1011', 'B')),
    'radix_sign': (('1', 'Minus'), ('0000101', 'Betrag 5')),
    'radix_twos': (('1', '−128'), ('1111011', '+123')),
    'radix_nibble': (('1011', 'B'), ('0111', '7')),
    'radix_bcd': (('0100', '4'), ('0101', '5')),
    'radix_fixed': (('0011', '3'), ('0100', '1/4')),
}
for _key, _groups in BLOCKS.items():
    TABLES[_key] = (('Bits', 'Bedeutung'), *_groups)


# Stage 826/827 – gemeinsame Navigation und Ausgabe für beide Verfahrenszweige.
SUBTOPICS = {**ARITHMETIC_TOPICS, **CONVERSION_TOPICS}
PAGES.update(CONVERSION_PAGES)
TABLES.update(CONVERSION_TABLES)
BLOCKS.update(CONVERSION_BLOCKS)
PAGES.update(ARITHMETIC_PAGES)
TABLES.update(ARITHMETIC_TABLES)
BLOCKS.update(ARITHMETIC_BLOCKS)


def _blocks(key):
    groups = BLOCKS[key]
    size = 40
    width = size*sum(len(bits) for bits, _ in groups) + 10*(len(groups)-1) + 8
    parts = ['<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
             f'viewBox="0 0 {width} 94" class="plots" role="img" aria-labelledby="bits-title">',
             '<title id="bits-title">' + escape(', '.join(
                 bits + ' → ' + label for bits, label in groups)) + '</title>',
             '<g fill="currentColor" text-anchor="middle" font-size="18">']
    x = 4
    for i, (bits, label) in enumerate(groups):
        style = 'first' if i % 2 == 0 else 'second'
        w = size*len(bits)
        parts.append(f'<rect class="{style}" x="{x}" y="5" width="{w}" height="41" rx="4" fill-opacity="0.17"/>')
        for j, bit in enumerate(bits):
            parts.append(f'<text x="{x+(j+0.5)*size}" y="32">{bit}</text>')
        parts.append(f'<path class="{style}" d="M{x} 51 v5 h{w} v-5" fill-opacity="0"/>')
        font = 13 if len(bits) == 1 else 17
        parts.append(f'<text x="{x+w/2}" y="79" font-size="{font}" font-weight="bold">{escape(label)}</text>')
        x += w+10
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


def radix_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if key in BLOCKS and mathjax:
        parts.append(_blocks(key))
    elif key in TABLES:
        parts.append(_table(key))
    parts.append('<p class="note">' + escape(page.explanation) + '</p>')
    children = SUBTOPICS.get(key) or BRANCHES.get(key)
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[k].title) + '</li>' for k in children) + '</ul>')
    return ''.join(parts)


def radix_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = radix_body(key, bool(scripts))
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
.first {{ fill:{blue}; stroke:{blue}; stroke-width:1.6; }}
.second {{ fill:{accent}; stroke:{accent}; stroke-width:1.6; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
