# -*- coding: utf-8 -*-
"""Five-place fixed-point weights, old and new Prolog records."""
from decimal import Decimal
from pathlib import Path
import shutil
import pytest
from agent_0002_training import (TrainingStore, TrainingError, weight_units,
    format_weight, tokens, question_key, _balanced_sum, WEIGHT_SCALE)

CAT = 'mathe_grund'
Q = 'Was ist ein Rechteck?'
A = 'Vier rechte Winkel.'


def test_all_spinbox_values():
    for i in range(100001):
        assert weight_units(i / 100000) == i
        assert weight_units(format_weight(i)) == i
    assert weight_units(0.1 + 0.2) == 30000
    assert weight_units(0.99999) == 99999
    assert weight_units(Decimal('0.12345')) == 12345
    assert format_weight(204800000) == '2048.00000'


@pytest.mark.parametrize('bad', ['0.000001', 0.123456, '0.99999999999999999999999999999',
    '-0.00001', '1.00001', 'NaN', 'Infinity', 'abc'])
def test_invalid_weights(bad):
    with pytest.raises(TrainingError):
        weight_units(bad)


def test_threshold_and_real_prolog(tmp_path):
    s = TrainingStore(tmp_path)
    with pytest.raises(TrainingError, match='0.99999'):
        s.train(CAT, Q, A, ['0.33333'] * 3 + [0, 0])
    assert not s.training_path(CAT, Q).exists()
    r = s.train(CAT, Q, A, ['0.33333', '0.33333', '0.33334', 0, 0])
    assert r.total == WEIGHT_SCALE
    text = r.path.read_text(encoding='utf8')
    assert 'gewichte5(33333, 33333, 33334, 0, 0)' in text
    assert '0.33334).' in text
    assert 'Summe >= 100000' in text
    fresh = TrainingStore(tmp_path)
    assert fresh.answer(CAT, Q) == (A,)
    assert fresh.answer(CAT, 'Erkläre Rechteck.') == (A,)
    r.path.write_text(text.replace('gewichte5(33333, 33333, 33334', 'gewichte5(33333, 33333, 33333'), encoding='utf8')
    assert not fresh.answer(CAT, Q)
    assert not fresh.answer(CAT, 'Erkläre Rechteck.')
    r = s.train(CAT, Q, A, ['0.33333', '0.33333', '0.33335', 0, 0])
    assert r.total == 100001 and r.replaced
    assert fresh.answer(CAT, Q) == (A,)


def test_legacy_and_new_records_same_category(tmp_path):
    root = Path(__file__).parent / 'data' / '0002' / CAT
    s = TrainingStore(tmp_path)
    dest = s.category_dir(CAT)
    shutil.copytree(root, dest)
    old = {p.name: p.read_bytes() for p in dest.glob('*.pl')}
    assert s.answer(CAT, Q)
    assert s.find_answer(CAT, 'Was ist ein Rechtek?').score == pytest.approx(.86)
    # Actual Stage 750 long flat format, with key-specific threshold 100.
    q = 'Was ist ' + ' '.join(['begriffx'] * 90) + '?'
    key = question_key(q)
    n = len(tokens(q))
    names = [f'W{i}' for i in range(n)]
    units = [100] + [0] * (n-1)
    p = s.training_path(CAT, q)
    p.write_text(f'trainingsfrage("{q}").\n'
        f'training("{key}", "Alt lang", gewichte({", ".join(map(str, units))})).\n'
        f'antwort("{key}", Antwort) :- training("{key}", Antwort, '
        f'gewichte({", ".join(names)})), Summe is {_balanced_sum(names)}, Summe >= 100.\n', encoding='utf8')
    old[p.name] = p.read_bytes()
    s.train(CAT, 'Was ist ein Kreis?', 'Rund', [.12345, .12345, .12345, .62965, 0])
    assert s.answer(CAT, 'Erkläre Kreis.') == ('Rund',)
    assert s.answer(CAT, q) == ('Alt lang',)
    assert s.answer(CAT, 'Erkläre ' + ' '.join(['begriffx'] * 90) + '.') == ('Alt lang',)
    assert s.answer(CAT, 'Erkläre Rechteck.')
    assert all((dest / name).read_bytes() == data for name, data in old.items())


def test_fuzzy_precision(tmp_path):
    s = TrainingStore(tmp_path)
    for weight in (.12345, .12346):
        s.train(CAT, Q, A, [1, 0, 0, weight, 0])
        match = s.find_answer(CAT, 'Was ist ein Rechtek?')
        assert match.answers == (A,)
        assert match.score == pytest.approx(.91 - .05 * weight)


def test_2048_five_decimal_weights(tmp_path):
    q = 'xx ' + ' '.join(['x'] * 2047)
    answer = 'ä' * 64000
    s = TrainingStore(tmp_path)
    weights = ['0.00049'] * 2047 + ['0.00001']
    assert sum(map(weight_units, weights)) == 100304
    r = s.train(CAT, q, answer, weights)
    assert r.total == 100304
    assert s.answer(CAT, q) == (answer,)
