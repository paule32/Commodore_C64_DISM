"""Stage 824 – Mengenlehre in MathJax und im QTextBrowser."""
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


ROOT = 'sets_overview'
BRANCHES = {
    'sets_basics': ('sets_member', 'sets_list', 'sets_rule', 'sets_empty', 'sets_single', 'sets_universe'),
    'sets_relations': ('sets_subset', 'sets_proper', 'sets_equal', 'sets_disjoint', 'sets_partition'),
    'sets_operations': ('sets_union', 'sets_intersection', 'sets_difference', 'sets_reverse', 'sets_symmetric',
         'sets_complement'),
    'sets_laws': ('sets_commutative', 'sets_associative', 'sets_distributive', 'sets_idempotent',
         'sets_absorption', 'sets_inverse', 'sets_demorgan'),
    'sets_size': ('sets_finite', 'sets_power', 'sets_count', 'sets_inclusion', 'sets_bijection',
         'sets_infinite'),
    'sets_products': ('sets_pair', 'sets_productsize', 'sets_relation', 'sets_function', 'sets_image'),
    'sets_intervals': ('sets_closed', 'sets_open', 'sets_half', 'sets_unbounded', 'sets_range'),
}
NUMBER_TOPICS = ('sets_natural', 'sets_integer', 'sets_rational', 'sets_irrational', 'sets_real',
     'sets_algebraic', 'sets_complex')

PAGES = {
    'sets_overview': Lesson(
        'Mengen',
        'Eine Menge fasst eindeutig bestimmte Objekte zusammen. Diese Objekte heißen Elemente. Jedes Element zählt nur einmal, unabhängig von seiner Position in der Aufzählung.',
        r'A = \{x \in U \mid P(x)\}',
        'A = {x ∈ U | P(x)}',
        'Welche geraden Zahlen gehören zur Grundmenge U = {1, 2, 3, 4, 5, 6}?',
        r'A=\{x\in U\mid 2\text{ teilt }x\}=\{2,4,6\}',
        'A = {x ∈ U | 2 ∣ x} = {2, 4, 6}',
        'P steht für eine Bedingung. Hier bedeutet 2 ∣ x, dass 2 die Zahl x ohne Rest teilt. Die Tabelle zeigt, wie man die Bedingung für jedes Element prüft.'),

    'sets_basics': Lesson(
        'Grundbegriffe und Schreibweisen',
        'Eine Menge lässt sich durch Aufzählen ihrer Elemente oder durch eine gemeinsame Eigenschaft beschreiben. Beide Darstellungen müssen dieselben Elemente erfassen.',
        r'A = \{a_1, \ldots, a_n \} = \{x \in U \mid P(x)\}',
        'A = {a₁, …, aₙ} = {x ∈ U | P(x)}',
        'Welche positiven ganzen Zahlen sind kleiner als 5?',
        r'\{x \in \mathbb{N} \mid x < 5\} = \{1, 2, 3, 4\}',
        '{x ∈ ℕ | x < 5} = {1, 2, 3, 4}',
        'Hier beginnt ℕ mit 1. Für die natürlichen Zahlen einschließlich der Null verwenden wir ℕ₀.'),
    'sets_member': Lesson(
        'Element und Zugehörigkeit',
        'Das Zeichen ∈ verbindet ein Element mit einer Menge, zu der es gehört. Das durchgestrichene Zeichen ∉ verneint die Zugehörigkeit.',
        r'x \notin A \iff \neg (x \in A)',
        'x ∉ A ⇔ ¬(x ∈ A)',
        'A enthält die positiven Teiler von 12. Gehören 4 und 5 dazu?',
        r'A = \{1, 2, 3, 4, 6, 12\},\quad 4 \in A,\quad 5 \notin A',
        'A = {1, 2, 3, 4, 6, 12},  4 ∈ A,  5 ∉ A',
        '12 geteilt durch 4 ergibt 3. Bei der Division durch 5 bleibt der Rest 2.'),
    'sets_list': Lesson(
        'Aufzählende Schreibweise',
        'Bei der Aufzählung stehen die Elemente zwischen geschweiften Klammern. Weder die Reihenfolge noch Wiederholungen verändern die Menge.',
        r'\{a, b, a\} = \{b, a\}',
        '{a, b, a} = {b, a}',
        'Welche unterschiedlichen Werte liefert die Folge 4, 1, 4, 3, 1?',
        r'\{4, 1, 4, 3, 1\} = \{1, 3, 4\}',
        '{4, 1, 4, 3, 1} = {1, 3, 4}',
        'Die Folge hat fünf Einträge. Die zugehörige Menge hat drei Elemente.'),
    'sets_rule': Lesson(
        'Beschreibende Schreibweise',
        'Links vom Trennstrich steht die Variable mit ihrem Wertebereich. Rechts steht die Bedingung, die ein Element erfüllen muss.',
        r'x \in \{t \in U \mid P(t)\} \iff (x \in U \land P(x))',
        'x ∈ {t ∈ U | P(t)} ⇔ (x ∈ U ∧ P(x))',
        'Welche ganzen Zahlen erfüllen x² < 5?',
        r'\{x \in \mathbb{Z} \mid x^2 < 5\} = \{-2, -1, 0, 1, 2\}',
        '{x ∈ ℤ | x² < 5} = {−2, −1, 0, 1, 2}',
        'Die Quadrate von −2 und 2 sind jeweils 4. Bei −3 und 3 ist das Quadrat bereits 9.'),
    'sets_empty': Lesson(
        'Leere Menge',
        'Die leere Menge hat kein Element. Eine Menge, die nur die leere Menge enthält, hat dagegen genau ein Element.',
        r'|\varnothing | = 0,\quad |\{\varnothing \}| = 1',
        '|∅| = 0,  |{∅}| = 1',
        'Welche reellen Zahlen haben das Quadrat −1?',
        r'\{x \in \mathbb{R} \mid x^2 = -1\} = \varnothing',
        '{x ∈ ℝ | x² = −1} = ∅',
        'Das Quadrat jeder reellen Zahl ist mindestens null. Auch die Zahl 0 erfüllt die Gleichung nicht.'),
    'sets_single': Lesson(
        'Einelementige Menge',
        'Eine einelementige Menge enthält genau ein Objekt. Dieses Objekt kann selbst eine Menge sein.',
        r'x \in \{a\} \iff x = a',
        'x ∈ {a} ⇔ x = a',
        'Wie viele Elemente hat A = {{1, 2}}?',
        r'\{1, 2\} \in A,\quad 1 \notin A,\quad |A| = 1',
        '{1, 2} ∈ A,  1 ∉ A,  |A| = 1',
        'Die äußeren Klammern fassen ein einziges Objekt ein. Erst die innere Menge enthält die beiden Zahlen.'),
    'sets_universe': Lesson(
        'Grundmenge und Lösungsmenge',
        'Die Grundmenge U legt fest, welche Werte als Lösungen zugelassen sind. Die Lösungsmenge enthält alle Werte aus U, die die vorgegebene Bedingung erfüllen.',
        r'L = \{x \in U \mid P(x)\} \subseteq U',
        'L = {x ∈ U | P(x)} ⊆ U',
        'Löse x² = 4 einmal in ℕ und einmal in ℤ.',
        r'L_1 = \{2\},\quad L_2 = \{-2, 2\}',
        'L₁ = {2},  L₂ = {−2, 2}',
        'Beide Zahlen haben das Quadrat 4. Nur in der zweiten Grundmenge ist auch −2 zugelassen.'),

    'sets_relations': Lesson(
        'Beziehungen zwischen Mengen',
        'Um zwei Mengen zu vergleichen, prüft man für jedes Element der ersten Menge, ob es auch zur zweiten gehört. Der Vergleich in Gegenrichtung liefert zusätzliche Information.',
        r'A \subseteq B \iff \forall x (x \in A \Rightarrow x \in B)',
        'A ⊆ B ⇔ ∀x (x ∈ A ⇒ x ∈ B)',
        'Vergleiche A = {2, 4} und B = {2, 4, 6} in beiden Richtungen.',
        r'A \subseteq B,\quad 6 \in B,\quad 6 \notin A,\quad B \nsubseteq A',
        'A ⊆ B,  6 ∈ B,  6 ∉ A,  B ⊈ A',
        'Die 6 reicht als Gegenbeispiel zur umgekehrten Inklusion aus.'),
    'sets_subset': Lesson(
        'Teilmenge und Obermenge',
        'Ist jedes Element von A auch Element von B, so heißt A Teilmenge von B und B Obermenge von A. Beide Mengen dürfen gleich sein.',
        r'A \subseteq B \iff B \supseteq A',
        'A ⊆ B ⇔ B ⊇ A',
        'Welche Mengen liegen zwischen der leeren Menge und {1, 2} einschließlich der beiden Grenzen?',
        r'\varnothing \subseteq \{1\} \subseteq \{1, 2\},\quad \varnothing \subseteq \{2\} \subseteq \{1, 2\}',
        '∅ ⊆ {1} ⊆ {1, 2},  ∅ ⊆ {2} ⊆ {1, 2}',
        'Es gibt vier Möglichkeiten. Die leere Menge ist Teilmenge jeder Menge, weil sie kein Gegenbeispiel enthalten kann.'),
    'sets_proper': Lesson(
        'Echte Teilmenge',
        'Eine echte Teilmenge enthält nur Elemente der größeren Menge und lässt mindestens eines von ihnen aus.',
        r'A \subsetneq B \iff (A \subseteq B \land A \ne B)',
        'A ⊊ B ⇔ (A ⊆ B ∧ A ≠ B)',
        'Vergleiche die positiven Teiler von 3 mit denen von 6.',
        r'\{1, 3\} \subsetneq \{1, 2, 3, 6\}',
        '{1, 3} ⊊ {1, 2, 3, 6}',
        'Die Teiler 2 und 6 fehlen links. Eine Menge ist stets Teilmenge, aber nie echte Teilmenge ihrer selbst.'),
    'sets_equal': Lesson(
        'Gleichheit von Mengen',
        'Zwei Mengen sind gleich, wenn sie genau dieselben Elemente enthalten. Zum Nachweis genügt es, beide Inklusionen zu zeigen.',
        r'A = B \iff (A \subseteq B \land B \subseteq A)',
        'A = B ⇔ (A ⊆ B ∧ B ⊆ A)',
        'Sind die ganzzahligen Lösungen von x² = 9 genau die Zahlen 3 und −3?',
        r'\{x \in \mathbb{Z} \mid x^2 = 9\} = \{-3, 3\} = \{3, -3\}',
        '{x ∈ ℤ | x² = 9} = {−3, 3} = {3, −3}',
        'Aus (x − 3)(x + 3) = 0 folgt, dass nur 3 und −3 infrage kommen. Einsetzen bestätigt beide Lösungen.'),
    'sets_disjoint': Lesson(
        'Disjunkte Mengen',
        'Zwei Mengen heißen disjunkt, wenn sie kein gemeinsames Element besitzen.',
        r'A \cap B = \varnothing \iff \neg \exists x (x \in A \land x \in B)',
        'A ∩ B = ∅ ⇔ ¬∃x (x ∈ A ∧ x ∈ B)',
        'Betrachte die geraden und die ungeraden Augenzahlen eines Würfels.',
        r'\{2, 4, 6\} \cap \{1, 3, 5\} = \varnothing',
        '{2, 4, 6} ∩ {1, 3, 5} = ∅',
        'Jede Augenzahl ist entweder gerade oder ungerade. Kein Wurf gehört zu beiden Gruppen.'),
    'sets_partition': Lesson(
        'Partition einer Menge',
        'Eine Partition zerlegt eine Menge U in nichtleere, paarweise disjunkte Teilmengen. Jedes Element von U liegt in genau einem dieser Blöcke.',
        r'B_i\ne\varnothing,\quad B_i\cap B_j=\varnothing\ (i\ne j),\quad\bigcup_i B_i=U',
        'Bᵢ ≠ ∅,  Bᵢ ∩ Bⱼ = ∅ (i ≠ j),  ⋃ᵢ Bᵢ = U',
        'Zerlege die Zahlen 1 bis 6 nach ihrem Rest bei Division durch 3.',
        r'\Pi=\{\{3,6\},\{1,4\},\{2,5\}\}',
        'Π = {{3, 6}, {1, 4}, {2, 5}}',
        'Die Blöcke entsprechen den Resten 0, 1 und 2. Zusammen decken sie die Grundmenge lückenlos ab.'),

    'sets_operations': Lesson(
        'Mengenoperationen',
        'Eine Mengenoperation erzeugt aus gegebenen Mengen eine neue Menge. Der zugehörige logische Ausdruck entscheidet für jedes Element, ob es zum Ergebnis gehört.',
        r'x \in A \cap B \iff (x \in A \land x \in B)',
        'x ∈ A ∩ B ⇔ (x ∈ A ∧ x ∈ B)',
        'Für alle Venn-Diagramme gilt U = {1, 2, 3, 4, 5, 6}, A = {1, 2, 3} und B = {3, 4, 5}. Wie verteilen sich die Elemente?',
        r'A \setminus B = \{1, 2\},\quad A \cap B = \{3\},\quad B \setminus A = \{4, 5\}',
        'A ∖ B = {1, 2},  A ∩ B = {3},  B ∖ A = {4, 5}',
        'Die 6 liegt außerhalb beider Kreise. In der Tabelle bedeutet 1, dass ein Element zur jeweiligen Ergebnismenge gehört.'),
    'sets_union': Lesson(
        'Vereinigung',
        'Die Vereinigung enthält alle Elemente, die in mindestens einer der beiden Mengen liegen. Das logische Oder schließt den Fall ein, dass beide Bedingungen zutreffen.',
        r'A \cup B = \{x \in U \mid x \in A \lor x \in B\}',
        'A ∪ B = {x ∈ U | x ∈ A ∨ x ∈ B}',
        'Vereinige A = {1, 2, 3} und B = {3, 4, 5}.',
        r'A \cup B = \{1, 2, 3, 4, 5\}',
        'A ∪ B = {1, 2, 3, 4, 5}',
        'Die 3 kommt in beiden Mengen vor und wird im Ergebnis einmal gezählt.'),
    'sets_intersection': Lesson(
        'Schnittmenge',
        'Die Schnittmenge enthält genau die Elemente, die zu beiden Mengen gehören.',
        r'A \cap B = \{x \in U \mid x \in A \land x \in B\}',
        'A ∩ B = {x ∈ U | x ∈ A ∧ x ∈ B}',
        'Welche Elemente haben A = {1, 2, 3} und B = {3, 4, 5} gemeinsam?',
        r'A \cap B = \{3\}',
        'A ∩ B = {3}',
        'Nur die 3 liegt im Überlappungsbereich der beiden Kreise.'),
    'sets_difference': Lesson(
        'Differenzmenge',
        'Die Differenz A ∖ B enthält alle Elemente von A, die nicht zu B gehören. Die Reihenfolge der Mengen beeinflusst das Ergebnis.',
        r'A \setminus B = \{x \in A \mid x \notin B\}',
        'A ∖ B = {x ∈ A | x ∉ B}',
        'Entferne aus A = {1, 2, 3} alle Elemente von B = {3, 4, 5}.',
        r'A \setminus B = \{1, 2\}',
        'A ∖ B = {1, 2}',
        'Die gemeinsame 3 wird entfernt. In der umgekehrten Richtung bleiben die Elemente 4 und 5 übrig.'),
    'sets_reverse': Lesson(
        'Umgekehrte Differenz',
        'Für B ∖ A beginnt man mit B und schließt alle Elemente aus, die auch in A vorkommen. Man kann dazu B mit dem Komplement von A schneiden.',
        r'B \setminus A = B \cap (U \setminus A)',
        'B ∖ A = B ∩ (U ∖ A)',
        'Welche Elemente von B = {3, 4, 5} fehlen in A = {1, 2, 3}?',
        r'B \setminus A = \{4, 5\}',
        'B ∖ A = {4, 5}',
        'Das Diagramm markiert den Teil des rechten Kreises, der außerhalb des linken liegt.'),
    'sets_symmetric': Lesson(
        'Symmetrische Differenz',
        'Die symmetrische Differenz enthält genau diejenigen Elemente, die in einer der beiden Mengen liegen und nicht zugleich in der anderen. Sie entspricht dem exklusiven Oder.',
        r'A \triangle B = (A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B)',
        'A △ B = (A ∖ B) ∪ (B ∖ A) = (A ∪ B) ∖ (A ∩ B)',
        'Bestimme die symmetrische Differenz von A = {1, 2, 3} und B = {3, 4, 5}.',
        r'A \triangle B = \{1, 2\} \cup \{4, 5\} = \{1, 2, 4, 5\}',
        'A △ B = {1, 2} ∪ {4, 5} = {1, 2, 4, 5}',
        'Die gemeinsame 3 und die außen liegende 6 gehören beide nicht zum Ergebnis.'),
    'sets_complement': Lesson(
        'Komplement',
        'Das Komplement einer Menge A bezüglich der Grundmenge U enthält genau die Elemente von U, die außerhalb von A liegen.',
        r'A^{c} = U \setminus A = \{x \in U \mid x \notin A\}',
        'Aᶜ = U ∖ A = {x ∈ U | x ∉ A}',
        'Bilde das Komplement von A = {1, 2, 3} in U = {1, 2, 3, 4, 5, 6}.',
        r'A^{c} = \{4, 5, 6\}',
        'Aᶜ = {4, 5, 6}',
        'Die 6 gehört zum Komplement, obwohl sie außerhalb beider Kreise liegt. Bei einer anderen Grundmenge kann das Komplement anders ausfallen.'),

    'sets_laws': Lesson(
        'Rechengesetze für Mengen',
        'Ein Mengengesetz ist eine Gleichheit, die für alle zulässigen Mengen gilt. Über die Zugehörigkeit eines beliebigen Elements lässt sich ein solches Gesetz beweisen.',
        r'A = B \iff \forall x (x \in A \iff x \in B)',
        'A = B ⇔ ∀x (x ∈ A ⇔ x ∈ B)',
        'Warum entspricht die Differenz einem Schnitt mit dem Komplement?',
        r'x \in A \setminus B \iff (x \in A \land x \notin B) \iff x \in A \cap B^{c}',
        'x ∈ A ∖ B ⇔ (x ∈ A ∧ x ∉ B) ⇔ x ∈ A ∩ Bᶜ',
        'Für jedes x der Grundmenge sind beide Bedingungen gleichwertig. Daher stimmen auch die Mengen überein.'),
    'sets_commutative': Lesson(
        'Kommutativgesetze',
        'Bei Vereinigung und Schnitt darf man die beiden Mengen vertauschen.',
        r'A \cup B = B \cup A,\quad A \cap B = B \cap A',
        'A ∪ B = B ∪ A,  A ∩ B = B ∩ A',
        'Vertausche A = {1, 2} und B = {2, 3} in beiden Operationen.',
        r'A \cup B = B \cup A = \{1, 2, 3\},\quad A \cap B = B \cap A = \{2\}',
        'A ∪ B = B ∪ A = {1, 2, 3},  A ∩ B = B ∩ A = {2}',
        'Bei der Differenz funktioniert das Vertauschen hier nicht. A ∖ B enthält nur 1, während B ∖ A nur 3 enthält.'),
    'sets_associative': Lesson(
        'Assoziativgesetze',
        'Bei der Vereinigung oder dem Schnitt dreier Mengen darf man die Klammern verschieben. Die Reihenfolge der Mengen bleibt dabei erhalten.',
        r'\begin{aligned}(A\cup B)\cup C&=A\cup(B\cup C)\\(A\cap B)\cap C&=A\cap(B\cap C)\end{aligned}',
        '(A ∪ B) ∪ C = A ∪ (B ∪ C),  (A ∩ B) ∩ C = A ∩ (B ∩ C)',
        'Bilde den Schnitt von A = {1, 2}, B = {2, 3} und C = {2, 3, 4} in beiden Klammerungen.',
        r'\{2\} \cap C = \{2\} = A \cap \{2, 3\}',
        '{2} ∩ C = {2} = A ∩ {2, 3}',
        'Links bildet man zuerst A ∩ B, rechts zuerst B ∩ C. In beiden Fällen bleibt die 2.'),
    'sets_distributive': Lesson(
        'Distributivgesetze',
        'Der Schnitt verteilt sich über eine Vereinigung. Auch die Vereinigung verteilt sich über einen Schnitt.',
        r'\begin{aligned}A\cap(B\cup C)&=(A\cap B)\cup(A\cap C)\\A\cup(B\cap C)&=(A\cup B)\cap(A\cup C)\end{aligned}',
        'A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C),  A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)',
        'Verteile den Schnitt mit A = {1, 2} auf B = {2, 3} und C = {1, 3}.',
        r'A \cap \{1, 2, 3\} = \{2\} \cup \{1\} = \{1, 2\}',
        'A ∩ {1, 2, 3} = {2} ∪ {1} = {1, 2}',
        'Die 3 gehört sowohl zu B als auch zu C. Sie entfällt, weil sie in A fehlt.'),
    'sets_idempotent': Lesson(
        'Idempotenz und neutrale Mengen',
        'Wiederholtes Vereinigen oder Schneiden einer Menge mit sich selbst lässt sie unverändert. Bei der Vereinigung wirkt die leere Menge neutral, beim Schnitt die Grundmenge U.',
        r'A \cup A = A \cup \varnothing = A,\quad A \cap A = A \cap U = A',
        'A ∪ A = A ∪ ∅ = A,  A ∩ A = A ∩ U = A',
        'Prüfe beide neutralen Mengen für A = {1, 3} und U = {1, 2, 3}.',
        r'\{1, 3\} \cup \varnothing = \{1, 3\},\quad \{1, 3\} \cap U = \{1, 3\}',
        '{1, 3} ∪ ∅ = {1, 3},  {1, 3} ∩ U = {1, 3}',
        'Die leere Menge fügt nichts hinzu. Die Grundmenge enthält jedes Element von A und schließt daher keines aus.'),
    'sets_absorption': Lesson(
        'Absorptionsgesetze',
        'Die Vereinigung mit einer Teilmenge ändert die größere Menge nicht. Entsprechend bleibt beim Schnitt mit einer Obermenge die kleinere Menge erhalten.',
        r'A \cup (A \cap B) = A,\quad A \cap (A \cup B) = A',
        'A ∪ (A ∩ B) = A,  A ∩ (A ∪ B) = A',
        'Vereinfache beide Ausdrücke für A = {1, 2} und B = {2, 3}.',
        r'A \cup \{2\} = \{1, 2\},\quad A \cap \{1, 2, 3\} = \{1, 2\}',
        'A ∪ {2} = {1, 2},  A ∩ {1, 2, 3} = {1, 2}',
        'Der Schnitt A ∩ B ist in A enthalten. Die Vereinigung A ∪ B umfasst bereits ganz A.'),
    'sets_inverse': Lesson(
        'Komplementgesetze',
        'Eine Menge und ihr Komplement zerlegen die Grundmenge in zwei disjunkte Teile. Zweimaliges Komplementieren liefert wieder die Ausgangsmenge.',
        r'A \cup A^{c} = U,\quad A \cap A^{c} = \varnothing,\quad (A^{c})^{c} = A',
        'A ∪ Aᶜ = U,  A ∩ Aᶜ = ∅,  (Aᶜ)ᶜ = A',
        'Setze U = {1, 2, 3, 4} und A = {1, 3}. Was passiert beim zweimaligen Komplementieren?',
        r'A^{c} = \{2, 4\},\quad (A^{c})^{c} = \{1, 3\}',
        'Aᶜ = {2, 4},  (Aᶜ)ᶜ = {1, 3}',
        'Für beide Schritte muss dieselbe Grundmenge verwendet werden.'),
    'sets_demorgan': Lesson(
        'De Morgansche Gesetze',
        'Beim Komplementieren einer Vereinigung entsteht der Schnitt der Komplemente. Beim Komplementieren eines Schnitts entsteht ihre Vereinigung.',
        r'(A \cup B)^{c} = A^{c} \cap B^{c},\quad (A \cap B)^{c} = A^{c} \cup B^{c}',
        '(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ,  (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ',
        'Seien U = {1, 2, 3, 4, 5, 6}, A = {1, 2, 3} und B = {3, 4, 5}. Welche Zahl liegt in keiner der beiden Mengen?',
        r'(A \cup B)^{c} = \{4, 5, 6\} \cap \{1, 2, 6\} = \{6\}',
        '(A ∪ B)ᶜ = {4, 5, 6} ∩ {1, 2, 6} = {6}',
        'Wer weder zu A noch zu B gehört, liegt in beiden Komplementen. Die zweite Regel schließt nur die gemeinsame 3 aus.'),

    'sets_size': Lesson(
        'Mächtigkeit und Potenzmenge',
        'Die Mächtigkeit gibt an, wie viele verschiedene Elemente eine Menge besitzt. Bei endlichen Mengen kann man die Elemente durchnummerieren.',
        r'A=\{a_1,\ldots,a_n\},\quad a_i\ne a_j\ \text{für }i\ne j\ \Longrightarrow\ |A|=n',
        'A = {a₁, …, aₙ}, aᵢ ≠ aⱼ für i ≠ j ⇒ |A| = n',
        'Wie viele verschiedene Buchstaben enthält ANANAS?',
        r'M=\{\mathrm{A},\mathrm{N},\mathrm{S}\},\quad |M|=3',
        'M = {A, N, S},  |M| = 3',
        'Die sechs Zeichen des Wortes verteilen sich auf drei verschiedene Buchstaben. In der Formel sind die aufgezählten Elemente paarweise verschieden.'),
    'sets_finite': Lesson(
        'Endliche Mengen',
        'Eine Menge ist endlich, wenn sich ihre Elemente ohne Lücken oder Wiederholungen von 1 bis n nummerieren lassen. Auch die leere Menge ist endlich.',
        r'|\{m, m + 1, \ldots, n\}| = n - m + 1,\quad m \le n,\quad m, n \in \mathbb{Z}',
        '|{m, m + 1, …, n}| = n − m + 1,  m ≤ n,  m, n ∈ ℤ',
        'Wie viele ganze Zahlen liegen einschließlich der Grenzen zwischen −2 und 3?',
        r'|\{-2, -1, 0, 1, 2, 3\}| = 3 - (-2) + 1 = 6',
        '|{−2, −1, 0, 1, 2, 3}| = 3 − (−2) + 1 = 6',
        'Für ganzzahlige Grenzen m und n zählt die Differenz nur die Schritte. Mit dem Summanden 1 zählt auch der Startwert mit.'),
    'sets_power': Lesson(
        'Potenzmenge',
        'Die Potenzmenge von A enthält als Elemente sämtliche Teilmengen von A, einschließlich der leeren Menge und A selbst.',
        r'\mathcal{P}(A) = \{B \mid B \subseteq A\}',
        '𝒫(A) = {B | B ⊆ A}',
        'Liste alle Teilmengen von A = {1, 2} auf.',
        r'\mathcal{P}(A) = \{\varnothing, \{1\}, \{2\}, \{1, 2\}\}',
        '𝒫(A) = {∅, {1}, {2}, {1, 2}}',
        'Jede der vier Teilmengen ist ein Element der Potenzmenge. Also gilt zum Beispiel {1} ∈ 𝒫(A) und zugleich {1} ⊆ A.'),
    'sets_count': Lesson(
        'Anzahl der Teilmengen',
        'Für jedes Element einer endlichen Menge kann man unabhängig entscheiden, ob es zu einer Teilmenge gehört. Bei n Elementen gibt es daher n binäre Entscheidungen.',
        r'|\mathcal{P}(A)| = 2^n,\quad n = |A|',
        '|𝒫(A)| = 2ⁿ,  n = |A|',
        'Wie viele Teilmengen besitzt A = {a, b, c}?',
        r'|\mathcal{P}(A)| = 2^3 = 8',
        '|𝒫(A)| = 2³ = 8',
        'In der Tabelle entspricht jede Bitfolge einer Teilmenge. Das erste Bit steht für a, das zweite für b und das dritte für c. Selbst die leere Menge besitzt genau eine Teilmenge.'),
    'sets_inclusion': Lesson(
        'Ein- und Ausschlussprinzip',
        'Beim Addieren der Mächtigkeiten zweier endlicher Mengen zählt man die gemeinsamen Elemente doppelt. Einmaliges Abziehen der Schnittgröße korrigiert die Summe.',
        r'|A \cup B| = |A| + |B| - |A \cap B|',
        '|A ∪ B| = |A| + |B| − |A ∩ B|',
        'Von 24 Personen spielen 14 Fußball, 11 Tennis und 5 beides. Wie viele spielen mindestens eine der beiden Sportarten?',
        r'|A \cup B| = 14 + 11 - 5 = 20,\quad 24 - 20 = 4',
        '|A ∪ B| = 14 + 11 − 5 = 20,  24 − 20 = 4',
        'Neun spielen nur Fußball, sechs nur Tennis und fünf beides. Die übrigen vier spielen keine der beiden Sportarten.'),
    'sets_bijection': Lesson(
        'Gleichmächtigkeit',
        'Zwei Mengen heißen gleichmächtig, wenn eine Bijektion zwischen ihnen existiert. Jedes Element der einen Menge hat dann genau einen Partner in der anderen und umgekehrt.',
        r'|A|=|B|\iff\exists\,f\colon A\to B\ \text{bijektiv}',
        '|A| = |B| ⇔ ∃f : A → B bijektiv',
        'Wie lassen sich die positiven natürlichen Zahlen mit den positiven geraden Zahlen paaren?',
        r'f(n) = 2n,\quad 1 \mapsto 2,\quad 2 \mapsto 4,\quad 3 \mapsto 6,\quad \ldots',
        'f(n) = 2n,  1 ↦ 2,  2 ↦ 4,  3 ↦ 6,  …',
        'Zu jeder positiven geraden Zahl m gehört genau die natürliche Zahl m/2. Eine unendliche Menge kann also gleichmächtig zu einer echten Teilmenge sein.'),
    'sets_infinite': Lesson(
        'Abzählbar und überabzählbar',
        'Eine abzählbar unendliche Menge lässt sich ohne Wiederholung mit den positiven natürlichen Zahlen durchnummerieren. Für eine überabzählbare Menge gibt es keine solche vollständige Liste.',
        r'|\mathbb{N}| = |\mathbb{Z}| = |\mathbb{Q}| < |\mathbb{R}|',
        '|ℕ| = |ℤ| = |ℚ| < |ℝ|',
        'Wie kann man alle ganzen Zahlen in einer einzigen Liste anordnen?',
        r'0,1,-1,2,-2,3,-3,\ldots',
        '0, 1, −1, 2, −2, 3, −3, …',
        'Nach der Null folgen zu jedem positiven Betrag beide Vorzeichen. Jede ganze Zahl erscheint genau einmal. Warum das für die reellen Zahlen nicht gelingt, behandelt das Cantorsche Diagonalargument unter Allgemein.'),

    'sets_products': Lesson(
        'Kartesische Produkte und Relationen',
        'Im kartesischen Produkt verbindet man jedes Element der ersten Menge mit jedem Element der zweiten. So entstehen geordnete Paare.',
        r'A \times B = \{(a, b) \mid a \in A \land b \in B\}',
        'A × B = {(a, b) | a ∈ A ∧ b ∈ B}',
        'Bilde alle Kombinationen von A = {1, 2} und B = {3, 4, 5}.',
        r'A \times B = \{(1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)\}',
        'A × B = {(1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)}',
        'Die Zeile der Tabelle gibt die erste Koordinate an, die Spalte die zweite.'),
    'sets_pair': Lesson(
        'Geordnete Paare',
        'Bei einem geordneten Paar haben die beiden Komponenten feste Positionen. Paare sind nur dann gleich, wenn sie in beiden Positionen übereinstimmen.',
        r'(a, b) = (c, d) \iff (a = c \land b = d)',
        '(a, b) = (c, d) ⇔ (a = c ∧ b = d)',
        'Was ändert sich, wenn man 2 und 5 vertauscht?',
        r'(2, 5) \ne (5, 2),\quad \{2, 5\} = \{5, 2\}',
        '(2, 5) ≠ (5, 2),  {2, 5} = {5, 2}',
        'Als Punkte im Koordinatensystem liegen die Paare an verschiedenen Stellen. In einer Menge ist die Reihenfolge unerheblich.'),
    'sets_productsize': Lesson(
        'Anzahl der Paare',
        'Sind A und B endlich, kann jede erste Komponente mit allen möglichen zweiten Komponenten kombiniert werden.',
        r'|A \times B| = |A| \cdot |B|',
        '|A × B| = |A| · |B|',
        'Ein Menü bietet drei Hauptgerichte und zwei Nachspeisen. Wie viele Paare aus je einem Gericht und einer Nachspeise sind möglich?',
        r'|A \times B| = 3 \cdot 2 = 6',
        '|A × B| = 3 · 2 = 6',
        'Vorausgesetzt ist, dass jede Kombination verfügbar ist. Bei einer leeren Auswahl auf einer Seite gibt es kein vollständiges Paar.'),
    'sets_relation': Lesson(
        'Binäre Relation',
        'Eine binäre Relation von A nach B ist eine Teilmenge von A × B. Sie enthält genau die Paare, zwischen deren Komponenten die gewählte Beziehung gilt.',
        r'R \subseteq A \times B,\quad a R b \iff (a, b) \in R',
        'R ⊆ A × B,  a R b ⇔ (a, b) ∈ R',
        'Welche Paare aus A × A erfüllen a < b für A = {1, 2, 3}?',
        r'R = \{(1, 2), (1, 3), (2, 3)\}',
        'R = {(1, 2), (1, 3), (2, 3)}',
        'Von den neun möglichen Paaren erfüllen drei die Bedingung. Die drei Paare mit identischen Komponenten entfallen wegen der strengen Ungleichung.'),
    'sets_function': Lesson(
        'Funktionen als Relationen',
        'Eine Funktion von A nach B ordnet jedem Element von A genau ein Element von B zu. Ihr Graph ist eine spezielle Relation.',
        r'\forall a\in A\ \exists!\,b\in B\colon (a,b)\in G',
        '∀a ∈ A ∃! b ∈ B : (a, b) ∈ G',
        'Bilde den Graphen von f(x) = x² auf A = {−2, 0, 2} mit Zielmenge B = {0, 4}.',
        r'G = \{(-2, 4), (0, 0), (2, 4)\}',
        'G = {(−2, 4), (0, 0), (2, 4)}',
        'Das Zeichen ∃! bedeutet „es gibt genau ein“. Zwei Eingaben dürfen dieselbe Ausgabe haben. Die Eingabe 2 darf aber nicht gleichzeitig zu 0 und 4 führen.'),
    'sets_image': Lesson(
        'Bild und Urbild',
        'Das Bild einer Teilmenge S des Definitionsbereichs enthält ihre Funktionswerte. Das Urbild einer Teilmenge T der Zielmenge umfasst alle Eingaben, die nach T abgebildet werden.',
        r'f(S) = \{f(x) \mid x \in S\},\quad f^{-1}(T) = \{x \in A \mid f(x) \in T\}',
        'f(S) = {f(x) | x ∈ S},  f⁻¹(T) = {x ∈ A | f(x) ∈ T}',
        'Sei f(x) = x² auf ℝ. Bestimme das Bild von {−2, 1} und das Urbild von {4}.',
        r'f(\{-2, 1\}) = \{1, 4\},\quad f^{-1}(\{4\}) = \{-2, 2\}',
        'f({−2, 1}) = {1, 4},  f⁻¹({4}) = {−2, 2}',
        'Die Schreibweise für das Urbild verlangt keine Umkehrfunktion. Sowohl −2 als auch 2 werden auf 4 abgebildet.'),

    'sets_intervals': Lesson(
        'Intervalle und Zahlenstrahl',
        'Ein reelles Intervall enthält mit zwei Zahlen auch jede reelle Zahl dazwischen. Die Klammern zeigen an, ob seine Randpunkte dazugehören.',
        r'a, b \in I,\quad a < x < b \Rightarrow x \in I',
        'a, b ∈ I,  a < x < b ⇒ x ∈ I',
        'Welche ganzen Zahlen gehören zu I = [−2, 2)?',
        r'I \cap \mathbb{Z} = \{-2, -1, 0, 1\}',
        'I ∩ ℤ = {−2, −1, 0, 1}',
        'Die eckige Klammer links schließt −2 ein. Die runde Klammer rechts schließt 2 aus. Ein ausgefüllter Punkt bedeutet, dass der Randwert dazugehört.'),
    'sets_closed': Lesson(
        'Abgeschlossenes Intervall',
        'Ein beschränktes abgeschlossenes Intervall enthält beide Grenzen und alle reellen Zahlen dazwischen.',
        r'[a, b] = \{x \in \mathbb{R} \mid a \le x \le b\}',
        '[a, b] = {x ∈ ℝ | a ≤ x ≤ b}',
        'Gib alle reellen Lösungen der Ungleichung |x| ≤ 2 an.',
        r'|x| \le 2 \iff -2 \le x \le 2 \iff x \in [-2, 2]',
        '|x| ≤ 2 ⇔ −2 ≤ x ≤ 2 ⇔ x ∈ [−2, 2]',
        'Der Abstand zur Null darf höchstens 2 betragen. Beide Randpunkte haben genau diesen Abstand und gehören dazu.'),
    'sets_open': Lesson(
        'Offenes Intervall',
        'Ein offenes Intervall zwischen zwei verschiedenen reellen Grenzen enthält alle Zahlen strikt zwischen ihnen. Beide Grenzen sind ausgeschlossen.',
        r'(a, b) = \{x \in \mathbb{R} \mid a < x < b\}',
        '(a, b) = {x ∈ ℝ | a < x < b}',
        'Welche reellen Zahlen erfüllen x² < 4?',
        r'x^2 < 4 \iff -2 < x < 2 \iff x \in (-2, 2)',
        'x² < 4 ⇔ −2 < x < 2 ⇔ x ∈ (−2, 2)',
        'Die Werte −2 und 2 liefern genau 4. Die strenge Ungleichung schließt sie deshalb aus.'),
    'sets_half': Lesson(
        'Halboffene Intervalle',
        'Ein halboffenes Intervall enthält genau einen der beiden verschiedenen Randpunkte. Die eckige Klammer markiert den enthaltenen Rand.',
        r'\begin{aligned}\left[a,b\right)&=\{x\in\mathbb R\mid a\le x<b\}\\(a,b]&=\{x\in\mathbb R\mid a<x\le b\}\end{aligned}',
        '[a, b) = {x ∈ ℝ | a ≤ x < b},  (a, b] = {x ∈ ℝ | a < x ≤ b}',
        'Verbinde die beiden aneinandergrenzenden Intervalle [−2, 0) und [0, 2).',
        r'[-2, 0) \cup [0, 2) = [-2, 2)',
        '[−2, 0) ∪ [0, 2) = [−2, 2)',
        'Die Null gehört nur zum zweiten Intervall. Auf diese Weise lässt sich ein Bereich ohne Lücke und ohne doppelte Zuordnung unterteilen.'),
    'sets_unbounded': Lesson(
        'Unbeschränkte Intervalle',
        'Ein nach oben unbeschränktes Intervall besitzt keine endliche obere Grenze. Die Zeichen für positive und negative Unendlichkeit sind keine reellen Randpunkte und stehen stets neben einer offenen Klammer.',
        r'[a, \infty ) = \{x \in \mathbb{R} \mid x \ge a\}',
        '[a, ∞) = {x ∈ ℝ | x ≥ a}',
        'Löse die Ungleichung 2x − 3 ≥ 1 über den reellen Zahlen.',
        r'2x - 3 \ge 1 \iff 2x \ge 4 \iff x \ge 2 \iff x \in [2, \infty )',
        '2x − 3 ≥ 1 ⇔ 2x ≥ 4 ⇔ x ≥ 2 ⇔ x ∈ [2, ∞)',
        'Die Division durch die positive Zahl 2 erhält die Richtung der Ungleichung. Ein Pfeil zeigt, in welcher Richtung das Intervall unbegrenzt weitergeht.'),
    'sets_range': Lesson(
        'Schnitt und Vereinigung von Intervallen',
        'Im Schnitt müssen beide Intervallbedingungen gelten. Für die Vereinigung genügt mindestens eine der beiden Bedingungen.',
        r'x \in I \cap J \iff (x \in I \land x \in J)',
        'x ∈ I ∩ J ⇔ (x ∈ I ∧ x ∈ J)',
        'Bestimme Schnitt und Vereinigung von I = [−2, 1] und J = (0, 2].',
        r'I \cap J = (0, 1],\quad I \cup J = [-2, 2]',
        'I ∩ J = (0, 1],  I ∪ J = [−2, 2]',
        'Die Null liegt nur in I. Die 1 gehört zu beiden Intervallen. Deshalb ist beim Schnitt der linke Rand offen und der rechte geschlossen.'),
    'sets_natural': Lesson(
        'Natürliche Zahlen',
        'Mit natürlichen Zahlen zählt man Objekte. In dieser Übersicht beginnt ℕ mit 1. Das zusätzliche Symbol ℕ₀ schließt die Null ein.',
        r'\mathbb{N} = \{1, 2, 3, \ldots \},\quad \mathbb{N}_0 = \mathbb{N} \cup \{0\}',
        'ℕ = {1, 2, 3, …},  ℕ₀ = ℕ ∪ {0}',
        'Welche natürlichen Zahlen einschließlich null sind kleiner als 4?',
        r'\{x \in \mathbb{N}_0 \mid x < 4\} = \{0, 1, 2, 3\}',
        '{x ∈ ℕ₀ | x < 4} = {0, 1, 2, 3}',
        'Andere Texte zählen die Null direkt zu ℕ. Prüfe deshalb bei jeder Aufgabe die vereinbarte Schreibweise.'),
    'sets_integer': Lesson(
        'Ganze Zahlen',
        'Die ganzen Zahlen bestehen aus den positiven natürlichen Zahlen, ihren Gegenzahlen und der Null. Jede Differenz zweier ganzer Zahlen ist wieder ganzzahlig.',
        r'\mathbb{Z} = \{\ldots, -2, -1, 0, 1, 2, \ldots \}',
        'ℤ = {…, −2, −1, 0, 1, 2, …}',
        'In welchem Zahlenbereich lässt sich 3 − 8 berechnen?',
        r'3 - 8 = -5,\quad -5 \in \mathbb{Z},\quad -5 \notin \mathbb{N}_0',
        '3 − 8 = −5,  −5 ∈ ℤ,  −5 ∉ ℕ₀',
        'Die Null und alle positiven ganzen Zahlen gehören ebenfalls zu ℤ. Es gilt ℕ₀ ⊊ ℤ.'),
    'sets_rational': Lesson(
        'Rationale Zahlen',
        'Eine rationale Zahl lässt sich als Quotient zweier ganzer Zahlen mit von null verschiedenem Nenner schreiben.',
        r'\mathbb Q=\left\{\frac{p}{q}\;\middle|\;p,q\in\mathbb Z,\ q\ne 0\right\}',
        'ℚ = {p/q | p, q ∈ ℤ, q ≠ 0}',
        'Schreibe die Dezimalzahl −0,75 als vollständig gekürzten Bruch.',
        r'-0{,}75=-\frac{75}{100}=-\frac34\in\mathbb Q',
        '−0,75 = −75/100 = −3/4 ∈ ℚ',
        'Zähler und Nenner lassen sich durch 25 teilen. Jede ganze Zahl ist rational, denn sie lässt sich mit dem Nenner 1 schreiben.'),
    'sets_irrational': Lesson(
        'Irrationale Zahlen',
        'Irrationale Zahlen sind reelle Zahlen, die sich nicht als Quotient zweier ganzer Zahlen darstellen lassen. Ihre Dezimalentwicklung bricht nicht ab und wird nie periodisch.',
        r'\mathbb{R} \setminus \mathbb{Q} = \{x \in \mathbb{R} \mid x \notin \mathbb{Q}\}',
        'ℝ ∖ ℚ = {x ∈ ℝ | x ∉ ℚ}',
        'Warum ist die positive Quadratwurzel aus 2 irrational?',
        r'\sqrt{2}=\frac pq\ \Longrightarrow\ p^2=2q^2\ \Longrightarrow\ 2\mid p\ \land\ 2\mid q',
        '√2 = p/q ⇒ p² = 2q² ⇒ 2 ∣ p ∧ 2 ∣ q',
        'Nimm einen vollständig gekürzten Bruch p/q an. Aus dem geraden Quadrat p² folgt, dass p gerade ist. Mit p = 2k ergibt sich q² = 2k², also ist auch q gerade. Das widerspricht der vollständigen Kürzung.'),
    'sets_real': Lesson(
        'Reelle Zahlen',
        'Die reellen Zahlen entsprechen allen Punkten der Zahlengeraden. Die rationalen und irrationalen Zahlen bilden zwei disjunkte Teile dieser Menge.',
        r'\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})',
        'ℝ = ℚ ∪ (ℝ ∖ ℚ)',
        'Zwischen welchen ganzen Zahlen liegt die positive Quadratwurzel aus 7?',
        r'2^2 < 7 < 3^2 \Rightarrow 2 < \sqrt 7 < 3',
        '2² < 7 < 3² ⇒ 2 < √7 < 3',
        'Das Quadrieren erhält auf den nichtnegativen Zahlen die Reihenfolge. Die Wurzel liegt deshalb im offenen Intervall (2, 3).'),
    'sets_algebraic': Lesson(
        'Algebraische und transzendente Zahlen',
        'Eine komplexe Zahl heißt algebraisch, wenn sie Nullstelle eines von null verschiedenen Polynoms mit ganzzahligen Koeffizienten ist. Alle anderen komplexen Zahlen heißen transzendent.',
        r'z\ \text{algebraisch}\iff\exists p\in\mathbb Z[X]\setminus\{0\}\colon p(z)=0',
        'z algebraisch ⇔ ∃p ∈ ℤ[X] ∖ {0} mit p(z) = 0',
        'Zeige, dass die irrationale Zahl √2 algebraisch ist.',
        r'p(X) = X^2 - 2,\quad p(\sqrt 2) = (\sqrt 2)^2 - 2 = 0',
        'p(X) = X² − 2,  p(√2) = (√2)² − 2 = 0',
        'Das Polynom hat ganzzahlige Koeffizienten. Eine Zahl kann also gleichzeitig irrational und algebraisch sein. Ein Beispiel für eine transzendente Zahl ist π.'),
    'sets_complex': Lesson(
        'Komplexe Zahlen',
        'Eine komplexe Zahl hat einen reellen und einen imaginären Anteil. Die imaginäre Einheit i erfüllt i² = −1.',
        r'\mathbb{C} = \{a + bi \mid a, b \in \mathbb{R}\},\quad i^2 = -1',
        'ℂ = {a + bi | a, b ∈ ℝ},  i² = −1',
        'Löse z² = −4 in den komplexen Zahlen.',
        r'(2i)^2 = (-2i)^2 = 4i^2 = -4,\quad L = \{-2i, 2i\}',
        '(2i)² = (−2i)² = 4i² = −4,  L = {−2i, 2i}',
        'Beide Lösungen haben den Realteil 0. Jede reelle Zahl ist als a + 0i auch eine komplexe Zahl.'),
}

# Gemeinsames Beispiel für die sechs Venn-Diagramme und die Ergebnistabelle.
U = frozenset(range(1, 7))
A, B = frozenset((1, 2, 3)), frozenset((3, 4, 5))
VENN = {
    'sets_union': A | B,
    'sets_intersection': A & B,
    'sets_difference': A - B,
    'sets_reverse': B - A,
    'sets_symmetric': A ^ B,
    'sets_complement': U - A,
}
# Endpunkte mit Angabe, ob sie zum Intervall gehören. None steht für +∞.
RANGES = {
    'sets_intervals': (-2, 2, True, False),
    'sets_closed': (-2, 2, True, True),
    'sets_open': (-2, 2, False, False),
    'sets_half': (-2, 2, True, False),
    'sets_unbounded': (2, None, True, False),
    'sets_range': (0, 1, False, True),
}

TABLES = {
    ROOT: (('x', 'Durch 2 teilbar?', 'Zugehörigkeit'),
           *((str(x), 'Ja' if x % 2 == 0 else 'Nein',
              f'{x} ∈ A' if x % 2 == 0 else f'{x} ∉ A') for x in sorted(U))),
    'sets_basics': (
        ('Zeichen', 'Bedeutung', 'Beispiel'),
        ('∈', 'ist Element von', '1 ∈ {1, 2}'),
        ('∉', 'ist kein Element von', '3 ∉ {1, 2}'),
        ('⊆', 'ist Teilmenge von', '{1} ⊆ {1, 2}'),
        ('∅', 'leere Menge', '∅ ⊆ {1, 2}')),
    'sets_relations': (
        ('Aussage', 'Gilt sie?', 'Grund'),
        ('2 ∈ A', 'Ja', '2 ist ein Element von A.'),
        ('{2} ⊆ A', 'Ja', 'Das einzige Element von {2} liegt in A.'),
        ('{2} ∈ A', 'Nein', 'A enthält nur Zahlen.'),
        ('A ⊊ B', 'Ja', 'Die 6 ist zusätzlich in B enthalten.')),
    'sets_partition': (
        ('Rest', 'Block', 'Beispiel'),
        ('0', '{3, 6}', '6 = 2 · 3 + 0'),
        ('1', '{1, 4}', '4 = 1 · 3 + 1'),
        ('2', '{2, 5}', '5 = 1 · 3 + 2')),
    'sets_operations': (
        ('x', 'A', 'B', 'A ∪ B', 'A ∩ B', 'A ∖ B', 'B ∖ A', 'A △ B', 'Aᶜ'),
        *((str(x), *(str(int(x in region)) for region in (A, B, *VENN.values())))
          for x in sorted(U))),
    'sets_count': (
        ('Bits für a, b, c', 'Teilmenge', 'Anzahl'),
        ('000', '∅', '0'), ('001', '{c}', '1'), ('010', '{b}', '1'),
        ('011', '{b, c}', '2'), ('100', '{a}', '1'), ('101', '{a, c}', '2'),
        ('110', '{a, b}', '2'), ('111', '{a, b, c}', '3')),
    'sets_inclusion': (
        ('Gruppe', 'Personen'),
        ('Nur Fußball', '14 − 5 = 9'), ('Nur Tennis', '11 − 5 = 6'),
        ('Beide Sportarten', '5'), ('Keine der beiden', '24 − 20 = 4')),
    'sets_products': (
        ('A × B', '3', '4', '5'),
        ('1', '(1, 3)', '(1, 4)', '(1, 5)'),
        ('2', '(2, 3)', '(2, 4)', '(2, 5)')),
    'sets_relation': (
        ('a < b', 'b = 1', 'b = 2', 'b = 3'),
        ('a = 1', 'Nein', 'Ja', 'Ja'), ('a = 2', 'Nein', 'Nein', 'Ja'),
        ('a = 3', 'Nein', 'Nein', 'Nein')),
    'sets_intervals': (
        ('Intervall', 'Bedingung', 'Randpunkte'),
        ('[a, b]', 'a ≤ x ≤ b', 'Beide enthalten'),
        ('(a, b)', 'a < x < b', 'Beide ausgeschlossen'),
        ('[a, b)', 'a ≤ x < b', 'Nur a enthalten'),
        ('(a, b]', 'a < x ≤ b', 'Nur b enthalten')),
    'sets_natural': (
        ('Zahlenbereich', 'Beispiel', 'Teilmenge von'),
        ('ℕ', '5', 'ℕ₀'), ('ℕ₀', '0', 'ℤ'), ('ℤ', '−2', 'ℚ'),
        ('ℚ', '−3/4', 'ℝ'), ('ℝ', '√2', 'ℂ')),
}


def _venn(key):
    # Die Kreise mit Radius 100 schneiden sich bei (240, 50) und (240, 210).
    region = VENN[key]
    shapes = ['<rect x="4" y="4" width="472" height="252" rx="8" class="outline"/>']
    # Ein Pfad je disjunktem Bereich. Die Außenfläche hat die Vereinigung als Loch.
    paths = (
        (A - B, 'M240 50 A100 100 0 1 0 240 210 A100 100 0 0 1 240 50 Z'),
        (A & B, 'M240 50 A100 100 0 0 1 240 210 A100 100 0 0 1 240 50 Z'),
        (B - A, 'M240 50 A100 100 0 1 1 240 210 A100 100 0 0 0 240 50 Z'),
        (U - (A | B), 'M5 5 H475 V255 H5 Z M240 50 A100 100 0 1 0 240 210 A100 100 0 1 0 240 50 Z'),
    )
    for values, path in paths:
        if values <= region:
            shapes.append(f'<path class="marked" fill-rule="evenodd" fill-opacity="0.32" d="{path}"/>')
    for x, label in ((180, 'A'), (300, 'B')):
        shapes.append(f'<circle class="outline" cx="{x}" cy="130" r="100"/>'
                      f'<text x="{x}" y="24">{label}</text>')
    shapes.append('<text x="26" y="32">U</text>')
    for n, (x, y) in enumerate(((144, 110), (164, 168), (240, 137),
                                (323, 110), (342, 168), (438, 215)), 1):
        weight = 'bold' if n in region else 'normal'
        shapes.append(f'<text font-size="21" font-weight="{weight}" x="{x}" y="{y}">{n}</text>')
    return ''.join(shapes)


def _line(key):
    left, right, closed_left, closed_right = RANGES[key]
    def pos(n):
        return 240 + 62 * n
    end = pos(right) if right is not None else 447
    items = ['<path class="outline" d="M22 44 H456 M448 37 L456 44 L448 51"/>']
    for n in range(-3, 4):
        x = pos(n)
        items.append(f'<path class="outline" d="M{x} 36 V52"/>'
                     f'<text x="{x}" y="78">{n}</text>')
    items.append(f'<path class="selected" d="M{pos(left)} 44 H{end}"/>')
    for n, closed in ((left, closed_left), (right, closed_right)):
        if n is None:
            items.append('<path class="marked" d="M438 34 L458 44 L438 54 Z"/>')
        else:
            style = 'closed' if closed else 'open'
            items.append(f'<circle class="{style}" cx="{pos(n)}" cy="44" r="7"/>')
    return ''.join(items)


def _figure(key):
    venn = key in VENN
    graphic = _venn(key) if venn else _line(key)
    title = PAGES[key].title + ' – ' + PAGES[key].result
    if key == 'sets_range':
        title = 'Schnittmenge (0, 1]'
    caption = ('Die markierten Bereiche zeigen das Ergebnis in U = {1, 2, 3, 4, 5, 6}.'
               if venn else 'Schnittmenge (0, 1]' if key == 'sets_range' else
               'Gefüllte Punkte gehören zum Intervall, offene Punkte liegen außerhalb.')
    return ('<div class="scroll"><svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 480 {260 if venn else 93}" role="img" aria-labelledby="graph-title" class="plots">'
            f'<title id="graph-title">{escape(title)}</title>'
            '<g fill="currentColor" font-size="17" text-anchor="middle">' + graphic +
            '</g></svg></div><p class="caption">' + caption + '</p>')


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


def sets_body(key, mathjax=False):
    page = PAGES[key]
    parts = ['<h2>Definition</h2>', '<p>' + escape(page.definition) + '</p>',
             '<h2>Mathematische Formel</h2>', _equation(page.formula, page.plain, mathjax),
             '<h2>Beispiel</h2>', '<p>' + escape(page.question) + '</p>',
             _equation(page.example, page.result, mathjax)]
    if key in VENN or key in RANGES:
        if mathjax:
            parts.append(_figure(key))
    if key in TABLES and key != ROOT:
        parts.append(_table(key))
    parts.append('<p class="note">' + escape(page.explanation) + '</p>')
    if key == ROOT:
        parts.append(_table(key))
    children = tuple(BRANCHES) if key == ROOT else BRANCHES.get(key, ())
    if children:
        parts.append('<h2>Themen</h2><ul>' + ''.join(
            '<li>' + escape(PAGES[k].title) + '</li>' for k in children) +
            ('<li>Zahlen Bereiche</li><li>Zahlen Systeme</li>' if key == ROOT else '') + '</ul>')
    return ''.join(parts)


def sets_html(key, dark, web=True):
    title = escape(PAGES[key].title)
    scripts = mathjax_head() if web else ''
    body = sets_body(key, bool(scripts))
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
.plots {{ width:100%; min-width:390px; max-width:580px; display:block; margin:auto; }}
.marked {{ fill:{blue}; }}
.outline {{ stroke:currentColor; fill:none; stroke-width:2; }}
.closed {{ fill:{blue}; stroke:{blue}; stroke-width:3; }}
.open {{ fill:{bg}; stroke:{blue}; stroke-width:3; }}
.caption {{ font-size:14px; text-align:center; }}
.selected {{ stroke:{blue}; stroke-width:5; }}
table {{ border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }}
td {{ white-space:nowrap; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; }}
th {{ background:{panel}; }}
tr th:first-child {{ text-align:left; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
