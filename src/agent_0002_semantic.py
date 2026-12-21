# -*- coding: utf-8 -*-
"""Conservative, local German paraphrase matching for Agent 0002.

No generated answers: this module only ranks existing Prolog facts.
Scores are heuristics, not probabilities. Unknown terminology is retained.
"""
from collections import Counter
from dataclasses import dataclass
import re
import unicodedata

# Small explicit lexicon; no broad compound splitting or arbitrary stemming.
_GROUPS = (
    ('würfel', 'würfels', 'würfeln', 'wuerfel', 'wuerfels', 'wuerfeln'),
    ('quader', 'quaders', 'quadern'),
    ('kugel', 'kugeln'),
    ('zylinder', 'zylinders', 'zylindern', 'kreiszylinder', 'kreiszylinders', 'kreiszylindern'),
    ('kegel', 'kegels', 'kegeln', 'kreiskegel', 'kreiskegels', 'kreiskegeln'),
    ('pyramide', 'pyramiden'),
    ('rechteck', 'rechtecke', 'rechtecken', 'rechtecks', 'rechteckes'),
    ('quadrat', 'quadrate', 'quadraten', 'quadrats', 'quadrates'),
    ('dreieck', 'dreiecke', 'dreiecken', 'dreiecks', 'dreieckes'),
    ('kreis', 'kreise', 'kreisen', 'kreises'),
    ('ellipse', 'ellipsen'),
    ('trapez', 'trapeze', 'trapezen', 'trapezes'),
    ('raute', 'rauten'),
    ('parallelogramm', 'parallelogramme', 'parallelogrammen', 'parallelogramms', 'parallelogrammes'),
    ('viereck', 'vierecke', 'vierecken', 'vierecks'),
    ('fläche', 'flächen', 'flächeninhalt', 'flächeninhalte', 'flächeninhalts'),
    ('umfang', 'umfanges', 'umfangs'),
    ('addition', 'addieren', 'plusrechnung'),
    ('subtraktion', 'subtrahieren', 'minusrechnung'),
    ('multiplikation', 'multiplizieren', 'malrechnung'),
    ('division', 'dividieren'),
    ('algorithmus', 'algorithmen'),
    ('variable', 'variablen'),
    ('schleife', 'schleifen'),
    ('funktion', 'funktionen'),
    ('prozess', 'prozesse', 'prozessen'),
    ('prozessor', 'prozessoren', 'cpu'),
    ('arbeitsspeicher', 'ram', 'hauptspeicher'),
    ('datenbank', 'datenbanken'),
    ('programmiersprache', 'programmiersprachen'),
    ('quellcode', 'quelltext', 'sourcecode'),
    ('fehlerbehebung', 'debugging'),
    ('schnittstelle', 'schnittstellen', 'interface', 'interfaces'),
    ('bildschirm', 'monitor', 'bildschirme', 'monitore'),
    ('betriebssystem', 'betriebssysteme', 'betriebssystems'),
    ('geschwindigkeit', 'geschwindigkeiten', 'tempo'),
    ('compiler', 'übersetzer'),
    ('photosynthese', 'fotosynthese'),
    ('elektromotor', 'elektromotoren'),
    ('motor', 'motoren', 'motors'),
    ('spannung', 'spannungen'),
    ('widerstand', 'widerstände', 'widerstands'),
    ('stromstärke', 'stromstärken'),
    ('berechnen', 'berechnet', 'berechne', 'ausrechnen', 'errechnen', 'ermitteln'),
    ('unterschied', 'unterschiede', 'unterscheidet', 'unterscheiden', 'vergleich', 'vergleiche'),
    ('eigenschaft', 'eigenschaften', 'merkmale', 'merkmal'),
)
_LEXICON = {alias: group[0] for group in _GROUPS for alias in group}
_STOP = frozenset('der die das den dem des ein eine einen einem einer eines ich du er sie es wir ihr mir dir uns euch man bitte mal denn doch auch eigentlich kann kannst können koennen könnte könnten würdest würde würden wird werden ist sind sein seid bist war waren zu zum zur von vom im in an am auf für bei mit sich was wie welcher welche welches welchen welchem welche einem einem'.split())
_NEG = frozenset('nicht kein keine keinen keinem keiner keines ohne weder niemals nie'.split())
_QUESTION_TOKEN = re.compile(r'\w+|[^\w\s]', re.UNICODE)
# Preserve mathematical symbols, language names and numeric conditions.
_PROTECTED = frozenset(('+', '-', '*', '/', '=', '<', '>', '%', '^', '#', '&', '|', '!', '~', ':', '\\', '≤', '≥', '≠', '×', '÷', '±', '(', ')', '[', ']', '{', '}'))
_DEFINITION = frozenset('erkläre erklären erklärst erklärung erläutere erläutern erläutert beschreibe beschreiben beschreibung definiere definieren definiert definition bedeutet bedeuten bedeutung versteht verstehen verstehe begriff bezeichnet bezeichnen gemeint erzähle erzählen'.split())
_FILLER = frozenset('genau kurz einfach bitte genauer näher etwas einmal ausführlich verständlich allgemein'.split())

@dataclass(frozen=True)
class Profile:
    intent: str
    terms: tuple[str, ...]
    protected: tuple[str, ...]
    negative: tuple[str, ...]
    structure: tuple[str, ...]


def canonical(word):
    word = unicodedata.normalize('NFC', word).casefold()
    return _LEXICON.get(word, word)


def profile(text):
    words = _QUESTION_TOKEN.findall(unicodedata.normalize('NFC', text).casefold())
    phrase = ' '.join(words)
    normalized = [canonical(w) for w in words]
    found = set(normalized)
    remove = set()
    if 'unterschied' in found or ('vergleich' in found):
        intent = 'vergleich'
        # Preserve compared concepts, and their order for directional questions.
        remove = {'unterschied', 'zwischen', 'und', 'gegenüber', 'wodurch'}
    elif found & {'berechnen', 'formel'} or re.search(r'\bwie (?:viel|viele)\b', phrase):
        intent = 'berechnung'
        remove = {'berechnen', 'formel', 'viel', 'viele', 'lautet', 'lauten'}
    elif re.search(r'\b(?:warum|wieso|weshalb|weswegen)\b', phrase):
        intent = 'grund'
        remove = {'warum', 'wieso', 'weshalb', 'weswegen'}
    elif 'eigenschaft' in found:
        intent = 'eigenschaften'
        remove = {'eigenschaft', 'hat', 'haben', 'besitzt', 'besitzen'}
    elif re.search(r'\bwie\b.*\b(?:funktioniert|funktionieren|arbeitet|arbeiten)\b', phrase):
        intent = 'funktion'
        remove = {'funktioniert', 'funktionieren', 'arbeitet', 'arbeiten'}
    elif found & _DEFINITION or re.search(r'\bwas\b.*\b(?:ist|sind|war|waren)\b', phrase):
        intent = 'definition'
        remove = set(_DEFINITION)
    elif words and words[0] in ('wo', 'wann', 'wer', 'wie', 'was', 'welche', 'welcher', 'welches'):
        intent = words[0]
    else:
        intent = 'sonstiges'
    # Definition wrappers only; keep modifiers and unknown words intact.
    if intent == 'definition':
        remove |= {'bedeutet', 'steht', 'genannt', 'sagen', 'sag', 'sagt', 'lässt', 'lassen'}
        if found & {'versteht', 'verstehen', 'verstehe', 'gemeint'}:
            remove.add('unter')
        if found & {'erzähle', 'erzählen'}:
            remove.add('über')
    protected = tuple(w for i, w in enumerate(words)
                      if w in _PROTECTED or any(c.isdigit() for c in w)
                      or (w in {'.', ','} and 0 < i < len(words)-1
                          and words[i-1].isdigit() and words[i+1].isdigit()))
    negative = tuple(w for w in words if w in _NEG)
    # For unclassified questions, preserve grammatical roles and question words.
    known_intent = intent in {'definition', 'berechnung', 'vergleich', 'grund', 'eigenschaften', 'funktion'}
    stop = _STOP if known_intent else frozenset({'bitte'})
    filler = _FILLER if known_intent else frozenset()
    def content(w):
        return (any(c.isalnum() for c in w) and w not in stop
                and w not in filler and w not in remove and w not in _NEG)
    terms = tuple(w for w in normalized if content(w))
    # Preserve the relative placement of negations, symbols and operands.
    # A mathematical or negated question is not a bag of words.
    structure = tuple(w for i, w in enumerate(normalized) if content(w) or w in _NEG
                      or w in _PROTECTED or (w in {'.', ','} and 0 < i < len(words)-1
                          and words[i-1].isdigit() and words[i+1].isdigit()))
    return Profile(intent, terms, protected, negative, structure)


def _one_edit(a, b):
    # Avoid short/leading-letter confusion (Kreis/Preis, RAM/ROM etc.).
    if min(len(a), len(b)) < 6 or a[0] != b[0] or abs(len(a)-len(b)) > 1:
        return False
    if a in _LEXICON and b in _LEXICON:
        return False  # distinct known concepts are never typos
    if a.isdigit() or b.isdigit() or not (a.isalpha() and b.isalpha()):
        return False
    if len(a) == len(b):
        diff = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
        return len(diff) == 1 or (len(diff) == 2 and diff[1] == diff[0]+1
            and a[diff[0]] == b[diff[1]] and a[diff[1]] == b[diff[0]])
    if len(a) > len(b):
        a, b = b, a
    i = 0
    while i < len(a) and a[i] == b[i]:
        i += 1
    return a[i:] == b[i+1:]


def similarity(query, candidate, weight_by_term):
    """Return (score, mode) or None; weights are normalized to 0..1; bidirectional coverage is mandatory."""
    if (query.intent != candidate.intent or query.negative != candidate.negative
            or query.protected != candidate.protected or not query.terms or not candidate.terms):
        return None
    if (query.protected or query.negative) and query.structure != candidate.structure:
        return None
    if query.terms == candidate.terms:
        return 0.99, 'semantisch'
    # Preserve the order of directional/unknown questions; definitions may
    # reorder subject modifiers. Never drop content terms to force a match.
    reorder = (query.intent in {'definition', 'eigenschaften'}
               and not query.negative and not query.protected
               and not set(query.terms + candidate.terms) & {'unter', 'über', 'vor', 'nach', 'gegen'})
    if not reorder and len(query.terms) != len(candidate.terms):
        return None
    qc, cc = Counter(query.terms), Counter(candidate.terms)
    if qc == cc and reorder:
        return 0.96, 'semantisch'
    if sum(qc.values()) != sum(cc.values()):
        return None
    if not reorder:
        pairs = [(a,b) for a,b in zip(query.terms, candidate.terms) if a != b]
    else:
        left = list((qc - cc).elements())
        right = list((cc - qc).elements())
        # Limit ambiguous spelling corrections, regardless of question size.
        if len(left) != 1 or len(right) != 1:
            return None
        pairs = list(zip(left, right))
    if len(pairs) != 1 or not _one_edit(*pairs[0]):
        return None
    # Penalize typos of important trained terms more than low-weight words.
    weight = weight_by_term.get(pairs[0][1], 1.0)
    return 0.91 - 0.05 * weight, 'unscharf'
