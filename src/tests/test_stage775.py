"""Stage 775 – Informatikkürzel und lokales Training, nur mit temporären Schreibzugriffen."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from agent_0002_dictionary import Dictionary, SEED
from agent_0002_prolog import Facts
from agent_0002_training import TrainingStore, tokens
from d64prolog import PrologKnowledgeBase, KnowledgePredicate

CAT = "informatik_allgemein"


class ComputingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.store = TrainingStore(Path(tmp.name))
        cls.engine = cls.store.engine()
        cls.kb = Facts(cls.store, CAT).load()
        cls.rows = [tuple(a.value for a in c.head.args) for c in cls.kb.clauses
                    if c.head.value == "abkuerzung"]

    def test_dictionary(self):
        new = PrologKnowledgeBase.from_file(SEED / "dictionary" / "informatik_kuerzel.pl")
        additions = {c.head.args[1].value: c.head.args[0].value for c in new.clauses}
        self.assertEqual(len(new.clauses), 100)
        self.assertEqual(set(additions.values()), set(range(10775001, 10775101)))
        old = {"ram": 10000030, "rom": 10000031, "cpu": 10000033}
        self.assertFalse(additions.keys() & old.keys())
        self.assertEqual({row[0] for row in self.rows}, additions.keys() | old.keys())
        self.assertEqual(len(self.rows), 103)
        self.assertEqual(len(set(row[1] for row in self.rows)), 103)
        for word, concept, full in self.rows:
            entry = self.engine.dictionary.get(word.upper())
            self.assertEqual(entry.id, (additions | old)[word])
            self.assertEqual(entry.concept, concept)
            self.assertEqual(entry.pos, "nomen")

    def test_every_answer(self):
        for word, concept, full in self.rows:
            with self.subTest(word=word):
                term = self.kb.parse_value('"' + word + '"')
                expected = self.kb.query(KnowledgePredicate("kuerzel_definition", 2), [term]).alternatives
                self.assertEqual(len(expected), 1)
                self.assertIn(full, expected[0])
                for q in (f"Was ist {word.upper()}?", f"Wofür steht {word}?", f"Was bedeutet {full}?"):
                    decision = self.engine.decide(CAT, q)
                    self.assertEqual(decision.mode, "logisch", q)
                    self.assertEqual(decision.answers, expected, q)
                    self.assertIn('definition("' + concept + '"', decision.detail)

    def test_queries(self):
        for q, abbreviation in (("Was ist ein Grafikprozessor?", "GPU"),
                                ("Was ist die Festplatte?", "HDD"),
                                ("Was heißt SSD?", "SSD"),
                                ("Erkläre mir die CPU.", "CPU"),
                                ("Wofür steht die Abkürzung RAM?", "RAM"),
                                ("Was ist eine SSD?", "SSD"), ("IPv6", "IPv6")):
            self.assertTrue(self.store.answer(CAT, q)[0].startswith(abbreviation + " "))
        for q in ("Was ist keine SSD?", "Was ist RAM und ROM?", "Was ist eine andere CPU?",
                  "Wie schnell ist die CPU?", "Was ist eine SSD mit 1 TB?", "Was ist XYZ?"):
            self.assertFalse(self.store.answer(CAT, q))
        self.assertFalse(self.store.answer("natur", "Was ist RAM?"))

    def test_local_precedence_and_refresh(self):
        with TemporaryDirectory() as root:
            s = TrainingStore(root)
            facts = Facts(s, CAT)
            original = facts.load()
            with patch.object(Path, "read_text", side_effect=AssertionError("Reload")):
                self.assertIs(facts.load(), original)
            facts.add("definition", "arbeitsspeicher", "", "Eigene Definition.")
            self.assertIsNot(original, facts.load())
            self.assertEqual(s.answer(CAT, "Was ist RAM?"), ("Eigene Definition.",))
            q = "Was ist RAM?"
            path = s.train(CAT, q, "Eigene Antwort.", [1] * len(tokens(q))).path
            self.assertEqual(path.parent, Path(root) / "0002" / CAT)
            self.assertEqual(s.answer(CAT, q), ("Eigene Antwort.",))
            self.assertEqual(s.answer(CAT, "Was ist Arbeitsspeicher?"), ("Eigene Definition.",))
            self.assertNotIn("GPU", facts.path.read_text(encoding="utf-8"))

    def test_existing_user_word(self):
        with TemporaryDirectory() as root:
            path = Path(root) / "dictionary" / "user.pl"
            path.parent.mkdir()
            line = 'wort(10010001, "gpu", "gpu", "nomen", "feminin", "singular", "", "", "grafikprozessor").\n'
            path.write_text(line, encoding="utf-8")
            d = Dictionary(root)
            self.assertEqual(d.get("GPU").id, 10010001)
            self.assertEqual(path.read_text(encoding="utf-8"), line)
            self.assertEqual(d.get("HDD").id, 10775002)


if __name__ == "__main__":
    unittest.main()
