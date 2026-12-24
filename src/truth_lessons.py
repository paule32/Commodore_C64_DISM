"""Stage 837 – Wahrheitstabellen mit Zeilenindex und kanonischen Normalformen."""
from html import escape
from typing import NamedTuple

from boolean_lessons import interactive_table, lesson_html, tex
from truth_tables_fact import TABLE_GROUPS, TruthTable, logic_formula, truth_tables_html

ROOT = 'truth_tables'

THREE = (
    ('Drei Eingänge und Parität', (
        TruthTable('UND mit drei Eingängen', 'A ∧ B ∧ C', lambda a,b,c: a and b and c,
                   'Der Ausgang ist genau dann 1, wenn alle drei Bedingungen erfüllt sind.',
                   (1,1,0), 'Karte A und PIN B sind gültig. Ohne Freigabe C bleibt die Tür zu.'),
        TruthTable('ODER mit drei Eingängen', 'A ∨ B ∨ C', lambda a,b,c: a or b or c,
                   'Eine einzige 1 genügt. Weitere Einsen ändern das Ergebnis nicht.',
                   (0,1,0), 'Nur Melder B spricht an. Der gemeinsame Alarm ertönt.'),
        TruthTable('NAND mit drei Eingängen', '¬(A ∧ B ∧ C)', lambda a,b,c: not (a and b and c),
                   'Die Verneinung bezieht sich auf das gesamte UND. Mindestens eine Null ergibt 1.',
                   (1,0,1), 'Die Prüfungen A und C sind bestanden. Weil B noch fehlt, bleibt die Warnung aktiv.'),
        TruthTable('NOR mit drei Eingängen', '¬(A ∨ B ∨ C)', lambda a,b,c: not (a or b or c),
                   'Der Ausgang ist nur dann 1, wenn alle Eingänge 0 sind.',
                   (0,0,0), 'Keines der drei Geräte ist beschäftigt. Die Anzeige meldet „frei“.'),
        TruthTable('Ungerade Parität', 'A ⊕ B ⊕ C', lambda a,b,c: (a+b+c) % 2,
                   'Das verkettete XOR erkennt eine ungerade Anzahl von Einsen. Das können eine oder drei sein.',
                   (1,1,1), 'Die ersten beiden Einsen ergeben im XOR eine Null. Die dritte Eins schaltet das Ergebnis wieder auf 1.'),
        TruthTable('Gerade Parität', '¬(A ⊕ B ⊕ C)', lambda a,b,c: (a+b+c) % 2 == 0,
                   'Die Prüfung liefert 1 bei null oder zwei Einsen. Sie kehrt das Ergebnis des verketteten XOR um.',
                   (1,0,1), 'Ein Datenwort mit gerader Parität wird geprüft. Die beiden Einsen erfüllen die Prüfbedingung.'),
    )),
    ('Anzahl und Vergleich', (
        TruthTable('Genau eine Eins', '(A ∧ ¬B ∧ ¬C) ∨ (¬A ∧ B ∧ ¬C) ∨ (¬A ∧ ¬B ∧ C)',
                   lambda a,b,c: a+b+c == 1,
                   'Genau ein Eingang muss 1 sein. Anders als beim dreifachen XOR scheidet 111 aus.',
                   (0,1,0), 'An einem Wahlschalter ist nur Position B aktiv. Die Auswahl ist eindeutig.'),
        TruthTable('Genau zwei Einsen', '(A ∧ B ∧ ¬C) ∨ (A ∧ ¬B ∧ C) ∨ (¬A ∧ B ∧ C)',
                   lambda a,b,c: a+b+c == 2,
                   'Jeder der drei Terme legt eine andere Position für die einzige Null fest.',
                   (1,0,1), 'Auf den Plätzen A und C sitzen Gäste. Nur Platz B ist noch frei.'),
        TruthTable('Höchstens eine Eins', '¬((A ∧ B) ∨ (A ∧ C) ∨ (B ∧ C))',
                   lambda a,b,c: a+b+c <= 1,
                   'Kein Paar darf gleichzeitig aktiv sein. Die Belegung 000 ist ebenfalls erlaubt.',
                   (1,1,0), 'Zwei Geräte treiben gleichzeitig dieselbe Leitung. Die Bedingung für einen konfliktfreien Betrieb ist verletzt.'),
        TruthTable('Mehrheit von drei', '(A ∧ B) ∨ (A ∧ C) ∨ (B ∧ C)', lambda a,b,c: a+b+c >= 2,
                   'Mindestens zwei von drei Stimmen müssen positiv sein. Ein einziges aktives Paar genügt.',
                   (0,1,1), 'B und C stimmen zu. Damit ist der Antrag trotz der Gegenstimme A angenommen.'),
        TruthTable('Alle gleich', '(A ↔ B) ∧ (B ↔ C)', lambda a,b,c: a == b == c,
                   'Sind A und B gleich und stimmen B und C überein, dann haben alle drei denselben Wert.',
                   (0,0,0), 'Drei Sensoren melden „aus“. Auch drei Nullen bedeuten Übereinstimmung.'),
        TruthTable('Mindestens eine Abweichung', '(A ⊕ B) ∨ (B ⊕ C)', lambda a,b,c: not (a == b == c),
                   'Eine Abweichung zwischen zwei benachbarten Werten genügt, um die Gleichheit aller drei zu widerlegen.',
                   (1,0,1), 'Zwei gespeicherte Kopien A und C stimmen überein. Weil Kopie B abweicht, meldet die Prüfung einen Unterschied.'),
    )),
    ('Auswahl und Arithmetik', (
        TruthTable('2-zu-1-Multiplexer', '(¬C ∧ A) ∨ (C ∧ B)', lambda a,b,c: b if c else a,
                   'Das Auswahlbit C leitet bei 0 den Wert A und bei 1 den Wert B an den Ausgang weiter.',
                   (0,1,1), 'A liefert 0, B liefert 1. C wählt den zweiten Kanal, daher erscheint die 1 am Ausgang.'),
        TruthTable('Freigabe mit Sperre', '(A ∨ B) ∧ ¬C', lambda a,b,c: (a or b) and not c,
                   'A oder B kann die Ausgabe anfordern. Eine aktive Sperre C hat Vorrang vor beiden Anforderungen.',
                   (1,0,1), 'Taster A fordert den Start an. Die aktive Sperre C verhindert den Start.'),
        TruthTable('Volladdierer – Summe', 'A ⊕ B ⊕ C', lambda a,b,c: (a+b+c) % 2,
                   'Das Summenbit ist die Einerstelle der Summe von A, B und dem eingehenden Übertrag C.',
                   (1,1,0), 'Zwei Einsen ergeben binär 10. Das Summenbit ist 0 und die nächste Stelle erhält einen Übertrag.'),
        TruthTable('Volladdierer – Übertrag', '(A ∧ B) ∨ (C ∧ (A ⊕ B))', lambda a,b,c: (a+b+c)//2,
                   'Der ausgehende Übertrag ist 1, sobald die Summe von A, B und dem eingehenden Übertrag C mindestens 2 beträgt.',
                   (0,1,1), 'B und der eingehende Übertrag liefern je eine Eins. Die Summe ist binär 10, also wird 1 übertragen.'),
        TruthTable('Vollsubtrahierer – Differenz', 'A ⊕ B ⊕ C', lambda a,b,c: (a-b-c) % 2,
                   'Von A werden B und das eingehende Entleihbit C abgezogen. Das Differenzbit ist der Rest modulo 2.',
                   (1,1,1), 'Nach dem ersten Abzug bleibt 0. Für den zweiten Abzug wird eine Zwei entliehen. Davon bleibt 1 übrig.'),
        TruthTable('Vollsubtrahierer – Entleihbit', '(¬A ∧ B) ∨ (¬(A ⊕ B) ∧ C)', lambda a,b,c: a < b+c,
                   'Ist A kleiner als die Summe aus B und dem eingehenden Entleihbit C, muss von der nächsten Stelle eine Zwei entliehen werden.',
                   (0,1,1), 'Von 0 sind zwei Einsen abzuziehen. Die entliehene Zwei reicht genau aus. Das Differenzbit ist 0, das Entleihbit 1.'),
    )),
)

GROUPS = TABLE_GROUPS + THREE
# Stabile Schlüssel unabhängig von Umlauten und den sichtbaren Beschriftungen.
TOPICS = (
    ('basic', 'and or not identity',
     'Eine Wahrheitstabelle führt jede mögliche Eingabe genau einmal auf. Bei n Eingängen gibt es 2ⁿ Zeilen. UND, ODER und NICHT verknüpfen oder ändern die Eingaben, die Identität gibt den Eingang unverändert aus.'),
    ('gates', 'xor xnor nand nor',
     'Die Folge der Ausgänge von oben nach unten heißt Wahrheitsvektor. Bei komplementären Funktionen wie XOR und XNOR sind alle Stellen vertauscht.'),
    ('implications', 'implies reverse only_a only_b',
     'Eine Implikation schließt genau eine Belegung aus. Die Funktion „A ohne B“ erkennt gerade das Gegenbeispiel zur Implikation von A nach B.'),
    ('projections', 'project_a project_b not_a not_b false true',
     'Eine Projektion übernimmt einen ausgewählten Eingang. Eine Konstante ignoriert alle Eingänge. Gleiche Ausgänge nach dem Umschalten eines Bits zeigen, wann dieses Bit keinen Einfluss hat.'),
    ('three', 'and3 or3 nand3 nor3 odd even',
     'Bei drei Eingängen läuft die Tabelle von 000 bis 111. Bei jeder Zeile wechselt C, nach je zwei Zeilen B und nach je vier Zeilen A. Die Parität unterscheidet gerade und ungerade Anzahlen von Einsen.'),
    ('compare', 'one two at_most_one majority equal different',
     'Für diese Funktionen zählt nur die Anzahl der Einsen. Eine Vertauschung der Eingänge lässt den Ausgang unverändert. So lassen sich etwa Einstimmigkeit und Mehrheit unterscheiden.'),
    ('circuits', 'mux enable sum carry difference borrow',
     'Eine Schaltung kann Daten auswählen oder eine Binärstelle berechnen. Beim Multiplexer wählt C den Kanal. Beim Addieren und Subtrahieren kommt C von der vorherigen Stelle.'),
)


class Page(NamedTuple):
    name: str
    meaning: str
    table: TruthTable

    @property
    def rule(self):
        return 'Y = ' + self.table.expression

    @property
    def example(self):
        return self.table.calculation


PAGES, BRANCHES = {}, {}
for (title, tables), (slug, keys, intro) in zip(GROUPS, TOPICS, strict=True):
    group = 'truth_' + slug
    PAGES[group] = Page(title, intro, tables[0])
    BRANCHES[group] = tuple('truth_' + word for word in keys.split())
    for key, table in zip(BRANCHES[group], tables, strict=True):
        PAGES[key] = Page(table.name, table.meaning, table)


def truth_overview_html(dark, web=True):
    return truth_tables_html(dark, web, groups=GROUPS)


def normal_form(table, target):
    """Kanonische DNF aus den Einszeilen bzw. KNF aus den Nullzeilen."""
    inner, outer = (' ∧ ', ' ∨ ') if target else (' ∨ ', ' ∧ ')
    terms = []
    for row in table.rows:
        if row[-1] == target:
            literals = [name if bit == target else '¬'+name for name, bit in zip('ABC', row[:-1])]
            terms.append('(' + inner.join(literals) + ')')
    return outer.join(terms) or str(1-target)


def _normal_tex(term, target):
    """Lange Normalformen termweise umbrechen, damit sie auch ins schmale Dock passen."""
    joiner = ' ∨ ' if target else ' ∧ '
    if len(term) <= 27:
        return tex(term)
    return (r'\begin{aligned}&' + (r'\\&{}' + tex(joiner)).join(
        tex(part) for part in term.split(joiner)) + r'\end{aligned}')


def _table(key, table, mathjax):
    names = 'ABC'[:len(table.inputs)]
    start = ''.join(map(str, table.inputs))
    labels = ['Nr.', *names]
    outputs = [table]
    if key in ('truth_sum', 'truth_carry'):
        labels.extend(['Summe', 'Übertrag'])
        outputs = [PAGES[k].table for k in ('truth_sum', 'truth_carry')]
    elif key in ('truth_difference', 'truth_borrow'):
        labels.extend(['Differenz', 'Entleihbit'])
        outputs = [PAGES[k].table for k in ('truth_difference', 'truth_borrow')]
    else:
        labels.append('Y')
    data = []
    for i, row in enumerate(table.rows):
        bits = row[:-1]
        values = tuple(int(t.evaluate(*bits)) for t in outputs)
        data.append((bits, (i, *bits, *values)))
    return interactive_table(labels, data, names, start, len(outputs), mathjax)


def truth_body(key, mathjax=False):
    p = PAGES[key]
    t = p.table
    n = len(t.inputs)
    code = ''.join(map(str, t.inputs))
    index = int(code, 2)
    formulas = []
    items = ['<h2>Definition</h2><p>'+escape(p.meaning)+'</p>']

    def equation(label, plain, source=None):
        source = source or tex(plain)
        formulas.append((label, source))
        content = r'\[' + escape(source) + r'\]' if mathjax else escape(plain)
        items.append('<div class="equation" align="center">'+content+'</div>')

    if key in BRANCHES:
        items.append('<h2>Funktionen im Vergleich</h2><p>Die letzte Spalte zeigt alle Ausgänge '
                     'in aufsteigender Reihenfolge der Eingaben, beginnend mit lauter Nullen.</p>'
                     '<div class="scroll"><table cellspacing="0" cellpadding="6">'
                     '<tr><th>Funktion</th><th>Formel</th><th>Wahrheitsvektor</th></tr>')
        for child in BRANCHES[key]:
            q = PAGES[child]
            vector = ''.join(str(row[-1]) for row in q.table.rows)
            items.append('<tr><td>'+escape(q.name)+'</td><td>'+logic_formula(q.rule, mathjax)
                         +'</td><td>'+vector+'</td></tr>')
        items.append('</table></div><h2>'+escape(t.name)+'</h2><p>'+escape(t.meaning)+'</p>')

    items.append('<h2>Mathematische Formel</h2>')
    equation('Formel', p.rule)
    addition = key in ('truth_sum', 'truth_carry')
    subtraction = key in ('truth_difference', 'truth_borrow')
    if addition or subtraction:
        if addition:
            eq = 'A + B + C = S + 2K'
            note = 'S bezeichnet das Summenbit, K den ausgehenden Übertrag.'
            y = 'S' if key == 'truth_sum' else 'K'
            value = sum(t.inputs)
        else:
            eq = 'A − B − C = D − 2E'
            note = 'D bezeichnet das Differenzbit, E das ausgehende Entleihbit.'
            y = 'D' if key == 'truth_difference' else 'E'
            value = t.inputs[0] - sum(t.inputs[1:])
        items.append(f'<p>{note} Hier gilt Y = {y}.</p>')
        equation('Stellenwert', eq, eq.replace('−', '-'))

    items.append('<h2>Beispiel</h2><p>'+escape(t.example)+'</p>')
    equation('Einsetzen', p.example)
    if addition or subtraction:
        symbol = ' + ' if addition else ' − '
        check = symbol.join(map(str, t.inputs))+' = '+str(value % 2)+symbol+'2 · '+str(abs(value//2))
        equation('Probe', check, check.replace('−', '-').replace('·', r'\cdot '))
    items.append(f'<p class="note">Die Tabelle hat {2**n} Zeilen. Die Nummerierung beginnt bei 0. '
                 f'Die Eingabe {code} entspricht der Zeile mit der Nummer {index}.</p>')
    items.append(_table(key, t, mathjax))
    if key not in BRANCHES:
        if mathjax:
            items.append('<details><summary>Normalformen aus der Tabelle ablesen</summary>')
        else:
            items.append('<h2>Normalformen aus der Tabelle ablesen</h2>')
        for target, label, explanation in (
                (1, 'Disjunktive Normalform (DNF)', 'Für jede Einszeile bilde einen UND-Term. '
                 'Verneine darin die Eingänge mit Wert 0. Verbinde die Terme mit ODER.'),
                (0, 'Konjunktive Normalform (KNF)', 'Für jede Nullzeile bilde einen ODER-Term. '
                 'Verneine darin die Eingänge mit Wert 1. Verbinde die Terme mit UND.')):
            numbers = [str(i) for i, row in enumerate(t.rows) if row[-1] == target]
            if not numbers:
                explanation = ('Ohne Einszeilen ist die leere Disjunktion falsch.' if target
                               else 'Ohne Nullzeilen ist die leere Konjunktion wahr.')
            rows = ', '.join(numbers) or 'keine'
            items.append(f'<h3>{label}</h3><p>{explanation}</p><p>Zeilennummern für Y = {target} · {rows}</p>')
            term = normal_form(t, target)
            equation(label, term, _normal_tex(term, target))
        if mathjax:
            items.append('</details>')
    if mathjax:
        items.append('<details><summary>TeX für MathJax anzeigen</summary>')
        for label, source in formulas:
            items.append('<p>'+label+'</p><pre><code>'+escape(source)+'</code></pre>')
        items.append('</details>')
    return ''.join(items)


def truth_html(key, dark, web=True):
    return lesson_html(PAGES[key].name, True, lambda use_tex: truth_body(key, use_tex), dark, web)
