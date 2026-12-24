"""Lernseiten zur Booleschen Algebra. Formeln und Tabellen nutzen dieselben Terme."""
from functools import lru_cache
from html import escape
from itertools import product
from typing import NamedTuple, Optional

from agent_0002_mathjax import WEB_SCROLLBAR_CSS, mathjax_head
from boolean_algebra_fact import LAW_GROUPS, Law
from math_constants_fact import reference_table_html

ROOT = 'boolean_algebra'
_TEX = str.maketrans({'¬': r'\neg ', '∧': r'\land ', '∨': r'\lor ', '⊕': r'\oplus ',
                      '↔': r'\leftrightarrow ', '→': r'\to ', '↑': r'\uparrow ', '↓': r'\downarrow '})
_OPERATORS = {
    '∧': lambda a, b: a & b,
    '∨': lambda a, b: a | b,
    '⊕': lambda a, b: a ^ b,
    '→': lambda a, b: (1-a) | b,
    '↔': lambda a, b: int(a == b),
    '↑': lambda a, b: 1 - (a & b),
    '↓': lambda a, b: 1 - (a | b),
}
_PRIORITY = {'↔': 1, '→': 2, '∨': 3, '⊕': 4, '∧': 5, '↑': 5, '↓': 5}


@lru_cache(maxsize=256)
def parse(term):
    """Liest die fest hinterlegten Terme ohne Ausführung von Python-Code."""
    s = term.replace(' ', '')
    pos = 0

    def expression(minimum):
        nonlocal pos
        start = pos
        if pos >= len(s):
            raise ValueError(term)
        token = s[pos]
        pos += 1
        if token in 'ABC01':
            node = (token, token, ())
        elif token == '¬':
            child = expression(6)
            node = (s[start:pos], token, (child,))
        elif token == '(':
            node = expression(1)
            if pos >= len(s) or s[pos] != ')':
                raise ValueError(term)
            pos += 1
        else:
            raise ValueError(term)
        while pos < len(s) and _PRIORITY.get(s[pos], 0) >= minimum:
            op = s[pos]
            pos += 1
            right = expression(_PRIORITY[op] + (op != '→'))
            node = (s[start:pos], op, (node, right))
        return node

    tree = expression(1)
    if pos != len(s):
        raise ValueError(term)
    return tree


def evaluate(tree, env, steps):
    label, op, children = tree
    if not children:
        return int(op) if op in '01' else env[op]
    values = [evaluate(child, env, steps) for child in children]
    result = 1-values[0] if op == '¬' else _OPERATORS[op](*values)
    steps[label] = result
    return result


def tex(plain):
    """Bricht lange Gleichungen vor dem Gleichheitszeichen um."""
    parts = plain.split(' = ')
    if len(plain) > 24 and len(parts) > 1:
        return (r'\begin{aligned}&' + parts[0].translate(_TEX) + r'\\&= '
                + ' = '.join(parts[1:]).translate(_TEX) + r'\end{aligned}')
    return plain.translate(_TEX)


class Lesson(NamedTuple):
    name: str
    meaning: str
    rule: str
    values: str
    note: str
    original: Optional[Law] = None

    @property
    def names(self):
        return ''.join(k for k in 'ABC' if k in self.rule)

    @property
    def context(self):
        if self.original:
            return self.original.context
        return ', '.join(f'{k} = {v}' for k, v in zip(self.names, self.values))

    @property
    def sides(self):
        return self.rule.split(' = ')

    def row(self, values):
        env = dict(zip(self.names, map(int, values), strict=True))
        steps = {}
        results = []
        for term in self.sides:
            tree = parse(term)
            results.append(evaluate(tree, env, steps))
        # Die beiden Ergebnisse erhalten eigene Spalten.
        for term in self.sides:
            steps.pop(parse(term)[0], None)
        return steps, tuple(results)

    @property
    def example(self):
        if self.original:
            return self.original.example
        applied = self.rule.translate(str.maketrans(self.names, self.values))
        result = self.row(self.values)[1][0]
        return applied if applied.endswith(' = '+str(result)) else applied + f' = {result}'

    @property
    def example_tex(self):
        return tex(self.example)

    @property
    def rows(self):
        return tuple((v, *self.row(v)) for v in product((0, 1), repeat=len(self.names)))


PAGES = {}
BRANCHES = {}


def _group(code, name, definition, rule, values, note):
    key = 'bool_'+code
    PAGES[key] = Lesson(name, definition, rule, values, note)
    BRANCHES[key] = []
    return key


def _entry(group, code, name, definition, rule, values, note, original=None):
    key = 'bool_'+code
    PAGES[key] = Lesson(name, definition, rule, values, note, original)
    BRANCHES[group].append(key)


_basic = _group('operations', 'Logische Verknüpfungen',
    'Eine boolesche Variable nimmt genau einen der Werte 0 (falsch) oder 1 (wahr) an. Eine Verknüpfung bildet aus Eingabewerten wieder einen Wahrheitswert.',
    'A ∧ (B ∨ C)', '101',
    'Die Klammer wird zuerst ausgewertet. B oder C ergibt 1. Da auch A den Wert 1 hat, ist der gesamte Ausdruck wahr.')
_entry(_basic, 'and', 'UND (AND)',
    'Eine Konjunktion ist genau dann wahr, wenn beide Aussagen wahr sind.',
    'A ∧ B', '10',
    'Ein Programm startet nur mit Startsignal A und Freigabe B. Das Startsignal liegt an, die fehlende Freigabe verhindert den Start.')
_entry(_basic, 'or', 'ODER (OR)',
    'Eine Disjunktion ist wahr, wenn mindestens eine der beiden Aussagen wahr ist. Auch zwei wahre Eingänge ergeben 1.',
    'A ∨ B', '11',
    'Zwei Klingeltaster steuern dieselbe Klingel. Drücken beide Personen gleichzeitig, bleibt die Klingel eingeschaltet.')
_entry(_basic, 'not', 'NICHT (NOT)',
    'Die Negation einer Aussage vertauscht die beiden Wahrheitswerte.',
    '¬A', '0',
    'Der Sensor meldet Tageslicht mit A = 1. Bei Dunkelheit meldet er 0 und die negierte Anzeige „Nacht“ ist wahr.')
_entry(_basic, 'xor', 'Exklusiv-ODER (XOR)',
    'Das exklusive ODER zweier Aussagen ist wahr, wenn genau eine der beiden wahr ist.',
    'A ⊕ B = (A ∧ ¬B) ∨ (¬A ∧ B)', '01',
    'Ein Bitvergleich meldet eine Abweichung. Bei A = 0 und B = 1 ist nur die zweite UND-Gruppe wahr. Zwei Einsen ergeben bei XOR den Wert 0.')
_entry(_basic, 'xnor', 'Äquivalenz (XNOR)',
    'Zwei Aussagen sind bei einer Belegung äquivalent, wenn ihre Wahrheitswerte übereinstimmen.',
    'A ↔ B = ¬(A ⊕ B)', '00',
    'Auch zwei ausgeschaltete Signale stimmen überein. Das XOR ergibt 0 und die nachfolgende Negation liefert 1.')
_entry(_basic, 'nand', 'NICHT-UND (NAND)',
    'NAND ist die Negation der Konjunktion. Nur bei zwei wahren Eingängen ist der Ausgang falsch.',
    'A ↑ B = ¬(A ∧ B)', '11',
    'Beide Prüfsignale liegen an. Das UND liefert 1, daher erlischt die Warnanzeige am NAND-Ausgang.')
_entry(_basic, 'nor', 'NICHT-ODER (NOR)',
    'NOR ist die Negation der Disjunktion. Der Ausgang ist genau dann wahr, wenn beide Eingänge falsch sind.',
    'A ↓ B = ¬(A ∨ B)', '00',
    'Wenn weder Eingang A noch Eingang B belegt ist, meldet der NOR-Ausgang einen freien Platz.')
_entry(_basic, 'implies', 'Implikation',
    'Die Aussage „Wenn A, dann B“ ist nur dann falsch, wenn die Voraussetzung A erfüllt ist und die Folge B ausbleibt.',
    'A → B = ¬A ∨ B', '10',
    'Die Regel „Ein laufender Motor benötigt Strom“ ist verletzt, wenn der Motor läuft und kein Strom anliegt. Bei stehendem Motor stellt die Regel keine Anforderung an B.')


# Die Namen, Formeln und Belegungen der 25 bisherigen Gesetze bleiben erhalten.
_INTROS = (
    ('laws', 'Neutrale Elemente lassen einen Wert unverändert. Dominierende Elemente legen das Ergebnis fest. Idempotenz bedeutet, dass die Wiederholung einer Eingabe den Wert erhält.',
     '(A ∧ 1) ∨ 0 = A', '1',
     'Zuerst fällt die neutrale 1 beim UND weg. Anschließend kann die neutrale 0 beim ODER entfallen.'),
    ('negation', 'Das Komplement einer Aussage ist genau dann wahr, wenn die Aussage falsch ist. Beim Negieren einer ganzen Klammer ist die Reichweite des Negationszeichens entscheidend.',
     '¬(¬A ∨ B) = A ∧ ¬B', '10',
     'De Morgan liefert ¬(¬A) ∧ ¬B. Die doppelte Negation vor A hebt sich auf.'),
    ('transform', 'Eine gültige Umformung verändert die Schreibweise eines Terms und erhält seinen Wert bei jeder Belegung.',
     '(A ∧ B) ∨ (A ∧ C) = A ∧ (B ∨ C)', '110',
     'Beide Alternativen verlangen A. Nach dem Ausklammern kommt A nur noch einmal vor.'),
    ('simplify', 'Eine Vereinfachung entfernt überflüssige Teilausdrücke, ohne eine Zeile der Wahrheitstabelle zu verändern.',
     '(A ∧ B) ∨ (A ∧ ¬B) = A', '11',
     'Klammerst du A aus, bleibt B ∨ ¬B in der Klammer. Dieser Ausdruck ist immer 1. Damit bleibt A übrig.'),
)
_NOTES = (
    (
        ('and_one', 'Eine fest eingeschaltete Freigabe lässt das Signal A unverändert passieren. Für A = 0 bleibt der Ausgang 0.'),
        ('or_zero', 'Ein unbetätigter zweiter Taster liefert 0. Deshalb bestimmt der erste Taster A allein den Ausgang.'),
        ('and_zero', 'Ein einziges gesperrtes UND-Signal verhindert die Ausgabe. Auch A = 1 kann die Sperre nicht aufheben.'),
        ('or_one', 'Ein aktiver Daueralarm hält den ODER-Ausgang auf 1. Ein Wechsel von A bleibt ohne Wirkung.'),
        ('and_self', 'Ein zweifacher Test derselben Bedingung lässt sich auf einen Test kürzen. Beide Kopien haben immer denselben Wert.'),
        ('or_self', 'Eine doppelt eingetragene Alternative eröffnet keinen neuen Fall. Bei A = 0 bleiben beide Einträge falsch.'),
    ),
    (
        ('not_zero', 'Das innere UND liefert zuerst 0. Dessen Verneinung ergibt 1. Die Regel selbst enthält keinen veränderlichen Eingang.'),
        ('not_one', 'Das innere ODER liefert zuerst 1. Dessen Verneinung ergibt 0. Die Regel selbst enthält keinen veränderlichen Eingang.'),
        ('double', 'Aus der ersten Negation von 1 wird 0. Die zweite Negation macht daraus wieder 1. Zwei hintereinander geschaltete Inverter wirken wie eine direkte Verbindung.'),
        ('contradiction', 'Der Eingang A und sein Komplement haben stets verschiedene Werte. Das UND ergibt in jeder Zeile 0. Eine solche Aussage heißt Widerspruch.'),
        ('tautology', 'Ist A falsch, dann ist ¬A wahr. Ist A wahr, genügt schon A. Der Ausdruck ist eine Tautologie.'),
        ('demorgan_and', 'A ist wahr, B ist falsch. Links wird das falsche UND negiert. Rechts reicht ¬B aus. Beide Seiten liefern 1.'),
        ('demorgan_or', 'Bei zwei falschen Eingängen ist das ODER falsch. Seine Negation ist wahr, ebenso die Konjunktion der zwei negierten Eingänge.'),
    ),
    (
        ('comm_and', 'Bei A = 1 und B = 0 liefert sowohl 1 ∧ 0 als auch 0 ∧ 1 den Wert 0. Die Position der Null spielt für UND keine Rolle.'),
        ('comm_or', 'Bei A = 0 und B = 1 genügt die Eins an jeder der beiden Positionen. Deshalb liefern beide Seiten 1.'),
        ('assoc_and', 'Egal, welche zwei Eingänge zuerst geprüft werden, die Null an B macht das gesamte UND falsch.'),
        ('assoc_or', 'B ist der einzige wahre Eingang. Seine Eins reicht bei beiden Klammerungen aus.'),
        ('dist_and', 'Links liefert C die wahre Alternative in der Klammer. Rechts wird A ∧ C wahr. Der andere Zweig bleibt falsch.'),
        ('dist_or', 'B ist wahr und C falsch. Das UND in der linken Klammer ist falsch. Rechts scheitert die zweite ODER-Gruppe an A = C = 0.'),
    ),
    (
        ('absorb_or', 'Wenn A wahr ist, genügt der erste Term. Ist A falsch, kann auch A ∧ B nicht wahr sein. B ist daher entbehrlich.'),
        ('absorb_and', 'Für A = 0 ist die äußere Konjunktion falsch, selbst wenn B die Klammer wahr macht. Für A = 1 ist die Klammer ohnehin wahr.'),
        ('reduce_or', 'Mit dem Distributivgesetz entsteht (A ∨ ¬A) ∧ (A ∨ B). Die erste Klammer ist immer wahr und kann gestrichen werden.'),
        ('reduce_and', 'Ausmultiplizieren ergibt (A ∧ ¬A) ∨ (A ∧ B). Die erste Klammer ist immer falsch. Deshalb genügt A ∧ B.'),
        ('merge_or', 'Nach dem Ausklammern erhältst du A ∧ (B ∨ ¬B). Die Klammer ist immer 1. Im Beispiel ist der zweite ursprüngliche Term wahr.'),
        ('merge_and', 'Rückwärts angewandt liefert das Distributivgesetz A ∨ (B ∧ ¬B). Der zweite Term ist immer 0. Im Beispiel bleibt nur A = 0.'),
    ),
)

for (group_name, laws), intro, notes in zip(LAW_GROUPS, _INTROS, _NOTES, strict=True):
    code, definition, rule, values, note = intro
    group = _group(code, group_name, definition, rule, values, note)
    for law, (identifier, explanation) in zip(laws, notes, strict=True):
        _entry(group, identifier, law.name, law.meaning, law.rule, law.values, explanation, law)

_inference = _group('inference', 'Logische Folgerungen',
    'Eine Schlussregel ist gültig, wenn keine Belegung alle Voraussetzungen wahr und zugleich die Folgerung falsch macht. Das lässt sich mit einer Implikation prüfen.',
    '((A → B) ∧ A) → B = 1', '11',
    'Wenn die Regel A → B gilt und A wahr ist, muss B wahr sein. Steht in der letzten Spalte einer solchen Implikation überall eine Eins, ist der Schluss gültig.')
_entry(_inference, 'contra', 'Kontraposition',
    'Eine Implikation ist gleichwertig mit der umgekehrten Implikation der beiden verneinten Aussagen.',
    'A → B = ¬B → ¬A', '01',
    'Ist A „durch 4 teilbar“ und B „gerade“, dann gilt auch der Schluss von „ungerade“ auf „nicht durch 4 teilbar“. Die Zahl 6 zeigt, dass die bloße Umkehrung B → A scheitern kann.')
_entry(_inference, 'not_implies', 'Negation einer Implikation',
    'Die Verneinung von „Wenn A, dann B“ beschreibt genau den Fall, in dem A eintritt und B ausbleibt.',
    '¬(A → B) = A ∧ ¬B', '10',
    'Eine Taste wird gedrückt, aber die Lampe leuchtet nicht. Dieses eine Gegenbeispiel widerlegt die Behauptung, jeder Tastendruck schalte die Lampe ein.')
_entry(_inference, 'both', 'Äquivalenz durch Implikationen',
    'Eine Äquivalenz fordert beide Richtungen. A muss für B sowohl hinreichend als auch notwendig sein.',
    'A ↔ B = (A → B) ∧ (B → A)', '01',
    'Von der falschen Voraussetzung A aus ist A → B wahr. Die Rückrichtung B → A ist hier falsch. Das UND beider Richtungen ergibt 0.')
_entry(_inference, 'tollens', 'Modus tollens',
    'Aus einer gültigen Implikation und einer falschen Folge lässt sich auf die Falschheit der Voraussetzung schließen.',
    '((A → B) ∧ ¬B) → ¬A = 1', '00',
    'Wenn ein Vielfaches von 4 immer gerade ist, kann eine ungerade Zahl kein Vielfaches von 4 sein. Für 7 sind A und B beide falsch.')
_entry(_inference, 'chain', 'Kettenschluss',
    'Zwei Implikationen mit einem gemeinsamen Mittelglied erlauben den Schluss von der ersten Voraussetzung auf die letzte Folge.',
    '((A → B) ∧ (B → C)) → (A → C) = 1', '111',
    'Ein Vielfaches von 8 ist durch 4 teilbar. Jede durch 4 teilbare Zahl ist gerade. Damit folgt aus der Teilbarkeit durch 8 die Teilbarkeit durch 2.')

_forms = _group('forms', 'Normalformen',
    'Ein Literal ist eine Variable oder ihre Negation. Normalformen ordnen solche Literale in UND- und ODER-Gruppen an. Dadurch lassen sich Terme aus einer Wahrheitstabelle gewinnen.',
    'A ∧ (B ∨ C) = (A ∧ B) ∨ (A ∧ C)', '101',
    'Links stehen zwei durch UND verbundene Klauseln, nämlich A und B ∨ C. Rechts stehen zwei durch ODER verbundene Produkte. Beide Seiten beschreiben dieselbe Funktion.')
_entry(_forms, 'minterm', 'Minterm',
    'Ein Minterm ist ein UND aller betrachteten Variablen, jede genau einmal direkt oder negiert. Er ist in genau einer Tabellenzeile wahr.',
    'A ∧ ¬B ∧ C', '101',
    'Die Zeile 1, 0, 1 benötigt A und C direkt. B wird negiert, damit diese Stelle bei B = 0 den Wert 1 liefert.')
_entry(_forms, 'maxterm', 'Maxterm',
    'Ein Maxterm ist ein ODER aller betrachteten Variablen, jede genau einmal direkt oder negiert. Er ist in genau einer Tabellenzeile falsch.',
    '¬A ∨ B ∨ ¬C', '101',
    'In der Zeile 1, 0, 1 werden alle drei Literale null. Beim Maxterm wird eine Variable für den Tabellenwert 1 negiert.')
_entry(_forms, 'dnf', 'Disjunktive Normalform (DNF)',
    'Eine DNF ist ein ODER aus UND-Termen von Literalen. Ein einzelnes Literal darf dabei schon einen ganzen Term bilden.',
    'A ∨ (B ∧ ¬C)', '010',
    'A ist falsch. Der zweite Term ist wahr, weil B wahr und C falsch ist. Für das äußere ODER genügt dieser eine wahre Term.')
_entry(_forms, 'cnf', 'Konjunktive Normalform (KNF)',
    'Eine KNF ist ein UND aus ODER-Klauseln von Literalen. Jede Klausel muss mindestens ein wahres Literal enthalten, damit das Ergebnis wahr ist.',
    '(A ∨ B) ∧ (A ∨ ¬C)', '010',
    'Die erste Klausel ist wegen B wahr, die zweite wegen ¬C. Das Distributivgesetz führt zurück zur benachbarten DNF A ∨ (B ∧ ¬C).')
_entry(_forms, 'kdnf', 'Kanonische DNF',
    'Die kanonische DNF verknüpft die Minterme aller Zeilen mit Ausgang 1 durch ODER. Jeder Minterm enthält alle Eingangsvariablen.',
    'A → B = (¬A ∧ ¬B) ∨ (¬A ∧ B) ∨ (A ∧ B)', '00',
    'Die Implikation ist für 00, 01 und 11 wahr. Jede dieser Zeilen liefert einen Minterm. Bei 00 ist der erste Minterm wahr.')
_entry(_forms, 'kcnf', 'Kanonische KNF',
    'Die kanonische KNF verknüpft die Maxterme aller Zeilen mit Ausgang 0 durch UND. Jeder Maxterm enthält alle Eingangsvariablen.',
    'A ⊕ B = (A ∨ B) ∧ (¬A ∨ ¬B)', '11',
    'XOR ist für 00 und 11 falsch. Die erste Klausel schließt 00 aus und die zweite 11. Die beiden übrigen Zeilen erfüllen beide Klauseln.')

_circuit = _group('circuits', 'Schaltalgebra',
    'In der Schaltalgebra stehen 0 und 1 für zwei Signalzustände. Eine kombinatorische Schaltung liefert den Ausgang allein aus den gegenwärtigen Eingängen.',
    '(A ∨ B) ∧ ¬C', '100',
    'A und B sind zwei Taster, C ist eine Sperre. Ein gedrückter Taster genügt, solange die Sperre inaktiv ist. Setze C auf 1 und beobachte den Ausgang.')
_entry(_circuit, 'nand_only', 'UND nur mit NAND',
    'Ein NAND-Gatter mit zwei gleichen Eingängen wirkt als Inverter. Ein zweites NAND kann daher die Negation des ersten aufheben.',
    '(A ↑ B) ↑ (A ↑ B) = A ∧ B', '11',
    'Das erste NAND liefert 0. Sein Ausgang geht auf beide Eingänge des zweiten NAND. Dieses gibt 1 aus. Das Zeichen ↑ bedeutet NAND.')
_entry(_circuit, 'nor_only', 'ODER nur mit NOR',
    'Ein NOR-Gatter mit zwei gleichen Eingängen negiert das Eingangssignal. Zwei NOR-Gatter können so ein ODER bilden.',
    '(A ↓ B) ↓ (A ↓ B) = A ∨ B', '10',
    'Das erste NOR liefert 0. Wenn beide Eingänge des zweiten NOR diese 0 übernehmen, entsteht 1. Das Zeichen ↓ bedeutet NOR.')
_entry(_circuit, 'half', 'Halbaddierer',
    'Ein Halbaddierer addiert zwei einzelne Bits ohne eingehenden Übertrag. Das Summenbit ist XOR, der Übertrag ist UND.',
    'A ⊕ B', '11',
    'Die Summe 1 + 1 ergibt binär 10. Das niedrige Bit ist 0 und der Übertrag ist 1. Die Wahrheitstabelle zeigt beide Ausgänge.')
_entry(_circuit, 'full', 'Volladdierer',
    'Ein Volladdierer verrechnet A und B mit einem eingehenden Übertrag C. Das Summenbit ist die Parität der drei Eingänge.',
    '(A ⊕ B) ⊕ C', '111',
    'Drei Einsen ergeben binär 11. Summenbit und ausgehender Übertrag sind beide 1. Der Übertrag wird bereits bei zwei gesetzten Eingängen wahr.')
_entry(_circuit, 'mux', '2-zu-1-Multiplexer',
    'Ein Multiplexer wählt einen von zwei Dateneingängen aus. C = 0 schaltet A durch, C = 1 schaltet B durch.',
    '(¬C ∧ A) ∨ (C ∧ B)', '101',
    'Das Steuersignal C ist 1. Der Pfad von A ist gesperrt. Der Ausgang übernimmt den Wert 0 von B. Wechsle C auf 0, um A zu wählen.')
_entry(_circuit, 'majority', 'Mehrheitsfunktion',
    'Die Mehrheitsfunktion für drei Eingänge ist wahr, wenn mindestens zwei der drei Signale wahr sind.',
    '(A ∧ B) ∨ (A ∧ C) ∨ (B ∧ C)', '101',
    'A und C bilden ein wahres Paar. Damit genügt der mittlere Term. Genau diese Funktion liefert das Übertragsbit eines Volladdierers.')

BRANCHES = {key: tuple(children) for key, children in BRANCHES.items()}
CATALOG = tuple((PAGES[k].name, tuple(PAGES[c] for c in children))
                for k, children in BRANCHES.items())
CARRY = {'bool_half': 'A ∧ B', 'bool_full': '(A ∧ B) ∨ (C ∧ (A ⊕ B))'}


def boolean_overview_html(dark, web=True):
    return reference_table_html('Boolesche Algebra', CATALOG, lambda p: (p.rule, tex(p.rule)),
                                dark, web, kind='boolean_algebra')


def _formula(plain, mathjax, display=True):
    if not mathjax:
        return escape(plain)
    if display:
        return r'\[' + escape(tex(plain)) + r'\]'
    return r'\(' + escape(plain.translate(_TEX)) + r'\)'


def interactive_table(cols, rows, names, start, outputs, mathjax):
    """Eingangscode und sichtbare Spalten getrennt halten, etwa für Zeilennummern."""
    head = ''.join('<th scope="col">'+escape(label)+'</th>' for label in cols)
    items = ['<h2>Wahrheitstabelle</h2>']
    if mathjax and names:
        items.append(f'<section id="logic-demo" class="mathjax_ignore" data-start="{start}" '
                     f'data-names="{names}" data-outputs="{outputs}" hidden>'
                     '<p>Ändere die Eingänge. Die markierte Zeile zeigt die zugehörigen Werte.</p>'
                     '<div class="switches"></div><output aria-live="polite"></output>'
                     '<button id="logic-reset" type="button">Beispiel zurücksetzen</button></section>')
    items.append('<div class="scroll"><table id="truth" cellspacing="0" cellpadding="6">'
                 '<thead><tr>'+head+'</tr></thead><tbody>')
    for values, numbers in rows:
        code = ''.join(map(str, values))
        active = code == start
        cells = ''.join(f'<td>{x}</td>' for x in numbers)
        attr = ' class="selected" aria-current="true"' if active else ''
        items.append(f'<tr data-input="{code}"{attr}>{cells}</tr>')
    items.append('</tbody></table></div>')
    return ''.join(items)


def _truth_table(key, p, mathjax):
    rows = p.rows
    cols = list(p.names) + list(rows[0][1])
    if key in CARRY:
        cols.extend(('Summe', 'Übertrag'))
    elif len(p.sides) == 2:
        cols.extend(('Links', 'Rechts'))
    else:
        cols.append('Ausgang')
    data = []
    for values, steps, result in rows:
        numbers = (*values, *steps.values(), *result)
        if key in CARRY:
            carry = evaluate(parse(CARRY[key]), dict(zip(p.names, values)), {})
            numbers += (carry,)
        data.append((values, numbers))
    outputs = 2 if key in CARRY else len(p.sides)
    items = [interactive_table(cols, data, p.names, p.values, outputs, mathjax)]
    if len(p.sides) == 2:
        items.append('<p>Die letzten beiden Spalten zeigen die linke und die rechte Seite der '
                     'Gleichung. Sie stimmen bei jeder Belegung überein.</p>')
    if key in CARRY:
        items.append('<p>Das Summenbit S hat den Stellenwert 1 und der Übertrag K den Stellenwert 2.</p>')
    return ''.join(items)


def boolean_body(key, mathjax=False):
    p = PAGES[key]
    formulas = []
    items = ['<h2>Definition</h2>', '<p>'+escape(p.meaning)+'</p>',
             '<h2>Mathematische Formel</h2>']

    def equation(label, expr):
        formulas.append((label, tex(expr)))
        items.append('<div class="equation" align="center">'+_formula(expr, mathjax)+'</div>')

    equation('Formel', 'S = '+p.rule if key in CARRY else p.rule)
    if key in CARRY:
        equation('Übertrag', 'K = '+CARRY[key])
        items.append('<p>S ist das Summenbit. K ist der ausgehende Übertrag.</p>')
    items.extend(['<h2>Beispiel</h2>', '<p>'+escape(p.context)+'</p>'])
    equation('Beispiel', 'S = '+p.example if key in CARRY else p.example)
    if key in CARRY:
        carry = CARRY[key].translate(str.maketrans(p.names,p.values))
        result = evaluate(parse(CARRY[key]), dict(zip(p.names, map(int, p.values))), {})
        equation('Übertrag im Beispiel', 'K = '+carry+f' = {result}')
    items.append('<p class="note">'+escape(p.note)+'</p>')
    items.append(_truth_table(key, p, mathjax))
    if key in BRANCHES:
        items.append('<h2>Themen dieser Gruppe</h2><div class="scroll">'
                     '<table cellspacing="0" cellpadding="6"><tr><th>Thema</th><th>Formel</th></tr>')
        for child in BRANCHES[key]:
            entry = PAGES[child]
            items.append('<tr><td>'+escape(entry.name)+'</td><td>'+
                         _formula(entry.rule, mathjax, False)+'</td></tr>')
        items.append('</table></div>')
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for label, source in formulas:
            items.append('<p>'+label+'</p><pre><code>'+escape(source)+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def boolean_html(key, dark, web=True):
    p = PAGES[key]
    return lesson_html(p.name, bool(p.names), lambda use_tex: boolean_body(key, use_tex), dark, web)


def lesson_html(name, interactive, render_body, dark, web=True, *, demo='boolean_examples.js'):
    """Gemeinsame Darstellung für Boolesche Algebra und Wahrheitstabellen."""
    title = escape(name)
    scripts = mathjax_head() if web else ''
    if scripts and interactive:
        scripts += f"<script defer src='../{demo}'></script>"
    body = render_body(bool(scripts))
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
#logic-demo {{ background:{panel}; padding:10px 14px; margin-bottom:12px; border-radius:6px; }}
#logic-demo[hidden] {{ display:none; }}
#logic-demo .switches {{ display:flex; flex-wrap:wrap; gap:9px; }}
#logic-demo button {{ cursor:pointer; padding:7px 13px; font:inherit; border-radius:5px;
                     color:{fg}; background:{bg}; border:1px solid {line}; }}
#logic-demo button:focus, #logic-demo button:hover {{ outline:2px solid {accent}; }}
#logic-demo button[aria-pressed=true] {{ color:{bg}; background:{blue}; font-weight:bold; }}
#logic-demo output {{ display:block; font-weight:bold; color:{accent}; margin:12px 0; }}
#logic-reset {{ font-size:14px !important; }}
#truth td {{ text-align:center; font-variant-numeric:tabular-nums; }}
#truth tr.selected td {{ color:{bg}; background:{accent}; font-weight:bold; }}
#truth th {{ font-size:15px; }}
table {{ border-collapse:collapse; width:100%; }}
th,td {{ text-align:center; border:1px solid {line}; padding:7px 10px; white-space:nowrap; }}
th {{ background:{panel}; }}
td:first-child {{ text-align:left; }}
details {{ margin:1em 0; padding:9px; border-top:1px solid {line}; }}
summary {{ cursor:pointer; color:{accent}; }}
pre {{ padding:10px; background:{panel}; white-space:pre-wrap; overflow-wrap:anywhere; user-select:all; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head>
<body><main><h1>{title}</h1>{body}</main></body></html>"""
