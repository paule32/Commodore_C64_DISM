"""Stage 764: full dictionary load, stable IDs and actionable diagnostics."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
import agent_0002_dictionary as dictionary
from agent_0002_dictionary import Dictionary, BASES, SEED, norm
from agent_0002_training import TrainingError, TrainingStore
from agent_0002_hybrid import Hybrid


class RealDictionaryTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = Hybrid(TrainingStore(SEED.parent))

    def test_all_words_and_ids(self):
        entries = self.engine.dictionary.entries
        self.assertEqual(len(entries), 55364 + 100)  # Stage 775, new IT abbreviations
        self.assertEqual(len({entry.id for entry in entries.values()}), len(entries))
        self.assertEqual(len({norm(entry.word) for entry in entries.values()}), len(entries))
        for entry in entries.values():
            self.assertTrue(BASES[entry.pos] < entry.id < BASES[entry.pos] + 10000000)
        for word, ident in [('das', 40000001), ('ein', 40000007),
                            ('wo', 100000001), ('wie', 100000002),
                            ('was', 100000005), ('apfel', 10000001),
                            ('liegen', 30000001)]:
            self.assertEqual(self.engine.dictionary.get(word).id, ident)
        self.assertEqual(sum(e.pos == 'artikel' for e in entries.values()), 106)

    def test_screenshot_question(self):
        sentence = self.engine.analyze('Was ist ein Rechteck?')
        self.assertTrue(sentence.complete)
        self.assertEqual(sentence.entities, ('rechteck',))
        self.assertEqual(sentence.verbs, ('sein',))
        self.assertEqual(tuple(t.pos for t in sentence.tokens),
                         ('fragewort', 'verb', 'artikel', 'nomen', 'zeichen'))
        result = self.engine.decide('mathe_grund', 'Was ist ein Rechteck?')
        self.assertEqual(result.mode, 'exakt')
        self.assertTrue(result.answers)
        self.assertIn('Ein Rechteck ist ein Viereck', result.answers[0])


class DiagnosticsTests(TestCase):
    def assert_invalid(self, rows, message):
        with TemporaryDirectory() as directory:
            seed = Path(directory)
            (seed / 'grammar').mkdir()
            (seed / 'grammar' / 'syntax.pl').write_text(
                'satzrolle("artikel", "Artikel").\n', encoding='utf8')
            (seed / 'dictionary').mkdir()
            (seed / 'dictionary' / 'artikel.pl').write_text(rows, encoding='utf8')
            with patch.object(dictionary, 'SEED', seed):
                with self.assertRaisesRegex(TrainingError, message):
                    Dictionary(seed)

    def test_wrong_range(self):
        self.assert_invalid('wort(100000001, "das", "das", "artikel", "", "", "", "", "das").\n',
                            r"artikel.pl:1: Ungültige Wort-ID 100000001.*40000001")

    def test_duplicate_id(self):
        self.assert_invalid('wort(40000001, "das", "das", "artikel", "", "", "", "", "das").\n'
                            'wort(40000001, "ein", "ein", "artikel", "", "", "", "", "ein").\n',
                            r"artikel.pl:2: Doppelte Wort-ID 40000001.*artikel.pl:1")

    def test_duplicate_word(self):
        self.assert_invalid('wort(40000001, "das", "das", "artikel", "", "", "", "", "das").\n'
                            'wort(40000002, "Das", "das", "artikel", "", "", "", "", "das").\n',
                            r"artikel.pl:2: Doppeltes Wort.*artikel.pl:1")


if __name__ == '__main__':
    main(verbosity=2)
