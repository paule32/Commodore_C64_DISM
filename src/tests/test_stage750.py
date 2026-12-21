# -*- coding: utf-8 -*-
"""Stage 750: real Prolog round trips, conservative semantic ranking and limits."""
from pathlib import Path
import ast
import pytest
from agent_0002_training import (TrainingStore, TrainingError, tokens,
    MAX_TOKENS, MAX_QUESTION_LENGTH, MAX_ANSWER_LENGTH)
from agent_0001_data import MAX_SENTENCE_LENGTH
from agent_0002_semantic import profile, similarity

CAT = 'mathe_grund'
Q = 'Was ist ein Rechteck?'
A = 'Ein Rechteck hat vier rechte Winkel.'


def train(store, q=Q, a=A, category=CAT):
    return store.train(category, q, a, [1] * len(tokens(q)))


@pytest.fixture
def store(tmp_path):
    return TrainingStore(tmp_path)


@pytest.mark.parametrize('question', [
    'Was versteht man unter einem Rechteck?',
    'Erkläre mir bitte, was ein Rechteck ist.',
    'Kannst du mir ein Rechteck erklären?',
    'Wie definiert man ein Rechteck?',
    'Was bedeutet der Begriff Rechteck?',
    'Was ist unter einem Rechteck zu verstehen?',
    'Was sind Rechtecke?',
    'Rechteck – was ist das?',
    'Erzähle mir etwas über Rechtecke.',
    'Wie lässt sich ein Rechteck definieren?',
])
def test_paraphrases(store, question):
    train(store)
    match = store.find_answer(CAT, question)
    assert match.answers == (A,)
    assert match.mode == 'semantisch' and match.question == Q
    assert 0.85 <= match.score < 1


@pytest.mark.parametrize('question', ['Was ist ein Rechtek?', 'Was ist ein Rechetck?'])
def test_typo(store, question):
    train(store)
    match = store.find_answer(CAT, question)
    assert match.answers == (A,)
    assert match.mode == 'unscharf'
    assert 0.85 <= match.score < 0.99


@pytest.mark.parametrize('question', [
    'Was ist ein Quadrat?', 'Was ist ein Dreieck?', 'Was ist kein Rechteck?',
    'Wie berechnet man ein Rechteck?', 'Was ist der Umfang eines Rechtecks?',
    'Was ist ein rotes Rechteck?', 'Welche Eigenschaften hat ein Rechteck?',
    'Was ist ein Rechteck ohne rechte Winkel?', 'Was ist ein Kreis?',
])
def test_different_meaning(store, question):
    train(store)
    assert not store.answer(CAT, question)


@pytest.mark.parametrize('trained,query', [
    ('Was ist eine Zahl unter 5?', 'Was ist eine Zahl über 5?'),
    ('Was ist 2+3?', 'Was ist 2-3?'),
    ('Was ist 2.5?', 'Was ist 2,5?'),
    ('Was ist C++?', 'Was ist C#?'),
    ('Was ist C++?', 'Was ist ++C?'),
    ('Was ist (a+b)*c?', 'Was ist a+(b*c)?'),
    ('Woran arbeiten Sie?', 'Woran arbeiten wir?'),
    ('Was ist ein Kreis?', 'Was ist ein Preis?'),
    ('Was ist RAM?', 'Was ist ROM?'),
    ('Was ist ein Widerstand mit 10 Ohm?', 'Was ist ein Widerstand mit 100 Ohm?'),
    ('Was ist ein Unterschied zwischen A und B?', 'Was ist ein Unterschied zwischen B und A?'),
])
def test_critical_distinctions(store, trained, query):
    train(store, trained)
    assert not store.answer(CAT, query)


def test_synonyms_and_category(store):
    train(store, 'Was ist ein Algorithmus?', 'Rechenvorschrift', 'informatik_programmieren')
    train(store, 'Was ist RAM?', 'Flüchtiger Speicher', 'informatik_allgemein')
    train(store, 'Wie berechnet man die Fläche eines Rechtecks?', 'A = a * b')
    assert store.answer('informatik_programmieren', 'Erkläre Algorithmen.') == ('Rechenvorschrift',)
    assert store.answer('informatik_allgemein', 'Was versteht man unter Arbeitsspeicher?') == ('Flüchtiger Speicher',)
    assert store.answer(CAT, 'Wie lautet die Formel für den Flächeninhalt eines Rechtecks?') == ('A = a * b',)
    assert not store.answer('technik', 'Was versteht man unter Arbeitsspeicher?')


def test_exact_priority_and_ambiguity(store):
    train(store)
    train(store, 'Definiere Rechteck.', 'Andere Antwort')
    assert store.find_answer(CAT, Q).mode == 'exakt'
    assert store.answer(CAT, Q) == (A,)
    match = store.find_answer(CAT, 'Erkläre Rechteck.')
    assert not match.answers and match.mode == 'mehrdeutig'
    train(store, 'Definiere Rechteck.', A)
    assert store.answer(CAT, 'Erkläre Rechteck.') == (A,)


def test_weights_affect_fuzzy_score(store):
    store.train(CAT, Q, A, [1, 0, 0, 0, 0])
    first = store.find_answer(CAT, 'Was ist ein Rechtek?')
    store.train(CAT, Q, A, [0, 0, 0, 1, 0])
    second = store.find_answer(CAT, 'Was ist ein Rechtek?')
    assert first.answers == second.answers == (A,)
    assert first.score > second.score


def test_both_maximums_and_reload(store):
    question = 'xx ' + ' '.join(['x'] * 2047)
    answer = ('Ä漢😀"\\\n' * 10666) + 'abcd'
    assert len(question) == MAX_QUESTION_LENGTH == 4096
    assert len(tokens(question)) == MAX_TOKENS == 2048
    assert len(answer) == MAX_ANSWER_LENGTH == 64000
    weights = [0.01] * 100 + [0] * (MAX_TOKENS - 100)
    result = store.train(CAT, question, answer, weights)
    assert result.total == 100000
    assert 'gewichte5(' in result.path.read_text(encoding='utf8')
    assert store.add_example(CAT, question)
    fresh = TrainingStore(store.data_dir)
    assert fresh.load_examples(CAT) == [question]
    assert fresh.answer(CAT, question) == (answer,)
    # Actual resolver must verify the stored weights, not a precomputed total.
    source = result.path.read_text(encoding='utf8')
    result.path.write_text(source.replace('gewichte5(1000, 1000,', 'gewichte5(999, 1000,', 1), encoding='utf8')
    assert not fresh.answer(CAT, question)


def test_limits_rejected_independently(store):
    for q in ('x' * 4097, 'x' + '!' * 2048):
        with pytest.raises(TrainingError):
            train(store, q)
        with pytest.raises(TrainingError):
            store.add_example(CAT, q)
        with pytest.raises(TrainingError):
            store.answer(CAT, q)
    with pytest.raises(TrainingError):
        train(store, Q, 'a' * 64001)
    assert MAX_SENTENCE_LENGTH == 800  # Agent 0001 untouched


def test_long_semantic_and_short_legacy_in_same_category(store):
    long = ' '.join(['begriffx'] * 300)
    q = 'Was ist ' + long + '?'
    # Long and short new records alongside each other.
    train(store, q, 'Lang')
    train(store)
    assert store.answer(CAT, 'Erkläre ' + long + '.') == ('Lang',)
    assert store.answer(CAT, 'Erkläre Rechteck.') == (A,)


def test_bad_weight_never_returned_semantically(store):
    result = store.train(CAT, Q, A, [.25] * 4 + [0])
    result.path.write_text(result.path.read_text().replace('gewichte5(25000, 25000, 25000, 25000, 0)', 'gewichte5(24999, 25000, 25000, 25000, 0)'), encoding='utf8')
    assert not store.answer(CAT, 'Erkläre Rechteck.')


def test_bundled_legacy_record_and_gui_integration():
    root = Path(__file__).parent
    assert 'vier rechten Winkeln' in TrainingStore(root / 'data').answer(CAT, 'Was versteht man unter einem Rechteck?')[0]
    gui = (root / 'agent_0002.py').read_text(encoding='utf8')
    ast.parse(gui)
    for name in ('find_answer(', 'MAX_QUESTION_LENGTH', 'MAX_TOKENS', 'MAX_ANSWER_LENGTH', 'Semantischer Treffer', 'Unscharfer Treffer', 'mehrdeutig', 'Trainierte Frage:'):
        assert name in gui
    assert '"agent_0002_semantic"' in (root / 'd64_dism.spec').read_text(encoding='utf8')
