"""Gesetze der Booleschen Algebra für die Wahrheitswerte 0 und 1."""
from typing import NamedTuple

from math_constants_fact import reference_table_html


_OPERATORS = str.maketrans({'∧': r'\land ', '∨': r'\lor ', '¬': r'\neg '})


def _tex(equation):
    """Lange Gleichungen am Gleichheitszeichen umbrechen, auch im schmalen Dock."""
    text = equation.translate(_OPERATORS)
    if len(equation) <= 17:
        return text
    left, right = text.split(' = ', 1)
    return r'\begin{aligned}&' + left + r'\\&= ' + right + r'\end{aligned}'


class Law(NamedTuple):
    name: str
    rule: str
    meaning: str
    values: str  # Belegung in der Reihenfolge A, B, C
    result: int

    @property
    def context(self):
        if not self.values:
            return 'Negation eines Ausdrucks'
        return ', '.join(f'{key} = {value}' for key, value in zip('ABC', self.values))

    @property
    def example(self):
        if not self.values:
            return '¬(1 ∧ 0) = ¬0 = 1' if self.result else '¬(1 ∨ 0) = ¬1 = 0'
        names = 'ABC'[:len(self.values)]
        equation = self.rule.translate(str.maketrans(names, self.values))
        if equation.split(' = ')[1] == str(self.result):
            return equation
        return f'{equation} = {self.result}'

    @property
    def example_tex(self):
        return _tex(self.example)


LAW_GROUPS = (
    ('Grundgesetze', (
        Law('Neutralität von 1', 'A ∧ 1 = A',
            'UND mit einer wahren Aussage lässt den Wert von A unverändert.', '0', 0),
        Law('Neutralität von 0', 'A ∨ 0 = A',
            'ODER mit einer falschen Aussage lässt den Wert von A unverändert.', '1', 1),
        Law('Dominanz der 0', 'A ∧ 0 = 0',
            'Eine falsche Bedingung genügt, damit die gesamte UND-Verknüpfung falsch ist.', '1', 0),
        Law('Dominanz der 1', 'A ∨ 1 = 1',
            'Eine wahre Bedingung genügt, damit die gesamte ODER-Verknüpfung wahr ist.', '0', 1),
        Law('Idempotenz bei UND', 'A ∧ A = A',
            'Wird dieselbe Bedingung zweimal verlangt, genügt eine Prüfung.', '1', 1),
        Law('Idempotenz bei ODER', 'A ∨ A = A',
            'Die Wiederholung derselben Alternative ändert das Ergebnis nicht.', '0', 0),
    )),
    ('Negation', (
        Law('Negation der 0', '¬0 = 1',
            'Die Verneinung einer falschen Aussage ist wahr.', '', 1),
        Law('Negation der 1', '¬1 = 0',
            'Die Verneinung einer wahren Aussage ist falsch.', '', 0),
        Law('Doppelte Negation', '¬(¬A) = A',
            'Zweimaliges Verneinen stellt den ursprünglichen Wert wieder her.', '1', 1),
        Law('Komplement bei UND', 'A ∧ ¬A = 0',
            'Eine Aussage und ihr Gegenteil können nicht gleichzeitig wahr sein.', '1', 0),
        Law('Komplement bei ODER', 'A ∨ ¬A = 1',
            'Von einer Aussage und ihrem Gegenteil ist immer genau eine wahr.', '0', 1),
        Law('De Morgan für UND', '¬(A ∧ B) = ¬A ∨ ¬B',
            'Wenn nicht beide Bedingungen wahr sind, ist mindestens eine falsch.', '10', 1),
        Law('De Morgan für ODER', '¬(A ∨ B) = ¬A ∧ ¬B',
            'Wenn keine der beiden Bedingungen wahr ist, sind beide falsch.', '00', 1),
    )),
    ('Umformungen', (
        Law('Kommutativgesetz für UND', 'A ∧ B = B ∧ A',
            'Bei UND dürfen die beiden Bedingungen ihre Plätze tauschen.', '10', 0),
        Law('Kommutativgesetz für ODER', 'A ∨ B = B ∨ A',
            'Bei ODER spielt die Reihenfolge der beiden Bedingungen keine Rolle.', '01', 1),
        Law('Assoziativgesetz für UND', '(A ∧ B) ∧ C = A ∧ (B ∧ C)',
            'Bei drei UND-verknüpften Bedingungen darfst du die Klammer verschieben.', '101', 0),
        Law('Assoziativgesetz für ODER', '(A ∨ B) ∨ C = A ∨ (B ∨ C)',
            'Bei drei ODER-verknüpften Bedingungen ist die Gruppierung frei wählbar.', '010', 1),
        Law('Distributivgesetz für UND', 'A ∧ (B ∨ C) = (A ∧ B) ∨ (A ∧ C)',
            'Die Voraussetzung A gilt für beide Alternativen. Du kannst sie auf B und C verteilen.', '101', 1),
        Law('Distributivgesetz für ODER', 'A ∨ (B ∧ C) = (A ∨ B) ∧ (A ∨ C)',
            'Die Alternative A lässt sich über beide Teile der UND-Verknüpfung verteilen.', '010', 0),
    )),
    ('Vereinfachungen', (
        Law('Absorption bei ODER', 'A ∨ (A ∧ B) = A',
            'Wenn A und B zusammen gelten, gilt bereits A. Der zweite Term ist damit überflüssig.', '10', 1),
        Law('Absorption bei UND', 'A ∧ (A ∨ B) = A',
            'Sobald A wahr ist, ist auch die Klammer wahr. Nur A entscheidet.', '01', 0),
        Law('Reduktion bei ODER', 'A ∨ (¬A ∧ B) = A ∨ B',
            'B entscheidet nur dann, wenn A falsch ist. In diesem Fall ist ¬A ohnehin wahr.', '01', 1),
        Law('Reduktion bei UND', 'A ∧ (¬A ∨ B) = A ∧ B',
            'Ist A wahr, bleibt in der Klammer nur B. Ist A falsch, ist das Ergebnis bereits 0.', '10', 0),
        Law('Zusammenfassen bei ODER', '(A ∧ B) ∨ (A ∧ ¬B) = A',
            'Beide Fälle für B sind abgedeckt. Die gemeinsame Voraussetzung A bleibt übrig.', '10', 1),
        Law('Zusammenfassen bei UND', '(A ∨ B) ∧ (A ∨ ¬B) = A',
            'Ist A falsch, müssten B und sein Gegenteil zugleich wahr sein. Daher entscheidet allein A.', '01', 0),
    )),
)


def boolean_algebra_html(dark, web=True):
    return reference_table_html('Boolesche Algebra', LAW_GROUPS,
                                lambda law: (law.rule, _tex(law.rule)), dark, web,
                                kind='boolean_algebra')
