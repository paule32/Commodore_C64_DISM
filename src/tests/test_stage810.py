"""Struktur- und Regressionstests ohne PyQt5."""
import ast
import re
import unittest
from pathlib import Path
from knowledge_tree import build_knowledge_tree, NEW_FACT_PAGES, new_fact_html

SOURCE = Path(__file__).with_name('d64_dism.py').read_text(encoding='utf-8')
# Unveränderte Lazy-Imports aus Stage 809 setzen einen neueren Parser voraus.
MODULE = ast.parse(re.sub(r'(?m)^(\s*)lazy (?=(?:from|import) )', r'\1', SOURCE))

def cls(name):
    return next(x for x in ast.walk(MODULE)
                if isinstance(x, ast.ClassDef) and x.name == name)

def attr(class_name, name):
    return next(x.value for x in cls(class_name).body
                if isinstance(x, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == name for t in x.targets))

AREA_FACTS = {
    ast.literal_eval(key): {'title': ast.literal_eval(next(
        kw.value for kw in val.keywords if kw.arg == 'title'))}
    for key, val in zip(attr('AreaFactWidget', 'FACTS').keys,
                        attr('AreaFactWidget', 'FACTS').values)
}
MATRIX_TYPES = ast.literal_eval(attr('BasicMathRulesFactWidget', 'MATRIX_TYPES'))

def walk(node, prefix=()):
    path = prefix + (node.title,)
    yield path, node
    for child in node.children:
        yield from walk(child, path)


class HierarchyTests(unittest.TestCase):
    def setUp(self):
        self.root = build_knowledge_tree(AREA_FACTS, MATRIX_TYPES)
        self.paths = {n.key: p for p, n in walk(self.root) if n.key}
        self.nodes = {p: n for p, n in walk(self.root)}

    def test_categories_order(self):
        self.assertEqual(self.root.title, 'Grundwissen')
        self.assertEqual([n.title for n in self.root.children],
                         ['Mathematik', 'Informatik', 'Technik', 'Physik', 'Allgemein'])
        self.assertEqual([n.title for n in self.root.children[0].children],
                         ['SI-Präfixe', 'Algebra', 'Geometrie', 'Trigonometrie',
                          'Symbole', 'Konstanten', 'Formeln', 'Matrizen', 'Vektoren'])
        tech = self.root.children[2]
        self.assertEqual([n.key for n in tech.children], [
            'logic_gates', 'flipflops', 'shift_registers', 'counters', 'multiplexers',
            'demultiplexers', 'encoders', 'decoders', 'adders', 'subtractors',
            'multipliers', 'dividers', 'comparators', 'alu', 'fpu', 'cpu', 'gpu', 'npu'])

    def test_deep_paths(self):
        start = ('Grundwissen', 'Mathematik', 'Algebra')
        self.assertEqual(self.paths['fraction_divide'], start + (
            'Rechengesetze', 'Teilbarkeit', 'Brüche', 'Brüche dividieren'))
        self.assertEqual(self.paths['number_conversions'], start + (
            'Mengen', 'Zahlen Systeme', 'Umrechnung von Zahlen-Systemen'))
        self.assertEqual([n.key for n in self.nodes[start + ('lustiges',)].children],
            ['math_roots_ones', 'math_powers_ones', 'math_times_nine', 'math_nines',
             'math_amazing', 'math_magic_88', 'math_magic_37'])
        self.assertEqual(self.paths['truth_tables'],
            ('Grundwissen', 'Informatik', 'boolsche Algebra', 'Wahrheits-Tabellen'))
        self.assertEqual(self.paths['npu'], ('Grundwissen', 'Technik', 'NPU'))
        self.assertEqual(self.paths['cantor_diagonal_argument'],
            ('Grundwissen', 'Allgemein', 'Cantor Diagonal Argument'))
        self.assertEqual(self.paths['matrix_rotation'],
            ('Grundwissen', 'Mathematik', 'Matrizen', 'Rechnen mit Matrizen', '3D Verschieben'))

    def test_old_keys_and_new_keys(self):
        old = set("""
            number_sets greek_alphabet math_symbols math_constants math_formulas
            physical_constants physical_formulas physical_quantities physical_units
            si_prefixes binary_prefixes number_systems number_conversions number_arithmetic
            bit_operations boolean_algebra truth_tables logic_gates flipflops shift_registers
            counters multiplexers demultiplexers encoders decoders adders subtractors
            multipliers dividers comparators alu fpu cpu gpu npu
            basic_arithmetic divisibility_rules powers_rules order_of_operations sign_rules
            root_rules law_commutative law_associative_add law_associative_multiply law_distributive
            fraction_overview fraction_add fraction_subtract fraction_multiply fraction_divide
            interest_calculation volume_cube volume_rectangular volume_cylinder volume_sphere
            volume_hemisphere volume_ellipsoid volume_cone volume_frustum volume_square_pyramid
            volume_rectangular_pyramid volume_triangular_prism trigonometry_right_triangle
            matrix_multiplication matrix_rotation roman_numerals prime_numbers math_magic_37
            math_magic_88 math_amazing math_roots_ones math_powers_ones math_times_nine math_nines
            cantor_diagonal_argument pascal_triangle fibonacci_spiral
        """.split()) | set(AREA_FACTS) | {m[0] for m in MATRIX_TYPES}
        actual = [n.key for _, n in walk(self.root) if n.key]
        self.assertEqual(len(actual), len(set(actual)))
        self.assertEqual(set(actual), old | set(NEW_FACT_PAGES))
        for key in ('number_systems', 'boolean_algebra', 'divisibility_rules', 'fraction_overview'):
            self.assertTrue(self.nodes[self.paths[key]].children)
        self.assertEqual(len(self.nodes[('Grundwissen','Mathematik','Matrizen',
            'Arten von Matrizen')].children), len(MATRIX_TYPES) + 1)

    def test_new_pages(self):
        for key, (title, _) in NEW_FACT_PAGES.items():
            for dark in (True, False):
                for web in (True, False):
                    html = new_fact_html(key, dark, web)
                    self.assertIn(f'<h1>{title}</h1>', html)
                    self.assertIn('#151e2b' if dark else '#f8f6f1', html)
                    self.assertIn('</html>', html)

    def test_source_integration(self):
        klass = cls('MathematicsLearningDockWidget')
        methods = {x.name: ast.get_source_segment(
            re.sub(r'(?m)^(\s*)lazy (?=(?:from|import) )', r'\1', SOURCE), x)
            for x in klass.body if isinstance(x, ast.FunctionDef)
            and x.name in ('_populate_facts_tree','open_fact','_render_math_web_fact')}
        self.assertIn('build_knowledge_tree(', methods['_populate_facts_tree'])
        self.assertIn('self._fact_items[node.key] = item', methods['_populate_facts_tree'])
        self.assertIn('ancestor.setExpanded(True)', methods['open_fact'])
        self.assertIn('fact_key in NEW_FACT_PAGES', methods['open_fact'])
        self.assertIn('new_fact_html(', methods['_render_math_web_fact'])


if __name__ == '__main__':
    unittest.main()
