"""Stage 817 – Zinsrechnung. Jede Seite enthält auch eine reine Textfassung."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


class Lesson(NamedTuple):
    title: str
    definition: str
    formula: str
    plain: str
    question: str
    example: str
    result: str
    explanation: str


# Der vorhandene Schlüssel interest_calculation öffnet weiterhin die Qt-Prozentrechnung.
BRANCHES = {
    'int_basics': ('int_principal', 'int_rate', 'int_factor', 'int_period', 'int_points'),
    'int_simple': ('int_year', 'int_month', 'int_day', 'int_find_principal',
                   'int_find_rate', 'int_find_time'),
    'int_compound': ('int_future', 'int_present', 'int_growth_rate', 'int_duration',
                     'int_double', 'int_variable'),
    'int_conventions': ('int_subannual', 'int_effective', 'int_equivalent',
                        'int_mixed', 'int_continuous', 'int_real'),
    'int_savings': ('int_arrears', 'int_advance', 'int_target', 'int_deposit',
                    'int_pension'),
    'int_loans': ('int_payment', 'int_balance', 'int_schedule', 'int_fixed',
                  'int_bullet', 'int_cost'),
}

PAGES = {
    'int_basics': Lesson(
        'Grundbegriffe',
        'Zinsen sind das Entgelt für die zeitweise Überlassung von Kapital. Für ein Jahr entspricht das Kapital K₀ dem Grundwert, der Zinsbetrag Z dem Prozentwert und p der Prozentzahl des Jahreszinssatzes.',
        r'i=\frac{p}{100},\qquad Z=K_0\,i,\qquad K_1=K_0+Z',
        'i = p/100,  Z = K₀ · i,  K₁ = K₀ + Z',
        'Wie viel Zinsen bringen 2 000 € bei 5 % in einem Jahr?',
        r'Z=2\,000\cdot0{,}05=100\,\mathrm{EUR}',
        'Z = 2 000 · 0,05 = 100 €',
        'Der Zinssatz beschreibt den Anteil. Der Zinsbetrag ist der Geldbetrag. Nach der Gutschrift stehen 2 100 € auf dem Konto.'),
    'int_principal': Lesson(
        'Anfangskapital, Zinsen und Endkapital',
        'Das Anfangskapital K₀ ist der Betrag zu Beginn. Ohne weitere Ein- oder Auszahlungen ist der Zinsbetrag Z die Differenz zwischen Endkapital Kₙ und Anfangskapital.',
        r'K_n=K_0+Z,\qquad Z=K_n-K_0',
        'Kₙ = K₀ + Z,  Z = Kₙ − K₀',
        'Ein Guthaben steigt von 800 € auf 824 €. Wie hoch ist der Zinsbetrag?',
        r'Z=824-800=24\,\mathrm{EUR}',
        'Z = 824 − 800 = 24 €',
        'Nur der Zuwachs von 24 € entfällt auf Zinsen. Die ursprünglichen 800 € sind weiterhin im Endkapital enthalten.'),
    'int_rate': Lesson(
        'Zinssatz und Prozentzahl',
        'Der Zinssatz i gibt die Zinsen je Einheit Kapital und Periode an. Bei einer Angabe von p Prozent setzt man in der Rechnung i = p/100 ein.',
        r'i=\frac{Z}{K_0}=\frac{p}{100},\qquad K_0>0',
        'i = Z/K₀ = p/100 für K₀ > 0',
        'Aus 800 € entstehen in einem Jahr 24 € Zinsen. Welcher Zinssatz liegt vor?',
        r'i=\frac{24}{800}=0{,}03=3\,\%',
        'i = 24/800 = 0,03 = 3 %',
        'Die Prozentzahl p ist 3. Wer mit dem Dezimalwert 0,03 rechnet, hat die Division durch 100 bereits berücksichtigt.'),
    'int_factor': Lesson(
        'Zinsfaktor',
        'Der Zinsfaktor q fasst das bisherige Kapital und die Zinsen einer Periode in einem Multiplikator zusammen.',
        r'q=1+i,\qquad K_1=K_0q',
        'q = 1 + i,  K₁ = K₀ · q',
        'Welches Guthaben ergibt sich nach einem Jahr bei 1 200 € und 2,5 %?',
        r'q=1+0{,}025=1{,}025,\quad K_1=1\,200\cdot1{,}025=1\,230\,\mathrm{EUR}',
        'q = 1 + 0,025 = 1,025,  K₁ = 1 200 · 1,025 = 1 230 €',
        'Die 1 im Faktor steht für 100 % des Ausgangskapitals. Die übrigen 0,025 entsprechen 30 € Zinsen.'),
    'int_period': Lesson(
        'Zinsperiode und Laufzeit',
        'Die Zinsperiode ist der Abstand zwischen zwei Zinsgutschriften. Die Laufzeit umfasst den gesamten betrachteten Zeitraum. Bei m gleich langen Perioden pro Jahr ergeben t Jahre insgesamt n Perioden.',
        r'n=m\,t,\qquad t=\frac{n}{m}',
        'n = m · t,  t = n/m',
        'Wie viele Zinsperioden liegen bei vierteljährlicher Gutschrift in 18 Monaten?',
        r'n=4\cdot\frac{18}{12}=6',
        'n = 4 · 18/12 = 6',
        'Zu sechs Quartalen gehört in der Zinseszinsformel ein Quartalszinssatz. Die Zeiteinheiten müssen übereinstimmen.'),
    'int_points': Lesson(
        'Prozent und Prozentpunkte',
        'Die Differenz zweier Prozentzahlen wird in Prozentpunkten angegeben. Die relative Änderung bezieht diese Differenz auf die ursprüngliche Prozentzahl p₁.',
        r'\Delta p=p_2-p_1,\qquad r=\frac{p_2-p_1}{p_1}\quad(p_1>0)',
        'Δp = p₂ − p₁,  r = (p₂ − p₁)/p₁ für p₁ > 0',
        'Ein Zinssatz steigt von 2 % auf 3 %. Um wie viel steigt er relativ zum Ausgangswert?',
        r'\Delta p=3-2=1,\qquad r=\frac{3-2}{2}=50\,\%',
        'Δp = 3 − 2 = 1 Prozentpunkt,  r = (3 − 2)/2 = 50 %',
        'Bei 1 000 € steigen die Jahreszinsen von 20 € auf 30 €. Der zusätzliche Prozentpunkt erhöht den Zinsbetrag um die Hälfte.'),

    'int_simple': Lesson(
        'Einfache Zinsrechnung',
        'Bei einfacher Verzinsung berechnet man die Zinsen immer auf das Anfangskapital K₀. Bereits angefallene Zinsen bleiben unverzinst. i bezeichnet den Jahreszinssatz als Dezimalzahl und t die Zeit in Jahren.',
        r'Z=K_0it,\qquad K_t=K_0(1+it)',
        'Z = K₀ · i · t,  K(t) = K₀ · (1 + i · t)',
        'Wie viel sind 2 000 € nach drei Jahren bei 5 % pro Jahr einschließlich aller einfachen Zinsen wert?',
        r'K_3=2\,000(1+0{,}05\cdot3)=2\,300\,\mathrm{EUR}',
        'K₃ = 2 000 · (1 + 0,05 · 3) = 2 300 €',
        'In jedem Jahr entstehen genau 100 € Zinsen. In drei Jahren kommen also 300 € zusammen.'),
    'int_year': Lesson(
        'Jahreszinsen',
        'Die Jahreszinsen sind der Zinsbetrag für ein volles Jahr auf ein unverändertes Kapital K. Der Jahreszinssatz lautet p Prozent.',
        r'Z_{\mathrm{Jahr}}=\frac{Kp}{100}',
        'Z(Jahr) = K · p/100',
        'Wie hoch sind die Jahreszinsen für 2 400 € bei 3 %?',
        r'Z_{\mathrm{Jahr}}=\frac{2\,400\cdot3}{100}=72\,\mathrm{EUR}',
        'Z(Jahr) = 2 400 · 3/100 = 72 €',
        'Ein Prozent entspricht 24 €. Drei Prozent sind das Dreifache.'),
    'int_month': Lesson(
        'Monatszinsen',
        'Bei einfacher zeitanteiliger Verzinsung zählt jeder volle Monat als ein Zwölftel des Jahres. M ist die Zahl der Monate und i der Jahreszinssatz.',
        r'Z=Ki\frac{M}{12}',
        'Z = K · i · M/12',
        'Welche Zinsen entstehen für 2 400 € zu 3 % pro Jahr in fünf Monaten?',
        r'Z=2\,400\cdot0{,}03\cdot\frac5{12}=30\,\mathrm{EUR}',
        'Z = 2 400 · 0,03 · 5/12 = 30 €',
        'Die Jahreszinsen von 72 € entsprechen 6 € je Monat. Es erfolgt keine monatliche Wiederanlage.'),
    'int_day': Lesson(
        'Tageszinsen und Zinstage',
        'Bei einfacher Tagesverzinsung teilt man die gezählten Zinstage d durch die vereinbarte Jahresbasis B. Die Zählweise der Tage und die Basis gehören zusammen.',
        r'Z=Ki\frac{d}{B}',
        'Z = K · i · d/B',
        'Wie viel bringen 2 400 € zu 3 % pro Jahr über 45 tatsächliche Tage bei einer festen Jahresbasis von 360 Tagen?',
        r'Z=2\,400\cdot0{,}03\cdot\frac{45}{360}=9\,\mathrm{EUR}',
        'Z = 2 400 · 0,03 · 45/360 = 9 €',
        'Bei gleicher Tageszahl und einer festen Basis von 365 Tagen wären es rund 8,88 €. Die Basis allein legt noch nicht fest, wie die Tage gezählt werden.'),
    'int_find_principal': Lesson(
        'Kapital berechnen',
        'Gesucht ist das Anfangskapital, das bei einfacher Verzinsung den Betrag Z erwirtschaftet. Dazu teilt man die Zinsen durch das Produkt aus Jahreszinssatz i und Laufzeit t in Jahren.',
        r'K_0=\frac{Z}{it},\qquad it\ne0',
        'K₀ = Z/(i · t) für i · t ≠ 0',
        'Welches Kapital bringt in sechs Monaten bei 4 % pro Jahr genau 50 € Zinsen?',
        r'K_0=\frac{50}{0{,}04\cdot6/12}=2\,500\,\mathrm{EUR}',
        'K₀ = 50/(0,04 · 6/12) = 2 500 €',
        'In einem halben Jahr fallen 2 % an. Wenn 2 % genau 50 € entsprechen, sind 100 % das Fünfzigfache.'),
    'int_find_rate': Lesson(
        'Jahreszinssatz berechnen',
        'Bei einfacher Verzinsung ergibt sich der Jahreszinssatz i aus den Zinsen Z je Einheit Anfangskapital K₀ und je Jahr der Laufzeit t.',
        r'i=\frac{Z}{K_0t},\qquad K_0t>0',
        'i = Z/(K₀ · t) für K₀ · t > 0',
        'Für 2 500 € wurden in sechs Monaten 50 € Zinsen bezahlt. Wie hoch ist der Jahreszinssatz?',
        r'i=\frac{50}{2\,500\cdot0{,}5}=0{,}04=4\,\%',
        'i = 50/(2 500 · 0,5) = 0,04 = 4 %',
        'Der Anteil für das halbe Jahr beträgt 2 %. Bei einfacher Verzinsung verdoppelt er sich für ein ganzes Jahr.'),
    'int_find_time': Lesson(
        'Laufzeit berechnen',
        'Die Zeit t in Jahren ist bei einfacher Verzinsung das Verhältnis der gesamten Zinsen Z zu den Zinsen eines Jahres.',
        r't=\frac{Z}{K_0i},\qquad K_0i\ne0',
        't = Z/(K₀ · i) für K₀ · i ≠ 0',
        'Wie lange brauchen 2 500 € bei 4 % jährlich für 50 € Zinsen?',
        r't=\frac{50}{2\,500\cdot0{,}04}=0{,}5\,\text{Jahre}=6\,\text{Monate}',
        't = 50/(2 500 · 0,04) = 0,5 Jahre = 6 Monate',
        'Die Jahreszinsen betragen 100 €. Die Hälfte davon fällt nach einem halben Jahr an.'),

    'int_compound': Lesson(
        'Zinseszins',
        'Bei Zinseszins erhöht jede Gutschrift das Kapital, das in der nächsten Periode verzinst wird. Bei konstantem Periodenzinssatz i und ohne weitere Zahlungen wächst das Kapital in jedem Schritt um den Faktor 1 + i.',
        r'K_{k+1}=K_k(1+i),\qquad Z_{k+1}=K_ki',
        'K(k+1) = K(k) · (1 + i),  Z(k+1) = K(k) · i',
        'Wie hoch sind im zweiten Jahr die Zinsen für ursprünglich 2 000 € bei jährlich 5 % mit Wiederanlage?',
        r'Z_2=(2\,000+100)\cdot0{,}05=105\,\mathrm{EUR}',
        'Z₂ = (2 000 + 100) · 0,05 = 105 €',
        'Von den 105 € stammen 5 € aus der Verzinsung der ersten Gutschrift. Nach drei Jahren beträgt der Vorsprung gegenüber der einfachen Verzinsung 15,25 €.'),
    'int_future': Lesson(
        'Endkapital und Gesamtzinsen',
        'Aufzinsen bedeutet, den zukünftigen Wert einer einmaligen Zahlung K₀ zu berechnen. Bei gleichbleibendem Zinssatz i wird der Zinsfaktor für jede der n Perioden einmal angewendet.',
        r'K_n=K_0(1+i)^n,\qquad Z=K_n-K_0',
        'Kₙ = K₀ · (1 + i)ⁿ,  Z = Kₙ − K₀',
        'Wie viel ergeben 2 000 € nach drei Jahren bei jährlich 5 % mit Wiederanlage?',
        r'K_3=2\,000\cdot1{,}05^3=2\,315{,}25\,\mathrm{EUR}',
        'K₃ = 2 000 · 1,05³ = 2 315,25 €',
        'Zieht man die Einzahlung von 2 000 € ab, bleiben 315,25 € Gesamtzinsen.'),
    'int_present': Lesson(
        'Barwert und Abzinsung',
        'Der Barwert ist der heutige Gegenwert einer zukünftigen Zahlung Kₙ. Für n Perioden mit positivem Zinsfaktor q = 1 + i kehrt man das Aufzinsen durch Division um.',
        r'K_0=\frac{K_n}{(1+i)^n}=K_nq^{-n}',
        'K₀ = Kₙ/(1 + i)ⁿ = Kₙ · q^(−n)',
        'Welches Anfangskapital wächst bei 5 % jährlich in drei Jahren auf 2 315,25 €?',
        r'K_0=\frac{2\,315{,}25}{1{,}05^3}=2\,000\,\mathrm{EUR}',
        'K₀ = 2 315,25/1,05³ = 2 000 €',
        'Die Gegenprobe besteht darin, den Barwert dreimal mit 1,05 zu multiplizieren.'),
    'int_growth_rate': Lesson(
        'Zinssatz aus Anfangs- und Endkapital',
        'Ohne Zwischenzahlungen ist der konstante Zinsfaktor die n-te Wurzel aus dem Verhältnis von positivem Endkapital zu positivem Anfangskapital. n ist die Anzahl der Perioden.',
        r'i=\sqrt[n]{\frac{K_n}{K_0}}-1,\qquad n>0',
        'i = (Kₙ/K₀)^(1/n) − 1 für n > 0',
        '2 000 € wachsen in drei Jahren auf 2 315,25 €. Wie hoch war der konstante Jahreszinssatz?',
        r'i=\sqrt[3]{\frac{2\,315{,}25}{2\,000}}-1=0{,}05=5\,\%',
        'i = (2 315,25/2 000)^(1/3) − 1 = 0,05 = 5 %',
        'Die dritte Wurzel liefert den jährlichen Faktor 1,05. Erst das Abziehen von 1 ergibt den Zinssatz.'),
    'int_duration': Lesson(
        'Laufzeit mit Logarithmen',
        'Die Laufzeit steckt beim Zinseszins im Exponenten. Für positive Kapitalbeträge und einen positiven Zinsfaktor ungleich 1 lässt sie sich durch Logarithmieren bestimmen.',
        r'n=\frac{\ln(K_n/K_0)}{\ln(1+i)}',
        'n = ln(Kₙ/K₀) / ln(1 + i)',
        'Nach wie vielen Jahren wachsen 2 000 € mit jährlichen 5 % auf 2 315,25 €?',
        r'n=\frac{\ln(2\,315{,}25/2\,000)}{\ln(1{,}05)}=3',
        'n = ln(2 315,25/2 000) / ln(1,05) = 3',
        'Bei genau drei jährlichen Gutschriften wird der Zielbetrag erreicht. Bei 0 % bliebe das Kapital ohne zusätzliche Zahlungen konstant.'),
    'int_double': Lesson(
        'Verdopplungszeit',
        'Die Verdopplungszeit gibt an, wann bei einem konstanten positiven Zinssatz i das Doppelte des Anfangskapitals erreicht ist. Bei ausschließlich ganzen Perioden zählt die nächste volle Gutschrift.',
        r'n_*=\frac{\ln 2}{\ln(1+i)},\qquad n_{\min}=\lceil n_*\rceil',
        'n* = ln(2)/ln(1 + i),  n(min) = aufgerundetes n*',
        'Nach wie vielen jährlichen Zinsgutschriften erreicht ein Guthaben bei 5 % mindestens das Doppelte?',
        r'n_*=\frac{\ln2}{\ln(1{,}05)}\approx14{,}21,\quad n_{\min}=15',
        'n* = ln(2)/ln(1,05) ≈ 14,21,  n(min) = 15',
        'Nach 14 Jahren ist der Faktor rund 1,980 und nach 15 Jahren rund 2,079. Die Höhe der ursprünglichen Einzahlung kürzt sich heraus.'),
    'int_variable': Lesson(
        'Wechselnde Zinssätze',
        'Ändert sich der Zinssatz zwischen den Perioden, wird das jeweilige Guthaben mit dem neuen Faktor multipliziert. Dabei bleiben alle Gutschriften auf dem Konto.',
        r'K_n=K_0\prod_{k=1}^{n}(1+i_k)',
        'Kₙ = K₀ · (1 + i₁) · … · (1 + iₙ)',
        '1 000 € werden im ersten Jahr mit 2 % und im zweiten mit 4 % verzinst. Wie groß ist das Endkapital?',
        r'K_2=1\,000\cdot1{,}02\cdot1{,}04=1\,060{,}80\,\mathrm{EUR}',
        'K₂ = 1 000 · 1,02 · 1,04 = 1 060,80 €',
        'Die Verzinsung im zweiten Jahr bezieht sich auf 1 020 €. Dadurch kommen zu den ersten 20 € weitere 40,80 € hinzu.'),

    'int_conventions': Lesson(
        'Zinssätze und Zinsperioden',
        'Je nach Zinsvereinbarung kann ein Jahr mehrere Gutschriften enthalten. Bei m gleichen Perioden pro Jahr und einem nominalen Jahreszinssatz j beträgt der proportionale Periodenzinssatz i genau j/m.',
        r'i=\frac{j}{m},\qquad n=mt',
        'i = j/m,  n = m · t',
        'Wie viele Zinsperioden und welcher Periodenzinssatz ergeben sich bei 6 % nominal pro Jahr, monatlicher Gutschrift und zwei Jahren Laufzeit?',
        r'i=\frac{0{,}06}{12}=0{,}005=0{,}5\,\%,\qquad n=12\cdot2=24',
        'i = 0,06/12 = 0,005 = 0,5 %,  n = 12 · 2 = 24',
        'Für das Endkapital verwendet man den Faktor 1,005 insgesamt 24-mal. Alle folgenden Zinssätze sind Modellwerte ohne zusätzliche Kosten.'),
    'int_subannual': Lesson(
        'Unterjährige Verzinsung',
        'Bei mehreren Zinsgutschriften pro Jahr tragen die Gutschriften schon innerhalb des Jahres wieder Zinsen. Bei nominalem Jahreszinssatz j gibt es in t Jahren insgesamt mt volle Perioden.',
        r'K_t=K_0\left(1+\frac jm\right)^{mt}',
        'K(t) = K₀ · (1 + j/m)^(m · t)',
        'Wie wachsen 1 000 € bei nominal 4 % jährlich mit vierteljährlicher Gutschrift in einem Jahr?',
        r'K_1=1\,000\left(1+\frac{0{,}04}{4}\right)^4\approx1\,040{,}60\,\mathrm{EUR}',
        'K₁ = 1 000 · (1 + 0,04/4)⁴ ≈ 1 040,60 €',
        'Jedes Quartal erhöht sich das Guthaben um 1 %. Gegenüber einmaliger jährlicher Gutschrift ergeben sich rund 60 Cent zusätzlich.'),
    'int_effective': Lesson(
        'Nominalzins und effektiver Jahreszins',
        'Im Modell ohne Gebühren misst der effektive Jahreszinssatz die tatsächliche relative Zunahme in einem Jahr. Der Nominalzins j wird auf m gleiche Zinsperioden verteilt.',
        r'i_{\mathrm{eff}}=\left(1+\frac jm\right)^m-1',
        'i(eff) = (1 + j/m)^m − 1',
        'Welcher Jahreszuwachs entspricht 4 % nominal mit vier Gutschriften?',
        r'i_{\mathrm{eff}}=1{,}01^4-1=0{,}04060401=4{,}060401\,\%',
        'i(eff) = 1,01⁴ − 1 = 0,04060401 = 4,060401 %',
        'Viermal 1 % auf das jeweils neue Guthaben ergibt etwas mehr als 4 %. Zusätzliche Kosten und abweichende Zahlungszeitpunkte sind hier ausgeschlossen.'),
    'int_equivalent': Lesson(
        'Äquivalenter Periodenzinssatz',
        'Ein äquivalenter Periodenzinssatz i liefert bei m Gutschriften denselben Endwert wie der vorgegebene effektive Jahreszinssatz. Dafür zieht man aus dem Jahresfaktor die m-te Wurzel.',
        r'i=(1+i_{\mathrm{eff}})^{1/m}-1',
        'i = (1 + i(eff))^(1/m) − 1',
        'Welcher Halbjahreszinssatz entspricht einem effektiven Jahreszins von 4,04 %?',
        r'i=\sqrt{1{,}0404}-1=0{,}02=2\,\%',
        'i = √1,0404 − 1 = 0,02 = 2 %',
        'Zwei Halbjahre mit je 2 % liefern den Faktor 1,02² = 1,0404. Eine einfache Halbierung des effektiven Jahreszinssatzes ergäbe dagegen 2,02 %.'),
    'int_mixed': Lesson(
        'Gemischte Verzinsung',
        'In diesem Modell gelten Zinseszinsen für n volle Jahre und einfache Zinsen für den anschließenden Jahresbruchteil u. Das Restjahr wird auf das bereits angesammelte Kapital gerechnet.',
        r'K_{n+u}=K_0(1+i)^n(1+iu),\quad 0\le u<1',
        'K(n+u) = K₀ · (1 + i)ⁿ · (1 + i · u),  0 ≤ u < 1',
        '4 000 € werden zwei volle Jahre zu 5 % und danach ein halbes Jahr anteilig verzinst. Welcher Betrag entsteht?',
        r'K_{2{,}5}=4\,000\cdot1{,}05^2\cdot1{,}025=4\,520{,}25\,\mathrm{EUR}',
        'K(2,5) = 4 000 · 1,05² · 1,025 = 4 520,25 €',
        'Nach zwei Jahren liegen 4 410 € vor. Im letzten Halbjahr kommen 2,5 % davon hinzu, also 110,25 €.'),
    'int_continuous': Lesson(
        'Stetige Verzinsung',
        'Bei stetiger Verzinsung wächst das Kapital fortlaufend mit der konstanten Zinsintensität δ pro Jahr. e ist die Eulersche Zahl und t die Zeit in Jahren.',
        r'K(t)=K_0e^{\delta t},\qquad i_{\mathrm{eff}}=e^\delta-1',
        'K(t) = K₀ · e^(δ · t),  i(eff) = e^δ − 1',
        'Wie viel ergeben 1 000 € bei einer jährlichen Zinsintensität von 0,05 nach einem Jahr?',
        r'K(1)=1\,000\,e^{0{,}05}\approx1\,051{,}27\,\mathrm{EUR}',
        'K(1) = 1 000 · e^0,05 ≈ 1 051,27 €',
        'Das entspricht einem effektiven Jahreszuwachs von rund 5,127 %.'),
    'int_real': Lesson(
        'Realzins und Kaufkraft',
        'Der Realzins beschreibt, wie sich die Kaufkraft des Guthabens verändert. Dazu teilt man den Wachstumsfaktor des Geldbetrags durch den Preisfaktor derselben Periode. π steht hier für die Inflationsrate.',
        r'i_{\mathrm{real}}=\frac{1+i}{1+\pi}-1,\qquad 1+\pi>0',
        'i(real) = (1 + i)/(1 + π) − 1 für 1 + π > 0',
        'Das Guthaben wächst um 4 % und das Preisniveau um 2 %. Um wie viel steigt die Kaufkraft?',
        r'i_{\mathrm{real}}=\frac{1{,}04}{1{,}02}-1\approx1{,}96\,\%',
        'i(real) = 1,04/1,02 − 1 ≈ 1,96 %',
        'Ein Warenkorb für ursprünglich 100 € kostet nun 102 €. Mit 104 € kann man rund 1,0196 solcher Warenkörbe kaufen.'),

    'int_savings': Lesson(
        'Sparpläne und Rentenrechnung',
        'Eine finanzmathematische Rente ist eine Folge regelmäßiger Zahlungen. Beim Sparplan mit einer Rate R am Ende jeder Periode wird zuerst das bisherige Guthaben K verzinst und danach die Rate hinzugefügt.',
        r'K_k=K_{k-1}(1+i)+R',
        'K(k) = K(k−1) · (1 + i) + R',
        'Zu Beginn sind 500 € vorhanden. Wie viel steht nach einem Jahr mit 4 % Zinsen und 100 € Einzahlung am Jahresende auf dem Konto?',
        r'K_1=500\cdot1{,}04+100=620\,\mathrm{EUR}',
        'K₁ = 500 · 1,04 + 100 = 620 €',
        'Nur die 500 € vom Jahresanfang werfen in diesem Jahr Zinsen ab. Die neue Rate wird erst im nächsten Jahr mitverzinst.'),
    'int_arrears': Lesson(
        'Nachschüssiges Sparen',
        'Nachschüssig bedeutet, dass die Rate R jeweils am Periodenende eingezahlt wird. Ohne Anfangskapital ist der Endwert E die Summe der n aufgezinsten Raten. i ist der Zinssatz je Periode.',
        r'E=R\frac{(1+i)^n-1}{i}\quad(i\ne0)',
        'E = R · ((1 + i)ⁿ − 1)/i für i ≠ 0',
        'Am Ende jedes Jahres werden drei Jahre lang 100 € eingezahlt. Wie hoch ist das Guthaben nach der letzten Rate bei 4 % jährlich?',
        r'E=100(1{,}04^2+1{,}04+1)=312{,}16\,\mathrm{EUR}',
        'E = 100 · (1,04² + 1,04 + 1) = 312,16 €',
        'Die erste Rate erhält zweimal Zinsen, die zweite einmal und die letzte noch keine. Bei 0 % beträgt der Endwert einfach n · R.'),
    'int_advance': Lesson(
        'Vorschüssiges Sparen',
        'Vorschüssige Raten R werden jeweils am Periodenanfang eingezahlt. Am Ende der n Perioden hatte jede Rate eine Zinsperiode mehr als bei nachschüssiger Zahlung.',
        r'E_{\mathrm{vor}}=(1+i)R\frac{(1+i)^n-1}{i}\quad(i\ne0)',
        'E(vor) = (1 + i) · R · ((1 + i)ⁿ − 1)/i für i ≠ 0',
        'Was ergeben drei Einzahlungen von je 100 € am Jahresanfang bei jährlich 4 % bis zum Ende des dritten Jahres?',
        r'E_{\mathrm{vor}}=1{,}04\cdot312{,}16\approx324{,}65\,\mathrm{EUR}',
        'E(vor) = 1,04 · 312,16 ≈ 324,65 €',
        'Die 312,16 € aus der nachschüssigen Rechnung wachsen um weitere 4 %. Bei 0 % ergibt sich für beide Zahlungszeitpunkte dieselbe Summe n · R.'),
    'int_target': Lesson(
        'Sparrate für ein Zielkapital',
        'Für ein Zielkapital E ohne Startguthaben lässt sich die gleichbleibende Rate R durch Umstellen der nachschüssigen Endwertformel bestimmen. Gezahlt wird jeweils am Periodenende.',
        r'R=\frac{Ei}{(1+i)^n-1}\qquad(i>0,\ n\ge1)',
        'R = E · i/((1 + i)ⁿ − 1) für i > 0 und n ≥ 1',
        'Welche drei Jahresraten ergeben bei 4 % ein Zielkapital von 624,32 €?',
        r'R=\frac{624{,}32\cdot0{,}04}{1{,}04^3-1}=200\,\mathrm{EUR}',
        'R = 624,32 · 0,04/(1,04³ − 1) = 200 €',
        'Die Einzahlungen summieren sich auf 600 €. Die übrigen 24,32 € sind Zinsen. Bei 0 % teilt man das Zielkapital durch die Zahl der Raten.'),
    'int_deposit': Lesson(
        'Sparplan mit Anfangskapital',
        'Der Endwert setzt sich aus dem aufgezinsten Startguthaben K₀ und dem Endwert der n nachschüssigen Raten R zusammen. Für beide Teile gilt derselbe Periodenzinssatz i.',
        r'E=K_0(1+i)^n+R\frac{(1+i)^n-1}{i}\quad(i\ne0)',
        'E = K₀ · (1 + i)ⁿ + R · ((1 + i)ⁿ − 1)/i für i ≠ 0',
        'Wie viel ergeben 500 € Startguthaben und dreimal je 100 € am Jahresende bei 4 % jährlich?',
        r'E=500\cdot1{,}04^3+312{,}16\approx874{,}59\,\mathrm{EUR}',
        'E = 500 · 1,04³ + 312,16 ≈ 874,59 €',
        '800 € wurden insgesamt eingezahlt. Der Zuwachs beträgt rund 74,59 €. Ohne Zinsen ergäbe sich K₀ + n · R.'),
    'int_pension': Lesson(
        'Rentenbarwert und Entnahmeplan',
        'Der Rentenbarwert B ist das heute benötigte Guthaben für n gleich hohe Entnahmen R am Periodenende. Jede Zahlung wird mit dem Periodenzinssatz i auf den heutigen Zeitpunkt abgezinst.',
        r'B=R\frac{1-(1+i)^{-n}}{i}\quad(i>0)',
        'B = R · (1 − (1 + i)^(−n))/i für i > 0',
        'Wie viel muss heute vorhanden sein, um bei 4 % jährlich zweimal am Jahresende je 108,16 € entnehmen zu können?',
        r'B=\frac{108{,}16}{1{,}04}+\frac{108{,}16}{1{,}04^2}=204\,\mathrm{EUR}',
        'B = 108,16/1,04 + 108,16/1,04² = 204 €',
        'Nach einem Jahr sind 212,16 € vorhanden. Nach der ersten Entnahme bleiben 104 €. Mit weiteren 4 % reicht das genau für die zweite Entnahme.'),

    'int_loans': Lesson(
        'Darlehen und Tilgung',
        'Bei einem Darlehen besteht die Rate A aus den Zinsen Z auf die bisherige Restschuld S und der Tilgung T. Nur die Tilgung verringert die Schuld. Hier erfolgen alle Zahlungen am Periodenende.',
        r'Z_k=iS_{k-1},\qquad T_k=A_k-Z_k,\qquad S_k=S_{k-1}-T_k',
        'Z(k) = i · S(k−1),  T(k) = A(k) − Z(k),  S(k) = S(k−1) − T(k)',
        'Ein Darlehen von 2 050 € kostet jährlich 5 % Zinsen. Wie viel der ersten Jahresrate von 1 102,50 € tilgt die Schuld?',
        r'T_1=1\,102{,}50-2\,050\cdot0{,}05=1\,000\,\mathrm{EUR}',
        'T₁ = 1 102,50 − 2 050 · 0,05 = 1 000 €',
        '102,50 € der Rate decken die Zinsen. Nach der Zahlung bleiben 1 050 € Restschuld.'),
    'int_payment': Lesson(
        'Annuität berechnen',
        'Eine Annuität A ist eine gleichbleibende Rate. Bei konstantem Periodenzinssatz i soll sie die Anfangsschuld S₀ in n Zahlungen am Periodenende vollständig tilgen.',
        r'A=S_0\frac{i}{1-(1+i)^{-n}}\qquad(i>0,\ n\ge1)',
        'A = S₀ · i/(1 − (1 + i)^(−n)) für i > 0 und n ≥ 1',
        'Welche Jahresrate tilgt 2 050 € bei 5 % in zwei Jahren?',
        r'A=2\,050\frac{0{,}05}{1-1{,}05^{-2}}=1\,102{,}50\,\mathrm{EUR}',
        'A = 2 050 · 0,05/(1 − 1,05^(−2)) = 1 102,50 €',
        'Beide Raten sind gleich hoch. Bei einem Zinssatz von 0 % wäre jede Rate einfach die Anfangsschuld geteilt durch n.'),
    'int_balance': Lesson(
        'Restschuld',
        'Die Restschuld Sₖ ist der offene Betrag unmittelbar nach der k-ten Rate. Man verzinst die vorige Restschuld für eine Periode und zieht die Zahlung A ab.',
        r'S_k=S_{k-1}(1+i)-A',
        'S(k) = S(k−1) · (1 + i) − A',
        'Wie viel bleibt von 2 050 € nach einem Jahr mit 5 % und einer Zahlung von 1 102,50 € offen?',
        r'S_1=2\,050\cdot1{,}05-1\,102{,}50=1\,050\,\mathrm{EUR}',
        'S₁ = 2 050 · 1,05 − 1 102,50 = 1 050 €',
        'Im zweiten Jahr wachsen 1 050 € mit Zinsen auf 1 102,50 €. Die zweite Rate begleicht die Schuld vollständig.'),
    'int_schedule': Lesson(
        'Tilgungsplan',
        'Ein Tilgungsplan zerlegt jede Zahlung in Zins- und Tilgungsanteil und führt die Restschuld fort. Die Restschuld einer Zeile ist die Anfangsschuld der nächsten.',
        r'Z_k=iS_{k-1},\quad T_k=A-Z_k,\quad S_k=S_{k-1}-T_k',
        'Z(k) = i · S(k−1),  T(k) = A − Z(k),  S(k) = S(k−1) − T(k)',
        'Wie ändern sich die Anteile bei 2 050 € Darlehen, 5 % Jahreszins und zwei gleichen Jahresraten von je 1 102,50 €? Alle Tabellenbeträge sind in Euro.',
        r'Z_2=1\,050\cdot0{,}05=52{,}50\,\mathrm{EUR},\quad T_2=1\,102{,}50-52{,}50=1\,050\,\mathrm{EUR}',
        'Z₂ = 1 050 · 0,05 = 52,50 €,  T₂ = 1 102,50 − 52,50 = 1 050 €',
        'Im zweiten Jahr sinkt der Zinsanteil um 50 €. Genau dieser Betrag fließt zusätzlich in die Tilgung.'),
    'int_fixed': Lesson(
        'Ratentilgung',
        'Bei Ratentilgung bleibt der Tilgungsbetrag T konstant. Die Zinsen werden auf die jeweilige Restschuld berechnet. Bei positivem Zinssatz i sinkt daher die gesamte Rate A von Periode zu Periode.',
        r'T=\frac{S_0}{n},\qquad A_k=T+iS_{k-1}',
        'T = S₀/n,  A(k) = T + i · S(k−1)',
        'Wie entwickeln sich die Zahlungen für 2 000 € bei 5 % jährlich und zwei gleich großen Tilgungen?',
        r'T=1\,000\,\mathrm{EUR},\quad A_1=1\,100\,\mathrm{EUR},\quad A_2=1\,050\,\mathrm{EUR}',
        'T = 1 000 €,  A₁ = 1 100 €,  A₂ = 1 050 €',
        'Im ersten Jahr fallen 100 € Zinsen auf 2 000 € an. Im zweiten Jahr fallen nur noch 50 € auf 1 000 € an.'),
    'int_bullet': Lesson(
        'Endfälliges Darlehen',
        'Bei endfälliger Tilgung bleibt die gesamte Anfangsschuld S₀ bis zum Laufzeitende bestehen. In diesem Modell werden die Zinsen jährlich bezahlt und die Schuld erst mit der letzten Rate zurückgezahlt.',
        r'Z_k=iS_0,\qquad A_n=S_0(1+i)',
        'Z(k) = i · S₀,  Aₙ = S₀ · (1 + i)',
        'Welche Zahlungen fallen für 2 000 € über zwei Jahre zu jährlich 5 % an?',
        r'A_1=2\,000\cdot0{,}05=100\,\mathrm{EUR},\quad A_2=2\,000+100=2\,100\,\mathrm{EUR}',
        'A₁ = 2 000 · 0,05 = 100 €,  A₂ = 2 000 + 100 = 2 100 €',
        'Die erste Zahlung deckt nur die Zinsen. Dadurch werden im zweiten Jahr erneut die gesamten 2 000 € verzinst.'),
    'int_cost': Lesson(
        'Gesamtzinsen eines Darlehens',
        'Bei vollständiger Rückzahlung ohne Gebühren oder weitere Auszahlungen ist die Summe aller Raten abzüglich der Anfangsschuld gleich der gesamten Zinsbelastung.',
        r'Z_{\mathrm{gesamt}}=\sum_{k=1}^{n}A_k-S_0',
        'Gesamtzinsen = A₁ + … + Aₙ − S₀',
        'Wie hoch sind die Gesamtzinsen für 2 050 € bei zwei Jahresraten von je 1 102,50 €?',
        r'Z_{\mathrm{gesamt}}=2\cdot1\,102{,}50-2\,050=155\,\mathrm{EUR}',
        'Gesamtzinsen = 2 · 1 102,50 − 2 050 = 155 €',
        'Die Zinsbeträge des Tilgungsplans ergeben dieselbe Summe. 102,50 € im ersten Jahr und 52,50 € im zweiten Jahr ergeben zusammen 155 €.'),
}

TABLES = {
    'int_compound': (
        ('Jahr', 'Einfache Zinsen inkl. Kapital', 'Mit Zinseszins', 'Differenz'),
        ('0', '2 000,00 €', '2 000,00 €', '0,00 €'),
        ('1', '2 100,00 €', '2 100,00 €', '0,00 €'),
        ('2', '2 200,00 €', '2 205,00 €', '5,00 €'),
        ('3', '2 300,00 €', '2 315,25 €', '15,25 €')),
    'int_advance': (
        ('Einzahlung', 'Am Jahresende', 'Am Jahresanfang'),
        ('1. Rate am Ende der Laufzeit', '108,16 €', '112,49 €'),
        ('2. Rate am Ende der Laufzeit', '104,00 €', '108,16 €'),
        ('3. Rate am Ende der Laufzeit', '100,00 €', '104,00 €'),
        ('Endwert', '312,16 €', '324,65 €')),
    'int_schedule': (
        ('Jahr', 'Anfangsschuld', 'Zinsen', 'Rate', 'Tilgung', 'Restschuld'),
        ('1', '2 050,00', '102,50', '1 102,50', '1 000,00', '1 050,00'),
        ('2', '1 050,00', '52,50', '1 102,50', '1 050,00', '0,00')),
}


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def interest_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>']
    if key in TABLES:
        parts.append('<div class="scroll"><table cellspacing="0" cellpadding="6">')
        for i, row in enumerate(TABLES[key]):
            parts.append('<tr>')
            for j, text in enumerate(row):
                tag = 'th' if i == 0 or j == 0 else 'td'
                parts.append(f'<{tag}>{escape(text)}</{tag}>')
            parts.append('</tr>')
        parts.append('</table></div>')
    parts.extend((_equation(page.example, page.result, mathjax),
                  '<p class="note">' + escape(page.explanation) + '</p>'))
    if key in BRANCHES:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[k].title) + '</li>' for k in BRANCHES[key]) + '</ul>')
    return ''.join(parts)


def interest_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = interest_body(key, bool(scripts))
    bg, fg, accent, panel, line = (
        ('#151e2b', '#f0f6fc', '#ff8585', '#1d2b3d', '#516273') if dark else
        ('#f8f6f1', '#181818', '#ad2222', '#efebe3', '#b8b2a7'))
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
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
