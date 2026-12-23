"""Offscreen Qt5 checks for the Agent 0002 answer/graphics layout."""
import os
import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    from PyQt5.QtWidgets import QApplication
except ImportError:
    raise unittest.SkipTest("Qt5 not installed")

from agent_0002 import GermanAssociationWidget
from agent_0002_core import recognize_association
from agent_0002_training import TrainingStore
from agent_0002_dictionary import SEED


class LayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        # Never change the included or the user's local training data.
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        data = Path(self.temp.name)
        for path in SEED.parent.glob('agent_0002_*.json'):
            shutil.copyfile(path, data / path.name)
        store = TrainingStore(data)
        with patch('agent_0002.TrainingStore', return_value=store), \
             patch.object(GermanAssociationWidget, '_show_knowledge',
                          lambda w, text: w.knowledge_scroll.show_text("Antwort", text)):
            self.widget = GermanAssociationWidget()
        self.widget.resize(1100, 800)
        self.widget.show()
        self.app.processEvents()
        self.addCleanup(self.widget.close)

    def run_question(self, text):
        with patch.object(GermanAssociationWidget, '_show_knowledge',
                          lambda w, q: w.knowledge_scroll.show_text("Antwort", q)):
            self.widget._run_analysis(text)
        self.app.processEvents()

    def test_graphic_is_under_answer_and_hidden_without_geometry(self):
        w = self.widget
        self.assertEqual(w.main_splitter.count(), 1)
        self.assertEqual(w.knowledge_splitter.count(), 3)
        self.assertIs(w.knowledge_splitter.widget(1), w.knowledge_scroll)
        self.assertIs(w.knowledge_splitter.widget(2), w.visual_group)
        self.run_question("Was ist ein Apfel?")
        self.assertTrue(w.visual_group.isHidden())
        self.assertEqual(w.knowledge_splitter.sizes()[2], 0)
        large_answer = w.knowledge_scroll.height()
        self.run_question("Was ist ein Kreis?")
        self.assertTrue(w.visual_group.isVisible())
        self.assertEqual(w.canvas.shape, "kreis")
        self.assertGreater(w.visual_group.height(), 150)
        self.assertLess(w.knowledge_scroll.height(), large_answer)
        original = w.knowledge_splitter.sizes()
        self.run_question("Zeige mir ein Dreieck")
        self.assertEqual(w.canvas.shape, "dreieck")
        self.assertEqual(w.knowledge_splitter.sizes(), original)
        self.run_question("Zeige mir keinen Kreis")
        self.assertTrue(w.visual_group.isHidden())
        self.assertIsNone(w.canvas.shape)
        self.assertGreater(w.knowledge_scroll.height(), original[1])
        self.assertEqual(w.knowledge_splitter.sizes()[2], 0)

    def test_invalid_empty_and_other_category(self):
        w = self.widget
        self.run_question("Was ist ein Kreis?")
        self.assertTrue(w.visual_group.isVisible())
        self.run_question("x" * 4097)
        self.assertTrue(w.visual_group.isHidden())
        self.run_question("Was ist ein Dreieck?")
        self.assertTrue(w.visual_group.isVisible())
        self.run_question("")
        self.assertTrue(w.visual_group.isHidden())
        with patch.object(GermanAssociationWidget, '_show_knowledge', lambda w, q: None):
            w.category_combo.setCurrentIndex(w.category_combo.findData("technik"))
            self.run_question("Was ist ein Kreis?")
        self.assertTrue(w.visual_group.isHidden())

    def test_theme_and_agent0003_base_layout(self):
        w = self.widget
        self.run_question("Was ist ein Kreis?")
        for enabled in (True, False):
            w.set_dark_mode(enabled)
            self.app.processEvents()
            self.assertTrue(w.visual_group.isVisible())
            self.assertEqual(w.canvas._dark, enabled)
        legacy = GermanAssociationWidget(training_enabled=False)
        try:
            self.assertEqual(legacy.main_splitter.count(), 2)
            self.assertIs(legacy.main_splitter.widget(1), legacy.visual_group)
            self.assertFalse(hasattr(legacy, 'knowledge_scroll'))
            legacy._set_visual_association(recognize_association("Hallo"))
            self.assertFalse(legacy.visual_group.isHidden())
        finally:
            legacy.close()

if __name__ == '__main__':
    unittest.main(verbosity=2)
