"""Stage 816 – Wahrscheinlichkeitsrechnung im Faktenbaum, ohne Qt-Abhängigkeit."""
from html import escape
from typing import NamedTuple

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head


class Formula(NamedTuple):
    tex: str
    plain: str


class Lesson(NamedTuple):
    title: str
    definition: str
    rule: Formula
    question: str
    example: Formula
    explanation: str


# Auch die Übersichten sind vollständige Lernblätter. Die Schlüssel bleiben
# unabhängig von den sichtbaren deutschen Überschriften.
ROOT = 'probability'
PAGES = {
    ROOT: Lesson(
        'Wahrscheinlichkeit',
        'Eine Wahrscheinlichkeit ordnet einem Ereignis A eine Zahl zwischen 0 und 1 zu. Bei endlich vielen gleich wahrscheinlichen Ergebnissen teilt man die Anzahl der günstigen Ergebnisse durch die Gesamtzahl aller Ergebnisse.',
        Formula(r'0\le P(A)\le 1,\qquad P(A)=\frac{|A|}{|\Omega|}\quad\text{(Laplace)}',
                '0 ≤ P(A) ≤ 1,  bei Laplace gilt P(A) = |A| / |Ω|'),
        'Wie wahrscheinlich ist eine gerade Augenzahl beim einmaligen Wurf eines fairen sechsseitigen Würfels?',
        Formula(r'A=\{2,4,6\},\qquad P(A)=\frac36=\frac12=50\,\%',
                'A = {2, 4, 6},  P(A) = 3/6 = 1/2 = 50 %'),
        'Drei der sechs Seiten tragen gerade Zahlen. Bei einem gezinkten Würfel müsste man stattdessen die Wahrscheinlichkeiten dieser drei Seiten addieren.'),
    'prob_basics': Lesson(
        'Grundlagen',
        'Ein Wahrscheinlichkeitsmodell legt mögliche Ergebnisse, betrachtete Ereignisse und deren Wahrscheinlichkeiten fest. Der Ergebnisraum Ω ist das sichere Ereignis, die leere Menge das unmögliche Ereignis.',
        Formula(r'P(\Omega)=1,\qquad P(\varnothing)=0', 'P(Ω) = 1,  P(∅) = 0'),
        'Eine Münze fällt im Modell entweder auf Kopf K oder auf Zahl Z. Wie wahrscheinlich ist es, eines dieser beiden Ergebnisse zu beobachten?',
        Formula(r'\Omega=\{K,Z\},\quad P(\{K,Z\})=1=100\,\%', 'Ω = {K, Z},  P({K, Z}) = 1 = 100 %'),
        'Das gilt auch für eine unfaire Münze. Die beiden Ergebnisse müssen zusammen die gesamte Wahrscheinlichkeit abdecken.'),
    'prob_experiment': Lesson(
        'Zufallsexperiment und Ergebnisraum',
        'Ein Zufallsexperiment hat einen ungewissen Ausgang. Ein einzelner möglicher Ausgang heißt Ergebnis ω. Alle möglichen Ergebnisse bilden den Ergebnisraum Ω.',
        Formula(r'\omega\in\Omega,\qquad \Omega=\Omega_1\times\Omega_2',
                'ω ∈ Ω,  bei allen möglichen Paaren gilt Ω = Ω₁ × Ω₂'),
        'Eine Münze wird zweimal geworfen. Welche geordneten Folgen aus Kopf K und Zahl Z sind möglich?',
        Formula(r'\Omega=\{KK,KZ,ZK,ZZ\},\qquad |\Omega|=2\cdot2=4',
                'Ω = {KK, KZ, ZK, ZZ},  |Ω| = 2 · 2 = 4'),
        'KZ und ZK sind verschiedene Ergebnisse, weil die Reihenfolge der Würfe festgehalten wird.'),
    'prob_event': Lesson(
        'Ereignis und Elementarereignis',
        'Ein Ereignis ist eine Menge von Ergebnissen. Es tritt ein, wenn das beobachtete Ergebnis zu dieser Menge gehört. Ein Elementarereignis enthält genau ein Ergebnis.',
        Formula(r'A\subseteq\Omega,\qquad A\text{ tritt ein}\iff\omega\in A',
                'A ⊆ Ω,  A tritt genau dann ein, wenn ω ∈ A'),
        'Beim fairen Würfel bezeichnet A eine Augenzahl größer als vier. Wie wahrscheinlich sind A und das Elementarereignis „Sechs“?',
        Formula(r'A=\{5,6\},\quad P(A)=\frac26=\frac13,\quad P(\{6\})=\frac16',
                'A = {5, 6},  P(A) = 2/6 = 1/3,  P({6}) = 1/6'),
        'Eine gewürfelte Sechs erfüllt beide Ereignisse. Eine Fünf erfüllt nur A.'),
    'prob_sets': Lesson(
        'Schnittmenge und Vereinigung',
        'Die Schnittmenge enthält Ergebnisse, die beide Ereignisse erfüllen. Die Vereinigung enthält alle Ergebnisse, die mindestens eines von beiden erfüllen.',
        Formula(r'A\cap B=\{\omega:\omega\in A\land\omega\in B\},\quad A\cup B=\{\omega:\omega\in A\lor\omega\in B\}',
                'A ∩ B bedeutet A und B,  A ∪ B bedeutet A oder B oder beide'),
        'Auf einem Würfel sei A = {2, 4, 6} das Ereignis „gerade“ und B = {4, 5, 6} das Ereignis „mindestens vier“.',
        Formula(r'A\cap B=\{4,6\},\qquad A\cup B=\{2,4,5,6\}',
                'A ∩ B = {4, 6},  A ∪ B = {2, 4, 5, 6}'),
        'In der Vereinigung zählt jedes Ergebnis einmal, auch wenn es zu beiden Mengen gehört.'),
    'prob_laplace': Lesson(
        'Laplace-Wahrscheinlichkeit',
        'In einem endlichen Laplace-Experiment sind alle einzelnen Ergebnisse gleich wahrscheinlich. Die Betragsstriche bezeichnen hier die Anzahl der Elemente einer Menge.',
        Formula(r'P(A)=\frac{|A|}{|\Omega|}', 'P(A) = |A| / |Ω|'),
        'Zwei unterscheidbare faire Würfel fallen unabhängig voneinander. Wie wahrscheinlich ist die Augensumme sieben?',
        Formula(r'|\Omega|=6^2=36,\qquad P(S=7)=\frac6{36}=\frac16',
                '|Ω| = 6² = 36,  P(S = 7) = 6/36 = 1/6'),
        'Die sechs günstigen Paare sind (1,6), (2,5), (3,4), (4,3), (5,2) und (6,1). Die Summen selbst sind unterschiedlich wahrscheinlich.'),
    'prob_frequency': Lesson(
        'Absolute und relative Häufigkeit',
        'Die absolute Häufigkeit Hₙ zählt, wie oft A in n Versuchen eintritt. Die relative Häufigkeit hₙ gibt den Anteil dieser Treffer an allen Versuchen an.',
        Formula(r'h_n(A)=\frac{H_n(A)}{n},\qquad n\ge1', 'hₙ(A) = Hₙ(A) / n für n ≥ 1'),
        'Bei 40 Würfen einer Münze wurde 23-mal Kopf beobachtet. Welcher Anteil ist das?',
        Formula(r'H_{40}(K)=23,\quad h_{40}(K)=\frac{23}{40}=0{,}575=57{,}5\,\%',
                'H₄₀(K) = 23,  h₄₀(K) = 23/40 = 0,575 = 57,5 %'),
        'Die 57,5 % beschreiben die beobachtete Serie. Daraus allein folgt keine exakte Wahrscheinlichkeit für den nächsten Wurf.'),
    'prob_complement': Lesson(
        'Gegenereignis',
        'Das Gegenereignis zu A umfasst alle Ergebnisse, bei denen A nicht eintritt. Beide Ereignisse sind disjunkt und bilden zusammen den Ergebnisraum.',
        Formula(r'A^c=\Omega\setminus A,\qquad P(A^c)=1-P(A)', 'Aᶜ = Ω ∖ A,  P(Aᶜ) = 1 − P(A)'),
        'Wie wahrscheinlich ist bei zwei unabhängigen Würfen eines fairen Würfels mindestens eine Sechs?',
        Formula(r'P(\text{mindestens eine Sechs})=1-\left(\frac56\right)^2=\frac{11}{36}',
                'P(mindestens eine Sechs) = 1 − (5/6)² = 11/36'),
        'Einfacher zu zählen ist der Gegenfall. Bei beiden Würfen muss die Sechs ausbleiben.'),
    'prob_lln': Lesson(
        'Gesetz der großen Zahlen',
        'Bei unabhängigen Wiederholungen mit derselben Trefferwahrscheinlichkeit p konzentriert sich die relative Häufigkeit mit wachsender Versuchszahl um p. Die Formel zeigt das schwache Gesetz der großen Zahlen.',
        Formula(r'\lim_{n\to\infty}P\!\left(|h_n-p|>\varepsilon\right)=0\quad(\varepsilon>0)',
                'Für jedes ε > 0 gilt P(|hₙ − p| > ε) → 0 für n → ∞.'),
        'Wie stark sinkt die typische Schwankung des Kopfanteils einer fairen Münze, wenn die Wurfzahl von 100 auf 10 000 steigt?',
        Formula(r'\sigma(h_n)=\sqrt{\frac{p(1-p)}{n}},\quad \sigma(h_{100})=0{,}05,\quad\sigma(h_{10000})=0{,}005',
                'σ(hₙ) = √(p(1 − p)/n),  σ(h₁₀₀) = 0,05,  σ(h₁₀₀₀₀) = 0,005'),
        'Die Standardabweichung sinkt von fünf auf einen halben Prozentpunkt. Einzelne Serien können sich zwischendurch wieder weiter von 50 % entfernen.'),

    'prob_rules': Lesson(
        'Rechenregeln',
        'Beim Verknüpfen von Ereignissen entscheidet die Fragestellung, ob Wahrscheinlichkeiten addiert oder multipliziert werden. Ereignisse ohne gemeinsame Ergebnisse heißen disjunkt.',
        Formula(r'A\cap B=\varnothing\ \Longrightarrow\ P(A\cup B)=P(A)+P(B)',
                'A ∩ B = ∅ ⇒ P(A ∪ B) = P(A) + P(B)'),
        'Wie wahrscheinlich ist bei einem fairen Würfel eine Eins oder eine Sechs?',
        Formula(r'P(\{1,6\})=\frac16+\frac16=\frac13', 'P({1, 6}) = 1/6 + 1/6 = 1/3'),
        'Ein einzelner Wurf kann nicht zugleich Eins und Sechs sein. Darum muss hier keine Überschneidung abgezogen werden.'),
    'prob_addition': Lesson(
        'Additionssatz',
        'Um die Wahrscheinlichkeit für A oder B zu berechnen, addiert man die Einzelwahrscheinlichkeiten und zieht die doppelt gezählte Schnittmenge einmal ab.',
        Formula(r'P(A\cup B)=P(A)+P(B)-P(A\cap B)', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)'),
        'Ein fairer Würfel soll eine gerade Zahl oder mindestens vier zeigen. Beide Bedingungen treffen auf 4 und 6 zu.',
        Formula(r'P(A\cup B)=\frac36+\frac36-\frac26=\frac46=\frac23',
                'P(A ∪ B) = 3/6 + 3/6 − 2/6 = 4/6 = 2/3'),
        'Die vier günstigen Ergebnisse sind 2, 4, 5 und 6.'),
    'prob_conditional': Lesson(
        'Bedingte Wahrscheinlichkeit',
        'P(A | B) beschreibt die Wahrscheinlichkeit von A unter der Voraussetzung, dass B eingetreten ist. Als Bezugsmenge dient jetzt B.',
        Formula(r'P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad P(B)>0',
                'P(A | B) = P(A ∩ B) / P(B) für P(B) > 0'),
        'Ein fairer Würfel zeigt eine gerade Zahl. Wie wahrscheinlich ist es, dass die Zahl größer als drei ist?',
        Formula(r'B=\{2,4,6\},\quad A\cap B=\{4,6\},\quad P(A\mid B)=\frac{2/6}{3/6}=\frac23',
                'B = {2, 4, 6},  A ∩ B = {4, 6},  P(A | B) = (2/6)/(3/6) = 2/3'),
        'Von den drei noch möglichen Ergebnissen erfüllen zwei die gesuchte Bedingung.'),
    'prob_multiply': Lesson(
        'Multiplikationssatz',
        'Für das gemeinsame Eintreten von A und B multipliziert man die Wahrscheinlichkeit von A mit der bedingten Wahrscheinlichkeit von B nach A.',
        Formula(r'P(A\cap B)=P(A)\,P(B\mid A),\qquad P(A)>0',
                'P(A ∩ B) = P(A) · P(B | A) für P(A) > 0'),
        'Eine Urne enthält drei rote und zwei blaue Kugeln. Wie wahrscheinlich sind zwei rote Kugeln bei zwei zufälligen Ziehungen ohne Zurücklegen?',
        Formula(r'P(R_1\cap R_2)=\frac35\cdot\frac24=\frac3{10}=30\,\%',
                'P(R₁ ∩ R₂) = 3/5 · 2/4 = 3/10 = 30 %'),
        'Nach einer roten Kugel bleiben zwei rote unter insgesamt vier Kugeln. Die zweite Wahrscheinlichkeit hat sich geändert.'),
    'prob_independence': Lesson(
        'Unabhängige Ereignisse',
        'Zwei Ereignisse sind unabhängig, wenn ihre gemeinsame Wahrscheinlichkeit das Produkt der Einzelwahrscheinlichkeiten ist. Bei positiver Bedingungswahrscheinlichkeit ändert das Wissen um das eine Ereignis die Wahrscheinlichkeit des anderen nicht.',
        Formula(r'A,B\text{ unabhängig}\iff P(A\cap B)=P(A)P(B)',
                'A und B sind unabhängig ⇔ P(A ∩ B) = P(A) · P(B)'),
        'Eine faire Münze und ein fairer Würfel werden unabhängig voneinander verwendet. Wie wahrscheinlich sind Kopf und eine Sechs?',
        Formula(r'P(K\cap S)=\frac12\cdot\frac16=\frac1{12}', 'P(K ∩ S) = 1/2 · 1/6 = 1/12'),
        'Unabhängige Ereignisse mit positiver Wahrscheinlichkeit können gemeinsam eintreten. Disjunkte Ereignisse können das nie.'),
    'prob_tree': Lesson(
        'Baumdiagramm und Pfadregeln',
        'Ein Baumdiagramm stellt einen mehrstufigen Versuch dar. Entlang eines Pfades multipliziert man die Zweigwahrscheinlichkeiten. Für mehrere günstige vollständige Pfade addiert man die einzelnen Produkte.',
        Formula(r'P(A_1\cap A_2)=P(A_1)P(A_2\mid A_1),\qquad P(E)=\sum_{s\in S_E}P(s)',
                'P(A₁ ∩ A₂) = P(A₁) · P(A₂ | A₁),  P(E) = Summe der günstigen Pfadwahrscheinlichkeiten'),
        'Aus drei roten und zwei blauen Kugeln werden zufällig zwei ohne Zurücklegen gezogen. Wie wahrscheinlich ist genau eine rote Kugel?',
        Formula(r'P(RB)+P(BR)=\frac35\cdot\frac24+\frac25\cdot\frac34=\frac35=60\,\%',
                'P(RB) + P(BR) = 3/5 · 2/4 + 2/5 · 3/4 = 3/5 = 60 %'),
        'Die günstigen Pfade sind Rot–Blau und Blau–Rot. Alle vier Pfadwahrscheinlichkeiten zusammen ergeben 1.'),
    'prob_table': Lesson(
        'Vierfeldertafel',
        'Eine Vierfeldertafel ordnet Beobachtungen nach zwei Merkmalen mit jeweils zwei Ausprägungen. Die vier inneren Zellen enthalten die gemeinsamen Häufigkeiten. Die Randsummen liefern die Bezugsgrößen.',
        Formula(r'P(A\mid B)=\frac{n(A\cap B)}{n(B)},\qquad n(B)>0',
                'P(A | B) = n(A ∩ B) / n(B) für n(B) > 0 bei zufälliger Auswahl'),
        'Aus 40 Personen wird eine gleichwahrscheinlich ausgewählt. Sie spielt im Verein B. Wie wahrscheinlich ist es, dass sie auch ein Instrument A spielt?',
        Formula(r'P(A\mid B)=\frac{12}{12+8}=\frac{12}{20}=60\,\%',
                'P(A | B) = 12/(12 + 8) = 12/20 = 60 %'),
        'Die Bedingung B schränkt die Auswahl auf 20 Personen ein. Unter allen 40 Personen spielen dagegen 18 ein Instrument.'),
    'prob_total': Lesson(
        'Satz der totalen Wahrscheinlichkeit',
        'Die Ereignisse Bᵢ zerlegen den Ergebnisraum in disjunkte Fälle mit positiven Wahrscheinlichkeiten. Die Wahrscheinlichkeit von A ergibt sich als gewichtete Summe der bedingten Wahrscheinlichkeiten.',
        Formula(r'P(A)=\sum_{i=1}^{m}P(B_i)\,P(A\mid B_i)',
                'P(A) = Σᵢ P(Bᵢ) · P(A | Bᵢ)'),
        'Maschine 1 fertigt 60 % der Teile, Maschine 2 die übrigen 40 %. Die Fehleranteile liegen bei 2 % und 5 %. Wie wahrscheinlich ist ein Fehler F bei einem zufälligen Teil?',
        Formula(r'P(F)=0{,}6\cdot0{,}02+0{,}4\cdot0{,}05=0{,}032=3{,}2\,\%',
                'P(F) = 0,6 · 0,02 + 0,4 · 0,05 = 0,032 = 3,2 %'),
        'Von 1 000 Teilen sind im Mittel 12 fehlerhafte Teile der ersten und 20 der zweiten Maschine zu erwarten.'),
    'prob_bayes': Lesson(
        'Satz von Bayes',
        'Mit dem Satz von Bayes lässt sich eine bedingte Wahrscheinlichkeit umkehren. Die ursprüngliche Wahrscheinlichkeit eines Falls wird mit der Wahrscheinlichkeit der Beobachtung in diesem Fall gewichtet.',
        Formula(r'P(B\mid A)=\frac{P(A\mid B)P(B)}{P(A)},\qquad P(A),P(B)>0',
                'P(B | A) = P(A | B) · P(B) / P(A) für P(A), P(B) > 0'),
        'Maschine 2 stellt 40 % aller Teile her. Davon sind 5 % fehlerhaft, insgesamt sind es 3,2 %. Ein zufälliges Teil ist fehlerhaft. Mit welcher Wahrscheinlichkeit stammt es von Maschine 2?',
        Formula(r'P(M_2\mid F)=\frac{0{,}05\cdot0{,}4}{0{,}032}=\frac{20}{32}=62{,}5\,\%',
                'P(M₂ | F) = (0,05 · 0,4)/0,032 = 20/32 = 62,5 %'),
        'Unter den fehlerhaften Teilen ist der Anteil von Maschine 2 mit 62,5 % größer als ihr Anteil von 40 % an der Gesamtproduktion.'),

    'prob_counting': Lesson(
        'Kombinatorik',
        'Die Kombinatorik zählt mögliche Anordnungen und Auswahlen. Für eine Auswahl von k Objekten aus n Möglichkeiten sind zwei Fragen entscheidend. Zählt die Reihenfolge? Darf sich eine Auswahl wiederholen?',
        Formula(r'N=n_1\cdot n_2\cdots n_k', 'Produktregel für k Stufen mit jeweils nᵢ Möglichkeiten: N = n₁ · n₂ · … · nₖ'),
        'Ein Menü bietet drei Hauptgerichte und zu jedem davon zwei Desserts. Wie viele verschiedene Menüs sind möglich?',
        Formula(r'N=3\cdot2=6', 'N = 3 · 2 = 6'),
        'Die Tabelle vergleicht die vier Auswahlmodelle. Bei einer Auswahl ohne Wiederholung darf k nicht größer als n sein.'),
    'prob_factorial': Lesson(
        'Fakultät',
        'Die Fakultät einer positiven ganzen Zahl n ist das Produkt der natürlichen Zahlen von 1 bis n. Für die leere Anordnung gilt 0! = 1.',
        Formula(r'n!=\prod_{j=1}^{n}j,\qquad 0!=1', 'n! = 1 · 2 · … · n,  0! = 1'),
        'Wie groß ist 5 Fakultät?',
        Formula(r'5!=5\cdot4\cdot3\cdot2\cdot1=120', '5! = 5 · 4 · 3 · 2 · 1 = 120'),
        'Die Fakultät zählt etwa die möglichen Reihenfolgen von fünf verschiedenen Büchern.'),
    'prob_permutations': Lesson(
        'Permutationen ohne Wiederholung',
        'Eine Permutation ordnet alle n verschiedenen Objekte an. Jedes Objekt wird genau einmal verwendet.',
        Formula(r'P_n=n!', 'Pₙ = n!'),
        'Auf wie viele Arten können vier verschiedene Personen nebeneinander sitzen?',
        Formula(r'P_4=4!=4\cdot3\cdot2\cdot1=24', 'P₄ = 4! = 4 · 3 · 2 · 1 = 24'),
        'Für den ersten Platz gibt es vier Möglichkeiten. Für den zweiten bleiben drei, für den dritten zwei und für den letzten eine.'),
    'prob_repeated_permutations': Lesson(
        'Permutationen mit Wiederholung',
        'Kommen unter n Objekten mehrere identische Exemplare vor, führen deren Vertauschungen zur gleichen Anordnung. Die Anzahlen je Sorte sind n₁ bis nᵣ.',
        Formula(r'N=\frac{n!}{n_1!\cdots n_r!},\qquad \sum_{j=1}^r n_j=n',
                'N = n! / (n₁! · … · nᵣ!),  n₁ + … + nᵣ = n'),
        'Wie viele verschiedene Buchstabenfolgen lassen sich aus ANNA bilden?',
        Formula(r'N=\frac{4!}{2!\,2!}=\frac{24}{4}=6', 'N = 4! / (2! · 2!) = 24/4 = 6'),
        'Die beiden A sind untereinander austauschbar. Dasselbe gilt für die beiden N.'),
    'prob_variations': Lesson(
        'Variationen ohne Wiederholung',
        'Bei einer Variation ohne Wiederholung werden k verschiedene Objekte aus n ausgewählt. Die Reihenfolge zählt und 0 ≤ k ≤ n.',
        Formula(r'V(n,k)=\frac{n!}{(n-k)!}', 'V(n, k) = n! / (n − k)!'),
        'Acht Personen laufen um Gold, Silber und Bronze. Wie viele Rangfolgen für die ersten drei Plätze sind ohne Gleichstand möglich?',
        Formula(r'V(8,3)=\frac{8!}{5!}=8\cdot7\cdot6=336', 'V(8, 3) = 8! / 5! = 8 · 7 · 6 = 336'),
        'Wer bereits Gold erhalten hat, kann keinen weiteren Platz belegen. Ein Tausch von Gold und Silber zählt als neue Rangfolge.'),
    'prob_repeated_variations': Lesson(
        'Variationen mit Wiederholung',
        'Für jede der k Positionen stehen wieder alle n Möglichkeiten zur Auswahl. Die Reihenfolge ist wichtig.',
        Formula(r'V_{\mathrm{mit}}(n,k)=n^k', 'V mit Wiederholung = nᵏ'),
        'Eine Signallampe zeigt nacheinander vier Farben an. Bei jedem Schritt kann sie Rot, Gelb oder Grün wählen. Wie viele Folgen gibt es?',
        Formula(r'3^4=3\cdot3\cdot3\cdot3=81', '3⁴ = 3 · 3 · 3 · 3 = 81'),
        'Auch viermal Rot ist zulässig. Rot–Gelb–Grün–Rot und Gelb–Rot–Grün–Rot sind verschiedene Folgen.'),
    'prob_combinations': Lesson(
        'Kombinationen und Binomialkoeffizient',
        'Der Binomialkoeffizient zählt Auswahlen von k verschiedenen Objekten aus n verschiedenen Objekten ohne Beachtung der Reihenfolge. Es gilt 0 ≤ k ≤ n.',
        Formula(r'\binom nk=\frac{n!}{k!\,(n-k)!}', 'C(n, k) = n! / (k! · (n − k)!)'),
        'Wie viele verschiedene Dreierteams lassen sich aus acht Personen bilden?',
        Formula(r'\binom83=\frac{8\cdot7\cdot6}{3\cdot2\cdot1}=56', 'C(8, 3) = (8 · 7 · 6)/(3 · 2 · 1) = 56'),
        'Die sechs Reihenfolgen derselben drei Personen bilden nur ein Team. Darum wird die Zahl der geordneten Auswahlen durch 3! geteilt.'),
    'prob_repeated_combinations': Lesson(
        'Kombinationen mit Wiederholung',
        'Wähle k Objekte aus n Sorten. Jede Sorte darf mehrfach vorkommen und die Reihenfolge spielt keine Rolle. Es gilt n ≥ 1 und k ≥ 0.',
        Formula(r'N=\binom{n+k-1}{k}', 'N = C(n + k − 1, k)'),
        'Wie viele Zusammenstellungen von drei Eiskugeln aus vier Sorten sind möglich, wenn die Reihenfolge im Becher egal ist?',
        Formula(r'N=\binom{4+3-1}{3}=\binom63=20', 'N = C(4 + 3 − 1, 3) = C(6, 3) = 20'),
        'Drei Markierungen für die Kugeln und drei Trenner für die vier Sorten belegen sechs Plätze. Die Wahl der drei Markierungsplätze bestimmt die Zusammenstellung.'),

    'prob_variables': Lesson(
        'Zufallsgrößen und Kennzahlen',
        'Eine reelle Zufallsgröße X ordnet jedem Ergebnis eine Zahl zu. Kennzahlen wie Erwartungswert und Standardabweichung beschreiben Lage und Streuung der Verteilung.',
        Formula(r'X:\Omega\to\mathbb R,\qquad \omega\mapsto X(\omega)',
                'X ordnet jedem ω aus Ω einen Wert X(ω) in ℝ zu.'),
        'Zwei faire Münzen werden unabhängig geworfen. X zählt, wie oft Kopf erscheint. Was passiert mit den vier möglichen Ergebnissen?',
        Formula(r'X(ZZ)=0,\quad X(KZ)=X(ZK)=1,\quad X(KK)=2',
                'X(ZZ) = 0,  X(KZ) = X(ZK) = 1,  X(KK) = 2'),
        'Die vier gleich wahrscheinlichen Folgen liefern drei verschiedene Zahlenwerte. Der Wert 1 ist doppelt so wahrscheinlich wie der Wert 2.'),
    'prob_mass': Lesson(
        'Diskrete Wahrscheinlichkeitsfunktion',
        'Eine diskrete Zufallsgröße nimmt endlich oder abzählbar viele Werte an. Ihre Wahrscheinlichkeitsfunktion gibt jedem möglichen Wert x seine Wahrscheinlichkeit.',
        Formula(r'p_X(x)=P(X=x),\qquad p_X(x)\ge0,\quad \sum_x p_X(x)=1',
                'p(X = x) ≥ 0,  Summe aller Einzelwahrscheinlichkeiten = 1'),
        'X zählt Kopf bei zwei unabhängigen Würfen einer fairen Münze. Welche Wahrscheinlichkeiten haben die Werte 0, 1 und 2?',
        Formula(r'p_X(0)=\frac14,\quad p_X(1)=\frac24,\quad p_X(2)=\frac14',
                'P(X = 0) = 1/4,  P(X = 1) = 2/4,  P(X = 2) = 1/4'),
        'Genau einmal Kopf tritt bei KZ und ZK ein. Die Summe aller drei Wahrscheinlichkeiten ist 1.'),
    'prob_density': Lesson(
        'Stetige Zufallsgröße und Dichte',
        'Bei einer Zufallsgröße mit Dichte f erhält man die Wahrscheinlichkeit eines Intervalls durch die Fläche unter der Dichtekurve. Die Dichte ist nichtnegativ und ihre Gesamtfläche ist eins.',
        Formula(r'P(a\le X\le b)=\int_a^b f(x)\,\mathrm dx,\qquad \int_{-\infty}^{\infty} f(x)\,\mathrm dx=1',
                'P(a ≤ X ≤ b) = ∫ von a bis b f(x) dx,  Gesamtfläche = 1'),
        'Auf dem Intervall [0, 1] gelte f(x) = 2x, außerhalb sei f(x) = 0. Wie wahrscheinlich ist ein Wert zwischen 0 und 0,5?',
        Formula(r'\int_0^{1/2}2x\,\mathrm dx=\left[x^2\right]_0^{1/2}=\frac14=25\,\%',
                '∫ von 0 bis 1/2 2x dx = (1/2)² − 0² = 1/4 = 25 %'),
        'Ein einzelner Punkt hat die Wahrscheinlichkeit null. Eine Dichte kann durchaus größer als eins sein.'),
    'prob_cdf': Lesson(
        'Verteilungsfunktion',
        'Die Verteilungsfunktion F gibt die Wahrscheinlichkeit an, dass X höchstens den Wert x annimmt. Sie kann mit wachsendem x steigen oder gleich bleiben, aber nie fallen.',
        Formula(r'F(x)=P(X\le x),\qquad P(a<X\le b)=F(b)-F(a)',
                'F(x) = P(X ≤ x),  P(a < X ≤ b) = F(b) − F(a)'),
        'X ist die Augenzahl eines fairen Würfels. Wie groß ist die Wahrscheinlichkeit für mehr als zwei und höchstens fünf Augen?',
        Formula(r'P(2<X\le5)=F(5)-F(2)=\frac56-\frac26=\frac12',
                'P(2 < X ≤ 5) = F(5) − F(2) = 5/6 − 2/6 = 1/2'),
        'Die günstigen Werte sind 3, 4 und 5. Die Untergrenze 2 ist ausgeschlossen, die Obergrenze 5 eingeschlossen.'),
    'prob_mean': Lesson(
        'Erwartungswert',
        'Der Erwartungswert ist der mit den Wahrscheinlichkeiten gewichtete Mittelwert. Bei einer diskreten Zufallsgröße mit endlichem Erwartungswert summiert man die Produkte aus Wert und Wahrscheinlichkeit.',
        Formula(r'\mu=E(X)=\sum_i x_iP(X=x_i)', 'μ = E(X) = Σᵢ xᵢ · P(X = xᵢ)'),
        'Welche durchschnittliche Augenzahl ist bei sehr vielen unabhängigen Würfen eines fairen Würfels zu erwarten?',
        Formula(r'E(X)=\frac{1+2+3+4+5+6}{6}=\frac{21}{6}=3{,}5',
                'E(X) = (1 + 2 + 3 + 4 + 5 + 6)/6 = 21/6 = 3,5'),
        'Der Erwartungswert muss kein mögliches Einzelergebnis sein. Kein Wurf zeigt 3,5 Augen.'),
    'prob_variance': Lesson(
        'Varianz',
        'Die Varianz misst die mittlere quadratische Abweichung vom Erwartungswert μ. Hier wird die Varianz einer Verteilung berechnet.',
        Formula(r'\operatorname{Var}(X)=E[(X-\mu)^2]=E(X^2)-\mu^2',
                'Var(X) = E[(X − μ)²] = E(X²) − μ²'),
        'X hat mit gleicher Wahrscheinlichkeit die Werte 1 und 5. Der Erwartungswert ist (1 + 5)/2 = 3. Wie groß ist die Varianz?',
        Formula(r'\operatorname{Var}(X)=\frac{(1-3)^2+(5-3)^2}{2}=\frac{4+4}{2}=4',
                'Var(X) = ((1 − 3)² + (5 − 3)²)/2 = (4 + 4)/2 = 4'),
        'Durch Quadrieren tragen Abweichungen nach unten und nach oben gleichermaßen zur Streuung bei.'),
    'prob_std': Lesson(
        'Standardabweichung',
        'Die Standardabweichung σ ist die nichtnegative Quadratwurzel der Varianz. Sie hat dieselbe Einheit wie die Zufallsgröße.',
        Formula(r'\sigma_X=\sqrt{\operatorname{Var}(X)}', 'σₓ = √Var(X)'),
        'Eine Wartezeit beträgt mit gleicher Wahrscheinlichkeit eine oder fünf Minuten. Ihre Varianz beträgt vier Quadratminuten.',
        Formula(r'\sigma_X=\sqrt{4\,\mathrm{min}^2}=2\,\mathrm{min}', 'σₓ = √(4 min²) = 2 min'),
        'Beide möglichen Wartezeiten liegen zwei Minuten vom Erwartungswert von drei Minuten entfernt.'),
    'prob_covariance': Lesson(
        'Kovarianz und Korrelation',
        'Die Kovarianz beschreibt, wie zwei Zufallsgrößen gemeinsam von ihren Mittelwerten abweichen. Die Korrelation normiert diese Größe, sofern beide Standardabweichungen positiv und endlich sind.',
        Formula(r'\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y),\quad \rho=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}',
                'Cov(X,Y) = E(XY) − E(X)E(Y),  ρ = Cov(X,Y)/(σₓ · σᵧ)'),
        'Die Paare (1, 2) und (3, 6) sind gleich wahrscheinlich. Dann sind E(X) = 2, E(Y) = 4, E(XY) = 10 und die Standardabweichungen 1 und 2.',
        Formula(r'\operatorname{Cov}(X,Y)=10-2\cdot4=2,\qquad \rho=\frac{2}{1\cdot2}=1',
                'Cov(X,Y) = 10 − 2 · 4 = 2,  ρ = 2/(1 · 2) = 1'),
        'Hier gilt Y = 2X. Die beiden Größen sind perfekt positiv linear korreliert. Eine Korrelation von null würde im Allgemeinen keine Unabhängigkeit beweisen.'),
    'prob_urn': Lesson(
        'Urnenmodell mit und ohne Zurücklegen',
        'Bei einer zufälligen Ziehung ist jede vorhandene Kugel gleich wahrscheinlich. Mit Zurücklegen bleibt die Zusammensetzung gleich. Ohne Zurücklegen ändern sich die Anzahlen nach jeder Ziehung.',
        Formula(r'P(R_2\mid R_1)=\begin{cases}r/N&\text{mit Zurücklegen}\\(r-1)/(N-1)&\text{ohne Zurücklegen}\end{cases}',
                'Nach Rot gilt mit Zurücklegen P(R₂ | R₁) = r/N, ohne Zurücklegen (r − 1)/(N − 1).'),
        'Von N = 5 Kugeln sind r = 3 rot. Wie wahrscheinlich sind zwei rote Kugeln, wenn jede Ziehung zufällig erfolgt?',
        Formula(r'P_{\mathrm{mit}}(RR)=\frac35\cdot\frac35=36\,\%,\qquad P_{\mathrm{ohne}}(RR)=\frac35\cdot\frac24=30\,\%',
                'Mit Zurücklegen P(RR) = 3/5 · 3/5 = 36 %, ohne Zurücklegen P(RR) = 3/5 · 2/4 = 30 %'),
        'Die Formel für die zweite Ziehung nach Rot setzt mindestens eine rote Kugel und ohne Zurücklegen mindestens zwei Kugeln insgesamt voraus.'),
    'prob_distributions': Lesson(
        'Wahrscheinlichkeitsverteilungen',
        'Eine Verteilung beschreibt, wie die Wahrscheinlichkeit auf die möglichen Werte einer Zufallsgröße verteilt ist. Bei diskreten Modellen summiert man Einzelwahrscheinlichkeiten, bei Modellen mit Dichte integriert man über Intervalle.',
        Formula(r'P(a<X\le b)=F_X(b)-F_X(a)', 'P(a < X ≤ b) = Fₓ(b) − Fₓ(a)'),
        'Ein Spielrad hat vier gleich große Felder mit den Zahlen 1 bis 4. Es landet gleich wahrscheinlich auf jedem Feld. Wie wahrscheinlich ist ein Wert größer als 1 und höchstens 3?',
        Formula(r'P(1<X\le3)=\frac34-\frac14=\frac12', 'P(1 < X ≤ 3) = 3/4 − 1/4 = 1/2'),
        'Die Felder 2 und 3 erfüllen die Bedingung. Für die Wahl eines Modells ist entscheidend, ob man einzelne Ergebnisse, Anzahlen oder kontinuierliche Messwerte betrachtet.'),
    'prob_discrete_uniform': Lesson(
        'Diskrete Gleichverteilung',
        'Bei einer diskreten Gleichverteilung haben alle n möglichen Werte dieselbe Wahrscheinlichkeit.',
        Formula(r'P(X=x_i)=\frac1n,\qquad i=1,\ldots,n', 'P(X = xᵢ) = 1/n für i = 1, …, n'),
        'Eine Karte wird gleichwahrscheinlich aus zehn Karten mit den Zahlen 1 bis 10 gezogen. Wie wahrscheinlich ist eine Zahl größer als sieben?',
        Formula(r'P(X>7)=P(X=8)+P(X=9)+P(X=10)=\frac3{10}=30\,\%',
                'P(X > 7) = P(X = 8) + P(X = 9) + P(X = 10) = 3/10 = 30 %'),
        'Jede einzelne Karte hat die Wahrscheinlichkeit 1/10.'),
    'prob_bernoulli': Lesson(
        'Bernoulli-Versuch',
        'Ein Bernoulli-Versuch unterscheidet zwei Ausgänge. Die Zufallsgröße X ist bei einem Treffer 1 und sonst 0. Die Trefferwahrscheinlichkeit ist p.',
        Formula(r'P(X=1)=p,\qquad P(X=0)=1-p,\qquad 0\le p\le1',
                'P(X = 1) = p,  P(X = 0) = 1 − p,  0 ≤ p ≤ 1'),
        'Ein Wurf mit einem fairen Würfel zählt bei einer Sechs als Treffer. Wie wahrscheinlich ist ein Fehlschlag?',
        Formula(r'P(X=0)=1-\frac16=\frac56', 'P(X = 0) = 1 − 1/6 = 5/6'),
        'Die fünf anderen Augenzahlen bilden gemeinsam den zweiten Ausgang.'),
    'prob_chain': Lesson(
        'Bernoulli-Kette',
        'Eine Bernoulli-Kette besteht aus n unabhängigen Versuchen mit derselben Trefferwahrscheinlichkeit p. Für eine festgelegte Folge mit k Treffern multipliziert man die einzelnen Wahrscheinlichkeiten.',
        Formula(r'P(\text{eine bestimmte Folge})=p^k(1-p)^{n-k}', 'P(eine bestimmte Folge) = pᵏ · (1 − p)ⁿ⁻ᵏ'),
        'Eine faire Münze wird viermal unabhängig geworfen. Wie wahrscheinlich ist genau die Reihenfolge Kopf, Zahl, Kopf, Kopf?',
        Formula(r'P(KZKK)=\left(\frac12\right)^3\frac12=\frac1{16}=6{,}25\,\%',
                'P(KZKK) = (1/2)³ · 1/2 = 1/16 = 6,25 %'),
        'Für drei Treffer in beliebiger Reihenfolge gibt es vier mögliche Positionen der Zahl. Die Binomialverteilung zählt diese Folgen zusammen.'),
    'prob_binomial': Lesson(
        'Binomialverteilung',
        'Die Binomialverteilung zählt die Treffer in n unabhängigen Bernoulli-Versuchen mit konstanter Trefferwahrscheinlichkeit p. Der Binomialkoeffizient zählt die möglichen Positionen der k Treffer.',
        Formula(r'P(X=k)=\binom nk p^k(1-p)^{n-k},\qquad k=0,\ldots,n',
                'P(X = k) = C(n,k) · pᵏ · (1 − p)ⁿ⁻ᵏ für k = 0, …, n'),
        'Wie wahrscheinlich sind genau drei Treffer „Kopf“ bei vier unabhängigen Würfen einer fairen Münze?',
        Formula(r'P(X=3)=\binom43\left(\frac12\right)^3\left(\frac12\right)=\frac4{16}=25\,\%',
                'P(X = 3) = C(4,3) · (1/2)³ · (1/2) = 4/16 = 25 %'),
        'Die vier passenden Folgen sind ZKKK, KZKK, KKZK und KKKZ. Jede einzelne hat die Wahrscheinlichkeit 1/16.'),
    'prob_geometric': Lesson(
        'Geometrische Verteilung',
        'X zählt die Zahl der unabhängigen Versuche bis einschließlich des ersten Treffers. Die Trefferwahrscheinlichkeit p ist konstant und größer als null.',
        Formula(r'P(X=k)=(1-p)^{k-1}p,\qquad k=1,2,\ldots', 'P(X = k) = (1 − p)ᵏ⁻¹ · p für k = 1, 2, …'),
        'Wie wahrscheinlich erscheint beim unabhängigen Werfen eines fairen Würfels die erste Sechs im dritten Wurf?',
        Formula(r'P(X=3)=\left(\frac56\right)^2\frac16=\frac{25}{216}\approx11{,}57\,\%',
                'P(X = 3) = (5/6)² · 1/6 = 25/216 ≈ 11,57 %'),
        'Die ersten beiden Würfe müssen Fehlschläge sein. Erst der dritte Wurf darf eine Sechs zeigen.'),
    'prob_hypergeometric': Lesson(
        'Hypergeometrische Verteilung',
        'Aus N Objekten, von denen K ein Merkmal besitzen, wird eine gleichwahrscheinliche Stichprobe von n Objekten ohne Zurücklegen gezogen. X zählt die Objekte mit dem Merkmal.',
        Formula(r'P(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}',
                'P(X = k) = C(K,k) · C(N − K,n − k) / C(N,n)'),
        'Aus drei roten und zwei blauen Kugeln werden zwei ohne Zurücklegen gezogen. Wie wahrscheinlich ist genau eine rote Kugel?',
        Formula(r'P(X=1)=\frac{\binom31\binom21}{\binom52}=\frac{3\cdot2}{10}=\frac35=60\,\%',
                'P(X = 1) = C(3,1) · C(2,1) / C(5,2) = 6/10 = 3/5 = 60 %'),
        'Unter den zehn möglichen Paaren sind sechs gemischtfarbig. Das Ergebnis stimmt mit den beiden günstigen Pfaden im Baumdiagramm überein.'),
    'prob_poisson': Lesson(
        'Poisson-Verteilung',
        'Die Poisson-Verteilung modelliert die Anzahl von Ereignissen in einem festen Intervall, etwa bei einer konstanten mittleren Rate und unabhängigen Anzahlen in disjunkten Intervallen. λ ist die erwartete Anzahl im betrachteten Intervall.',
        Formula(r'P(X=k)=e^{-\lambda}\frac{\lambda^k}{k!},\qquad \lambda>0,\quad k=0,1,\ldots',
                'P(X = k) = exp(−λ) · λᵏ / k! für λ > 0 und k = 0, 1, …'),
        'Bei einem Druckprozess ist die Fehlerzahl pro Seite im Modell Poisson-verteilt mit Mittelwert 2. Wie wahrscheinlich ist eine Seite mit genau einem Fehler?',
        Formula(r'P(X=1)=e^{-2}\frac{2^1}{1!}=2e^{-2}\approx27{,}07\,\%',
                'P(X = 1) = exp(−2) · 2/1! = 2 · exp(−2) ≈ 27,07 %'),
        'Für Seiten mit einem anderen mittleren Fehleraufkommen müsste λ angepasst werden.'),
    'prob_uniform': Lesson(
        'Stetige Gleichverteilung',
        'Bei der stetigen Gleichverteilung auf [a, b] mit a < b haben Teilintervalle gleicher Länge dieselbe Wahrscheinlichkeit. Die Dichte ist im Intervall konstant.',
        Formula(r'P(c\le X\le d)=\frac{d-c}{b-a},\qquad a\le c\le d\le b',
                'P(c ≤ X ≤ d) = (d − c)/(b − a) für a ≤ c ≤ d ≤ b'),
        'Eine Wartezeit ist zwischen 0 und 10 Minuten gleichverteilt. Wie wahrscheinlich liegt sie zwischen 2 und 5 Minuten?',
        Formula(r'P(2\le X\le5)=\frac{5-2}{10-0}=\frac3{10}=30\,\%',
                'P(2 ≤ X ≤ 5) = (5 − 2)/(10 − 0) = 3/10 = 30 %'),
        'Das gesuchte Zeitfenster ist drei Minuten lang und belegt drei Zehntel des gesamten Intervalls.'),
    'prob_normal': Lesson(
        'Normalverteilung',
        'Die Normalverteilung hat eine glockenförmige Dichte, die symmetrisch um den Erwartungswert μ liegt. Die Standardabweichung σ ist positiv und bestimmt die Breite.',
        Formula(r'f(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)',
                'f(x) = exp(−(x − μ)²/(2σ²)) / (σ · √(2π))'),
        'Eine Länge X ist im Modell normalverteilt mit Mittelwert 100 mm und Standardabweichung 2 mm. Wie wahrscheinlich liegt sie zwischen 98 und 102 mm?',
        Formula(r'P(98\le X\le102)=\Phi(1)-\Phi(-1)\approx0{,}6827=68{,}27\,\%',
                'P(98 ≤ X ≤ 102) = Φ(1) − Φ(−1) ≈ 0,6827 = 68,27 %'),
        'Nach Abziehen von 100 und Teilen durch 2 ergeben sich die Grenzen −1 und 1. Φ bezeichnet die Verteilungsfunktion der Standardnormalverteilung.'),
    'prob_exponential': Lesson(
        'Exponentialverteilung',
        'Die Exponentialverteilung beschreibt die Wartezeit bis zum nächsten Ereignis in einem Poisson-Prozess mit konstanter Rate λ > 0. Die mittlere Wartezeit ist 1/λ.',
        Formula(r'P(X\le t)=1-e^{-\lambda t},\qquad t\ge0', 'P(X ≤ t) = 1 − exp(−λt) für t ≥ 0'),
        'Im Modell kommen im Mittel zwei Nachrichten pro Stunde an. Wie wahrscheinlich ist mindestens eine Nachricht innerhalb der nächsten halben Stunde?',
        Formula(r'P(X\le0{,}5)=1-e^{-2\cdot0{,}5}=1-e^{-1}\approx63{,}21\,\%',
                'P(X ≤ 0,5) = 1 − exp(−2 · 0,5) = 1 − exp(−1) ≈ 63,21 %'),
        'Die Zeit ist in Stunden angegeben. Der Gegenfall ist eine halbe Stunde ohne Nachricht.')
}


BRANCHES = {
    'prob_basics': ('prob_experiment', 'prob_event', 'prob_sets', 'prob_laplace',
                    'prob_frequency', 'prob_complement', 'prob_urn', 'prob_lln'),
    'prob_rules': ('prob_addition', 'prob_conditional', 'prob_multiply', 'prob_independence',
                   'prob_tree', 'prob_table', 'prob_total', 'prob_bayes'),
    'prob_counting': ('prob_factorial', 'prob_permutations', 'prob_repeated_permutations',
                      'prob_variations', 'prob_repeated_variations', 'prob_combinations',
                      'prob_repeated_combinations'),
    'prob_variables': ('prob_mass', 'prob_density', 'prob_cdf', 'prob_mean',
                       'prob_variance', 'prob_std', 'prob_covariance'),
    'prob_distributions': ('prob_discrete_uniform', 'prob_bernoulli', 'prob_chain',
                           'prob_binomial', 'prob_geometric', 'prob_hypergeometric',
                           'prob_poisson', 'prob_uniform', 'prob_normal', 'prob_exponential'),
}

# Die Beispiele sind auch ohne JavaScript im QTextBrowser vollständig lesbar.
TABLES = {
    'prob_table': (
        ('40 Personen', 'Verein B', 'Kein Verein', 'Summe'),
        ('Instrument A', '12', '6', '18'),
        ('Kein Instrument', '8', '14', '22'),
        ('Summe', '20', '20', '40')),
    'prob_counting': (
        ('Reihenfolge', 'Ohne Wiederholung', 'Mit Wiederholung'),
        ('Wichtig', 'n! / (n − k)!', 'nᵏ'),
        ('Egal', 'C(n, k)', 'C(n + k − 1, k)')),
    'prob_mass': (
        ('Treffer x', '0', '1', '2'),
        ('Folgen', 'ZZ', 'KZ, ZK', 'KK'),
        ('P(X = x)', '1/4', '1/2', '1/4')),
    'prob_binomial': (
        ('Kopfanzahl k', '0', '1', '2', '3', '4'),
        ('Folgen', '1', '4', '6', '4', '1'),
        ('P(X = k)', '1/16', '4/16', '6/16', '4/16', '1/16')),
    'prob_total': (
        ('Produktion', 'Teile', 'Fehleranteil', 'Erwartete Fehlerzahl'),
        ('Maschine 1', '600', '2 %', '12'),
        ('Maschine 2', '400', '5 %', '20'),
        ('Gesamt', '1 000', '3,2 %', '32')),
}
TABLES['prob_bayes'] = TABLES['prob_total']


def _table(rows):
    parts = ['<div class="scroll"><table cellspacing="0" cellpadding="6">']
    for i, row in enumerate(rows):
        parts.append('<tr>')
        for j, value in enumerate(row):
            tag = 'th' if i == 0 or j == 0 else 'td'
            parts.append(f'<{tag}>{escape(value)}</{tag}>')
        parts.append('</tr>')
    return ''.join(parts) + '</table></div>'


def _tree_graphic():
    # Die Buchstaben kennzeichnen die Farben auch bei eingeschränktem Farbsehen.
    svg = ['<svg class="urn" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 510 244" '
           'role="img" aria-labelledby="urn-title urn-desc">',
           '<title id="urn-title">Zweimal ziehen ohne Zurücklegen</title>',
           '<desc id="urn-desc">R steht für Rot, B für Blau. RR, RB und BR haben '
           'jeweils die Wahrscheinlichkeit 3/10, BB hat 1/10. RB und BR sind günstig.</desc>',
           '<g fill="currentColor" text-anchor="middle" font-size="16">',
           '<text x="44" y="130">Start</text><text x="170" y="21">1. Zug</text>',
           '<text x="320" y="21">2. Zug</text><text x="426" y="21">Pfad</text>']
    for x, y, end, target, label, ball in (
            (73, 125, 170, 72, '3/5', 'R'), (73, 125, 170, 178, '2/5', 'B'),
            (188, 72, 320, 46, '2/4', 'R'), (188, 72, 320, 98, '2/4', 'B'),
            (188, 178, 320, 152, '3/4', 'R'), (188, 178, 320, 204, '1/4', 'B')):
        mid = (x + end - 18) // 2
        offset = -14 if target < y else 25
        svg.extend((
            f'<line x1="{x}" y1="{y}" x2="{end-18}" y2="{target}" stroke="currentColor" stroke-width="1.5"/>',
            f'<text x="{mid}" y="{(y+target)//2+offset}">{label}</text>',
            f'<circle cx="{end}" cy="{target}" r="17" fill="{"#b32c39" if ball=="R" else "#2066ac"}" stroke="currentColor"/>',
            f'<text x="{end}" y="{target+5}" fill="white" font-weight="bold">{ball}</text>'))
    for y, path, prob in ((46, 'RR', 3), (98, 'RB', 3), (152, 'BR', 3), (204, 'BB', 1)):
        marker = '  ✓' if path in ('RB', 'BR') else ''
        weight = 'bold' if marker else 'normal'
        svg.append(f'<text x="426" y="{y+5}" font-weight="{weight}">{path}  {prob}/10{marker}</text>')
    svg.append('<text x="255" y="239" font-size="14">R = Rot · B = Blau · ✓ genau einmal Rot</text></g></svg>')
    return '<div class="scroll">' + ''.join(svg) + '</div>'


def _tree():
    # Spalten und Einrückung bleiben in beiden Qt-Ansichten identisch.
    return """<div class="scroll"><pre>Start
├── Rot  3/5
│   ├── Rot  2/4   →  RR  3/10
│   └── <b>Blau 2/4   →  RB  3/10  ✓</b>
└── Blau 2/5
    ├── <b>Rot  3/4   →  BR  3/10  ✓</b>
    └── Blau 1/4   →  BB  1/10</pre></div>"""


def _formula(expr, mathjax):
    value = r'\[' + escape(expr.tex) + r'\]' if mathjax else escape(expr.plain)
    return '<div class="equation" align="center">' + value + '</div>'


def probability_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _formula(page.rule, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>']
    if key == 'prob_tree':
        parts.append(_tree_graphic() if mathjax else _tree())
    if key in TABLES and key != 'prob_counting':
        parts.append(_table(TABLES[key]))
    parts.extend((_formula(page.example, mathjax),
                  '<p class="note">' + escape(page.explanation) + '</p>'))
    if key == 'prob_counting':
        parts.extend((_table(TABLES[key]), '<p>C(n, k) bezeichnet den Binomialkoeffizienten „n über k“.</p>'))
    children = tuple(BRANCHES) if key == ROOT else BRANCHES.get(key, ())
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[child].title) + '</li>' for child in children) + '</ul>')
    return ''.join(parts)


def probability_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = probability_body(key, bool(scripts))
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
table {{ border-collapse:collapse; width:100%; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
pre {{ font:16px "Consolas",monospace; line-height:1.55; margin:6px 0; }}
pre b {{ color:{accent}; }}
.urn {{ display:block; min-width:420px; width:100%; max-width:620px; margin:auto; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
