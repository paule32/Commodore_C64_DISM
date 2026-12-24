"""Mathematische Konstanten im Faktenbaum. Tafel und Detailseiten nutzen dieselben Daten."""
from html import escape
from typing import NamedTuple, Optional

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from constant_diagrams import diagram
from math_constants_fact import CONSTANT_GROUPS, Constant, constant_value, math_constants_html

ROOT = 'math_constants'
_BASE = {c.symbol: c for _, rows in CONSTANT_GROUPS for c in rows}


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: str
    plain: str
    question: str
    example: str
    result: str
    explanation: str
    entry: Optional[Constant] = None


def _lesson(entry, formula, plain, explanation, question=None, example=None, result=None):
    """Bei älteren Einträgen bleibt die bisherige Aufgabe als zweites Beispiel erhalten."""
    return Lesson(entry.name, entry.meaning, formula, plain, question or entry.context,
                  example or entry.example_tex, result or entry.example, explanation, entry)


PAGES = {
    'constant_geometry': Lesson(
        'Geometrie',
        'Bei ähnlichen Figuren bleiben die Verhältnisse entsprechender Längen gleich. Für Kreise ist das Verhältnis von Umfang U zu Durchmesser d immer π. Mit dem Radius r lässt sich derselbe Umfang über τ berechnen.',
        r'U=\pi d=\tau r,\qquad d=2r',
        'U = πd = τr,  d = 2r',
        'Berechne den Umfang eines Kreises mit 4 cm Radius auf beiden Wegen.',
        r'U=8\pi\,\mathrm{cm}=4\tau\,\mathrm{cm}\approx25{,}13\,\mathrm{cm}',
        'U = 8π cm = 4τ cm ≈ 25,13 cm',
        'Der Faktor vor π ist doppelt so groß wie der Faktor vor τ. Der Kreis bleibt derselbe.'),
    'constant_pi': _lesson(
        _BASE['π'],
        r'\pi=\frac{U}{d},\qquad A=\pi r^2',
        'π = U/d,  A = πr²',
        'Für den Umfang verwendet man den Durchmesser, für die Fläche den quadrierten Radius. Runde erst nach der Multiplikation.',
        'Wie groß ist die Fläche des Kreises mit 6 cm Durchmesser?',
        r'r=3\,\mathrm{cm},\quad A=\pi\cdot3^2\,\mathrm{cm}^2=9\pi\,\mathrm{cm}^2\approx28{,}27\,\mathrm{cm}^2',
        'r = 3 cm,  A = π · 3² cm² = 9π cm² ≈ 28,27 cm²'),
    'constant_tau': _lesson(
        _BASE['τ'],
        r'\tau=\frac{U}{r}=2\pi,\qquad s=r\alpha',
        'τ = U/r = 2π,  s = rα',
        'Eine volle Drehung entspricht τ Radiant. Für einen Viertelkreis teilt man diesen Winkel durch vier.',
        'Wie lang ist ein Viertel des Kreisumfangs bei r = 8 cm? Setze den Winkel α im Bogenmaß ein.',
        r's=8\cdot\frac{\tau}{4}\,\mathrm{cm}=2\tau\,\mathrm{cm}=4\pi\,\mathrm{cm}\approx12{,}57\,\mathrm{cm}',
        's = 8 · τ/4 cm = 2τ cm = 4π cm ≈ 12,57 cm'),
    'constant_rt2': _lesson(
        _BASE['√2'],
        r'd^2=a^2+a^2=2a^2,\qquad \frac da=\sqrt2',
        'd² = a² + a² = 2a²,  d/a = √2',
        'Die Diagonale zerlegt das Quadrat in zwei gleichschenklige rechtwinklige Dreiecke. Der Faktor √2 folgt aus dem Satz des Pythagoras.',
        'Welche Seitenlänge hat ein Quadrat mit 10 cm Diagonale?',
        r'a=\frac{10}{\sqrt2}\,\mathrm{cm}=5\sqrt2\,\mathrm{cm}\approx7{,}07\,\mathrm{cm}',
        'a = 10/√2 cm = 5√2 cm ≈ 7,07 cm'),
    'constant_rt3': _lesson(
        _BASE['√3'],
        r'd=\sqrt{a^2+a^2+a^2}=a\sqrt3',
        'd = √(a² + a² + a²) = a√3',
        'Die Flächendiagonale hat das Quadrat 2a². Für die Raumdiagonale kommt noch das Quadrat der dritten Kante hinzu.',
        'Wie lang ist die Kante eines Würfels mit der Raumdiagonale 9 cm?',
        r'a=\frac{9}{\sqrt3}\,\mathrm{cm}=3\sqrt3\,\mathrm{cm}\approx5{,}20\,\mathrm{cm}',
        'a = 9/√3 cm = 3√3 cm ≈ 5,20 cm'),
    'constant_rt5': _lesson(
        Constant(
            'Wurzel aus fünf',
            '√5',
            r'\sqrt5',
            '2,23606798',
            'Die positive Zahl mit dem Quadrat 5 ist das Verhältnis der Diagonale zur kürzeren Seite eines Rechtecks mit Seitenverhältnis 2 zu 1.',
            'Ein Rechteck ist 6 cm breit und 3 cm hoch. Wie lang ist die Diagonale?',
            'd = √(36 + 9) cm = 3√5 cm ≈ 6,71 cm',
            r'd=\sqrt{36+9}\,\mathrm{cm}=3\sqrt5\,\mathrm{cm}\approx6{,}71\,\mathrm{cm}'),
        r'd=\sqrt{(2a)^2+a^2}=a\sqrt5',
        'd = √((2a)² + a²) = a√5',
        'Aus 45 = 9 · 5 lässt sich der quadratische Faktor 9 als 3 vor die Wurzel ziehen.'),
    'constant_rt10': _lesson(
        Constant(
            'Wurzel aus zehn',
            '√10',
            r'\sqrt{10}',
            '3,16227766',
            'Die positive Quadratwurzel von 10 ist das Verhältnis der Diagonale zur kürzeren Seite eines Rechtecks mit Seitenverhältnis 3 zu 1.',
            'Wie lang ist eine direkte Strecke mit 6 m waagerechtem und 2 m senkrechtem Abstand?',
            'd = √(6² + 2²) m = 2√10 m ≈ 6,32 m',
            r'd=\sqrt{6^2+2^2}\,\mathrm{m}=2\sqrt{10}\,\mathrm{m}\approx6{,}32\,\mathrm{m}'),
        r'd=\sqrt{(3a)^2+a^2}=a\sqrt{10}',
        'd = √((3a)² + a²) = a√10',
        'Die beiden Abstände haben den gemeinsamen Faktor 2. Die direkte Strecke ist damit doppelt so lang wie die Diagonale eines Rechtecks von 3 m mal 1 m.'),
    'constant_algebra': Lesson(
        'Algebra',
        'Eine algebraische Zahl ist eine Lösung einer von null verschiedenen Polynomgleichung mit ganzzahligen Koeffizienten. Eine zusätzliche Bedingung wie x > 0 kann die gesuchte Lösung eindeutig festlegen.',
        r'x^2-2x-1=0\iff(x-1)^2=2',
        'x² − 2x − 1 = 0 ⇔ (x − 1)² = 2',
        'Welche der beiden Lösungen liefert ein positives Längenverhältnis?',
        r'x=1\pm\sqrt2,\qquad x_+=1+\sqrt2\approx2{,}4142',
        'x = 1 ± √2,  x₊ = 1 + √2 ≈ 2,4142',
        'Die andere Lösung ist negativ. Für den silbernen Schnitt verwendet man daher nur das Pluszeichen.'),
    'constant_gold': _lesson(
        _BASE['φ'],
        r'\varphi=\frac{1+\sqrt5}{2},\qquad \varphi^2=\varphi+1',
        'φ = (1 + √5)/2,  φ² = φ + 1',
        'Addiert man beide Teile, erhält man rund 16,18 cm. Die ganze Strecke geteilt durch 10 cm ergibt dasselbe Verhältnis wie 10 cm geteilt durch b.',
        'Eine Strecke ist im goldenen Schnitt geteilt. Der längere Teil misst 10 cm. Welche Länge hat der kürzere Teil?',
        r'b=\frac{10}{\varphi}\,\mathrm{cm}=10(\varphi-1)\,\mathrm{cm}\approx6{,}18\,\mathrm{cm}',
        'b = 10/φ cm = 10(φ − 1) cm ≈ 6,18 cm'),
    'constant_silver': _lesson(
        _BASE['δₛ'],
        r'\delta_s=1+\sqrt2,\qquad \delta_s^2=2\delta_s+1',
        'δₛ = 1 + √2,  δₛ² = 2δₛ + 1',
        'Entfernt man zwei Quadrate mit je 5 cm Seitenlänge, bleibt ein 5 cm mal etwa 2,07 cm großes Rechteck mit demselben Seitenverhältnis.',
        'Ein Rechteck hat die Seiten im Verhältnis δₛ zu 1. Wie lang ist die längere Seite bei 5 cm Breite?',
        r'l=5\delta_s\,\mathrm{cm}=5(1+\sqrt2)\,\mathrm{cm}\approx12{,}07\,\mathrm{cm}',
        'l = 5δₛ cm = 5(1 + √2) cm ≈ 12,07 cm'),
    'constant_cube2': _lesson(
        _BASE['∛2'],
        r'b^3=2a^3\implies b=a\sqrt[3]{2}',
        'b³ = 2a³ ⇒ b = a∛2',
        'Eine Verdopplung der Kante würde das Volumen verachtfachen. Die Kubikwurzel liefert genau den benötigten Längenfaktor.',
        'Kontrolliere die Verdopplung eines Würfelvolumens bei einer Ausgangskante von 3 cm.',
        r'V=(3\sqrt[3]{2})^3\,\mathrm{cm}^3=27\cdot2\,\mathrm{cm}^3=54\,\mathrm{cm}^3',
        'V = (3∛2)³ cm³ = 27 · 2 cm³ = 54 cm³'),
    'constant_imag': _lesson(
        _BASE['i'],
        r'i^2=-1,\qquad i^3=-i,\qquad i^4=1',
        'i² = −1,  i³ = −i,  i⁴ = 1',
        'Im komplexen Koordinatensystem dreht die Multiplikation mit i um 90° gegen den Uhrzeigersinn. Vier Drehungen führen zum Startpunkt zurück.',
        'Vereinfache i hoch 23, ohne 23 Faktoren einzeln auszumultiplizieren.',
        r'i^{23}=(i^4)^5\cdot i^3=1^5\cdot(-i)=-i',
        'i²³ = (i⁴)⁵ · i³ = 1⁵ · (−i) = −i'),
    'constant_cube3': _lesson(
        Constant(
            'Kubikwurzel aus drei',
            '∛3',
            r'\sqrt[3]{3}',
            '1,44224957',
            'Die Kubikwurzel aus 3 ist die positive Zahl mit der dritten Potenz 3. Sie ist der Längenfaktor für die Verdreifachung des Volumens ähnlicher Körper.',
            'Das Volumen eines Würfels mit 2 cm Kantenlänge soll sich verdreifachen. Welche Kante ist nötig?',
            'b = 2∛3 cm ≈ 2,8845 cm',
            r'b=2\sqrt[3]{3}\,\mathrm{cm}\approx2{,}8845\,\mathrm{cm}'),
        r'b^3=3a^3\implies\frac ba=\sqrt[3]{3}',
        'b³ = 3a³ ⇒ b/a = ∛3',
        'Der ursprüngliche Würfel hat 8 cm³ Volumen. Die neue Kante ergibt beim Kubieren exakt 24 cm³.'),
    'constant_fourth': _lesson(
        Constant(
            'Vierte Wurzel aus zwei',
            '⁴√2',
            r'\sqrt[4]{2}',
            '1,18920712',
            'Die vierte Wurzel aus 2 ist der positive Faktor, der bei vier aufeinanderfolgenden Multiplikationen eine Verdopplung bewirkt.',
            'Ein Messwert verdoppelt sich in vier gleich langen Schritten bei konstantem Wachstumsfaktor. Wie groß ist die prozentuale Zunahme pro Schritt?',
            'p = (⁴√2 − 1) · 100 % ≈ 18,92 %',
            r'p=(\sqrt[4]{2}-1)\cdot100\,\%\approx18{,}92\,\%'),
        r'q=\sqrt[4]{2}=\sqrt{\sqrt2},\qquad q^4=2',
        'q = ⁴√2 = √(√2),  q⁴ = 2',
        'Jeder Schritt bezieht sich auf den bereits gewachsenen Wert. Nach zwei Schritten ist der Ausgangswert mit √2 multipliziert.'),
    'constant_growth': Lesson(
        'Logarithmen und Wachstum',
        'Ein Logarithmus gibt an, welcher Exponent zu einer festen Basis einen bestimmten Wert erzeugt. Beim Wechsel der Basis treten feste Umrechnungsfaktoren auf.',
        r'\log_b x=\frac{\ln x}{\ln b},\qquad x>0,\quad b>0,\quad b\ne1',
        'logᵦ x = ln x / ln b,  x > 0, b > 0, b ≠ 1',
        'Bestimme den Zweierlogarithmus von 8 über natürliche Logarithmen.',
        r'\log_2 8=\frac{\ln8}{\ln2}=\frac{3\ln2}{\ln2}=3',
        'log₂ 8 = ln 8 / ln 2 = 3 ln 2 / ln 2 = 3',
        'Die Gegenprobe ist 2³ = 8. Die Basis bestimmt, in welcher Einheit man den Exponenten misst.'),
    'constant_e': _lesson(
        _BASE['e'],
        r'e=\lim_{n\to\infty}\left(1+\frac1n\right)^n,\qquad\ln e=1',
        'e = lim(n → ∞) (1 + 1/n)ⁿ,  ln e = 1',
        'Bei 100 Schritten ist der Wert noch um etwa 0,01347 kleiner als e. Je feiner man unterteilt, desto näher kommt die Folge dem Grenzwert.',
        'Wie nahe kommt der Ausdruck bei n = 100 dem Grenzwert?',
        r'\left(1+\frac1{100}\right)^{100}\approx2{,}70481<e',
        '(1 + 1/100)¹⁰⁰ ≈ 2,70481 < e'),
    'constant_ln2': _lesson(
        _BASE['ln 2'],
        r'e^{\ln 2}=2,\qquad T=\frac{\ln 2}{k}',
        'e^(ln 2) = 2,  T = ln 2 / k',
        'Der Anfangswert kürzt sich heraus. Für diese Verdopplungsformel ist die stetige Wachstumsrate k positiv.',
        'Eine Größe wächst nach N(t) = N₀ · e^(kt). Wie lange dauert eine Verdopplung bei k = 0,2 pro Stunde?',
        r'T=\frac{\ln 2}{0{,}2}\,\mathrm{h}\approx3{,}47\,\mathrm{h}',
        'T = (ln 2)/0,2 h ≈ 3,47 h'),
    'constant_ln10': _lesson(
        _BASE['ln 10'],
        r'e^{\ln10}=10,\qquad\ln x=\log_{10}(x)\cdot\ln10',
        'e^(ln 10) = 10,  ln x = log₁₀(x) · ln 10',
        'Positive Zahlen unter 1 haben einen negativen natürlichen Logarithmus. Die Zahl 0,01 ist der Kehrwert von 100.',
        'Berechne den natürlichen Logarithmus von 0,01.',
        r'\ln(0{,}01)=\ln(10^{-2})=-2\ln10\approx-4{,}6052',
        'ln(0,01) = ln(10⁻²) = −2 ln 10 ≈ −4,6052'),
    'constant_log10e': _lesson(
        _BASE['log₁₀ e'],
        r'\log_{10}e=\frac1{\ln10},\qquad\log_{10}x=\ln x\cdot\log_{10}e',
        'log₁₀ e = 1 / ln 10,  log₁₀ x = (ln x) · log₁₀ e',
        'Multipliziert man das ungerundete Ergebnis mit ln 10, erhält man wieder 5.',
        'Eine positive Zahl x hat den natürlichen Logarithmus 5. Wie groß ist ihr Zehnerlogarithmus?',
        r'\log_{10}x=5\log_{10}e\approx2{,}1715',
        'log₁₀ x = 5 log₁₀ e ≈ 2,1715'),
    'constant_ln3': _lesson(
        Constant(
            'Natürlicher Logarithmus von 3',
            'ln 3',
            r'\ln 3',
            '1,09861229',
            'Der natürliche Logarithmus von 3 ist der Exponent, mit dem die Basis e den Wert 3 ergibt. Er bestimmt die Verdreifachungszeit bei stetigem Wachstum.',
            'Wie lange dauert eine Verdreifachung bei einer positiven stetigen Rate von 0,2 pro Stunde?',
            'T = (ln 3)/0,2 h ≈ 5,4931 h',
            r'T=\frac{\ln3}{0{,}2}\,\mathrm{h}\approx5{,}4931\,\mathrm{h}'),
        r'e^{\ln3}=3,\qquad T=\frac{\ln3}{k}',
        'e^(ln 3) = 3,  T = ln 3 / k',
        'Setzt man diesen Zeitpunkt in den Wachstumsfaktor e^(0,2t) ein, ergibt sich bis auf die Rundung der Faktor 3.'),
    'constant_log2e': _lesson(
        Constant(
            'Zweierlogarithmus von e',
            'log₂ e',
            r'\log_2 e',
            '1,44269504',
            'Der Zweierlogarithmus von e ist der Kehrwert von ln 2. Er wandelt einen natürlichen Logarithmus in einen Logarithmus zur Basis 2 um.',
            'Wie viele Verdopplungen entsprechen einem Wachstumsfaktor von e³?',
            'log₂(e³) = 3 log₂ e ≈ 4,3281',
            r'\log_2(e^3)=3\log_2 e\approx4{,}3281'),
        r'\log_2 e=\frac1{\ln2},\qquad\log_2 x=\ln x\cdot\log_2 e',
        'log₂ e = 1 / ln 2,  log₂ x = (ln x) · log₂ e',
        'Der Faktor e³ liegt zwischen 16 und 32. Das Ergebnis liegt daher zwischen vier und fünf Verdopplungen.'),
    'constant_series': Lesson(
        'Reihen und Grenzwerte',
        'Eine unendliche Reihe erhält ihren Wert als Grenzwert ihrer Partialsummen, sofern dieser existiert. Für s > 1 liefert die Summe der Kehrwerte der s-ten Potenzen die reelle Zetafunktion.',
        r'\zeta(s)=\lim_{N\to\infty}\sum_{n=1}^{N}\frac1{n^s},\qquad s>1',
        'ζ(s) = lim(N → ∞) ∑ von n = 1 bis N 1/nˢ,  s > 1',
        'Berechne die Summe der ersten drei Terme für s = 2.',
        r'S_3=1+\frac14+\frac19=\frac{49}{36}\approx1{,}3611',
        'S₃ = 1 + 1/4 + 1/9 = 49/36 ≈ 1,3611',
        'Alle weiteren Summanden sind positiv. Die endliche Summe ist daher kleiner als der Grenzwert π²/6.'),
    'constant_z2': _lesson(
        _BASE['ζ(2)'],
        r'\zeta(2)=\sum_{n=1}^{\infty}\frac1{n^2}=\frac{\pi^2}{6}',
        'ζ(2) = ∑ von n = 1 bis ∞ 1/n² = π²/6',
        'Die geraden Indizes liefern genau ein Viertel der vollständigen Reihe. Subtrahiert man dieses Viertel, bleiben die ungeraden Indizes.',
        'Welchen Anteil liefern die ungeraden Indizes der Basler Summe?',
        r'1+\frac1{3^2}+\frac1{5^2}+\cdots=\left(1-\frac14\right)\zeta(2)=\frac{\pi^2}8\approx1{,}2337',
        '1 + 1/3² + 1/5² + … = (1 − 1/4)ζ(2) = π²/8 ≈ 1,2337'),
    'constant_z3': _lesson(
        _BASE['ζ(3)'],
        r'\zeta(3)=\sum_{n=1}^{\infty}\frac1{n^3}',
        'ζ(3) = ∑ von n = 1 bis ∞ 1/n³',
        'Jeder gerade Index hat die Form 2n. Wegen (2n)³ = 8n³ lässt sich der Faktor 1/8 vor die Summe ziehen.',
        'Wie groß ist die Summe der Kehrwerte der geraden Kubikzahlen?',
        r'\frac1{2^3}+\frac1{4^3}+\cdots=\frac{\zeta(3)}8\approx0{,}1503',
        '1/2³ + 1/4³ + … = ζ(3)/8 ≈ 0,1503'),
    'constant_catalan': _lesson(
        _BASE['G'],
        r'G=\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)^2}',
        'G = ∑ von k = 0 bis ∞ (−1)ᵏ/(2k + 1)²',
        'Bei dieser alternierenden Reihe nehmen die Beträge der Glieder ab. Die beiden Partialsummen liefern die Grenzen 0,90848 und 0,92889, jeweils nach außen gerundet.',
        'Grenze G mit der dritten und vierten Partialsumme ein.',
        r'1-\frac19+\frac1{25}-\frac1{49}<G<1-\frac19+\frac1{25}',
        '1 − 1/9 + 1/25 − 1/49 < G < 1 − 1/9 + 1/25'),
    'constant_gamma': _lesson(
        _BASE['γ'],
        r'H_n=\sum_{k=1}^{n}\frac1k,\qquad\gamma=\lim_{n\to\infty}(H_n-\ln n)',
        'Hₙ = ∑ von k = 1 bis n 1/k,  γ = lim(n → ∞) (Hₙ − ln n)',
        'Die Differenz liegt noch über γ. Für größere n nähert sie sich dem Grenzwert, obwohl sowohl Hₙ als auch ln n unbegrenzt wachsen.',
        'Wie groß ist die Differenz im Grenzausdruck bereits bei n = 10?',
        r'H_{10}-\ln10\approx2{,}928968-2{,}302585\approx0{,}626383',
        'H₁₀ − ln 10 ≈ 2,928968 − 2,302585 ≈ 0,626383'),
    'constant_z4': _lesson(
        Constant(
            'Summe der reziproken vierten Potenzen',
            'ζ(4)',
            r'\zeta(4)',
            '1,08232323',
            'Die Summe der Kehrwerte aller positiven vierten Potenzen ist der Wert der Zetafunktion an der Stelle 4.',
            'Wie groß ist die Summe über alle ungeraden Indizes?',
            '(1 − 1/16)ζ(4) = π⁴/96 ≈ 1,01468',
            r'\left(1-\frac1{16}\right)\zeta(4)=\frac{\pi^4}{96}\approx1{,}01468'),
        r'\zeta(4)=\sum_{n=1}^{\infty}\frac1{n^4}=\frac{\pi^4}{90}',
        'ζ(4) = ∑ von n = 1 bis ∞ 1/n⁴ = π⁴/90',
        'Bei geraden Indizes enthält der Nenner den Faktor 2⁴ = 16. Die geraden Terme tragen ein Sechzehntel bei.'),
    'constant_z6': _lesson(
        Constant(
            'Summe der reziproken sechsten Potenzen',
            'ζ(6)',
            r'\zeta(6)',
            '1,01734306',
            'Die Summe der Kehrwerte aller positiven sechsten Potenzen ist der Wert der Zetafunktion an der Stelle 6.',
            'Bestimme die Summe der Terme mit geradem Index.',
            '1/2⁶ + 1/4⁶ + … = ζ(6)/64 ≈ 0,015896',
            r'\frac1{2^6}+\frac1{4^6}+\cdots=\frac{\zeta(6)}{64}\approx0{,}015896'),
        r'\zeta(6)=\sum_{n=1}^{\infty}\frac1{n^6}=\frac{\pi^6}{945}',
        'ζ(6) = ∑ von n = 1 bis ∞ 1/n⁶ = π⁶/945',
        'Der erste Summand allein ist 1/64 = 0,015625. Die restlichen geraden Terme ergänzen nur noch rund 0,000271.'),
    'constant_angles': Lesson(
        'Trigonometrie und Winkelmaße',
        'Sinus und Kosinus hängen nur vom Winkel ab. Das gilt auch für den Tangens, sofern der Kosinus von null verschieden ist. Ein und derselbe Winkel kann im Gradmaß oder im Bogenmaß angegeben werden.',
        r'360^\circ=2\pi\,\mathrm{rad},\qquad180^\circ=\pi\,\mathrm{rad}',
        '360° = 2π rad,  180° = π rad',
        'Welchem Bogenmaß entspricht ein Drittel einer vollen Drehung?',
        r'120^\circ=\frac{120}{180}\pi\,\mathrm{rad}=\frac{2\pi}{3}\,\mathrm{rad}',
        '120° = (120/180)π rad = 2π/3 rad',
        'Die folgenden Umrechnungsfaktoren gelten für die Zahlenwerte der Winkel. Beim Einsetzen in Winkelfunktionen muss der Rechnermodus zur Einheit passen.'),
    'constant_deg': _lesson(
        Constant(
            'Bogenmaß eines Grades',
            'π/180',
            r'\frac{\pi}{180}',
            '0,01745329',
            'Ein Grad ist der 180. Teil eines gestreckten Winkels. Multipliziert man die Gradzahl d mit π/180, erhält man den Zahlenwert x in Radiant.',
            'Wandle 72° in das Bogenmaß um.',
            'x = 72 · π/180 = 2π/5 ≈ 1,25664',
            r'x=72\cdot\frac{\pi}{180}=\frac{2\pi}{5}\approx1{,}25664'),
        r'x=d\cdot\frac{\pi}{180}',
        'x = d · π/180',
        'Fünf solche Winkel ergeben eine volle Drehung. Deshalb ist auch das Bogenmaß ein Fünftel von 2π.'),
    'constant_rad': _lesson(
        Constant(
            'Gradzahl eines Radiants',
            '180/π',
            r'\frac{180}{\pi}',
            '57,29577951',
            'Ein Radiant entspricht dem Winkel, bei dem der Kreisbogen genauso lang wie der Radius ist. Der Faktor 180/π wandelt die Radiantzahl x in die Gradzahl d um.',
            'Wie viel Grad sind zwei Radiant?',
            '2 rad = (360/π)° ≈ 114,59°',
            r'2\,\mathrm{rad}=\left(\frac{360}{\pi}\right)^\circ\approx114{,}59^\circ'),
        r'd=x\cdot\frac{180}{\pi}',
        'd = x · 180/π',
        'Der Winkel liegt zwischen einem rechten und einem gestreckten Winkel. Die Rückrechnung mit π/180 liefert wieder 2.'),
    'constant_s45': _lesson(
        Constant(
            'Sinus und Kosinus von 45 Grad',
            '1/√2',
            r'\frac1{\sqrt2}',
            '0,70710678',
            'In einem gleichschenkligen rechtwinkligen Dreieck sind beide Katheten gleich lang. Daher stimmen bei 45° Sinus und Kosinus überein.',
            'Ein 10 cm langer Pfeil zeigt unter 45° nach rechts oben. Wie groß sind seine beiden Komponenten?',
            'x = y = 10/√2 cm = 5√2 cm ≈ 7,07 cm',
            r'x=y=\frac{10}{\sqrt2}\,\mathrm{cm}=5\sqrt2\,\mathrm{cm}\approx7{,}07\,\mathrm{cm}'),
        r'\sin45^\circ=\cos45^\circ=\frac1{\sqrt2}=\frac{\sqrt2}{2}',
        'sin 45° = cos 45° = 1/√2 = √2/2',
        'Die Summe der beiden Komponentenquadrate beträgt 100 cm². Die ursprüngliche Pfeillänge war also 10 cm.'),
    'constant_s60': _lesson(
        Constant(
            'Sinus von 60 Grad',
            '√3/2',
            r'\frac{\sqrt3}{2}',
            '0,86602540',
            'Die Höhe im gleichseitigen Dreieck teilt es in zwei rechtwinklige Dreiecke. Das Verhältnis von Höhe zu Seitenlänge ist der Sinus von 60°.',
            'Wie hoch ist ein gleichseitiges Dreieck mit 8 cm Seitenlänge?',
            'h = 8 · √3/2 cm = 4√3 cm ≈ 6,93 cm',
            r'h=8\cdot\frac{\sqrt3}{2}\,\mathrm{cm}=4\sqrt3\,\mathrm{cm}\approx6{,}93\,\mathrm{cm}'),
        r'\sin60^\circ=\cos30^\circ=\frac{\sqrt3}{2}',
        'sin 60° = cos 30° = √3/2',
        'Zur Kontrolle ergibt der Satz des Pythagoras h² = 8² − 4² = 48 in Quadratzentimetern.'),
    'constant_t30': _lesson(
        Constant(
            'Tangens von 30 Grad',
            '1/√3',
            r'\frac1{\sqrt3}',
            '0,57735027',
            'Der Tangens von 30° beschreibt das Verhältnis von Höhe zu waagerechter Strecke bei einem Steigungswinkel von 30°.',
            'Ein Dach steigt auf 6 m waagerechter Strecke mit einem Winkel von 30°. Wie hoch steigt es?',
            'h = 6/√3 m = 2√3 m ≈ 3,46 m',
            r'h=\frac{6}{\sqrt3}\,\mathrm{m}=2\sqrt3\,\mathrm{m}\approx3{,}46\,\mathrm{m}'),
        r'\tan30^\circ=\frac{\sin30^\circ}{\cos30^\circ}=\frac1{\sqrt3}',
        'tan 30° = sin 30° / cos 30° = 1/√3',
        'Der Faktor bezieht sich auf den waagerechten Abstand. Bei gegebener schräger Dachlänge würde man mit dem Sinus rechnen.'),
    'constant_t22': _lesson(
        Constant(
            'Tangens von 22,5 Grad',
            '√2 − 1',
            r'\sqrt2-1',
            '0,41421356',
            'Der Tangens des halben 45°-Winkels ist gleich dem Kehrwert des silbernen Schnitts. Die Halbwinkelbeziehung liefert seinen exakten Wert.',
            'Wie groß ist die Gegenkathete bei 12 cm Ankathete und einem Winkel von 22,5°?',
            'a = 12(√2 − 1) cm ≈ 4,97 cm',
            r'a=12(\sqrt2-1)\,\mathrm{cm}\approx4{,}97\,\mathrm{cm}'),
        r'\tan22{,}5^\circ=\frac{\sin45^\circ}{1+\cos45^\circ}=\sqrt2-1',
        'tan 22,5° = sin 45° / (1 + cos 45°) = √2 − 1',
        'Die Multiplikation von √2 − 1 und √2 + 1 ergibt 2 − 1 = 1. So lässt sich die Verbindung zur Algebra überprüfen.'),
    'constant_shape': Lesson(
        'Flächen- und Volumenfaktoren',
        'Bei ähnlichen Figuren ist die Fläche proportional zum Quadrat einer charakteristischen Länge. Für ähnliche Körper gilt die dritte Potenz. Die Wahl der Bezugslänge bestimmt den Faktor.',
        r'A=k_2 l^2,\qquad V=k_3 l^3',
        'A = k₂ l²,  V = k₃ l³',
        'Wie ändern sich Fläche und Volumen bei verdoppelter Bezugslänge?',
        r'A(2l)=4A(l),\qquad V(2l)=8V(l)',
        'A(2l) = 4A(l),  V(2l) = 8V(l)',
        'Bei einem Kreis kann man zum Beispiel den Radius oder den Durchmesser verwenden. Die Fläche bleibt gleich, obwohl sich der Faktor ändert.'),
    'constant_area': _lesson(
        Constant(
            'Kreisfläche über den Durchmesser',
            'π/4',
            r'\frac{\pi}{4}',
            '0,78539816',
            'Der Quotient aus Kreisfläche und Durchmesserquadrat beträgt π/4. Derselbe Wert ist der Flächenanteil eines einbeschriebenen Kreises am umgebenden Quadrat.',
            'Ein Kreis hat 10 cm Durchmesser. Wie groß ist seine Fläche?',
            'A = (π/4) · 100 cm² = 25π cm² ≈ 78,54 cm²',
            r'A=\frac{\pi}{4}\cdot100\,\mathrm{cm}^2=25\pi\,\mathrm{cm}^2\approx78{,}54\,\mathrm{cm}^2'),
        r'A=\pi\left(\frac d2\right)^2=\frac{\pi}{4}d^2',
        'A = π(d/2)² = (π/4)d²',
        'Das umschließende Quadrat hat 100 cm² Fläche. Rund 78,54 Prozent davon entfallen auf den Kreis.'),
    'constant_triangle': _lesson(
        Constant(
            'Fläche des gleichseitigen Dreiecks',
            '√3/4',
            r'\frac{\sqrt3}{4}',
            '0,43301270',
            'Die Fläche eines gleichseitigen Dreiecks ist das Quadrat der Seitenlänge a multipliziert mit √3/4. Der Faktor entsteht aus der halben Grundseite mal der Höhe.',
            'Wie groß ist die Fläche bei einer Seitenlänge von 6 cm?',
            'A = 36 · √3/4 cm² = 9√3 cm² ≈ 15,59 cm²',
            r'A=36\cdot\frac{\sqrt3}{4}\,\mathrm{cm}^2=9\sqrt3\,\mathrm{cm}^2\approx15{,}59\,\mathrm{cm}^2'),
        r'h=\frac{a\sqrt3}{2},\qquad A=\frac{ah}{2}=\frac{\sqrt3}{4}a^2',
        'h = a√3/2,  A = ah/2 = a²√3/4',
        'Die Höhe ist 3√3 cm. Multipliziert mit der halben Grundseite 3 cm ergibt sich die angegebene Fläche.'),
    'constant_hex': _lesson(
        Constant(
            'Fläche des regelmäßigen Sechsecks',
            '3√3/2',
            r'\frac{3\sqrt3}{2}',
            '2,59807621',
            'Ein regelmäßiges Sechseck mit Seitenlänge a setzt sich aus sechs gleichseitigen Dreiecken derselben Seitenlänge zusammen.',
            'Bestimme die Fläche eines regelmäßigen Sechsecks mit 4 cm Seitenlänge.',
            'A = (3√3/2) · 16 cm² = 24√3 cm² ≈ 41,57 cm²',
            r'A=\frac{3\sqrt3}{2}\cdot16\,\mathrm{cm}^2=24\sqrt3\,\mathrm{cm}^2\approx41{,}57\,\mathrm{cm}^2'),
        r'A=6\cdot\frac{\sqrt3}{4}a^2=\frac{3\sqrt3}{2}a^2',
        'A = 6 · (√3/4)a² = (3√3/2)a²',
        'Jedes der sechs Teildreiecke trägt 4√3 cm² bei. Der Faktor für das Sechseck ist sechsmal so groß wie der Dreiecksfaktor.'),
    'constant_ball': _lesson(
        Constant(
            'Kugelvolumen über den Radius',
            '4π/3',
            r'\frac{4\pi}{3}',
            '4,18879020',
            'Bei jeder Vollkugel ist das Verhältnis des Volumens zur dritten Potenz des Radius gleich 4π/3. Dieser Wert ist zugleich das Volumen der Einheitskugel in Kubikeinheiten.',
            'Berechne das Volumen einer Kugel mit 3 cm Radius.',
            'V = (4π/3) · 27 cm³ = 36π cm³ ≈ 113,10 cm³',
            r'V=\frac{4\pi}{3}\cdot27\,\mathrm{cm}^3=36\pi\,\mathrm{cm}^3\approx113{,}10\,\mathrm{cm}^3'),
        r'V=\frac{4\pi}{3}r^3',
        'V = (4π/3)r³',
        'Zur Kontrolle dient die Rechnung mit dem Durchmesser von 6 cm. Dann ist der passende Faktor π/6.'),
    'constant_diam': _lesson(
        Constant(
            'Kugelvolumen über den Durchmesser',
            'π/6',
            r'\frac{\pi}{6}',
            '0,52359878',
            'Der Quotient aus Kugelvolumen und Durchmesserkubus ist π/6. Er entspricht dem Rauminhaltsanteil einer in einen Würfel einbeschriebenen Kugel.',
            'Eine Kugel hat 6 cm Durchmesser. Welches Volumen besitzt sie?',
            'V = (π/6) · 216 cm³ = 36π cm³ ≈ 113,10 cm³',
            r'V=\frac{\pi}{6}\cdot216\,\mathrm{cm}^3=36\pi\,\mathrm{cm}^3\approx113{,}10\,\mathrm{cm}^3'),
        r'V=\frac{4\pi}{3}\left(\frac d2\right)^3=\frac{\pi}{6}d^3',
        'V = (4π/3)(d/2)³ = (π/6)d³',
        'Weil der Durchmesser doppelt so groß ist wie der Radius, ist der Faktor vor d³ nur ein Achtel des Faktors vor r³.'),
    'constant_tetra': _lesson(
        Constant(
            'Volumen des regelmäßigen Tetraeders',
            '√2/12',
            r'\frac{\sqrt2}{12}',
            '0,11785113',
            'Das regelmäßige Tetraeder hat sechs gleich lange Kanten. Sein Volumen ist das Produkt aus der dritten Potenz der Kantenlänge und dem Faktor √2/12.',
            'Wie viel Raum nimmt ein regelmäßiges Tetraeder mit 6 cm Kantenlänge ein?',
            'V = (√2/12) · 216 cm³ = 18√2 cm³ ≈ 25,46 cm³',
            r'V=\frac{\sqrt2}{12}\cdot216\,\mathrm{cm}^3=18\sqrt2\,\mathrm{cm}^3\approx25{,}46\,\mathrm{cm}^3'),
        r'V=\frac13\cdot\frac{a^2\sqrt3}{4}\cdot a\sqrt{\frac23}=\frac{\sqrt2}{12}a^3',
        'V = (1/3) · (a²√3/4) · a√(2/3) = a³√2/12',
        'In der allgemeinen Pyramidenformel stehen hier die Fläche eines gleichseitigen Dreiecks und die senkrechte Körperhöhe.'),
    'constant_stats': Lesson(
        'Wahrscheinlichkeit und Statistik',
        'Bei einer stetigen Zufallsvariablen mit Dichte f erhält man die Wahrscheinlichkeit eines Intervalls als Fläche unter dem Graphen von f.',
        r'P(a\le X\le b)=\int_a^b f(x)\,\mathrm dx',
        'P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx',
        'Wie wahrscheinlich ist ein nichtnegativer Wert bei einer standardnormalverteilten Zufallsvariablen Z?',
        r'P(Z\ge0)=\int_0^\infty\frac{e^{-x^2/2}}{\sqrt{2\pi}}\,\mathrm dx=\frac12',
        'P(Z ≥ 0) = ∫₀^∞ exp(−x²/2)/√(2π) dx = 1/2',
        'Die Glockenkurve ist symmetrisch zur senkrechten Achse. Die Gesamtfläche ist 1, also entfällt auf jede Seite die Hälfte.'),
    'constant_gauss': _lesson(
        Constant(
            'Gauß-Integral mit Exponent −x²/2',
            '√(2π)',
            r'\sqrt{2\pi}',
            '2,50662827',
            'Die Fläche unter der Kurve exp(−x²/2) über der gesamten reellen Achse beträgt √(2π). Dieser Wert dient zur Normierung der Gaußschen Glockenkurve.',
            'Wie groß ist die Fläche dieser Kurve rechts der senkrechten Achse?',
            '∫₀^∞ exp(−x²/2) dx = √(2π)/2 ≈ 1,25331',
            r'\int_0^\infty e^{-x^2/2}\,\mathrm dx=\frac{\sqrt{2\pi}}2\approx1{,}25331'),
        r'\int_{-\infty}^\infty e^{-x^2/2}\,\mathrm dx=\sqrt{2\pi}',
        '∫ von −∞ bis ∞ exp(−x²/2) dx = √(2π)',
        'Beide Hälften sind gleich groß. Bei der Variante mit dem Exponenten −x² beträgt die Gesamtfläche dagegen √π.'),
    'constant_density': _lesson(
        Constant(
            'Normierungsfaktor der Standardnormalverteilung',
            '1/√(2π)',
            r'\frac1{\sqrt{2\pi}}',
            '0,39894228',
            'Der Kehrwert des Gauß-Integrals für den Exponenten −x²/2 skaliert die Fläche auf 1. Er entspricht der Höhe der Standardnormaldichte im Ursprung.',
            'Wie hoch ist eine Normaldichte mit Standardabweichung σ = 2 an ihrem Mittelwert μ?',
            'f₂(μ) = 1/(2√(2π)) ≈ 0,19947',
            r'f_2(\mu)=\frac1{2\sqrt{2\pi}}\approx0{,}19947'),
        r'f(x)=\frac{e^{-x^2/2}}{\sqrt{2\pi}},\qquad f(0)=\frac1{\sqrt{2\pi}}',
        'f(x) = exp(−x²/2)/√(2π),  f(0) = 1/√(2π)',
        'Die doppelte Standardabweichung verdoppelt die Breite und halbiert die maximale Höhe. Die Fläche bleibt 1.'),
    'constant_absmean': _lesson(
        Constant(
            'Mittlerer Betrag einer Standardnormalvariablen',
            '√(2/π)',
            r'\sqrt{2/\pi}',
            '0,79788456',
            'Für eine standardnormalverteilte Zufallsvariable Z ist √(2/π) der Erwartungswert ihres Betrags. Positive und negative Abweichungen zählen gleich stark.',
            'Ein normalverteilter Messfehler X hat Mittelwert 0 und Standardabweichung 3 mm. Wie groß ist er im Mittel dem Betrag nach?',
            'E(|X|) = 3√(2/π) mm ≈ 2,39365 mm',
            r'E(|X|)=3\sqrt{\frac2\pi}\,\mathrm{mm}\approx2{,}39365\,\mathrm{mm}'),
        r'E(|Z|)=2\int_0^\infty x\frac{e^{-x^2/2}}{\sqrt{2\pi}}\,\mathrm dx=\sqrt{\frac2\pi}',
        'E(|Z|) = 2 ∫₀^∞ x exp(−x²/2)/√(2π) dx = √(2/π)',
        'Mit X = 3 mm · Z multipliziert sich auch der mittlere Betrag mit 3 mm. Der vorzeichenbehaftete Mittelwert ist weiterhin null.'),
    'constant_poisson': _lesson(
        Constant(
            'Nullwahrscheinlichkeit bei Poisson-Mittelwert 1',
            '1/e',
            r'\frac1e',
            '0,36787944',
            'Eine Poisson-verteilte Anzahl X mit Erwartungswert λ nimmt mit Wahrscheinlichkeit exp(−λ) den Wert null an. Bei λ = 1 ist das der Kehrwert der Eulerschen Zahl.',
            'Pro Minute trifft im Mittel eine Nachricht ein. Wie wahrscheinlich ist im Poisson-Modell mindestens eine Nachricht in einer Minute?',
            'P(X ≥ 1) = 1 − 1/e ≈ 0,63212',
            r'P(X\ge1)=1-\frac1e\approx0{,}63212'),
        r'P(X=0)=e^{-\lambda}\frac{\lambda^0}{0!}=e^{-\lambda},\qquad\lambda>0',
        'P(X = 0) = exp(−λ) · λ⁰/0! = exp(−λ),  λ > 0',
        'Das Gegenereignis ist eine Minute ohne Nachricht. Dessen Wahrscheinlichkeit beträgt rund 36,79 %.'),
    'constant_uniform': _lesson(
        Constant(
            'Varianz der Standardgleichverteilung',
            '1/12',
            r'\frac1{12}',
            '0,08333333',
            'Bei einer stetigen Gleichverteilung auf dem Einheitsintervall ist 1/12 die mittlere quadratische Abweichung vom Mittelwert 1/2.',
            'Die Wartezeit X ist gleichverteilt zwischen 2 und 8 Minuten. Wie groß ist ihre Varianz?',
            'Var(X) = (8 − 2)²/12 min² = 3 min²',
            r'\operatorname{Var}(X)=\frac{(8-2)^2}{12}\,\mathrm{min}^2=3\,\mathrm{min}^2'),
        r'\operatorname{Var}(U)=\int_0^1\left(u-\frac12\right)^2\,\mathrm du=\frac1{12}',
        'Var(U) = ∫₀¹ (u − 1/2)² du = 1/12',
        'Die Intervalllänge geht quadratisch in die Varianz ein. Die Standardabweichung ist deshalb √3 Minuten.'),
    'constant_projection': _lesson(
        Constant(
            'Mittelwert des Sinus über eine halbe Periode',
            '2/π',
            r'\frac2\pi',
            '0,63661977',
            'Wählt man einen Winkel gleichverteilt zwischen 0 und π im Bogenmaß, beträgt der Mittelwert seines Sinus 2/π.',
            'Ein Zeiger ist 5 cm lang und zeigt mit gleichverteiltem Winkel in den oberen Halbkreis. Wie hoch liegt seine Spitze im Mittel über der waagerechten Achse?',
            'E(y) = 5 · 2/π cm ≈ 3,18310 cm',
            r'E(y)=5\cdot\frac2\pi\,\mathrm{cm}\approx3{,}18310\,\mathrm{cm}'),
        r'E(\sin\alpha)=\frac1\pi\int_0^\pi\sin x\,\mathrm dx=\frac2\pi',
        'E(sin α) = (1/π) ∫₀^π sin x dx = 2/π',
        'Die Höhe ergibt sich aus der Zeigerlänge und dem Sinus des Winkels durch Multiplikation. Für eine ganze Umdrehung würden sich positive und negative Höhen ausgleichen.'),
    'constant_roots': Lesson(
        'Gleichungen und Fixpunkte',
        'Eine Nullstelle einer Funktion g erfüllt g(x) = 0. Ein Fixpunkt einer Funktion f bleibt bei ihrer Anwendung unverändert. Jede Fixpunktgleichung lässt sich als Nullstellenproblem schreiben.',
        r'f(x)=x\iff g(x)=f(x)-x=0',
        'f(x) = x ⇔ g(x) = f(x) − x = 0',
        'Welche Zahl bleibt bei der Vorschrift „6 addieren und durch 3 teilen“ unverändert?',
        r'x=\frac{x+6}3\iff3x=x+6\iff x=3',
        'x = (x + 6)/3 ⇔ 3x = x + 6 ⇔ x = 3',
        'Die Probe ergibt (3 + 6)/3 = 3. Im Koordinatensystem schneiden sich der Funktionsgraph und die Gerade y = x an der Stelle 3.'),
    'constant_plastic': _lesson(
        Constant(
            'Plastische Zahl',
            'ρ',
            r'\rho',
            '1,32471796',
            'Die plastische Zahl ρ ist die einzige positive Lösung der Gleichung x³ = x + 1. Sie liegt zwischen 1 und 2.',
            'Wie lässt sich der Kehrwert von ρ als Differenz schreiben?',
            'ρ² = 1 + 1/ρ ⇒ 1/ρ = ρ² − 1 ≈ 0,75488',
            r'\rho^2=1+\frac1\rho\implies\frac1\rho=\rho^2-1\approx0{,}75488'),
        r'\rho^3=\rho+1\iff\rho=\sqrt[3]{\rho+1}',
        'ρ³ = ρ + 1 ⇔ ρ = ∛(ρ + 1)',
        'Teile die Ausgangsgleichung durch ρ und ziehe auf beiden Seiten 1 ab. Die Division ist erlaubt, weil ρ positiv ist.'),
    'constant_omega': _lesson(
        Constant(
            'Omega-Konstante',
            'Ω',
            r'\Omega',
            '0,56714329',
            'Die Omega-Konstante ist der reelle Fixpunkt der Funktion exp(−x). Diese Funktion fällt streng, während die Gerade y = x steigt. Daher gibt es genau einen Schnittpunkt.',
            'Welchen Wert hat die Exponentialfunktion an dieser Stelle?',
            'exp(Ω) = 1/Ω ≈ 1,76322',
            r'e^\Omega=\frac1\Omega\approx1{,}76322'),
        r'\Omega=e^{-\Omega}\iff\Omega e^\Omega=1',
        'Ω = exp(−Ω) ⇔ Ω exp(Ω) = 1',
        'Multipliziert man den Funktionswert mit Ω, ergibt sich wieder 1. In der Schreibweise der Lambert-W-Funktion ist Ω = W(1).'),
    'constant_dottie': _lesson(
        Constant(
            'Dottie-Zahl',
            'D',
            'D',
            '0,73908513',
            'Die Dottie-Zahl ist der einzige reelle Fixpunkt der Kosinusfunktion im Bogenmaß. Wiederholtes Anwenden des Kosinus nähert sich diesem Wert.',
            'Welche beiden Näherungen entstehen aus dem Startwert 1?',
            'x₁ = cos(1) ≈ 0,54030,  x₂ = cos(cos(1)) ≈ 0,85755',
            r'x_1=\cos(1)\approx0{,}54030,\quad x_2=\cos(\cos(1))\approx0{,}85755'),
        r'D=\cos D,\qquad x_{n+1}=\cos(x_n)',
        'D = cos D,  xₙ₊₁ = cos(xₙ)',
        'Die beiden Werte liegen auf verschiedenen Seiten des Fixpunkts. Stelle am Taschenrechner RAD ein und rechne mit den ungerundeten Zwischenwerten weiter.'),
    'constant_tribo': _lesson(
        Constant(
            'Tribonacci-Konstante',
            'T',
            'T',
            '1,83928676',
            'Die Tribonacci-Konstante ist die reelle Lösung größer als 1 der Gleichung x³ = x² + x + 1. Sie beschreibt den Grenzwert der Quotienten aufeinanderfolgender positiver Tribonacci-Zahlen.',
            'Wie groß ist die dritte Potenz, wenn man nur die zweite Potenz und kleinere Potenzen verwendet?',
            'T³ = T² + T + 1 ≈ 6,22226',
            r'T^3=T^2+T+1\approx6{,}22226'),
        r'T^3=T^2+T+1,\qquad T>1',
        'T³ = T² + T + 1,  T > 1',
        'Die dritte Potenz lässt sich durch drei kleinere Potenzen ersetzen. Das entspricht der Regel, bei der jede neue Tribonacci-Zahl die Summe ihrer drei Vorgänger ist.'),
    'constant_bronze': _lesson(
        Constant(
            'Bronzener Schnitt',
            'δᵦ',
            r'\delta_b',
            '3,30277564',
            'Der bronzene Schnitt ist die positive Lösung von x² = 3x + 1. In der Familie der metallischen Schnitte ersetzt die 3 den Koeffizienten 1 des goldenen bzw. 2 des silbernen Schnitts.',
            'Wie groß ist der Kehrwert des bronzenen Schnitts?',
            '1/δᵦ = δᵦ − 3 = (√13 − 3)/2 ≈ 0,30278',
            r'\frac1{\delta_b}=\delta_b-3=\frac{\sqrt{13}-3}2\approx0{,}30278'),
        r'\delta_b=\frac{3+\sqrt{13}}2,\qquad\delta_b^2=3\delta_b+1',
        'δᵦ = (3 + √13)/2,  δᵦ² = 3δᵦ + 1',
        'Die Division der quadratischen Gleichung durch den positiven Wert δᵦ liefert δᵦ = 3 + 1/δᵦ.'),
    'constant_small': _lesson(
        Constant(
            'Kehrwert des goldenen Schnitts',
            '1/φ',
            r'\frac1{\varphi}',
            '0,61803399',
            'Der Kehrwert des goldenen Schnitts ist der Anteil des längeren Abschnitts an der gesamten Strecke. Er ist die positive Lösung von x² + x = 1.',
            'Eine 10 cm lange Strecke wird im goldenen Schnitt geteilt. Wie lang sind die beiden Teile?',
            'a = 10/φ cm ≈ 6,18 cm,  b = 10 cm − a ≈ 3,82 cm',
            r'a=\frac{10}{\varphi}\,\mathrm{cm}\approx6{,}18\,\mathrm{cm},\quad b=10\,\mathrm{cm}-a\approx3{,}82\,\mathrm{cm}'),
        r'x=\frac1{\varphi}=\varphi-1=\frac{\sqrt5-1}2',
        'x = 1/φ = φ − 1 = (√5 − 1)/2',
        'Die 10 cm bezeichnen hier die Gesamtlänge. Das Verhältnis des kürzeren zum längeren Abschnitt ist wieder 1/φ.'),
}

BRANCHES = {
    'constant_geometry': (
        'constant_pi', 'constant_tau', 'constant_rt2',
        'constant_rt3', 'constant_rt5', 'constant_rt10'),
    'constant_algebra': (
        'constant_gold', 'constant_silver', 'constant_cube2',
        'constant_imag', 'constant_cube3', 'constant_fourth'),
    'constant_growth': (
        'constant_e', 'constant_ln2', 'constant_ln10',
        'constant_log10e', 'constant_ln3', 'constant_log2e'),
    'constant_series': (
        'constant_z2', 'constant_z3', 'constant_catalan',
        'constant_gamma', 'constant_z4', 'constant_z6'),
    'constant_angles': (
        'constant_deg', 'constant_rad', 'constant_s45',
        'constant_s60', 'constant_t30', 'constant_t22'),
    'constant_shape': (
        'constant_area', 'constant_triangle', 'constant_hex',
        'constant_ball', 'constant_diam', 'constant_tetra'),
    'constant_stats': (
        'constant_gauss', 'constant_density', 'constant_absmean',
        'constant_poisson', 'constant_uniform', 'constant_projection'),
    'constant_roots': (
        'constant_plastic', 'constant_omega', 'constant_dottie',
        'constant_tribo', 'constant_bronze', 'constant_small'),
}

CATALOG = tuple((PAGES[k].title, tuple(PAGES[c].entry for c in children))
                for k, children in BRANCHES.items())


def constant_overview_html(dark, web=True):
    return math_constants_html(dark, web, groups=CATALOG)


def tree_label(key):
    page = PAGES[key]
    return f'{page.entry.symbol}  {page.title}' if page.entry else page.title


def _formula(plain, tex, mathjax, display=True):
    if not mathjax:
        return escape(plain)
    start, end = (r'\[', r'\]') if display else (r'\(', r'\)')
    return start + escape(tex) + end


def _table(rows):
    items = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(rows):
        cell = 'th' if i == 0 else 'td'
        items.append('<tr>' + ''.join(f'<{cell}>{value}</{cell}>' for value in row) + '</tr>')
    return ''.join(items) + '</table></div>'


def constant_body(key, mathjax=False):
    page = PAGES[key]
    entry = page.entry
    items, sources = [], []
    if entry:
        plain, tex = constant_value(entry)
        items.append('<div class="sign" align="center">' + _formula(plain, tex, mathjax) + '</div>')
        sources.append(('Wert', tex))
    items.extend(('<h2>Definition</h2>', '<p>'+escape(page.definition)+'</p>',
                  '<h2>Mathematische Formel</h2>', '<div class="equation" align="center">',
                  _formula(page.plain, page.formula, mathjax), '</div>',
                  '<h2>Beispiel</h2>', '<p>'+escape(page.question)+'</p>',
                  '<div class="equation" align="center">',
                  _formula(page.result, page.example, mathjax), '</div>'))
    sources.extend([('Formel', page.formula), ('Beispiel', page.example)])
    if mathjax:
        items.append(diagram(key, page.title))
    items.append('<p class="note">'+escape(page.explanation)+'</p>')
    if entry and entry.example_tex != page.example:
        items.extend(('<h2>Weiteres Beispiel</h2>', '<p>'+escape(entry.context)+'</p>',
                      '<div class="equation" align="center">',
                      _formula(entry.example, entry.example_tex, mathjax), '</div>'))
        sources.append(('Weiteres Beispiel', entry.example_tex))
    if key in BRANCHES:
        items.append('<h2>Konstanten dieser Gruppe</h2>')
        rows = [('Konstante', 'Wert')]
        for child in BRANCHES[key]:
            c = PAGES[child].entry
            rows.append((escape(c.name), _formula(*constant_value(c), mathjax, False)))
        items.append(_table(rows))
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for label, src in sources:
            items.append('<p>'+label+'</p><pre><code>'+escape(src)+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def constant_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = constant_body(key, bool(scripts))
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
.scroll,.sign,.equation,pre {{ overflow-x:auto; margin:10px 0; }}
.sign {{ font-size:clamp(20px,4vw,28px); color:{accent}; }}
.sign mjx-container[display="true"] {{ margin:.25em 0 !important; }}
.equation {{ background:{panel}; font-size:19px; padding:12px; border-radius:5px; }}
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
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; white-space:nowrap; }}
th {{ background:{panel}; }}
details {{ margin:1em 0; padding:9px; border-top:1px solid {line}; }}
summary {{ cursor:pointer; color:{accent}; }}
pre {{ padding:10px; background:{panel}; white-space:pre-wrap; overflow-wrap:anywhere; user-select:all; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
