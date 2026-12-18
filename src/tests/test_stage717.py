"""Selection-only styling of the project information tree."""
import ast
import copy
import re
from types import SimpleNamespace

from test_stage614 import FUNCS
from test_stage716 import selection_qss, CLASSES


def load_style_methods():
    names = ('_project_tree_selection_stylesheet',
             '_project_tree_checkbox_stylesheet',
             '_project_named_tree_header_stylesheet')
    module = ast.Module(body=[copy.deepcopy(FUNCS[name]) for name in names], type_ignores=[])
    namespace = {}
    exec(compile(ast.fix_missing_locations(module), '<project styles>', 'exec'), namespace)
    return namespace


def test_exact_selection_only_rules():
    qss = load_style_methods()['_project_tree_selection_stylesheet'](None)
    rules = {selector.strip(): dict(re.findall(r'([\w-]+):\s*([^;]+);', body))
             for selector, body in re.findall(r'([^{}]+)\{([^{}]+)\}', qss)}
    assert rules == {
        'QTreeWidget#project_tree': {'selection-background-color': '#000080', 'selection-color': '#ffff00'},
        'QTreeWidget#project_tree::item:selected': {'background-color': '#000080', 'color': '#ffff00'},
    }
    # Match the palette used by the settings navigation.
    for name in CLASSES:
        assert 'selection-background-color: #000080;' in selection_qss(name)
        assert 'selection-color: #ffff00;' in selection_qss(name)


def test_initial_and_theme_refresh_stylesheet_are_identical_compositions():
    for name in ('_create_project_tab', '_apply_application_theme'):
        method = FUNCS[name]
        calls = [node for node in ast.walk(method) if isinstance(node, ast.Call)
                 and ast.unparse(node.func) == 'self.project_tree.setStyleSheet']
        assert len(calls) == 1
        assert ast.unparse(calls[0].args[0]) == (
            'self._project_tree_checkbox_stylesheet() + '
            'self._project_named_tree_header_stylesheet() + '
            'self._project_tree_selection_stylesheet()')


def test_selection_style_independent_of_theme_and_checkbox_assets():
    methods = load_style_methods()
    for enabled in (False, True):
        for with_assets in (False, True):
            mode = 'dark' if enabled else 'light'
            host = SimpleNamespace(dark_mode_enabled=enabled,
                project_checkbox_assets={f'{mode}_{state}': f'{state}.png'
                    for state in ('checked', 'unchecked', 'partial')} if with_assets else {})
            header = methods['_project_named_tree_header_stylesheet'](host)
            checkbox = methods['_project_tree_checkbox_stylesheet'](host)
            selection = methods['_project_tree_selection_stylesheet'](host)
            combined = checkbox + header + selection
            assert 'QHeaderView::section' in combined
            assert ('#303844' if enabled else '#e8ecf1') in header
            assert ('::indicator:checked' in combined) == with_assets
            assert 'QTreeWidget#project_tree::item:selected' in combined
            assert 'selection-color: #ffff00' in combined


def test_existing_multiselection_and_item_formatting_not_changed():
    method = ast.unparse(FUNCS['_create_project_tab'])
    assert 'self.project_tree.setSelectionMode(QAbstractItemView.ExtendedSelection)' in method
    assert 'self.project_tree.setSelectionBehavior(QAbstractItemView.SelectRows)' in method
    selection = ast.unparse(FUNCS['_project_tree_selection_stylesheet'])
    for mutation in ('setFont', 'setForeground', 'setBackground', 'setData', 'setSelected'):
        assert mutation not in selection
    assert 'font' not in load_style_methods()['_project_tree_selection_stylesheet'](None)
