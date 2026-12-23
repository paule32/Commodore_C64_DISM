"""Stage 810: Hierarchie des Fakten-Tabs, unabhängig von Qt.

Ein Knoten kann zugleich einen Fachseiten-Schlüssel und Kinder besitzen.
Alle Schlüssel vorhandener Seiten bleiben unverändert.
"""
from typing import NamedTuple
from html import escape

from agent_0002_mathjax import WEB_SCROLLBAR_CSS
from radix_facts import (BRANCHES as RADIX_BRANCHES, PAGES as RADIX_PAGES,
                         SUBTOPICS as RADIX_SUBTOPICS,
                         radix_body, radix_html)
from set_facts import (BRANCHES as SET_BRANCHES, PAGES as SET_PAGES,
                       ROOT as SET_ROOT, NUMBER_TOPICS, sets_body, sets_html)
from distributive_facts import (BRANCHES as DIST_BRANCHES, PAGES as DIST_PAGES,
                                ROOT as DIST_ROOT, distributive_body, distributive_html)
from associative_multiplication_facts import (
    BRANCHES as MUL_BRANCHES, PAGES as MUL_PAGES, ROOT as MUL_ROOT,
    multiplication_body, multiplication_html)
from associative_addition_facts import (BRANCHES as ADD_BRANCHES, PAGES as ADD_PAGES,
                                        ROOT as ADD_ROOT, addition_body, addition_html)
from commutative_facts import (BRANCHES as COMM_BRANCHES, PAGES as COMM_PAGES,
                               ROOT as COMM_ROOT, commutative_body, commutative_html)
from root_facts import (BRANCHES as RADICAL_BRANCHES, PAGES as RADICAL_PAGES,
                        ROOT as RADICAL_ROOT, root_body, root_html)
from power_facts import (BRANCHES as POWER_BRANCHES, PAGES as POWER_PAGES,
                         ROOT as POWER_ROOT, power_body, power_html)
from interest_facts import (BRANCHES as INTEREST_BRANCHES, PAGES as INTEREST_PAGES,
                            interest_body, interest_html)
from probability_facts import (BRANCHES as PROB_BRANCHES, PAGES as PROB_PAGES,
                               ROOT as PROB_ROOT, probability_body, probability_html)
from matrix_types_fact import TYPES as MATRIX_TYPE_PAGES, type_body, type_html
from matrix_operations import MATRIX_ITEMS, MATRIX_TITLES, OVERVIEW as MATRIX_OVERVIEW, matrix_body, matrix_html
from vector_facts import VECTOR_BRANCHES, VECTOR_TITLES, vector_body, vector_html
from harmonic_matrix_fact import harmonic_matrix_body, harmonic_matrix_html


class FactNode(NamedTuple):
    title: str
    key: str = ''
    children: tuple = ()


def leaf(title, key):
    return FactNode(title, key)


def group(title, *children, key=''):
    return FactNode(title, key, children)


# Diese Seiten waren in Stage 809 nicht vorhanden.
# Stage 811: Die harmonische Matrix erhält eine eigene MathJax-Fachseite.
NEW_FACT_PAGES = {
    'arabic_numerals': (
        'Arabische Zahlen',
        '<p>Das heute gebräuchliche dezimale Stellenwertsystem verwendet die '
        'zehn Ziffern 0, 1, 2, 3, 4, 5, 6, 7, 8 und 9. Der Wert einer Ziffer '
        'hängt von ihrer Position ab.</p>'
        '<p><b>Beispiel:</b> 2026 = 2 · 1000 + 0 · 100 + 2 · 10 + 6 · 1.</p>'),
    **{key: (page.title, radix_body(key)) for key, page in RADIX_PAGES.items()},
    **{key: (page.title, sets_body(key)) for key, page in SET_PAGES.items()},
    **{key: (page.title, distributive_body(key)) for key, page in DIST_PAGES.items()},
    **{key: (page.title, multiplication_body(key)) for key, page in MUL_PAGES.items()},
    **{key: (page.title, addition_body(key)) for key, page in ADD_PAGES.items()},
    **{key: (page.title, commutative_body(key)) for key, page in COMM_PAGES.items()},
    **{key: (page.title, root_body(key)) for key, page in RADICAL_PAGES.items()},
    **{key: (page.title, power_body(key)) for key, page in POWER_PAGES.items()},
    **{key: (page.title, interest_body(key)) for key, page in INTEREST_PAGES.items()},
    **{key: (page.title, probability_body(key)) for key, page in PROB_PAGES.items()},
    **{key: (page.title, type_body(key)) for key, page in MATRIX_TYPE_PAGES.items()},
    **{key: (title, matrix_body(key)) for key, title in MATRIX_TITLES.items()},
    **{key: (title, vector_body(key)) for key, title in VECTOR_TITLES.items()},
    'harmonic_matrix': (
        'Harmonische Matrix',
        harmonic_matrix_body(False)),
}


def new_fact_html(key, dark, web=True):
    if key in RADIX_PAGES:
        return radix_html(key, dark, web)
    if key in SET_PAGES:
        return sets_html(key, dark, web)
    if key in DIST_PAGES:
        return distributive_html(key, dark, web)
    if key in MUL_PAGES:
        return multiplication_html(key, dark, web)
    if key in ADD_PAGES:
        return addition_html(key, dark, web)
    if key in COMM_PAGES:
        return commutative_html(key, dark, web)
    if key in RADICAL_PAGES:
        return root_html(key, dark, web)
    if key in POWER_PAGES:
        return power_html(key, dark, web)
    if key in INTEREST_PAGES:
        return interest_html(key, dark, web)
    if key in PROB_PAGES:
        return probability_html(key, dark, web)
    if key in MATRIX_TYPE_PAGES:
        return type_html(key, dark, web)
    if key in MATRIX_TITLES:
        return matrix_html(key, dark, web)
    if key in VECTOR_TITLES:
        return vector_html(key, dark, web)
    if key == 'harmonic_matrix':
        return harmonic_matrix_html(dark, web)
    title, body = NEW_FACT_PAGES[key]
    bg, fg, accent = ('#151e2b', '#f0f6fc', '#ff8585') if dark else (
        '#f8f6f1', '#181818', '#ad2222')
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<title>{escape(title)}</title><style>
html,body {{ background:{bg}; color:{fg}; }}
body {{ margin:16px; font:16px sans-serif; line-height:1.55; }}
h1 {{ color:{accent}; font-size:26px; }}
{WEB_SCROLLBAR_CSS if web else ''}
</style></head><body><h1>{escape(title)}</h1>{body}</body></html>"""


def build_knowledge_tree(area_facts, matrix_types):
    # Die bestehenden Reihenfolgen innerhalb der Flächen/Matrixarten werden
    # übernommen, außer den drei zusätzlichen Matrixarten, die hinter den
    # ausdrücklich gewünschten Einträgen erhalten bleiben.
    extras = ('matrix_identity', 'matrix_hermitian', 'matrix_skew_hermitian')
    matrix_nodes = []
    for key, title, _description, _example in matrix_types:
        if key in extras:
            continue
        matrix_nodes.append(leaf(title, key))
        if key == 'matrix_skew_symmetric':
            matrix_nodes.append(leaf('Harmonische Matrix', 'harmonic_matrix'))
    matrix_nodes.extend(leaf(title, key) for key, title, *_ in matrix_types
                        if key in extras)

    vector_branches = [
        group(title, *(leaf(entry.title, key) for key, entry in entries.items()),
              key=branch)
        for branch, (title, entries) in VECTOR_BRANCHES.items()
    ]

    # Die beiden interaktiven Übersichten erhalten Verfahrensseiten.
    existing_titles = {
        'number_arithmetic': 'Rechnen mit Zahlen-Systemen',
        'number_conversions': 'Umrechnung von Zahlen-Systemen',
    }
    def radix_node(key):
        if key in RADIX_SUBTOPICS:
            return group(RADIX_PAGES[key].title,
                         *(leaf(RADIX_PAGES[k].title, k) for k in RADIX_SUBTOPICS[key]),
                         key=key)
        return leaf(RADIX_PAGES[key].title, key)

    radix_branches = [
        group(existing_titles.get(branch) or RADIX_PAGES[branch].title,
              *(radix_node(key) for key in children), key=branch)
        for branch, children in RADIX_BRANCHES.items()
    ]

    set_branches = [
        group(SET_PAGES[branch].title,
              *(leaf(SET_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in SET_BRANCHES.items()
    ]

    distributive_branches = [
        group(DIST_PAGES[branch].title,
              *(leaf(DIST_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in DIST_BRANCHES.items()
    ]

    multiplication_branches = [
        group(MUL_PAGES[branch].title,
              *(leaf(MUL_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in MUL_BRANCHES.items()
    ]

    addition_branches = [
        group(ADD_PAGES[branch].title,
              *(leaf(ADD_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in ADD_BRANCHES.items()
    ]

    commutative_branches = [
        group(COMM_PAGES[branch].title,
              *(leaf(COMM_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in COMM_BRANCHES.items()
    ]

    radical_branches = [
        group(RADICAL_PAGES[branch].title,
              *(leaf(RADICAL_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in RADICAL_BRANCHES.items()
    ]

    power_branches = [
        group(POWER_PAGES[branch].title,
              *(leaf(POWER_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in POWER_BRANCHES.items()
    ]

    interest_branches = [
        group(INTEREST_PAGES[branch].title,
              *(leaf(INTEREST_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in INTEREST_BRANCHES.items()
    ]

    probability_branches = [
        group(PROB_PAGES[branch].title,
              *(leaf(PROB_PAGES[key].title, key) for key in children), key=branch)
        for branch, children in PROB_BRANCHES.items()
    ]

    return group('Grundwissen',
        group('Mathematik',
            leaf('SI-Präfixe', 'si_prefixes'),
            group('Algebra',
                leaf('arabische Zahlen', 'arabic_numerals'),
                leaf('römische Zahlen', 'roman_numerals'),
                leaf('Primzahlen', 'prime_numbers'),
                group('lustiges',
                    leaf('Wurzel und Eins', 'math_roots_ones'),
                    leaf('Potenzen und Eins', 'math_powers_ones'),
                    leaf('Alle mal Neun', 'math_times_nine'),
                    leaf('Neuner Reihe', 'math_nines'),
                    leaf('Amazing', 'math_amazing'),
                    leaf('88', 'math_magic_88'),
                    leaf('37', 'math_magic_37')),
                group('Rechengesetze',
                    leaf('Grundrechenarten', 'basic_arithmetic'),
                    leaf('Punkt-vor-Strich-Rechnung', 'order_of_operations'),
                    leaf('Vorzeichen Regeln', 'sign_rules'),
                    group('Teilbarkeit',
                        group('Brüche',
                            leaf('Brüche addieren', 'fraction_add'),
                            leaf('Brüche subtrahieren', 'fraction_subtract'),
                            leaf('Brüche multiplizieren', 'fraction_multiply'),
                            leaf('Brüche dividieren', 'fraction_divide'),
                            key='fraction_overview'),
                        key='divisibility_rules')),
                leaf('griechisches Alphabet', 'greek_alphabet'),
                group(PROB_PAGES[PROB_ROOT].title, *probability_branches, key=PROB_ROOT),
                group('Zinsrechnung', *interest_branches, key='interest_calculation'),
                group(POWER_PAGES[POWER_ROOT].title, *power_branches, key=POWER_ROOT),
                group(RADICAL_PAGES[RADICAL_ROOT].title, *radical_branches, key=RADICAL_ROOT),
                group(COMM_PAGES[COMM_ROOT].title, *commutative_branches, key=COMM_ROOT),
                group(ADD_PAGES[ADD_ROOT].title, *addition_branches, key=ADD_ROOT),
                group(MUL_PAGES[MUL_ROOT].title, *multiplication_branches, key=MUL_ROOT),
                group(DIST_PAGES[DIST_ROOT].title, *distributive_branches, key=DIST_ROOT),
                group(SET_PAGES[SET_ROOT].title, *set_branches,
                    group('Zahlen Bereiche',
                        *(leaf(SET_PAGES[key].title, key) for key in NUMBER_TOPICS),
                        key='number_sets'),
                    group('Zahlen Systeme', *radix_branches, key='number_systems'),
                    key=SET_ROOT)),
            group('Geometrie',
                group('Flächen', *(leaf(spec['title'], key)
                                   for key, spec in area_facts.items())),
                group('Volumen',
                    leaf('Würfel', 'volume_cube'),
                    leaf('Rechteck', 'volume_rectangular'),
                    leaf('Zylinder', 'volume_cylinder'),
                    leaf('Kugel', 'volume_sphere'),
                    leaf('Kugelschnitt', 'volume_hemisphere'),
                    leaf('Ellipse', 'volume_ellipsoid'),
                    leaf('Kegel', 'volume_cone'),
                    leaf('Kegelstumpf', 'volume_frustum'),
                    leaf('quadratische Pyramide', 'volume_square_pyramid'),
                    leaf('rechteckige Pyramide', 'volume_rectangular_pyramid'),
                    leaf('dreieckiges Prisma', 'volume_triangular_prism'))),
            group('Trigonometrie',
                leaf('rechtwinkliges Dreieck', 'trigonometry_right_triangle')),
            leaf('Symbole', 'math_symbols'),
            leaf('Konstanten', 'math_constants'),
            leaf('Formeln', 'math_formulas'),
            group('Matrizen',
                group('Arten von Matrizen', *matrix_nodes),
                group(MATRIX_TITLES[MATRIX_OVERVIEW],
                      *(leaf(title, key) for key, title in MATRIX_ITEMS),
                      key=MATRIX_OVERVIEW)),
            group('Vektoren', *vector_branches, key='vectors')),
        group('Informatik',
            leaf('binäre Präfixe', 'binary_prefixes'),
            leaf('Bitoperationen', 'bit_operations'),
            group('boolsche Algebra',
                leaf('Wahrheits-Tabellen', 'truth_tables'),
                key='boolean_algebra')),
        group('Technik',
            leaf('Logikgatter', 'logic_gates'),
            leaf('Flip-Flops', 'flipflops'),
            leaf('Schieberegister', 'shift_registers'),
            leaf('Zähler', 'counters'),
            leaf('Multiplexer', 'multiplexers'),
            leaf('Demultiplexer', 'demultiplexers'),
            leaf('EnCoder', 'encoders'),
            leaf('DeCoder', 'decoders'),
            leaf('Addierer', 'adders'),
            leaf('Subtrahierer', 'subtractors'),
            leaf('Multiplizierer', 'multipliers'),
            leaf('Dividierer', 'dividers'),
            leaf('Komparatoren', 'comparators'),
            leaf('ALU', 'alu'), leaf('FPU', 'fpu'),
            leaf('CPU', 'cpu'), leaf('GPU', 'gpu'), leaf('NPU', 'npu')),
        group('Physik',
            leaf('Einheiten', 'physical_units'),
            leaf('Größen', 'physical_quantities'),
            leaf('Konstanten', 'physical_constants'),
            leaf('Formeln', 'physical_formulas')),
        group('Allgemein',
            leaf('Cantor Diagonal Argument', 'cantor_diagonal_argument'),
            leaf('Pascal Dreieck', 'pascal_triangle'),
            leaf('Fibonacci Spirale', 'fibonacci_spiral')))
