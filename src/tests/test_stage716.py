"""Project settings navigation selection colors (no Qt dependency)."""
from pathlib import Path
import ast
import re
import textwrap
import unittest

SOURCE = Path(__file__).with_name('d64_dism.py').read_text(encoding='utf-8')
CLASSES = ('WindowsCompilerDirectorySettingsPage', 'C64CompilerSettingsPage')


def class_source(name):
    start = SOURCE.index(f'    class {name}(QWidget):')
    end = SOURCE.index('\n    class ', start + 1)
    return SOURCE[start:end]


def selection_qss(name):
    source = class_source(name)
    start = source.index('            self.tree.setStyleSheet(')
    end = source.index('\n            )', start) + len('\n            )')
    call = ast.parse(textwrap.dedent(source[start:end])).body[0].value
    return ast.literal_eval(call.args[0])


class ProjectSettingsSelectionTests(unittest.TestCase):
    def test_both_navigation_trees_have_identical_selection_colors(self):
        windows, c64 = map(selection_qss, CLASSES)
        self.assertEqual(windows, c64)
        self.assertIn('selection-background-color: #000080;', windows)
        self.assertIn('selection-color: #ffff00;', windows)

    def test_selected_item_rule_only_changes_selected_items(self):
        qss = selection_qss(CLASSES[0])
        self.assertEqual(re.findall(r'([^{}]+)\{([^{}]+)\}', qss), [
            ('QTreeWidget ', ' selection-background-color: #000080; selection-color: #ffff00; '),
            ('QTreeWidget::item:selected ', ' background-color: #000080; color: #ffff00; '),
        ])
        self.assertNotIn(':focus', qss)
        self.assertNotIn(':active', qss)

    def test_local_styles_installed_in_both_constructors(self):
        for name in CLASSES:
            with self.subTest(name=name):
                source = class_source(name)
                self.assertEqual(source.count('self.tree.setStyleSheet('), 1)
                self.assertLess(source.index('self.tree = QTreeWidget('),
                                source.index('self.tree.setStyleSheet('))
                self.assertLess(source.index('self.tree.setStyleSheet('),
                                source.index('QTreeWidgetItem('))

    def test_theme_change_retains_groupbox_style_and_does_not_replace_tree_qss(self):
        source = class_source('ProjectSettingsPanel')
        start = source.index('        def set_dark_mode(')
        end = source.index('\n        def ', start + 1)
        method = source[start:end]
        self.assertIn('QGroupBox::title', method)
        self.assertNotIn('tree.setStyleSheet', method)
        self.assertIn('project_settings_panel.set_dark_mode(enabled)', SOURCE)

    def test_windows_and_c64_pages_created_for_all_profiles(self):
        source = class_source('ProjectSettingsPanel')
        self.assertIn('owner, "pe32", self.windows_arch_tabs', source)
        self.assertIn('owner, "pe64", self.windows_arch_tabs', source)
        self.assertIn('for _profile in ("68000", "68010", "68020", "68030"):', source)
        self.assertIn('C64CompilerSettingsPage(owner, _profile, self.c64_arch_tabs)', source)


if __name__ == '__main__':
    unittest.main()
