"""Stage 820 – das Kommutativgesetz in der Mathematik und Informatik."""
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


ROOT = 'law_commutative'
BRANCHES = {
    'comm_add': ('comm_add_count', 'comm_add_signed', 'comm_add_fraction',
                 'comm_add_decimal', 'comm_add_terms'),
    'comm_mul': ('comm_mul_array', 'comm_mul_signed', 'comm_mul_fraction',
                 'comm_mul_decimal', 'comm_mul_terms'),
    'comm_apply': ('comm_pair_sum', 'comm_pair_product', 'comm_difference',
                   'comm_group', 'comm_distribute'),
    'comm_limits': ('comm_sub', 'comm_div', 'comm_power', 'comm_compose', 'comm_text'),
    'comm_logic': ('comm_union', 'comm_intersection', 'comm_and', 'comm_or', 'comm_xor'),
    'comm_linear': ('comm_vector', 'comm_dot', 'comm_cross', 'comm_matrix_sum',
                    'comm_matrix_product', 'comm_diagonal'),
}

PAGES = {
    ROOT: Lesson(
        'Kommutativgesetz',
        'Das Kommutativgesetz heißt auch Vertauschungsgesetz. Eine Rechenoperation ist kommutativ, wenn das Vertauschen der beiden Eingaben für jedes zulässige Paar denselben Wert liefert. Bei reellen Zahlen gilt das für Addition und Multiplikation.',
        r'a+b=b+a,\qquad a\cdot b=b\cdot a\quad(a,b\in\mathbb R)',
        'a + b = b + a,  a · b = b · a für reelle Zahlen a und b',
        'Was ändert sich bei der Summe und beim Produkt von 3 und 8, wenn man die beiden Zahlen vertauscht?',
        r'3+8=8+3=11,\qquad 3\cdot8=8\cdot3=24',
        '3 + 8 = 8 + 3 = 11,  3 · 8 = 8 · 3 = 24',
        'Die Reihenfolge der Zahlen ändert sich. Die Summe bleibt 11 und das Produkt bleibt 24. Bei anderen Rechenarten muss man die Vertauschbarkeit gesondert prüfen.'),

    'comm_add': Lesson(
        'Addition',
        'Die Zahlen, die man addiert, heißen Summanden. Bei der Addition reeller Zahlen darf man die beiden Summanden vertauschen, ohne die Summe zu verändern.',
        r'a+b=b+a',
        'a + b = b + a',
        'Ein Karton enthält 6 rote und 9 blaue Stifte. Spielt es eine Rolle, welche Farbe zuerst gezählt wird?',
        r'6+9=15,\qquad 9+6=15',
        '6 + 9 = 15,  9 + 6 = 15',
        'In beiden Fällen zählt man jeden Stift genau einmal. Die beiden Summanden bezeichnen dieselben Gruppen.'),
    'comm_add_count': Lesson(
        'Natürliche Zahlen am Zahlenstrahl',
        'Beim Addieren natürlicher Zahlen geht man auf dem Zahlenstrahl vom Startwert um die zweite Zahl nach rechts. Beim Vertauschen wechseln Startwert und Schrittweite die Rollen.',
        r'0+a+b=0+b+a,\qquad a,b\in\mathbb N',
        '0 + a + b = 0 + b + a für natürliche Zahlen a und b',
        'Starte bei null. Wo endest du nach 2 und dann 5 Schritten, wo nach 5 und dann 2 Schritten?',
        r'0\xrightarrow{+2}2\xrightarrow{+5}7,\qquad 0\xrightarrow{+5}5\xrightarrow{+2}7',
        '0 → 2 → 7,  0 → 5 → 7',
        'Die Zwischenstationen sind verschieden. Beide Wege enden bei 7.'),
    'comm_add_signed': Lesson(
        'Negative Summanden',
        'Ein negativer Summand wird mit seinem Vorzeichen vertauscht. Klammern zeigen, dass das Minus zur Zahl gehört.',
        r'a+(-b)=(-b)+a',
        'a + (−b) = (−b) + a',
        'Welches Ergebnis liefern 4 und −9, wenn jeweils die andere Zahl zuerst steht?',
        r'4+(-9)=-5,\qquad (-9)+4=-5',
        '4 + (−9) = −5,  (−9) + 4 = −5',
        'Vom Nullpunkt führen vier Schritte nach rechts und neun nach links insgesamt fünf Schritte nach links. Das gilt auch in umgekehrter Reihenfolge.'),
    'comm_add_fraction': Lesson(
        'Brüche addieren',
        'Auch Brüche sind als Summanden vertauschbar. Auf einem gemeinsamen Nenner erkennt man die Vertauschung an der Reihenfolge der beiden Zähler.',
        r'\frac ab+\frac cd=\frac{ad+bc}{bd}=\frac{bc+ad}{bd}=\frac cd+\frac ab,\quad b,d\ne0',
        'a/b + c/d = (ad + bc)/(bd) = (bc + ad)/(bd) = c/d + a/b für b, d ≠ 0',
        'Addiere ein Drittel und ein Viertel in beiden Reihenfolgen.',
        r'\frac13+\frac14=\frac{4+3}{12}=\frac{3+4}{12}=\frac14+\frac13=\frac7{12}',
        '1/3 + 1/4 = (4 + 3)/12 = (3 + 4)/12 = 1/4 + 1/3 = 7/12',
        'Ein Drittel sind vier Zwölftel, ein Viertel sind drei Zwölftel. Zusammen ergeben sie sieben Zwölftel.'),
    'comm_add_decimal': Lesson(
        'Dezimalzahlen addieren',
        'Endliche Dezimalzahlen kann man als ganze Vielfache derselben Einheit schreiben. Dann genügt es, die Anzahlen der Einheiten zu addieren.',
        r'\frac a{100}+\frac b{100}=\frac{a+b}{100}=\frac{b+a}{100}',
        'a/100 + b/100 = (a + b)/100 = (b + a)/100',
        'Was kosten ein Heft für 1,75 € und ein Stift für 0,85 € zusammen?',
        r'1{,}75+0{,}85=\frac{175+85}{100}=\frac{85+175}{100}=2{,}60',
        '1,75 + 0,85 = (175 + 85)/100 = (85 + 175)/100 = 2,60',
        'Die Summe beträgt 260 Cent oder 2,60 €. Die Reihenfolge der Artikel auf dem Kassenbon ist dafür unerheblich.'),
    'comm_add_terms': Lesson(
        'Terme als Summanden',
        'Ein ganzer Rechenausdruck kann ein Summand sein. Beim Vertauschen bleiben die Klammern und alle Rechenzeichen innerhalb des Ausdrucks erhalten.',
        r'(x+2)+(3x-1)=(3x-1)+(x+2)',
        '(x + 2) + (3x − 1) = (3x − 1) + (x + 2)',
        'Setze x = 4 ein und vergleiche die Reihenfolgen.',
        r'(4+2)+(3\cdot4-1)=6+11=11+6=17',
        '(4 + 2) + (3 · 4 − 1) = 6 + 11 = 11 + 6 = 17',
        'Die beiden Klammern haben die Werte 6 und 11. Die Subtraktion innerhalb der zweiten Klammer bleibt unverändert.'),

    'comm_mul': Lesson(
        'Multiplikation',
        'Die Zahlen, die man miteinander multipliziert, heißen Faktoren. Bei reellen Zahlen kann man die Faktoren eines Produkts vertauschen, ohne den Produktwert zu verändern.',
        r'a\cdot b=b\cdot a',
        'a · b = b · a',
        'Ein Rechteck ist 8 cm lang und 5 cm breit. Welchen Flächeninhalt hat es nach einer Vierteldrehung?',
        r'8\,\mathrm{cm}\cdot5\,\mathrm{cm}=5\,\mathrm{cm}\cdot8\,\mathrm{cm}=40\,\mathrm{cm}^2',
        '8 cm · 5 cm = 5 cm · 8 cm = 40 cm²',
        'Beim Drehen tauschen Länge und Breite ihre Lage. Die Fläche bleibt gleich.'),
    'comm_mul_array': Lesson(
        'Reihen und Spalten',
        'In einem rechteckigen Punktefeld steht der erste Faktor für die Zahl der Reihen und der zweite für die Anzahl der Punkte je Reihe. Durch Vertauschen der Faktoren werden die Spalten zu Reihen.',
        r'm\cdot n=n\cdot m,\qquad m,n\in\mathbb N',
        'm · n = n · m für natürliche Zahlen m und n',
        'Wie viele Punkte haben drei Reihen mit je vier Punkten und vier Reihen mit je drei Punkten?',
        r'4+4+4=3\cdot4=12=4\cdot3=3+3+3+3',
        '4 + 4 + 4 = 3 · 4 = 12 = 4 · 3 = 3 + 3 + 3 + 3',
        'Jeder Punkt lässt sich einmal über seine Reihe und einmal über seine Spalte zählen. Beide Zählweisen erfassen dasselbe Feld.'),
    'comm_mul_signed': Lesson(
        'Faktoren mit Vorzeichen',
        'Bei einer Multiplikation bleibt jedes Vorzeichen bei seinem Faktor. Ist genau einer der beiden Faktoren negativ und der andere positiv, ist das Produkt in beiden Reihenfolgen negativ.',
        r'(-a)b=b(-a)=-(ab),\qquad a,b>0',
        '(−a) · b = b · (−a) = −(a · b) für a, b > 0',
        'Berechne das Produkt aus −6 und 7 in beiden Reihenfolgen.',
        r'(-6)\cdot7=7\cdot(-6)=-42',
        '(−6) · 7 = 7 · (−6) = −42',
        'Das Minus bleibt an der 6. Die Reihenfolge der Faktoren hat keinen Einfluss auf das Vorzeichen des Produkts.'),
    'comm_mul_fraction': Lesson(
        'Brüche multiplizieren',
        'Beim Multiplizieren von Brüchen multipliziert man die Zähler miteinander und die Nenner miteinander. Beide Produkte sind vertauschbar.',
        r'\frac ab\cdot\frac cd=\frac{ac}{bd}=\frac{ca}{db}=\frac cd\cdot\frac ab,\quad b,d\ne0',
        'a/b · c/d = (ac)/(bd) = (ca)/(db) = c/d · a/b für b, d ≠ 0',
        'Wie viel sind zwei Drittel von drei Fünfteln und drei Fünftel von zwei Dritteln?',
        r'\frac23\cdot\frac35=\frac6{15}=\frac35\cdot\frac23=\frac25',
        '2/3 · 3/5 = 6/15 = 3/5 · 2/3 = 2/5',
        'In beiden Fällen kann man den gemeinsamen Faktor 3 in Zähler und Nenner kürzen.'),
    'comm_mul_decimal': Lesson(
        'Dezimalzahlen multiplizieren',
        'Zwei endliche Dezimalzahlen lassen sich als Brüche mit Zehnerpotenzen im Nenner schreiben. Die Reihenfolge der Zählerfaktoren und der Nennerfaktoren ist jeweils frei.',
        r'\frac{a}{10^m}\cdot\frac{b}{10^n}=\frac{ab}{10^{m+n}}=\frac{ba}{10^{n+m}}',
        'a/10ᵐ · b/10ⁿ = (ab)/10^(m+n) = (ba)/10^(n+m)',
        'Vergleiche 0,25 · 1,2 und 1,2 · 0,25.',
        r'0{,}25\cdot1{,}2=\frac{25\cdot12}{1\,000}=1{,}2\cdot0{,}25=0{,}3',
        '0,25 · 1,2 = (25 · 12)/1 000 = 1,2 · 0,25 = 0,3',
        'Die Zahl 0,25 entspricht einem Viertel. Als Gegenprobe kann man deshalb 1,2 durch 4 teilen.'),
    'comm_mul_terms': Lesson(
        'Faktoren mit Variablen',
        'Beim Multiplizieren reeller Zahlen und Variablen können Zahlenfaktoren und Variablen getrennt angeordnet werden. Dazu verwendet man das Vertauschungs- und das Verbindungsgesetz.',
        r'(ax)(by)=(ab)(xy)',
        '(a · x) · (b · y) = (a · b) · (x · y)',
        'Vereinfache (3x)(4y) und setze x = 2 und y = 5 ein.',
        r'(3x)(4y)=3\cdot4\cdot x\cdot y=12xy,\qquad 12\cdot2\cdot5=120',
        '(3x)(4y) = 3 · 4 · x · y = 12xy,  12 · 2 · 5 = 120',
        'Der Faktor 4 wird vor x gestellt. Die ursprüngliche Reihenfolge ergibt bei denselben Werten 6 · 20 und damit ebenfalls 120.'),

    'comm_apply': Lesson(
        'Geschickt rechnen',
        'Bei einer längeren Summe oder einem längeren Produkt kann man passende Zahlen nebeneinanderstellen und zuerst ausrechnen. Das Kommutativgesetz erlaubt das Vertauschen, das Assoziativgesetz das Umklammern.',
        r'(a+b)+c=a+(b+c)=a+(c+b)=(a+c)+b',
        '(a + b) + c = a + (b + c) = a + (c + b) = (a + c) + b',
        'Welche beiden Zahlen in 38 + 17 + 62 ergeben einen vollen Hunderter?',
        r'38+17+62=(38+62)+17=100+17=117',
        '38 + 17 + 62 = (38 + 62) + 17 = 100 + 17 = 117',
        'Die 62 rückt neben die 38. Dann kann man 100 als Zwischenergebnis verwenden.'),
    'comm_pair_sum': Lesson(
        'Summanden paarweise ordnen',
        'Ergänzen sich zwei Summanden zu einem glatten Zehner oder Hunderter, kann man sie zu einem Paar zusammenstellen. Bei mehreren Summanden lassen sich auch mehrere Paare bilden.',
        r'a+b+c+d=(a+c)+(b+d)',
        'a + b + c + d = (a + c) + (b + d)',
        'Welche Reihenfolge vereinfacht 26 + 37 + 74 + 63?',
        r'(26+74)+(37+63)=100+100=200',
        '(26 + 74) + (37 + 63) = 100 + 100 = 200',
        'Die Einerstellen 6 und 4 sowie 7 und 3 ergänzen sich jeweils zu 10. Das hilft beim Finden der beiden Paare.'),
    'comm_pair_product': Lesson(
        'Faktoren paarweise ordnen',
        'Bei einem Produkt kann man Faktoren so anordnen, dass zuerst leicht berechenbare Teilprodukte entstehen. Besonders nützlich sind Paare mit dem Produkt 10, 100 oder 1 000.',
        r'a\cdot b\cdot c\cdot d=(a\cdot c)(b\cdot d)',
        'a · b · c · d = (a · c) · (b · d)',
        'Berechne 25 · 8 · 4 · 125 im Kopf.',
        r'(25\cdot4)(8\cdot125)=100\cdot1\,000=100\,000',
        '(25 · 4) · (8 · 125) = 100 · 1 000 = 100 000',
        'Der Faktor 4 ergänzt 25 zu 100. Der Faktor 8 ergänzt 125 zu 1 000.'),
    'comm_difference': Lesson(
        'Minus als Addition der Gegenzahl',
        'Eine Subtraktion kann als Addition der Gegenzahl geschrieben werden. Danach dürfen die vollständigen Summanden einschließlich ihrer Vorzeichen vertauscht werden.',
        r'a-b+c=a+(-b)+c=(a+c)+(-b)',
        'a − b + c = a + (−b) + c = (a + c) + (−b)',
        'Wie lässt sich 53 − 18 + 47 besonders einfach berechnen?',
        r'53+(-18)+47=(53+47)+(-18)=100-18=82',
        '53 + (−18) + 47 = (53 + 47) + (−18) = 100 − 18 = 82',
        'Der verschobene Summand ist −18. Würde man nur die 18 verschieben und das Minus stehen lassen, entstünde ein anderer Term.'),
    'comm_group': Lesson(
        'Vertauschen und Umklammern',
        'Beim Vertauschen wechselt die Reihenfolge der beiden Operanden. Beim Umklammern bleibt ihre Reihenfolge erhalten, aber eine andere Teilrechnung wird zuerst ausgeführt.',
        r'\begin{aligned}a+b&=b+a\\(a+b)+c&=a+(b+c)\end{aligned}',
        'Vertauschen ergibt a + b = b + a. Umklammern ergibt (a + b) + c = a + (b + c).',
        'Was passiert, wenn man in (2 + 8) + 5 erst 2 und 8 vertauscht und dann die Klammer verschiebt?',
        r'(2+8)+5=(8+2)+5=8+(2+5)=15',
        '(2 + 8) + 5 = (8 + 2) + 5 = 8 + (2 + 5) = 15',
        'Der erste Schritt nutzt das Kommutativgesetz. Im zweiten Schritt bleibt die Reihenfolge 8, 2, 5 erhalten. Das ist das Assoziativgesetz.'),
    'comm_distribute': Lesson(
        'Vertauschen und Ausmultiplizieren',
        'Eine Summe in Klammern kann als ganzer Faktor vertauscht werden. Das anschließende Verteilen eines Faktors auf alle Summanden heißt Ausmultiplizieren und folgt aus dem Distributivgesetz.',
        r'(a+b)c=c(a+b)=ca+cb',
        '(a + b) · c = c · (a + b) = c · a + c · b',
        'Wie lässt sich (20 + 3) · 4 in zwei einfache Produkte zerlegen?',
        r'(20+3)\cdot4=4(20+3)=4\cdot20+4\cdot3=92',
        '(20 + 3) · 4 = 4 · (20 + 3) = 4 · 20 + 4 · 3 = 92',
        'Zunächst wechselt die 4 mit der ganzen Klammer den Platz. Danach wird sie mit beiden Summanden multipliziert.'),

    'comm_limits': Lesson(
        'Grenzen und Gegenbeispiele',
        'Eine Verknüpfung auf einer Menge M ist genau dann kommutativ, wenn beide Reihenfolgen für alle Elemente dasselbe Ergebnis liefern. Das Zeichen ∗ steht hier für die jeweils untersuchte Rechenoperation.',
        r'\forall a,b\in M:\quad a\ast b=b\ast a',
        'Für alle a, b aus M muss a ∗ b = b ∗ a gelten.',
        'Reicht die Gleichheit 2² = 2² aus, um das Vertauschen von Basis und Exponent zu rechtfertigen?',
        r'2^3=8\ne9=3^2',
        '2³ = 8 ≠ 9 = 3²',
        'Gleiche Eingaben bleiben beim Vertauschen unverändert. Schon ein einziges Paar mit verschiedenen Ergebnissen widerlegt das Gesetz.'),
    'comm_sub': Lesson(
        'Subtraktion',
        'Bei einer Differenz haben Minuend und Subtrahend verschiedene Rollen. Ihr Austausch kehrt das Vorzeichen des Ergebnisses um.',
        r'b-a=-(a-b)',
        'b − a = −(a − b)',
        'Vergleiche die Temperaturänderungen von 3 °C auf 10 °C und von 10 °C auf 3 °C.',
        r'10-3=7,\qquad 3-10=-7',
        '10 − 3 = 7,  3 − 10 = −7',
        'Einmal steigt die Temperatur um sieben Grad, einmal fällt sie um sieben Grad. Nur bei gleicher Ausgangs- und Endtemperatur ergeben beide Differenzen null.'),
    'comm_div': Lesson(
        'Division',
        'Wenn man zwei von null verschiedene Zahlen bei der Division vertauscht, entsteht der Kehrwert des ursprünglichen Quotienten.',
        r'\frac ba=\left(\frac ab\right)^{-1},\qquad a,b\ne0',
        'b/a = (a/b)⁻¹ für a, b ≠ 0',
        'Wie unterscheiden sich 12 geteilt durch 3 und 3 geteilt durch 12?',
        r'\frac{12}{3}=4,\qquad \frac3{12}=\frac14',
        '12/3 = 4,  3/12 = 1/4',
        'Die Werte 4 und 1/4 sind verschieden. Bei einer Null muss man zusätzlich prüfen, ob der jeweilige Nenner zulässig ist.'),
    'comm_power': Lesson(
        'Potenzieren',
        'Bei positiven ganzzahligen Exponenten legt die Basis den wiederholten Faktor fest und der Exponent seine Anzahl. Das Vertauschen beider Zahlen kann den Wert verändern.',
        r'a^b=\underbrace{a\cdot\ldots\cdot a}_{b\ \text{Faktoren}},\qquad a,b\in\mathbb Z_{>0}',
        'aᵇ ist ein Produkt aus b Faktoren a für positive ganze a und b.',
        'Bei 2 und 4 sind die beiden Potenzen gleich. Gilt das auch für 2 und 5?',
        r'2^4=4^2=16,\qquad 2^5=32\ne25=5^2',
        '2⁴ = 4² = 16,  2⁵ = 32 ≠ 25 = 5²',
        'Ein einzelnes vertauschbares Zahlenpaar kann einen allgemeinen Beweis nicht ersetzen. Das zweite Paar zeigt die Grenze.'),
    'comm_compose': Lesson(
        'Verkettung von Funktionen',
        'Bei einer Verkettung wird das Ergebnis der inneren Funktion zur Eingabe der äußeren Funktion. Zwei Funktionen kommutieren, wenn die beiden Verkettungen auf demselben Definitionsbereich überall übereinstimmen.',
        r'(f\circ g)(x)=f(g(x)),\qquad (g\circ f)(x)=g(f(x))',
        '(f ∘ g)(x) = f(g(x)),  (g ∘ f)(x) = g(f(x))',
        'Sei f(x) = x + 1 und g(x) = 2x. Welchen Unterschied macht die Reihenfolge bei x = 3?',
        r'f(g(3))=2\cdot3+1=7,\quad g(f(3))=2(3+1)=8',
        'f(g(3)) = 2 · 3 + 1 = 7,  g(f(3)) = 2 · (3 + 1) = 8',
        'Im zweiten Fall wird auch die hinzugefügte 1 verdoppelt. Daher ist das zweite Ergebnis um 1 größer.'),
    'comm_text': Lesson(
        'Verketten von Zeichenketten',
        'Beim Verketten zweier Zeichenketten wird die zweite unmittelbar an die erste angehängt. In Python hängt die Bedeutung des Pluszeichens vom Datentyp der Operanden ab.',
        r's\mathbin{\Vert}t=\text{Zeichen von }s\ \text{gefolgt von denen von }t',
        's ‖ t bedeutet, dass auf die Zeichen von s die Zeichen von t folgen.',
        'Was ergibt die Verkettung der beiden Zeichenketten „12“ und „3“ in Python?',
        r'\text{"12"}+\text{"3"}=\text{"123"},\quad \text{"3"}+\text{"12"}=\text{"312"}',
        '"12" + "3" = "123",  "3" + "12" = "312"',
        'Die Zeichen bleiben in ihrer jeweiligen Reihenfolge erhalten. Bei den ganzen Zahlen 12 und 3 ergibt die Addition dagegen in beiden Fällen 15.'),

    'comm_logic': Lesson(
        'Mengen und Logik',
        'Bei einer logischen Verknüpfung kann man die Vertauschbarkeit über eine Wahrheitstabelle prüfen. Die Tabelle enthält alle vier geordneten Paare der Wahrheitswerte 0 und 1. Bei Mengen kann man die Zugehörigkeit eines Elements als Wahrheitswert auffassen.',
        r'F(p,q)=F(q,p)\quad\text{für alle }p,q\in\{0,1\}',
        'F(p, q) = F(q, p) für alle p, q aus {0, 1}',
        'Die Funktion F liefert 1, wenn genau eine Eingabe 1 ist. Wie fallen die beiden gemischten Fälle aus?',
        r'F(0,1)=F(1,0)=1',
        'F(0, 1) = F(1, 0) = 1',
        'Die beiden Ergebnisspalten stimmen in jeder Zeile überein. Anders als bei einer Stichprobe mit beliebigen Zahlen erfasst die Tabelle hier den gesamten Eingabebereich.'),
    'comm_union': Lesson(
        'Vereinigung von Mengen',
        'Die Vereinigung enthält jedes Element, das in mindestens einer der beiden Mengen vorkommt. Die Reihenfolge der Mengen spielt für diese Bedingung keine Rolle.',
        r'A\cup B=B\cup A',
        'A ∪ B = B ∪ A',
        'Bestimme die Vereinigung von A = {1, 2, 4} und B = {2, 3, 4}.',
        r'A\cup B=B\cup A=\{1,2,3,4\}',
        'A ∪ B = B ∪ A = {1, 2, 3, 4}',
        'Die Zahlen 2 und 4 kommen in beiden Mengen vor. In der Vereinigung wird jede Zahl nur einmal aufgeführt.'),
    'comm_intersection': Lesson(
        'Schnittmenge',
        'Ein Element liegt genau dann in der Schnittmenge, wenn es zu beiden Mengen gehört. Diese Bedingung ist symmetrisch.',
        r'A\cap B=B\cap A',
        'A ∩ B = B ∩ A',
        'Welche Elemente haben A = {1, 2, 4} und B = {2, 3, 4} gemeinsam?',
        r'A\cap B=B\cap A=\{2,4\}',
        'A ∩ B = B ∩ A = {2, 4}',
        'Ob man zuerst A oder zuerst B durchgeht, die Zahlen 2 und 4 bestehen beide Zugehörigkeitsprüfungen.'),
    'comm_and': Lesson(
        'Logisches UND',
        'Eine Konjunktion ist genau dann wahr, wenn beide Aussagen wahr sind. Die Position einer falschen Eingabe beeinflusst das Ergebnis nicht.',
        r'p\land q=q\land p',
        'p ∧ q = q ∧ p',
        'Eine Kontrolllampe leuchtet nur bei zwei geschlossenen Schaltern. Der erste ist geschlossen, der zweite offen. Ändert sich der Zustand bei einem Tausch?',
        r'1\land0=0\land1=0',
        '1 ∧ 0 = 0 ∧ 1 = 0',
        'Die Lampe bleibt aus. 1 bezeichnet hier einen geschlossenen Schalter, 0 einen offenen.'),
    'comm_or': Lesson(
        'Logisches ODER',
        'Die inklusive Disjunktion ist wahr, wenn mindestens eine Aussage wahr ist. Auch zwei wahre Eingaben liefern wahr.',
        r'p\lor q=q\lor p',
        'p ∨ q = q ∨ p',
        'Ein Signal wird ausgelöst, wenn mindestens einer von zwei Tastern gedrückt ist. Nur der zweite Taster ist gedrückt.',
        r'0\lor1=1\lor0=1',
        '0 ∨ 1 = 1 ∨ 0 = 1',
        'Beide Eingänge können das Signal allein auslösen. Bei zwei gedrückten Tastern bleibt das Signal aktiv.'),
    'comm_xor': Lesson(
        'Exklusives ODER und Bitmuster',
        'Exklusives ODER, kurz XOR, liefert genau bei unterschiedlichen Bits den Wert 1. Bei zwei gleich langen Bitmustern wird jede Stelle einzeln verknüpft.',
        r'p\oplus q=q\oplus p=(p+q)\bmod 2,\qquad p,q\in\{0,1\}',
        'p ⊕ q = q ⊕ p = (p + q) mod 2 für Bits p und q',
        'Verknüpfe die vier Bits 1010 und 1100 in beiden Reihenfolgen mit XOR.',
        r'1010_2\oplus1100_2=1100_2\oplus1010_2=0110_2',
        '1010₂ ⊕ 1100₂ = 1100₂ ⊕ 1010₂ = 0110₂',
        'Nur die beiden mittleren Stellen sind verschieden. In Python ergibt 0b1010 ^ 0b1100 die Dezimalzahl 6.'),

    'comm_linear': Lesson(
        'Vektoren und Matrizen',
        'Ob zwei mathematische Objekte vertauscht werden dürfen, hängt von der gewählten Operation ab. Bei komponentenweiser Addition reeller Vektoren oder gleich großer Matrizen genügt die Vertauschbarkeit der Zahlenaddition an jeder Stelle.',
        r'(A+B)_{ij}=a_{ij}+b_{ij}=b_{ij}+a_{ij}=(B+A)_{ij}',
        '(A + B)ᵢⱼ = aᵢⱼ + bᵢⱼ = bᵢⱼ + aᵢⱼ = (B + A)ᵢⱼ',
        'An derselben Position stehen in A die Zahl 8 und in B die Zahl −3. Was steht an dieser Stelle in den beiden Summen?',
        r'8+(-3)=(-3)+8=5',
        '8 + (−3) = (−3) + 8 = 5',
        'Diese Rechnung gilt für jeden Eintrag. Beim Multiplizieren von Matrizen werden hingegen ganze Zeilen mit Spalten verknüpft.'),
    'comm_vector': Lesson(
        'Vektoraddition',
        'Vektoren gleicher Dimension werden komponentenweise addiert. Geometrisch führen die beiden Reihenfolgen der Verschiebungen vom selben Ausgangspunkt zum selben Endpunkt.',
        r'\vec u+\vec v=\vec v+\vec u',
        'u + v = v + u für Vektoren gleicher Dimension',
        'Gehe vom Ursprung aus um u = (3, 1) und um v = (1, 2) weiter. Wo liegt der Endpunkt?',
        r'\begin{pmatrix}3\\1\end{pmatrix}+\begin{pmatrix}1\\2\end{pmatrix}=\begin{pmatrix}1\\2\end{pmatrix}+\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}4\\3\end{pmatrix}',
        '(3, 1) + (1, 2) = (1, 2) + (3, 1) = (4, 3)',
        'Die Zwischenpunkte sind (3, 1) und (1, 2). Beide Wege führen nach (4, 3) und bilden die Seiten eines Parallelogramms.'),
    'comm_dot': Lesson(
        'Reelles Skalarprodukt',
        'Beim Standardskalarprodukt zweier reeller Vektoren multipliziert man die entsprechenden Komponenten und addiert die Produkte. Jeder Faktorentausch lässt das einzelne Produkt unverändert.',
        r'\vec u\cdot\vec v=\sum_{i=1}^{n}u_iv_i=\sum_{i=1}^{n}v_iu_i=\vec v\cdot\vec u',
        'u · v = Σ uᵢvᵢ = Σ vᵢuᵢ = v · u für i von 1 bis n',
        'Berechne das Skalarprodukt von u = (3, 1) und v = (1, 2).',
        r'3\cdot1+1\cdot2=1\cdot3+2\cdot1=5',
        '3 · 1 + 1 · 2 = 1 · 3 + 2 · 1 = 5',
        'Das Ergebnis ist eine einzelne Zahl. Beim üblichen komplexen Skalarprodukt erhält man beim Vertauschen den komplex konjugierten Wert.'),
    'comm_cross': Lesson(
        'Kreuzprodukt und Vorzeichenwechsel',
        'Das Kreuzprodukt zweier reeller dreidimensionaler Vektoren ist antikommutativ. Beim Vertauschen erhält man den Gegenvektor. Der Betrag bleibt gleich.',
        r'\vec u\times\vec v=-(\vec v\times\vec u)',
        'u × v = −(v × u)',
        'Welches Kreuzprodukt ergeben die Einheitsvektoren der x- und y-Achse in einem rechtshändigen Koordinatensystem?',
        r'\vec e_x\times\vec e_y=\vec e_z,\qquad\vec e_y\times\vec e_x=-\vec e_z',
        'eₓ × eᵧ = e_z,  eᵧ × eₓ = −e_z',
        'Die erste Reihenfolge zeigt in positive z-Richtung, die zweite in negative. Nur beim Nullvektor als Ergebnis stimmen beide Produkte überein.'),
    'comm_matrix_sum': Lesson(
        'Matrizen addieren',
        'Für die Addition müssen beide Matrizen dieselbe Zeilen- und Spaltenzahl haben. Die Summe ist kommutativ, weil die Zahlen an jeder Position vertauscht werden dürfen.',
        r'A+B=B+A,\qquad A,B\in\mathbb R^{m\times n}',
        'A + B = B + A für zwei reelle m × n-Matrizen',
        'Addiere die Zeilen (1, 2), (3, 4) von A zu den entsprechenden Zeilen (0, 5), (−1, 2) von B.',
        r'\begin{pmatrix}1&2\\3&4\end{pmatrix}+\begin{pmatrix}0&5\\-1&2\end{pmatrix}=\begin{pmatrix}1&7\\2&6\end{pmatrix}=B+A',
        '[[1, 2], [3, 4]] + [[0, 5], [−1, 2]] = [[1, 7], [2, 6]] = B + A',
        'Links unten erhält man 3 + (−1) = 2 oder (−1) + 3 = 2. Die übrigen Einträge folgen nach derselben Regel.'),
    'comm_matrix_product': Lesson(
        'Matrizen multiplizieren',
        'Bei einem Matrixprodukt trifft eine Zeile der ersten Matrix auf eine Spalte der zweiten. Auch wenn beide Produkte existieren und dieselbe Größe haben, können sich ihre Einträge unterscheiden.',
        r'(AB)_{ij}=\sum_{k=1}^n a_{ik}b_{kj},\quad (BA)_{ij}=\sum_{k=1}^n b_{ik}a_{kj}\quad(A,B\in\mathbb R^{n\times n})',
        '(AB)ᵢⱼ = Σ aᵢₖbₖⱼ,  (BA)ᵢⱼ = Σ bᵢₖaₖⱼ für k von 1 bis n bei quadratischen n × n-Matrizen',
        'A hat die Zeilen (1, 1) und (0, 1). B hat die Zeilen (1, 0) und (1, 1). Sind die Produkte gleich?',
        r'AB=\begin{pmatrix}2&1\\1&1\end{pmatrix}\ne\begin{pmatrix}1&1\\1&2\end{pmatrix}=BA',
        'AB = [[2, 1], [1, 1]] ≠ [[1, 1], [1, 2]] = BA',
        'Bereits links oben unterscheiden sich die Ergebnisse. Bei AB erhält man 1 · 1 + 1 · 1 = 2 und bei BA dagegen 1 · 1 + 0 · 0 = 1.'),
    'comm_diagonal': Lesson(
        'Kommutierende Diagonalmatrizen',
        'Zwei quadratische Diagonalmatrizen gleicher Größe mit reellen Einträgen kommutieren bei der Multiplikation. An jeder Diagonalstelle multipliziert man genau die beiden dort stehenden Zahlen.',
        r'D=\operatorname{diag}(a,b),\ E=\operatorname{diag}(c,d)\ \Longrightarrow\ DE=ED=\operatorname{diag}(ac,bd)',
        'Für D = diag(a, b) und E = diag(c, d) gilt DE = ED = diag(ac, bd).',
        'Multipliziere D = diag(2, 3) und E = diag(5, 4) in beiden Reihenfolgen.',
        r'DE=ED=\begin{pmatrix}2\cdot5&0\\0&3\cdot4\end{pmatrix}=\begin{pmatrix}10&0\\0&12\end{pmatrix}',
        'DE = ED = [[2 · 5, 0], [0, 3 · 4]] = [[10, 0], [0, 12]]',
        'Außerhalb der Hauptdiagonale bleiben alle Einträge null. Dieses Beispiel zeigt, dass einzelne Matrizenpaare auch bei einer allgemein nicht kommutativen Operation vertauschbar sein können.'),
}


def _truth_table(symbol, operation):
    return (('p', 'q', 'p ' + symbol + ' q', 'q ' + symbol + ' p'),) + tuple(
        tuple(map(str, (p, q, operation(p, q), operation(q, p))))
        for p in (0, 1) for q in (0, 1))


TABLES = {
    ROOT: (
        ('Rechenart', 'Erste Reihenfolge', 'Vertauscht', 'Kommutativ?'),
        ('Addition', '3 + 8 = 11', '8 + 3 = 11', 'Ja'),
        ('Multiplikation', '3 · 8 = 24', '8 · 3 = 24', 'Ja'),
        ('Subtraktion', '3 − 8 = −5', '8 − 3 = 5', 'Nein'),
        ('Division', '3 / 8', '8 / 3', 'Nein')),
    'comm_add_count': (
        ('Reihenfolge', 'Start', 'Zwischenwert', 'Ziel'),
        ('+2, dann +5', '0', '2', '7'),
        ('+5, dann +2', '0', '5', '7')),
    'comm_mul_array': (
        ('Reihen', 'Punkte je Reihe', 'Punkte insgesamt'),
        ('3', '4', '12'), ('4', '3', '12')),
    'comm_logic': _truth_table('⊕', lambda p, q: int(p != q)),
    'comm_and': _truth_table('∧', lambda p, q: p & q),
    'comm_or': _truth_table('∨', lambda p, q: p | q),
    'comm_xor': _truth_table('⊕', lambda p, q: p ^ q),
    'comm_vector': (
        ('Weg', 'Start', 'Zwischenpunkt', 'Ziel'),
        ('u, dann v', '(0, 0)', '(3, 1)', '(4, 3)'),
        ('v, dann u', '(0, 0)', '(1, 2)', '(4, 3)')),
    'comm_matrix_product': (
        ('Matrix', 'Erste Zeile', 'Zweite Zeile'),
        ('A', '(1, 1)', '(0, 1)'), ('B', '(1, 0)', '(1, 1)'),
        ('AB', '(2, 1)', '(1, 1)'), ('BA', '(1, 1)', '(1, 2)')),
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


def _number_lines():
    parts = []
    for y, first in ((59, 151), (154, 319)):
        parts.append(f'<path d="M29 {y}H457m-7 -4l7 4 -7 4" stroke="currentColor" fill="none"/>')
        for k in range(8):
            x = 39 + 56*k
            parts.append(f'<path d="M{x} {y-4}v8" stroke="currentColor"/>')
            parts.append(f'<text x="{x}" y="{y+21}">{k}</text>')
        for left, right in ((39, first), (first, 431)):
            m = (left+right)//2
            parts.append(f'<path d="M{left} {y-5} Q{m} {y-54} {right} {y-5}" '
                         'class="line" stroke-width="2.5" fill="none"/>')
            parts.append(f'<path d="M{right-9} {y-5}H{right}V{y-14}" class="line" '
                         'stroke-width="2.5" fill="none"/>')
            parts.append(f'<text x="{m}" y="{y-36}">+{(right-left)//56}</text>')
        parts.append(f'<circle cx="431" cy="{y}" r="4" class="curve"/>')
    return ''.join(parts)


def _arrays():
    parts = ['<text x="240" y="89" font-size="26">=</text>']
    for cx, rows, cols in ((125, 3, 4), (355, 4, 3)):
        for row in range(rows):
            for col in range(cols):
                x = cx + 36*(col-(cols-1)/2)
                y = 81 + 33*(row-(rows-1)/2)
                parts.append(f'<circle cx="{x}" cy="{y}" r="10" class="curve"/>')
        parts.append(f'<text x="{cx}" y="168">{rows} Reihen mit je {cols} Punkten</text>')
    return ''.join(parts)


def _vectors():
    return """<path d="M97 160H390m-6 -4l6 4 -6 4 M115 175V10m-4 6l4 -6 4 6"
      stroke="currentColor" fill="none"/>
    <text x="394" y="151">x</text><text x="100" y="19">y</text>
    <path d="M115 160L247 116L291 28 M115 160L159 72L291 28"
      class="line" fill="none" stroke-width="2.5"/>
    <g class="curve">
      <path d="M0 0L-11 -5V5Z" transform="translate(247 116) rotate(-18.435)"/>
      <path d="M0 0L-11 -5V5Z" transform="translate(291 28) rotate(-63.435)"/>
      <path d="M0 0L-11 -5V5Z" transform="translate(159 72) rotate(-63.435)"/>
      <path d="M0 0L-11 -5V5Z" transform="translate(291 28) rotate(-18.435)"/>
    </g>
    <text x="85" y="175">(0, 0)</text><text x="274" y="131">(3, 1)</text>
    <text x="145" y="53">(1, 2)</text><text x="326" y="30">(4, 3)</text>
    <text x="191" y="151">u</text><text x="285" y="81">v</text>
    <text x="151" y="127">v</text><text x="213" y="37">u</text>"""


FIGURES = {
    'comm_add_count': ('Zwei Wege auf dem Zahlenstrahl von 0 bis 7', _number_lines),
    'comm_mul_array': ('Drei mal vier und vier mal drei Punkte', _arrays),
    'comm_vector': ('Vektoraddition mit zwei Wegen vom Ursprung nach (4, 3)', _vectors),
}


def _figure(key):
    title, draw = FIGURES[key]
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            'viewBox="0 0 480 190" role="img" aria-labelledby="figure-title" class="plots">'
            '<title id="figure-title">' + escape(title) + '</title>'
            '<g fill="currentColor" font-size="15" text-anchor="middle">' +
            draw() + '</g></svg></div>')


def _equation(tex, plain, mathjax):
    content = r'\[' + escape(tex) + r'\]' if mathjax else escape(plain)
    return '<div class="equation" align="center">' + content + '</div>'


def commutative_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if key in FIGURES and mathjax:
        parts.append(_figure(key))
    if key in TABLES and key != ROOT:
        parts.append(_table(key))
    parts.append('<p class="note">' + escape(page.explanation) + '</p>')
    if key == ROOT:
        parts.append(_table(key))
    children = tuple(BRANCHES) if key == ROOT else BRANCHES.get(key, ())
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[k].title) + '</li>' for k in children) + '</ul>')
    return ''.join(parts)


def commutative_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = commutative_body(key, bool(scripts))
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
.plots {{ width:100%; min-width:410px; max-width:600px; display:block; margin:auto; }}
.curve {{ fill:{accent}; }}
.line {{ stroke:{accent}; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
