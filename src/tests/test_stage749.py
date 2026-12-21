# -*- coding: utf-8 -*-
"""Stage 749: actual project Prolog resolver and GUI integration checks."""
from pathlib import Path
import ast
import json
import tempfile
import unittest
from decimal import Decimal

from agent_0002_training import (CATEGORIES, TrainingStore, TrainingError,
    example_key, question_key, tokens, weight_units, MAX_TOKENS)
from agent_0002_logic import check_geometric_consistency
from agent_0002_core import recognize_association
from d64prolog import PrologKnowledgeBase, KnowledgePredicate, PrologTerm

ROOT = Path(__file__).parent


class TestTraining(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = TrainingStore(self.tmp.name)
        self.cat = 'mathe_grund'
        self.q = 'Was ist ein Rechteck?'
        self.a = 'Ein Rechteck hat vier rechte Winkel.'
        self.w = [.25, .25, .1, 1, 0]

    def test_six_categories_and_json_schema(self):
        self.assertEqual(len(CATEGORIES), 6)
        for _, key in CATEGORIES:
            self.assertEqual(self.store.load_examples(key), [])
            self.assertEqual(json.loads(self.store.examples_path(key).read_text()),
                             {'version': 1, 'examples': []})
            self.assertTrue(self.store.ensure_main(key).is_file())
        self.assertEqual(len(set(self.store.examples_path(k) for _, k in CATEGORIES)), 6)

    def test_requested_whitespace_and_duplicates(self):
        self.assertTrue(self.store.add_example(self.cat, 'Woran  arbeiten    Sie?'))
        self.assertTrue(self.store.add_example(self.cat, 'Woran arbeiten Sie   '))
        self.assertFalse(self.store.add_example(self.cat, 'Woran arbeiten Sie ?'))
        self.assertFalse(self.store.add_example(self.cat, 'WORAN arbeiten Sie?'))
        self.assertEqual(self.store.load_examples(self.cat), ['Woran arbeiten Sie?', 'Woran arbeiten Sie'])
        data = json.loads(self.store.examples_path(self.cat).read_text())
        self.assertEqual(data, {'version': 1, 'examples': [{'text': 'Woran arbeiten Sie?'}, {'text': 'Woran arbeiten Sie'}]})

    def test_existing_dirty_examples_are_cleaned(self):
        self.store.load_examples(self.cat)
        self.store.examples_path(self.cat).write_text(json.dumps({'version': 1, 'examples': [
            {'text': 'Woran  arbeiten    Sie?'}, {'text': 'Woran arbeiten Sie   '}, {'text': 'Woran arbeiten Sie ?'}]}))
        self.assertEqual(len(self.store.load_examples(self.cat)), 2)
        self.assertFalse(self.store.add_example(self.cat, 'Woran arbeiten Sie?'))
        self.assertEqual(len(json.loads(self.store.examples_path(self.cat).read_text())['examples']), 2)

    def test_no_word_boundary_collapse(self):
        self.assertNotEqual(example_key('a b'), example_key('ab'))
        self.assertEqual(example_key('C + +'), example_key('C++'))
        self.assertNotEqual(example_key('x_1'), example_key('x1'))
        self.assertEqual(example_key('u\u0308'), example_key('ü'))

    def test_training_and_reload_with_actual_prolog(self):
        result = self.store.train(self.cat, self.q, self.a, self.w)
        self.assertEqual(result.total, 160000)
        self.assertFalse(result.replaced)
        self.assertEqual(result.path.parent, Path(self.tmp.name) / '0002' / self.cat)
        self.assertIn('tokengewicht(', result.path.read_text())
        fresh = TrainingStore(self.tmp.name)
        self.assertEqual(fresh.answer(self.cat, ' Was  ist ein Rechteck ? '), (self.a,))
        self.assertEqual(fresh.answer(self.cat, 'Was ist ein Rechteck'), (self.a,))
        self.assertEqual(fresh.answer(self.cat, 'Was ist kein Rechteck?'), ())
        self.assertEqual(fresh.answer(self.cat, 'Was ist ein Quadrat?'), ())

    def test_independent_examples_and_knowledge(self):
        self.store.add_example(self.cat, self.q)
        self.store.train(self.cat, self.q, self.a, self.w)
        self.assertEqual(self.store.load_examples('technik'), [])
        self.assertEqual(self.store.answer('technik', self.q), ())
        self.store.train('technik', self.q, 'Andere Kategorie', self.w)
        self.assertEqual(self.store.answer('technik', self.q), ('Andere Kategorie',))
        self.assertEqual(self.store.answer(self.cat, self.q), (self.a,))

    def test_threshold_exact_and_below(self):
        with self.assertRaises(TrainingError):
            self.store.train(self.cat, self.q, self.a, [.24, .25, .25, .25, 0])
        self.assertFalse(self.store.training_path(self.cat, self.q).exists())
        self.assertEqual(self.store.train(self.cat, self.q, self.a, [.25] * 4 + [0]).total, 100000)
        self.assertEqual(self.store.answer(self.cat, self.q), (self.a,))

    def test_prolog_rechecks_weight_sum_not_just_python(self):
        result = self.store.train(self.cat, self.q, self.a, [.25] * 4 + [0])
        result.path.write_text(result.path.read_text().replace('gewichte5(25000, 25000, 25000, 25000, 0)', 'gewichte5(24999, 25000, 25000, 25000, 0)'), encoding='utf8')
        self.assertEqual(self.store.answer(self.cat, self.q), ())

    def test_weight_validation(self):
        for value in [-0.01, 1.01, float('nan'), float('inf'), 'abc', 0.000001]:
            with self.subTest(value=value), self.assertRaises(TrainingError):
                weight_units(value)
        self.assertEqual(weight_units(Decimal('0.99')), 99000)
        with self.assertRaises(TrainingError):
            self.store.train(self.cat, self.q, self.a, [1])
        with self.assertRaises(TrainingError):
            self.store.train(self.cat, self.q, ' ', self.w)

    def test_safe_escaping_multiline_and_prolog_syntax(self):
        answer = 'Größe: "x".\nC:\\Ordner\t<svg>\n"). fail. %'
        result = self.store.train(self.cat, self.q, answer, self.w)
        kb = self.store.load_knowledge(self.cat)
        self.assertEqual(self.store.answer(self.cat, self.q), (answer,))
        self.assertFalse(kb.accepts(KnowledgePredicate('fail', 0), []))
        self.assertTrue(result.path.is_file())

    def test_same_question_updated_without_duplicate(self):
        a = self.store.train(self.cat, self.q, self.a, self.w)
        b = self.store.train(self.cat, 'Was ist ein Rechteck', 'Neu', self.w[:-1])
        self.assertTrue(b.replaced)
        self.assertEqual(a.path, b.path)
        self.assertEqual(self.store.answer(self.cat, self.q), ('Neu',))
        self.assertEqual(len(list(a.path.parent.glob('wissen_*.pl'))), 1)

    def test_multiple_individual_knowledge_files(self):
        self.store.train(self.cat, self.q, self.a, self.w)
        self.store.train(self.cat, 'Was ist ein Kreis?', 'Rund', self.w)
        self.assertEqual(self.store.answer(self.cat, self.q), (self.a,))
        self.assertEqual(self.store.answer(self.cat, 'Was ist ein Kreis?'), ('Rund',))
        self.assertEqual(len(list(self.store.category_dir(self.cat).glob('wissen_*.pl'))), 2)

    def test_malformed_json_is_not_overwritten(self):
        path = self.store.examples_path(self.cat)
        path.write_text('{broken', encoding='utf8')
        with self.assertRaises(ValueError):
            self.store.add_example(self.cat, self.q)
        self.assertEqual(path.read_text(), '{broken')

    def test_invalid_loader_and_category(self):
        with self.assertRaises(TrainingError):
            self.store.category_dir('../other')
        path = self.store.ensure_main(self.cat)
        path.write_text('lade_datei("../other.pl").', encoding='utf8')
        with self.assertRaises(TrainingError):
            self.store.answer(self.cat, self.q)
        with self.assertRaises(TrainingError):
            self.store.train(self.cat, self.q, self.a, self.w)

    def test_maximum_question_token_count(self):
        q = ' '.join(['x'] * MAX_TOKENS)
        self.store.train(self.cat, q, self.a, [1] * MAX_TOKENS)
        self.assertEqual(self.store.answer(self.cat, q), (self.a,))
        with self.assertRaises(TrainingError):
            self.store.train(self.cat, q + ' x', self.a, [1] * (MAX_TOKENS + 1))

    def test_shipped_rectangle_and_old_geometry(self):
        store = TrainingStore(ROOT / 'data')
        self.assertIn('vier rechten Winkeln', store.answer(self.cat, self.q)[0])
        self.assertEqual(recognize_association('Zeige mir ein Dreieck').shape, 'dreieck')
        self.assertEqual(check_geometric_consistency('quadratisch', 'kreis').status, 'widerspruch')


class TestIntegration(unittest.TestCase):
    def test_gui_structure(self):
        source = (ROOT / 'agent_0002.py').read_text(encoding='utf8')
        ast.parse(source)
        for name in ['QScrollArea', 'QWebEnginePage', 'QWebEngineView', 'QDoubleSpinBox',
                     'Kategorie auswählen', 'Gewichte', 'Hinzufügen', '10pt', '#000000', '#ffffff',
                     'self.knowledge_splitter.addWidget(self.knowledge_scroll)',
                     'self.category_combo.currentIndexChanged.connect(self._category_changed)',
                     'self.add_training_button.clicked.connect(self._add_training)',
                     'escape(text)', 'training_enabled=True']:
            self.assertIn(name, source)
        self.assertIn('training_enabled=False', (ROOT / 'agent_0003.py').read_text(encoding='utf8'))

    def test_spec_seeds_without_overwrite(self):
        spec = (ROOT / 'd64_dism.spec').read_text(encoding='utf8')
        ast.parse(spec)
        self.assertIn('"agent_0002_training"', spec)
        self.assertIn('if not (bundle_root / relative).exists():', spec)
        for _, key in CATEGORIES:
            self.assertTrue((ROOT / 'data' / f'agent_0002_{key}.json').is_file())
            self.assertTrue((ROOT / 'data' / '0002' / key / 'main.pl').is_file())


if __name__ == '__main__':
    unittest.main()


def test_qt_training_controls_when_available(monkeypatch, tmp_path):
    """Optional real Qt widget test; the Chromium process is not required."""
    import os
    import pytest
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtWidgets import QApplication, QScrollArea, QLabel, QDoubleSpinBox, QMessageBox
    import agent_0002 as gui
    app = QApplication.instance() or QApplication([])
    store = TrainingStore(tmp_path)
    store.add_example('mathe_grund', 'Was ist ein Rechteck?')
    store.add_example('technik', 'Was ist ein Motor?')
    monkeypatch.setattr(gui, 'TrainingStore', lambda: store)
    class LocalView(QScrollArea):
        def __init__(self, parent):
            super().__init__(parent)
            self.label = QLabel(self)
            self.setWidget(self.label)
        def show_text(self, title, text, detail=''):
            self.label.setText(title + '\n' + text)
    monkeypatch.setattr(gui, '_KnowledgeView', LocalView)
    warnings = []
    monkeypatch.setattr(QMessageBox, 'warning', lambda *args: warnings.append(args[-1]))
    widget = gui.GermanAssociationWidget()
    try:
        assert widget.upper_splitter.count() == 2
        assert widget.knowledge_splitter.count() == 2
        assert widget.category_combo.count() == 6
        assert widget.token_table.columnCount() == 4
        assert isinstance(widget.token_table.cellWidget(0, 3), QDoubleSpinBox)
        widget.category_combo.setCurrentIndex(5)
        assert widget.example_combo.count() == 1
        assert widget.example_combo.currentText() == 'Was ist ein Motor?'
        widget.category_combo.setCurrentIndex(0)
        widget.input_edit.setPlainText('Was ist ein Rechteck?')
        widget.analyze_button.click()
        for editor in widget._weight_editors:
            editor.setValue(0.0)
        widget.training_edit.setPlainText('Vier rechte Winkel.')
        widget.add_training_button.click()
        assert warnings and not store.answer('mathe_grund', 'Was ist ein Rechteck')
        assert all(editor.decimals() == 5 for editor in widget._weight_editors)
        widget._weight_editors[0].setValue(0.33333)
        widget._weight_editors[1].setValue(0.33333)
        widget._weight_editors[3].setValue(0.33333)
        assert '0.99999' in widget.weight_label.text()
        widget.add_training_button.click()
        assert not store.answer('mathe_grund', 'Was ist ein Rechteck')
        widget._weight_editors[3].setValue(0.33334)
        assert '1.00000' in widget.weight_label.text()
        widget.add_training_button.click()
        assert store.answer('mathe_grund', 'Was ist ein Rechteck') == ('Vier rechte Winkel.',)
        assert 'Vier rechte Winkel.' in widget.knowledge_scroll.label.text()
        widget.category_combo.setCurrentIndex(5)
        assert 'Vier rechte Winkel.' not in widget.knowledge_scroll.label.text()
        legacy = gui.GermanAssociationWidget(training_enabled=False)
        assert legacy.upper_splitter.count() == 3
        assert legacy.token_table.columnCount() == 3
        legacy.close()
    finally:
        widget.close()
        app.processEvents()
