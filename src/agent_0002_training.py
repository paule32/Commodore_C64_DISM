# -*- coding: utf-8 -*-
"""Stage 749: kategorisierte Beispiele und trainierbare d64prolog-Wissensbasis.

Die JSON-Beispiele unterscheiden abschliessende Satzzeichen. Die Prolog-Abfrage
akzeptiert ein optionales abschliessendes Fragezeichen. Stage 750: konservative semantische Suche nach exakter Abfrage.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import hashlib
import json
import math
import os
from pathlib import Path
import re
import tempfile
import unicodedata

from agent_0002_cache import MemoryCache, ResidentKnowledge
from agent_0001_data import application_directory
from agent_0002_semantic import canonical, profile, similarity
from d64prolog import KnowledgePredicate, PrologKnowledgeBase, PrologCompilerError, parse_prolog, PrologTerm

CATEGORIES = (
    ('Mathematik - Grundkenntnisse', 'mathe_grund'),
    ('Mathematik', 'mathe'),
    ('Informatik Programmieren', 'informatik_programmieren'),
    ('Informatik Allgemein', 'informatik_allgemein'),
    ('Natur', 'natur'),
    ('Technik', 'technik'),
)
CATEGORY_IDS = frozenset(key for _, key in CATEGORIES)
MAX_TOKENS = 2048
MAX_QUESTION_LENGTH = 4096
MAX_ANSWER_LENGTH = 64000
LEGACY_LIST_LIMIT = 80
MIN_SEMANTIC_SCORE = 0.85
AMBIGUITY_MARGIN = 0.05
WEIGHT_DECIMALS = 5
WEIGHT_SCALE = 10 ** WEIGHT_DECIMALS
MIN_WEIGHT = WEIGHT_SCALE  # Hunderttausendstel, exakt ab 1.00000
LEGACY_WEIGHT_SCALE = 100
_TOKEN = re.compile(r'\w+|[^\w\s]', re.UNICODE)
_TRAINING_NAME = re.compile(r'wissen_[0-9a-f]{64}\.pl')
MAIN_SOURCE = '''% Agent 0002: interner Kategorie-Hauptcode.
% lade_datei/1 ist die deklarative Dateiliste fuer den Python-Loader.
% Der Loader oeffnet nur lokale, automatisch erzeugte Wissensdateien.
lade_datei("wissen_*.pl").

% Der Schluessel ist die vollstaendige normalisierte Tokenfolge der Frage.
% Alte Listen verwenden Hundertstel. Neue gewichte5-Terme verwenden
% Hunderttausendstel und ihre eigene schluesselspezifische antwort-Regel.
gewichtssumme([], 0).
gewichtssumme([Kopf|Rest], Summe) :-
    gewichtssumme(Rest, Teil),
    Summe is Kopf + Teil.

antwort(Schluessel, Antwort) :-
    training(Schluessel, Antwort, Gewichte),
    gewichtssumme(Gewichte, Summe),
    Summe >= 100.
'''


class TrainingError(ValueError):
    pass


def tokens(text: str) -> tuple[str, ...]:
    return tuple(_TOKEN.findall(unicodedata.normalize('NFC', text)))


def normalize_text(value: str) -> str:
    if not isinstance(value, str) or "\x00" in value:
        raise TrainingError('Bitte einen gültigen Text eingeben.')
    if len(value) > MAX_QUESTION_LENGTH:
        raise TrainingError(f'Maximal {MAX_QUESTION_LENGTH} Zeichen pro Frage.')
    cleaned = ' '.join(unicodedata.normalize('NFC', value).split())
    if not cleaned:
        raise TrainingError('Bitte zuerst einen Text eingeben.')
    if len(cleaned) > MAX_QUESTION_LENGTH:
        raise TrainingError(f'Maximal {MAX_QUESTION_LENGTH} Zeichen pro Frage.')
    if len(tokens(cleaned)) > MAX_TOKENS:
        raise TrainingError(f'Maximal {MAX_TOKENS} Tokens pro Frage.')
    return cleaned


def _balanced_sum(names):
    if len(names) == 1:
        return names[0]
    mid = len(names) // 2
    return '(' + _balanced_sum(names[:mid]) + '+' + _balanced_sum(names[mid:]) + ')'


def _weight_values(term):
    scale = LEGACY_WEIGHT_SCALE
    if term.kind == 'compound' and term.value in ('gewichte', 'gewichte5'):
        values = term.args
        if term.value == 'gewichte5':
            scale = WEIGHT_SCALE
    else:
        values = []
        while term.kind == 'compound' and term.value == '.' and len(term.args) == 2:
            values.append(term.args[0])
            term = term.args[1]
        if term.kind != 'atom' or term.value != '[]':
            return ()
    if not all(v.kind == 'number' and 0 <= v.value <= scale for v in values):
        return ()
    return tuple(int(v.value) * (WEIGHT_SCALE // scale) for v in values)


@dataclass(frozen=True)
class AnswerMatch:
    answers: tuple[str, ...] = ()
    question: str = ''
    score: float = 0.0
    mode: str = 'keine'
    detail: str = ''


def example_key(text: str) -> tuple[str, ...]:
    return tuple(word.casefold() for word in tokens(text))


def question_key(text: str) -> str:
    parts = example_key(text)
    if parts and parts[-1] == '?':
        parts = parts[:-1]
    return ' '.join(parts)


def default_weight(category: str, word: str) -> float:
    if category == 'Satzzeichen' or not any(c.isalnum() for c in word):
        return 0.0
    if category.startswith(('Nomen', 'Adjektiv')) or category == 'Wort':
        return 1.0
    if category in ('Artikel', 'Pronomen', 'Präposition'):
        return 0.10
    return 0.25


def weight_units(value) -> int:
    """Convert to exact fixed-point units; tolerate only binary float noise."""
    try:
        number = Decimal(str(value))
        if not number.is_finite() or not 0 <= number <= 1:
            raise TrainingError('Jedes Gewicht muss zwischen 0.00000 und 1.00000 liegen.')
        if isinstance(value, float):
            # QDoubleSpinBox and ordinary float arithmetic may produce e.g.
            # 0.30000000000000004. Do not silently round genuine extra digits.
            rounded = round(value, WEIGHT_DECIMALS)
            if abs(value - rounded) <= 2 * math.ulp(value):
                number = Decimal(str(rounded))
        numerator, denominator = number.as_integer_ratio()
        units, remainder = divmod(numerator * WEIGHT_SCALE, denominator)
        if remainder:
            raise TrainingError('Gewichte erlauben maximal fünf Nachkommastellen.')
        return units
    except (InvalidOperation, TypeError, OverflowError) as exc:
        raise TrainingError('Ungültiges Gewicht.') from exc


def format_weight(units: int) -> str:
    whole, fractional = divmod(units, WEIGHT_SCALE)
    return f'{whole}.{fractional:0{WEIGHT_DECIMALS}d}'


def _atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n',
                                         dir=path.parent, suffix='.tmp', delete=False) as out:
            name = out.name
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
        os.replace(name, path)
    finally:
        if name is not None and os.path.exists(name):
            os.unlink(name)


def _pl_string(value: str) -> str:
    # Escape exactly the string syntax supported by the project lexer.
    return '"' + value.replace('\\', '\\\\').replace('"', '\\"').replace('\r', '\\r').replace('\n', '\\n').replace('\t', '\\t') + '"'


@dataclass(frozen=True)
class TrainingResult:
    path: Path
    total: int
    replaced: bool


class TrainingStore:
    def __init__(self, data_dir=None):
        self.data_dir = Path(data_dir) if data_dir is not None else application_directory() / 'data'

        self.cache = MemoryCache()

    def engine(self):
        # Lazy import keeps the plain Prolog fallback usable without NumPy.
        from agent_0002_hybrid import Hybrid
        from agent_0002_dictionary import dictionary_sources
        from agent_0002_ontology import ontology_path
        root = self.data_dir / '0002'
        return self.cache.files('engine', (*dictionary_sources(root), ontology_path(root)),
                                lambda: Hybrid(self))

    @staticmethod
    def _category(category):
        if category not in CATEGORY_IDS:
            raise TrainingError('Unbekannte Kategorie.')
        return category

    def examples_path(self, category):
        return self.data_dir / f'agent_0002_{self._category(category)}.json'

    def category_dir(self, category):
        return self.data_dir / '0002' / self._category(category)

    def main_path(self, category):
        return self.category_dir(category) / 'main.pl'

    def _write_examples(self, category, examples):
        _atomic_write(self.examples_path(category), json.dumps({'version': 1, 'examples': [
            {'text': value} for value in examples]}, ensure_ascii=False, indent=2) + '\n')

    def load_examples(self, category):
        path = self.examples_path(category)
        if not path.exists():
            self._write_examples(category, [])
            return []
        return list(self.cache.files(('examples', category), [path],
                                     lambda: tuple(self._read_examples(path))))

    def _read_examples(self, path):
        raw = json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(raw, dict) or raw.get('version') != 1 or not isinstance(raw.get('examples'), list):
            raise TrainingError(f'Ungültiges JSON-Schema: {path.name}')
        examples, seen = [], set()
        for entry in raw['examples']:
            if not isinstance(entry, dict) or not isinstance(entry.get('text'), str):
                raise TrainingError(f'Ungültiger Beispieleintrag: {path.name}')
            text = normalize_text(entry['text'])
            key = example_key(text)
            if key not in seen:
                examples.append(text)
                seen.add(key)
        # Clean on read in memory; persist cleanup upon next explicit addition.
        return examples

    def add_example(self, category, text):
        text = normalize_text(text)
        entries = self.load_examples(category)
        added = example_key(text) not in {example_key(item) for item in entries}
        if added:
            entries.append(text)
        self._write_examples(category, entries)
        self.cache.files(('examples', category), [self.examples_path(category)],
                         lambda: tuple(entries), refresh=True)
        return added

    def ensure_main(self, category):
        path = self.main_path(category)
        if not path.exists():
            _atomic_write(path, MAIN_SOURCE)
        return path

    def training_path(self, category, question):
        key = question_key(question)
        return self.category_dir(category) / ('wissen_' + hashlib.sha256(key.encode('utf-8')).hexdigest() + '.pl')

    def train(self, category, question, answer, weights):
        question = normalize_text(question)
        key = question_key(question)
        words = tokens(question)
        if not key or not any(c.isalnum() for c in key):
            raise TrainingError('Bitte eine auswertbare Frage eingeben.')
        if len(words) > MAX_TOKENS:
            raise TrainingError(f'Maximal {MAX_TOKENS} Tokens pro Trainingsfrage.')
        if not isinstance(answer, str) or not answer.strip():
            raise TrainingError('Bitte einen Erklärungstext eingeben.')
        if len(answer) > MAX_ANSWER_LENGTH or '\x00' in answer:
            raise TrainingError(f'Erklärung zu lang oder ungültig (maximal {MAX_ANSWER_LENGTH} Zeichen).')
        answer = answer.strip()
        units = [weight_units(value) for value in weights]
        if len(units) != len(words):
            raise TrainingError('Die Gewichte gehören nicht zur aktuellen Frage. Bitte erneut prüfen.')
        total = sum(units)
        if total < MIN_WEIGHT:
            raise TrainingError(f'Gewichtssumme {format_weight(total)} liegt unter 1.00000.')
        path = self.training_path(category, question)
        # Prolog data only: user text never becomes executable source.
        source = '% Agent 0002: automatisch erzeugte Trainingsdaten.\n'
        source += f'trainingsfrage({_pl_string(question)}).\n'
        unit_text = ", ".join(map(str, units))
        long = len(units) > LEGACY_LIST_LIMIT
        # Distinguish the new scale even when all weights are <= 100.
        # Old main.pl rules remain valid for old lists and old flat terms.
        weight_term = f'gewichte5({unit_text})'
        source += f'training({_pl_string(key)}, {_pl_string(answer)}, {weight_term}).\n'
        # A key-specific rule checks the actual weights, not a cached sum.
        names = [f'W{i}' for i in range(len(units))]
        source += (f'antwort({_pl_string(key)}, Antwort) :- training({_pl_string(key)}, Antwort, '
                   f'gewichte5({", ".join(names)})), Summe is {_balanced_sum(names)}, Summe >= {MIN_WEIGHT}.\n')
        # Avoid repeating a 4096-character key 2048 times in large files.
        token_id = path.stem if long else key
        source += ''.join(f'tokengewicht({_pl_string(token_id)}, {index}, {_pl_string(word)}, {format_weight(weight)}).\n'
                          for index, (word, weight) in enumerate(zip(words, units), 1))
        self._knowledge_files(category)
        # Validate against the actual Prolog resolver before saving.
        kb = PrologKnowledgeBase.from_source(self.main_path(category).read_text(encoding='utf-8-sig') + '\n' + source)
        if answer not in self._answers(kb, key):
            raise TrainingError('Der interne Prolog-Resolver konnte den Trainingssatz nicht beweisen.')
        replaced = path.exists()
        _atomic_write(path, source)
        self.load_knowledge(category, refresh=True)
        return TrainingResult(path, total, replaced)

    def _knowledge_files(self, category):
        main = self.ensure_main(category)
        self.cache.files(('main', category), [main], lambda: self._validate_main(main))
        return [main, *(path for path in sorted(main.parent.glob('wissen_*.pl'))
                        if _TRAINING_NAME.fullmatch(path.name) and path.is_file() and not path.is_symlink())]

    @staticmethod
    def _validate_main(main):
        clauses, queries = parse_prolog(main.read_text(encoding='utf-8-sig'), filename=str(main))
        if queries:
            raise TrainingError('Im Kategorie-Hauptcode sind keine interaktiven Abfragen erlaubt.')
        declarations = 0
        for clause in clauses:
            head = clause.head
            if head.kind == 'compound' and head.value == 'lade_datei':
                declarations += 1
                if clause.body or len(head.args) != 1 or head.args[0].kind != 'string' or head.args[0].value != 'wissen_*.pl':
                    raise TrainingError('Ungültige lokale Prolog-Dateiliste.')
        if declarations != 1:
            raise TrainingError('Im Kategorie-Hauptcode muss genau eine lokale Dateiliste stehen.')

    def load_knowledge(self, category, *, refresh=False):
        paths = self._knowledge_files(category)
        return self.cache.files(('knowledge', category), paths,
                                lambda: ResidentKnowledge.from_files(paths), refresh=refresh)

    @staticmethod
    def _answers(kb, key):
        result = kb.query(KnowledgePredicate('antwort', 2), [PrologTerm('string', key)])
        return result.alternatives

    def find_answer(self, category, question, *, kb=None):
        if not question.strip():
            return AnswerMatch()
        question = normalize_text(question)
        key = question_key(question)
        if not key:
            return AnswerMatch()
        if kb is None:
            kb = self.load_knowledge(category)
        exact = self._answers(kb, key)
        originals = {question_key(c.head.args[0].value): c.head.args[0].value
                     for c in kb.clauses if not c.body and c.head.kind == 'compound'
                     and c.head.value == 'trainingsfrage' and len(c.head.args) == 1
                     and c.head.args[0].kind == 'string'}
        if exact:
            return AnswerMatch(exact, originals.get(key, question), 1.0, 'exakt')
        # Exact personal training wins. Use a known abbreviation before fuzzy matching
        # so that e.g. an HDD question can never return a similar SSD answer.
        if category == 'informatik_allgemein':
            from agent_0002_prolog import Facts
            answers, detail = Facts(self, category).abbreviation(question)
            if len(answers) == 1:
                return AnswerMatch(answers, '', 1.0, 'logisch', detail)
            if answers:
                return AnswerMatch(mode='mehrdeutig', detail=detail)
        query = profile(question)
        ranked = []
        for clause in kb.clauses:
            head = clause.head
            if (clause.body or head.kind != 'compound' or head.value != 'training'
                    or len(head.args) != 3 or head.args[0].kind != 'string'
                    or head.args[1].kind != 'string'):
                continue
            trained = head.args[0].value
            if trained == key:
                # Exact but invalid/disabled record: do not substitute another.
                return AnswerMatch()
            units = _weight_values(head.args[2])
            if sum(units) < MIN_WEIGHT:
                continue
            weight_map = {}
            for word, weight in zip(tokens(trained), units):
                term = canonical(word)
                weight_map[term] = max(weight / WEIGHT_SCALE, weight_map.get(term, 0.0))
            match = similarity(query, profile(trained), weight_map)
            if match and match[0] >= MIN_SEMANTIC_SCORE:
                ranked.append((match[0], trained, match[1]))
        ranked.sort(key=lambda item: (-item[0], item[1]))
        if not ranked:
            return AnswerMatch()
        best = ranked[0]
        answers = self._answers(kb, best[1])
        if not answers:
            return AnswerMatch()
        # Equal paraphrases with the same proven answer are harmless. Near
        # ties with different answers require clarification instead of guessing.
        seen = {best[1]}
        for other in ranked[1:]:
            if other[0] + 1e-9 < best[0] - AMBIGUITY_MARGIN:
                break
            if other[1] in seen:
                continue
            seen.add(other[1])
            alternatives = self._answers(kb, other[1])
            if alternatives and alternatives != answers:
                return AnswerMatch(mode='mehrdeutig')
        return AnswerMatch(answers, originals.get(best[1], best[1]), best[0], best[2])

    def answer(self, category, question):
        return self.find_answer(category, question).answers
