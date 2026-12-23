# -*- coding: utf-8 -*-
"""752: stable token IDs, editable Prolog lexicon (not numeric embeddings)."""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import unicodedata
from d64prolog import parse_prolog
from agent_0002_training import _atomic_write, _pl_string, TrainingError

BASES = {'nomen': 10000000, 'adjektiv': 20000000, 'verb': 30000000,
         'artikel': 40000000, 'pronomen': 50000000, 'praeposition': 60000000,
         'adverb': 70000000, 'konjunktion': 80000000, 'zahl': 90000000,
         'fragewort': 100000000, 'zeichen': 110000000, 'unbekannt': 120000000}
SEED = Path(__file__).resolve().parent / 'data' / '0002'

def norm(text):
    return unicodedata.normalize('NFC', text).casefold()

@dataclass(frozen=True)
class Entry:
    id: int
    word: str
    lemma: str
    pos: str
    genus: str = ''
    number: str = ''
    case: str = ''
    tense: str = ''
    concept: str = ''

def dictionary_sources(root):
    root = Path(root)
    grammar = root/'grammar'/'syntax.pl'
    if not grammar.exists():
        grammar = SEED/'grammar'/'syntax.pl'
    files = {p.name:p for p in (SEED/'dictionary').glob('*.pl') if p.name!='user.pl'}
    files.update({p.name:p for p in (root/'dictionary').glob('*.pl')})
    # Existing custom words retain their IDs when an upgrade supplies the same abbreviation.
    return grammar, *sorted(files.values(), key=lambda p: (p.name == "informatik_kuerzel.pl", p.name))


class Dictionary:
    def __init__(self, root):
        self.root = Path(root) / 'dictionary'
        self.entries = {}
        self.roles = {}
        grammar, *paths = dictionary_sources(root)
        clauses, queries = parse_prolog(grammar.read_text(encoding='utf8'), filename=str(grammar))
        if queries: raise TrainingError('Grammatikdatei darf keine Abfragen enthalten.')
        for c in clauses:
            if not c.body and c.head.value=='satzrolle' and len(c.head.args)==2 and all(a.kind=='string' for a in c.head.args):
                self.roles[c.head.args[0].value]=c.head.args[1].value
        # Stage 764: distinguish ID ranges, duplicate IDs and duplicate words.
        ids = {}
        sources = {}
        for path in paths:
            clauses, queries = parse_prolog(path.read_text(encoding='utf-8'), filename=str(path))
            if queries:
                raise TrainingError('Wörterbuch darf keine Abfragen enthalten.')
            for c in clauses:
                h = c.head
                if c.body or h.value != 'wort' or len(h.args) != 9 or h.args[0].kind != 'number' or any(a.kind != 'string' for a in h.args[1:]):
                    raise TrainingError(f'Ungültiger Wörterbucheintrag: {path.name}')
                e = Entry(int(h.args[0].value), *(a.value for a in h.args[1:]))
                k = norm(e.word)
                location = f'{path.name}:{h.line}'
                if e.pos not in BASES:
                    raise TrainingError(f'{location}: Unbekannte Wortart {e.pos!r} für {e.word!r}.')
                base = BASES[e.pos]
                if not base < e.id < base + 10000000:
                    raise TrainingError(
                        f'{location}: Ungültige Wort-ID {e.id} für {e.word!r} '
                        f'({e.pos}); erlaubt: {base + 1} bis {base + 9999999}.')
                if (path.name == "informatik_kuerzel.pl" and k in sources
                        and sources[k].startswith("user.pl:")):
                    continue
                if e.id in ids:
                    other, origin = ids[e.id]
                    raise TrainingError(
                        f'{location}: Doppelte Wort-ID {e.id} für {e.word!r}; '
                        f'bereits für {other!r} in {origin} vergeben.')
                if k in self.entries:
                    raise TrainingError(
                        f'{location}: Doppeltes Wort {e.word!r}; '
                        f'bereits mit ID {self.entries[k].id} in {sources[k]} vorhanden.')
                ids[e.id] = (e.word, location)
                sources[k] = location
                self.entries[k] = e
    def get(self, word):
        return self.entries.get(norm(word))
    def add(self, word, lemma, pos, concept='', genus='', number='', case='', tense=''):
        word, lemma = norm(word.strip()), norm(lemma.strip())
        if not word or not lemma or any(ch.isspace() for ch in word+lemma) or pos not in BASES:
            raise TrainingError('Wort, Grundform und gültige Wortart erforderlich.')
        if self.get(word):
            raise TrainingError('Wort bereits vorhanden. Bestehende IDs bleiben stabil.')
        # Seed files are copied only for fresh custom data roots.
        self.root.mkdir(parents=True, exist_ok=True)
        for src in (SEED/'dictionary').glob('*.pl'):
            if src.name != 'user.pl' and not (self.root/src.name).exists():
                _atomic_write(self.root/src.name, src.read_text(encoding='utf-8'))
        base = BASES[pos]
        ident = max([base]+[e.id for e in self.entries.values() if e.pos == pos])+1
        if ident >= base+10000000:
            raise TrainingError('Wort-ID-Bereich erschöpft.')
        e = Entry(ident, word, lemma, pos, genus, number, case, tense, norm(concept.strip()) or lemma)
        path = self.root/'user.pl'
        old = path.read_text(encoding='utf-8') if path.exists() else ''
        _atomic_write(path, old+'wort('+str(ident)+', '+', '.join(_pl_string(x) for x in (e.word,e.lemma,e.pos,e.genus,e.number,e.case,e.tense,e.concept))+').\n')
        self.entries[word] = e
        return e

def unknown_id(word, pos):
    # Separate namespace: full deterministic SHA-256, never used as a float feature.
    return (1 << 256) + int(hashlib.sha256(norm(word).encode()).hexdigest(),16)
