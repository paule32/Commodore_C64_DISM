"""Lernseiten zu den Binärpräfixen. Die Stammdaten stammen aus der bestehenden Tafel."""
from decimal import Decimal
from html import escape
from typing import NamedTuple, Optional

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from binary_prefixes_fact import BINARY_GROUPS, BinaryPrefix
from si_prefixes_fact import PREFIX_GROUPS
from symbol_diagrams import path, text


ROOT = 'binary_prefixes'
_SMALL, _LARGE, _PRACTICE = 'binary_small', 'binary_large', 'binary_practice'
_SI = {p.exponent: p.symbol + 'B' for _, rows in PREFIX_GROUPS for p in rows}


class Equation(NamedTuple):
    plain: str
    tex: str


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: Equation
    question: str
    step: Equation
    result: Equation
    note: str
    prefix: Optional[BinaryPrefix] = None


def _integer(n):
    return f'{n:,}'.replace(',', ' ')


def _number_tex(n):
    return _integer(n).replace(' ', r'\,')


def _unit_tex(symbol):
    return r'\,\mathrm{' + symbol + '}'


# Zusatzaufgaben beziehen sich jeweils auf eine andere Anwendung als die Hauptrechnung.
_EXERCISES = {
    'Ki': ('Wie viele Seiten zu je 256 Byte passen in 64 KiB?',
           Equation('65 536 / 256 = 256 Seiten', r'\frac{65\,536}{256}=256\,\mathrm{Seiten}')),
    'Mi': ('Wie viele KiB belegt ein Bild mit 1 024 × 1 024 Pixeln und einem Byte je Pixel ohne Zusatzdaten?',
           Equation('1 024² B = 1 MiB = 1 024 KiB',
                    r'1\,024^2\,\mathrm{B}=1\,\mathrm{MiB}=1\,024\,\mathrm{KiB}')),
    'Gi': ('Wie viele Dateien zu je 256 MiB passen ohne Verschnitt in 2 GiB?',
           Equation('2 · 1 024 / 256 = 8 Dateien', r'\frac{2\cdot1\,024}{256}=8\,\mathrm{Dateien}')),
    'Ti': ('Wie viele GiB sind drei Viertel eines TiB?',
           Equation('3/4 · 1 024 GiB = 768 GiB', r'\frac34\cdot1\,024\,\mathrm{GiB}=768\,\mathrm{GiB}')),
    'Pi': ('Wie viele TiB bleiben von 1 PiB übrig, wenn 300 TiB belegt sind?',
           Equation('(1 024 − 300) TiB = 724 TiB', r'(1\,024-300)\,\mathrm{TiB}=724\,\mathrm{TiB}')),
    'Ei': ('Welche Gesamtgröße haben acht Archive zu je 256 PiB?',
           Equation('8 · 256 PiB = 2 048 PiB = 2 EiB',
                    r'8\cdot256\,\mathrm{PiB}=2\,048\,\mathrm{PiB}=2\,\mathrm{EiB}')),
    'Zi': ('Wie viele EiB erhält jede von 16 gleich großen Partitionen eines theoretischen Speichers von 1 ZiB?',
           Equation('1 024 EiB / 16 = 64 EiB', r'\frac{1\,024\,\mathrm{EiB}}{16}=64\,\mathrm{EiB}')),
    'Yi': ('Wie viele EiB entsprechen 1 YiB? Überspringe die Zwischenstufe ZiB.',
           Equation('1 YiB = 1 024² EiB = 1 048 576 EiB',
                    r'1\,\mathrm{YiB}=1\,024^2\,\mathrm{EiB}=1\,048\,576\,\mathrm{EiB}')),
    'Ri': ('Wie viele Adressbits benötigt die Hälfte eines byteweise adressierten Raums von 1 RiB?',
           Equation('2⁹⁰ B / 2 = 2⁸⁹ B ⇒ 89 Bit',
                    r'\frac{2^{90}\,\mathrm{B}}2=2^{89}\,\mathrm{B}\implies89\,\mathrm{bit}')),
    'Qi': ('Wie viele gleich große Bereiche von je 256 RiB lassen sich aus einem theoretischen Raum von 1 QiB bilden?',
           Equation('1 024 / 256 = 4 Bereiche', r'\frac{1\,024}{256}=4\,\mathrm{Bereiche}')),
}


def _prefix_lesson(p):
    unit = p.symbol + 'B'
    exp = p.exponent
    level = exp // 10
    size = 1 << exp
    power, power_tex = p.power
    suffix = _unit_tex(unit)
    formula = Equation(
        f'1 {unit} = {power} B = {_integer(size)} B',
        '1' + suffix + '=' + power_tex + _unit_tex('B') + '=' + _number_tex(size) + _unit_tex('B'))
    definition = (f'{p.name} ({p.symbol}) ist das Binärpräfix der Stufe {level}. '
                  f'Es multipliziert die angegebene Einheit mit {power}. '
                  f'Ein {p.name}byte ({unit}) entspricht 1 024 {p.target}.')
    if exp >= 70:
        question = (f'Wie groß ist ein theoretischer Adressraum mit {exp} Adressbits in {p.target}, '
                    'wenn jede Adresse genau ein Byte bezeichnet?')
        step = Equation(f'{power} B = 2^({exp} − {exp-10}) {p.target} = 2¹⁰ {p.target}',
                        power_tex + _unit_tex('B') + f'=2^{{{exp}-{exp-10}}}' +
                        _unit_tex(p.target) + '=2^{10}' + _unit_tex(p.target))
        note = (f'Die Adressen beginnen bei 0 und enden bei {power} − 1. '
                'Die Rechnung beschreibt die Zahl der möglichen Bytepositionen. '
                'Wie viele davon tatsächlich mit Speicher belegt sind, hängt vom System ab.')
    else:
        target = 'Byte' if p.target == 'B' else p.target
        question = f'{p.context} · Wie viele {target} entsprechen {p.amount} {unit}?'
        step = Equation(f'{p.amount} {unit} = {p.amount} · 2¹⁰ {p.target}',
                        str(p.amount) + suffix + '=' + str(p.amount) + r'\cdot2^{10}' +
                        _unit_tex(p.target))
        note = {
            'Ki': 'Die 64 KiB des C64 beschreiben die Größe des Arbeitsspeichers. Für ein BASIC-Programm steht nur ein Teil davon zur Verfügung.',
            'Mi': 'In Byte ergibt sich die Dateigröße durch eine weitere Multiplikation mit 1 024. Die Bilddatei belegt genau 3 145 728 Byte.',
            'Gi': 'Bei einer Aufteilung in vier gleich große Speicherbereiche entfallen 4 GiB oder 4 096 MiB auf jeden Bereich.',
            'Ti': 'Hier ist die Kapazität ausdrücklich in TiB gegeben. Eine Angabe in TB verwendet den Dezimalfaktor 1 000 pro Stufe.',
            'Pi': 'Die Beispielkapazität entspricht der Summe von 4 096 Bereichen zu je 1 TiB. Redundanz und Verwaltungsdaten sind dabei nicht eingerechnet.',
            'Ei': 'Für eine Angabe in TiB folgt ein weiterer Schritt. Die beiden EiB entsprechen zusammen 2 097 152 TiB.',
        }[p.symbol]
    return Lesson(f'{p.name} ({p.symbol})', definition, formula, question, step,
                  Equation(p.example, p.example_tex), note, p)


def _key(p):
    return 'binary_' + p.name.lower()


PAGES = {
    _SMALL: Lesson(
        BINARY_GROUPS[0][0],
        'Ein Binärpräfix vor einer Einheit bezeichnet ein Vielfaches dieser Einheit. '
        'Jede Stufe erhöht den Exponenten der Zweierpotenz um zehn. Die Einheit ohne Präfix bildet Stufe 0.',
        Equation('Fₙ = 2^(10n) = 1 024ⁿ', r'F_n=2^{10n}=1\,024^n'),
        'Eine Datei ist 2 MiB groß. Wie viele Byte sind das?',
        Equation('2 MiB = 2 · 1 024 KiB = 2 048 KiB',
                 r'2\,\mathrm{MiB}=2\cdot1\,024\,\mathrm{KiB}=2\,048\,\mathrm{KiB}'),
        Equation('2 048 · 1 024 B = 2 097 152 B',
                 r'2\,048\cdot1\,024\,\mathrm{B}=2\,097\,152\,\mathrm{B}'),
        'Vom Mebibyte zum Byte sind es zwei Schritte. Multipliziere für jeden Schritt mit 1 024.'),
    _LARGE: Lesson(
        BINARY_GROUPS[1][0],
        'Auch oberhalb von Tebi ist jede Stufe das 1 024-Fache ihrer Vorgängerin. '
        'Der Quotient zweier Faktoren ergibt sich aus der Differenz ihrer Exponenten.',
        Equation('2ᵃ / 2ᵇ = 2ᵃ⁻ᵇ', r'\frac{2^a}{2^b}=2^{a-b}'),
        'Wie viele PiB entsprechen einem ZiB?',
        Equation('2⁷⁰ / 2⁵⁰ = 2²⁰ = 1 024²', r'\frac{2^{70}}{2^{50}}=2^{20}=1\,024^2'),
        Equation('1 ZiB = 1 048 576 PiB', r'1\,\mathrm{ZiB}=1\,048\,576\,\mathrm{PiB}'),
        'Der Weg von ZiB über EiB nach PiB umfasst zwei Stufen. Die großen Bytezahlen müssen dafür nicht ausgeschrieben werden.'),
    _PRACTICE: Lesson(
        'Umrechnen und Anwenden',
        'Eine Datenmenge bleibt beim Wechsel der Einheit gleich. Wird die gewählte Einheit größer, wird der Zahlenwert entsprechend kleiner.',
        Equation('Anzahl = Datenmenge / Größe einer Einheit',
                 r'N=\frac{\text{Datenmenge}}{\text{Größe einer Einheit}}'),
        'Ein Datenpuffer umfasst 8 192 Byte. Wie groß ist er in KiB?',
        Equation('1 KiB = 1 024 B', r'1\,\mathrm{KiB}=1\,024\,\mathrm{B}'),
        Equation('8 192 B / (1 024 B/KiB) = 8 KiB',
                 r'\frac{8\,192\,\mathrm{B}}{1\,024\,\mathrm{B}/\mathrm{KiB}}=8\,\mathrm{KiB}'),
        'Prüfe zuerst die Einheit, dann die Richtung der Umrechnung. Ein kleines i im Präfix kennzeichnet die binäre Stufe.'),
}

BRANCHES = {}
for group_key, (_, rows) in zip((_SMALL, _LARGE), BINARY_GROUPS):
    BRANCHES[group_key] = tuple(_key(row) for row in rows)
    PAGES.update({_key(row): _prefix_lesson(row) for row in rows})

APPLICATIONS = {
    'binary_bits': Lesson(
        'Bit und Byte',
        'Ein Bit kann die Werte 0 und 1 annehmen. Ein Byte (B) umfasst acht Bit. '
        'Ein Binärpräfix multipliziert die jeweilige Einheit mit derselben Zweierpotenz.',
        Equation('1 B = 8 bit, 1 KiB = 8 Kibit', r'1\,\mathrm{B}=8\,\mathrm{bit},\qquad 1\,\mathrm{KiB}=8\,\mathrm{Kibit}'),
        'Ein Speicherchip ist mit 64 Kibit angegeben. Wie viele KiB fasst er?',
        Equation('64 Kibit = 64 · 1 024 bit = 65 536 bit',
                 r'64\,\mathrm{Kibit}=64\cdot1\,024\,\mathrm{bit}=65\,536\,\mathrm{bit}'),
        Equation('65 536 bit / (8 bit/B) = 8 192 B = 8 KiB',
                 r'\frac{65\,536\,\mathrm{bit}}{8\,\mathrm{bit}/\mathrm{B}}=8\,192\,\mathrm{B}=8\,\mathrm{KiB}'),
        'Wenn das Präfix gleich bleibt, genügt die Division durch acht. Der Faktor 1 024 kürzt sich heraus.'),
    'binary_steps': Lesson(
        'Zwischen Binärpräfixen umrechnen',
        'Für einen Zahlenwert x auf Stufe n erhält man den Zahlenwert y auf Stufe m durch den Faktor 1 024 hoch (n − m). Byte hat die Stufe 0.',
        Equation('y = x · 1 024^(n − m)', r'y=x\cdot1\,024^{n-m}'),
        'Wandle 3 GiB direkt in KiB um.',
        Equation('n = 3, m = 1, n − m = 2', r'n=3,\quad m=1,\quad n-m=2'),
        Equation('3 GiB = 3 · 1 024² KiB = 3 145 728 KiB',
                 r'3\,\mathrm{GiB}=3\cdot1\,024^2\,\mathrm{KiB}=3\,145\,728\,\mathrm{KiB}'),
        'Der Rückweg führt über MiB zu GiB. Teile zweimal durch 1 024, um wieder 3 GiB zu erhalten.'),
    'binary_fraction': Lesson(
        'Bruchteile und gemischte Einheiten',
        'Ein Bruchteil einer größeren Einheit lässt sich in der nächsten kleineren Einheit ausdrücken. '
        'Für eine gemischte Angabe trennt man den ganzzahligen Anteil a vom Rest r mit 0 ≤ r < 1.',
        Equation('(a + r) MiB = a MiB + (1 024 · r) KiB',
                 r'(a+r)\,\mathrm{MiB}=a\,\mathrm{MiB}+(1\,024\cdot r)\,\mathrm{KiB}'),
        'Zerlege 2,75 MiB in ganze MiB und den Rest in KiB.',
        Equation('0,75 · 1 024 = 768', r'0{,}75\cdot1\,024=768'),
        Equation('2,75 MiB = 2 MiB + 768 KiB = 2 816 KiB',
                 r'2{,}75\,\mathrm{MiB}=2\,\mathrm{MiB}+768\,\mathrm{KiB}=2\,816\,\mathrm{KiB}'),
        'Die Gegenprobe ergibt 2 816 geteilt durch 1 024, also genau 2,75.'),
    'binary_si': Lesson(
        'Binärpräfixe und SI-Präfixe',
        'Ein dezimales Kilobyte (kB) umfasst 1 000 Byte, ein Kibibyte (KiB) dagegen 1 024 Byte. '
        'Für die Stufe n ergeben sich daraus zwei verschiedene Faktoren.',
        Equation('F_bin = 1 024ⁿ, F_dez = 1 000ⁿ', r'F_{\mathrm{bin}}=1\,024^n,\qquad F_{\mathrm{dez}}=1\,000^n'),
        'Ein Laufwerk ist mit 1 TB angegeben. Wie viele GiB entsprechen dieser Bytezahl?',
        Equation('1 TB = 10¹² B, 1 GiB = 2³⁰ B', r'1\,\mathrm{TB}=10^{12}\,\mathrm{B},\quad1\,\mathrm{GiB}=2^{30}\,\mathrm{B}'),
        Equation('1 TB = (10¹² / 2³⁰) GiB ≈ 931,32 GiB',
                 r'1\,\mathrm{TB}=\frac{10^{12}}{2^{30}}\,\mathrm{GiB}\approx931{,}32\,\mathrm{GiB}'),
        'Die beiden Angaben beschreiben dieselbe Bytezahl. Dateisystem und reservierter Platz sind in dieser Rechnung noch nicht berücksichtigt.'),
    'binary_address': Lesson(
        'Adressraum und Speichergrenzen',
        'Mit n Adressbits gibt es 2ⁿ verschiedene Bitmuster. Bei byteweiser Adressierung steht jedes Muster für genau eine Byteposition.',
        Equation('N = 2ⁿ, letzte Adresse = 2ⁿ − 1', r'N=2^n,\qquad A_{\max}=2^n-1'),
        'Wie groß ist ein 16-Bit-Adressraum von 0x0000 bis 0xFFFF einschließlich beider Grenzen?',
        Equation('65 535 − 0 + 1 = 65 536', r'65\,535-0+1=65\,536'),
        Equation('2¹⁶ B = 65 536 B = 64 KiB', r'2^{16}\,\mathrm{B}=65\,536\,\mathrm{B}=64\,\mathrm{KiB}'),
        'Die Adresse null zählt mit. Durch Bankumschaltung können im selben Adressbereich zu verschiedenen Zeiten unterschiedliche Speicherbereiche sichtbar sein.'),
    'binary_blocks': Lesson(
        'Blöcke und Speicherbedarf',
        'Bei festen Blockgrößen wird auch der letzte, nur teilweise gefüllte Block vollständig belegt. Für D Byte Nutzdaten und s Byte pro Block rundet man den Quotienten nach oben.',
        Equation('N = ⌈D/s⌉, belegt = N · s', r'N=\left\lceil\frac Ds\right\rceil,\qquad D_{\mathrm{belegt}}=N\cdot s'),
        'Eine Datei hat 10 KiB. Wie viel Platz benötigt sie bei 4 KiB je Block ohne zusätzliche Verwaltungsdaten?',
        Equation('N = ⌈10/4⌉ = ⌈2,5⌉ = 3', r'N=\left\lceil\frac{10}4\right\rceil=\lceil2{,}5\rceil=3'),
        Equation('3 · 4 KiB = 12 KiB, Rest = 2 KiB',
                 r'3\cdot4\,\mathrm{KiB}=12\,\mathrm{KiB},\quad(12-10)\,\mathrm{KiB}=2\,\mathrm{KiB}'),
        'Zwei Blöcke sind voll. Im dritten liegen 2 KiB Daten und 2 KiB bleiben ungenutzt.'),
    'binary_rate': Lesson(
        'Datenrate und Übertragungszeit',
        'Bei konstanter Nutzdatenrate R ist die benötigte Zeit t der Quotient aus Datenmenge D und Datenrate. Beide Größen müssen dieselbe Dateneinheit verwenden.',
        Equation('t = D/R', r't=\frac DR'),
        'Eine Datei von 12 MiB wird mit 8 Mbit/s übertragen. Wie lange dauert das ohne Protokollaufwand?',
        Equation('12 MiB = 12 · 2²⁰ · 8 bit = 100 663 296 bit',
                 r'12\,\mathrm{MiB}=12\cdot2^{20}\cdot8\,\mathrm{bit}=100\,663\,296\,\mathrm{bit}'),
        Equation('t = 100 663 296 bit / (8 000 000 bit/s) = 12,582912 s',
                 r't=\frac{100\,663\,296\,\mathrm{bit}}{8\,000\,000\,\mathrm{bit/s}}=12{,}582912\,\mathrm{s}'),
        'Das M in Mbit/s steht für eine Million. Bei 8 Mibit/s wären es genau 12 Sekunden.'),
    'binary_image': Lesson(
        'Speicherbedarf eines Bildes',
        'Bei einem unkomprimierten Bild ohne Zeilenauffüllung bestimmt die Pixelzahl zusammen mit der Farbtiefe den Speicherbedarf. '
        'Hier bezeichnet b die Anzahl der Bit je Pixel, w die Breite und h die Höhe in Pixeln.',
        Equation('N in Byte = ⌈w · h · b / 8⌉', r'N_{\mathrm{Byte}}=\left\lceil\frac{w\cdot h\cdot b}{8}\right\rceil'),
        'Wie groß ist ein Bildpuffer für 1 024 × 768 Pixel mit 32 Bit je Pixel?',
        Equation('32 bit = 4 B, 1 024 · 768 · 4 = 3 145 728',
                 r'32\,\mathrm{bit}=4\,\mathrm{B},\quad1\,024\cdot768\cdot4=3\,145\,728'),
        Equation('3 145 728 B = 3 072 KiB = 3 MiB',
                 r'3\,145\,728\,\mathrm{B}=3\,072\,\mathrm{KiB}=3\,\mathrm{MiB}'),
        'Für zwei gleich große Bildpuffer werden 6 MiB benötigt. Dateikopf, Palette oder Kompression können die Größe einer gespeicherten Datei ändern.'),
}
BRANCHES[_PRACTICE] = tuple(APPLICATIONS)
PAGES.update(APPLICATIONS)


def _size_comparison(p):
    """Prozentangabe mit der Dezimaleinheit als festem Bezugswert."""
    level = p.exponent // 10
    binary, decimal = 1 << p.exponent, 1000 ** level
    si = _SI[3*level]
    excess = Decimal((binary-decimal)*100)/Decimal(decimal)
    percent = f'{excess:.3f}'.replace('.', ',').rstrip('0').rstrip(',')
    sign = '=' if excess == excess.quantize(Decimal('0.001')) else '≈'
    calculation = Equation(
        f'({p.power[0]} / 10^{3*level} − 1) · 100 % {sign} {percent} %',
        r'\left(\frac{' + p.power[1] + '}{10^{' + str(3*level) +
        r'}}-1\right)\cdot100\,\%' + ('=' if sign == '=' else r'\approx ') +
        percent.replace(',', '{,}') + r'\,\%')
    return si, calculation


def _diagram(key, page):
    """Die Balken haben einen gemeinsamen Nullpunkt. Nur die Zeichnung verwendet Pixelwerte."""
    if page.prefix:
        p = page.prefix
        si = _SI[3*(p.exponent//10)]
        w = 340 * 1000**(p.exponent//10) / (1 << p.exponent)
        body = (text(47,73,'1 '+si) + text(47,162,'1 '+p.symbol+'B')
                + path(f'M94 46 h{w:.3f} v44 H94 Z','shape')
                + path('M94 135 H434 V179 H94 Z','shape')
                + path(f'M{94+w:.3f} 90 V198','guide')
                + path(f'M{94+w:.3f} 193 H434','measure')
                + text(264,229,'Gleicher Maßstab in Byte'))
        caption = 'Die markierte Strecke zeigt den Unterschied zur dezimalen Einheit.'
    elif key == 'binary_blocks':
        body = ''
        for i in range(3):
            x = 35+140*i
            body += text(x+65,62,'Block '+str(i+1))
            body += path(f'M{x} 84 h130 v66 h-130 Z')
            body += path(f'M{x} 84 h{130 if i<2 else 65} v66 H{x} Z','shape')
            body += text(x+65,180,'4 KiB' if i<2 else '2 KiB belegt')
        body += text(412,123,'frei')
        caption = 'Die freie Hälfte des letzten Blocks ist für diese Datei reserviert.'
    elif key in ('binary_steps', _SMALL, _PRACTICE):
        body = ''
        for i, unit in enumerate(('GiB','MiB','KiB','B')):
            x = 51+126*i
            body += path(f'M{x-31} 94 h62 v50 h-62 Z','shape') + text(x,124,unit)
            if i < 3:
                body += path(f'M{x+33} 111 h58 l-8 -6 m8 6 l-8 6 M{x+91} 128 h-58 l8 -6 m-8 6 l8 6','axis')
                body += text(x+63,81,'× 1 024')+text(x+63,172,'÷ 1 024')
        caption = 'Nach rechts multiplizierst du, nach links dividierst du.'
    elif key == 'binary_bits':
        body = ''.join(path(f'M{36+i*51} 82 h51 v68 h-51 Z','shape')+text(61+i*51,121,b)
                       for i,b in enumerate('01000001'))
        body += text(240,55,'8 Bit')+path('M36 164 v12 H444 v-12','measure')+text(240,206,'1 Byte')
        caption = 'Jede Stelle trägt genau ein Bit, unabhängig davon, ob dort 0 oder 1 steht.'
    elif key == 'binary_address':
        body = (path('M48 85 H432 V153 H48 Z','shape')
                + ''.join(path(f'M{48+i*24} 85 v68','grid') for i in range(1,16))
                + text(65,67,'0x0000') + text(414,67,'0xFFFF')
                + path('M48 164 v12 H432 v-12','measure')
                + text(240,205,'16 × 4 KiB = 64 KiB'))
        caption = 'Die 16 gleich großen Abschnitte umfassen jeweils 4 096 Adressen.'
    elif key == 'binary_fraction':
        body = ''
        for i in range(3):
            x = 32+i*142
            body += path(f'M{x} 88 h132 v58 h-132 Z')
            body += path(f'M{x} 88 h{132 if i<2 else 99} v58 H{x} Z','shape')
            body += ''.join(path(f'M{x+j*33} 88 v58','guide') for j in (1,2,3))
            body += text(x+66,174,'1 MiB' if i<2 else '768 KiB')
        caption = 'Jedes Viertel steht für 256 KiB. Elf Viertel ergeben 2,75 MiB.'
    elif key == 'binary_image':
        body = (path('M93 25 h256 v192 H93 Z','shape') + text(221,17,'1 024 Pixel')
                + text(404,128,'768 Pixel') + text(221,128,'3 MiB')
                + path('M93 28 H349','measure'))
        caption = 'Eine Zeile mit 1 024 Pixeln zu je 4 Byte belegt genau 4 KiB.'
    else:
        return ''
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" class="plots" '
            'role="img" aria-labelledby="sketch-title" viewBox="0 0 480 246">'
            f'<title id="sketch-title">{escape(page.title)}</title>'
            '<g fill="currentColor" text-anchor="middle" font-size="16">' + body +
            '</g></svg></div><p class="caption">'+escape(caption)+'</p>')


def binary_body(key, mathjax=False):
    lesson = PAGES[key]
    p = lesson.prefix
    sources = []
    items = []

    def equation(label, expr):
        if mathjax:
            sources.append((label, expr.tex))
            content = r'\[' + escape(expr.tex) + r'\]'
        else:
            content = escape(expr.plain)
        items.append('<div class="equation" align="center">'+content+'</div>')

    items.extend(['<h2>Definition</h2>', '<p>'+escape(lesson.definition)+'</p>',
                  '<h2>Mathematische Formel</h2>'])
    equation('Formel', lesson.formula)
    if p:
        items.append('<p>Für Bit gilt derselbe Präfixfaktor. Ein Byte enthält acht Bit.</p>')
        unit = p.symbol
        equation('Bit und Byte', Equation(
            f'1 {unit}B = 8 {unit}bit = 2^{p.exponent+3} bit',
            '1'+_unit_tex(unit+'B')+'=8'+_unit_tex(unit+'bit')+
            f'=2^{{{p.exponent+3}}}'+_unit_tex('bit')))
    items.extend(['<h2>Beispiel</h2>', '<p>'+escape(lesson.question)+'</p>'])
    equation('Rechenweg', lesson.step)
    equation('Ergebnis', lesson.result)
    items.append('<p class="note">'+escape(lesson.note)+'</p>')
    if p:
        si, comparison = _size_comparison(p)
        items.append(f'<h2>{p.symbol}B und {si} im Vergleich</h2>')
        items.append(f'<p>Um wie viel Prozent ist 1 {p.symbol}B größer als 1 {si}? '
                     f'Die Bezugsgröße ist 1 {si} mit {_integer(1000**(p.exponent//10))} Byte.</p>')
        equation('Unterschied in Prozent', comparison)
    if mathjax:
        items.append(_diagram(key, lesson))
    if key in BRANCHES:
        items.append('<h2>Themen dieser Gruppe</h2>')
        items.append('<div class="scroll"><table cellspacing="0" cellpadding="6">')
        if key == _PRACTICE:
            items.append('<tr><th>Thema</th><th>Aufgabe</th></tr>')
            for child in BRANCHES[key]:
                row = PAGES[child]
                items.append('<tr><td>'+escape(row.title)+'</td><td>'+escape(row.question)+'</td></tr>')
        else:
            items.append('<tr><th>Präfix</th><th>Faktor</th><th>Einheit</th></tr>')
            for child in BRANCHES[key]:
                row = PAGES[child]
                prefix = row.prefix
                factor = r'\('+prefix.power[1]+r'\)' if mathjax else prefix.power[0]
                items.append(f'<tr><td>{row.title}</td><td>{factor}</td>'
                             f'<td>1 {prefix.symbol}B = 1 024 {prefix.target}</td></tr>')
        items.append('</table></div>')
    if p:
        task, answer = _EXERCISES[p.symbol]
        items.extend(('<h2>Übung</h2>', '<p>'+escape(task)+'</p>'))
        items.append('<details><summary>Lösung anzeigen</summary>' if mathjax else '<b>Lösung</b>')
        equation('Lösung der Übung', answer)
        if mathjax:
            items.append('</details>')
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for name, tex in sources:
            items.append('<p>'+escape(name)+'</p><pre><code>'+escape(tex)+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def binary_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = binary_body(key, bool(scripts))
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
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; overflow-wrap:anywhere; }}
th {{ background:{panel}; }}
td:first-child {{ text-align:left; }}
details {{ margin:1em 0; padding:9px; border-top:1px solid {line}; }}
summary {{ cursor:pointer; color:{accent}; }}
pre {{ padding:10px; background:{panel}; white-space:pre-wrap; overflow-wrap:anywhere; user-select:all; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
