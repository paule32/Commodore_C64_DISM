"""Stage 852: exact long division and minimal decimal periods via remainders."""
from fractions import Fraction
from math import gcd
import re

from math_solver_periodic import _frac, _step

MAX_INPUT = 512
MAX_DIGITS = 2000
TRACE_BUDGET = 64000
_FRACTION = re.compile(r'\s*(?P<n>[+-]?[0-9]+)\s*(?:/\s*(?P<d>[+-]?[0-9]+))?\s*')


def parse_fraction(text):
    if not isinstance(text, str) or not text.strip() or len(text) > MAX_INPUT:
        raise ValueError('Bitte einen Bruch mit höchstens 512 Zeichen eingeben, z. B. 611/495.')
    match = _FRACTION.fullmatch(text.replace('\N{MINUS SIGN}', '-').replace('\N{FRACTION SLASH}', '/'))
    if not match:
        raise ValueError('Format: 611/495, -22/7 oder 1/-8. Zähler und Nenner müssen ganze Zahlen sein; '
                         'auch ganze Zahlen allein sind möglich. Keine Dezimalzahlen, gemischten Zahlen oder Rechenausdrücke eingeben.')
    n, d = int(match['n']), int(match['d'] or '1')
    if d == 0:
        raise ValueError('Der Nenner darf nicht 0 sein. Eine Division durch null ist nicht definiert.')
    return n, d


def _division_trace(report, trace, denominator):
    # Keep every step for usual inputs. For large inputs retain the beginning
    # and end within the existing worker/MathJax report limits.
    priority = list(range(max(0, len(trace) - 8), len(trace))) + list(range(min(64, len(trace))))
    selected = {}
    budget = TRACE_BUDGET
    for i in dict.fromkeys(priority):
        previous, digit, remainder = trace[i]
        tex = rf'10\cdot {previous}={digit}\cdot {denominator}+{remainder}'
        plain = f'10 * {previous} = {digit} * {denominator} + {remainder}'
        cost = len(tex) + len(plain)
        if cost <= budget:
            selected[i] = tex, plain
            budget -= cost
    last = -1
    for i, formula in sorted(selected.items()):
        if i > last + 1:
            _step(report, 'Divisionsschritte zusammengefasst',
                  f'{i-last-1} berechnete Zwischenschritte werden aus Platzgründen nicht einzeln angezeigt. '
                  'Die Dezimalziffern und die Restfolge wurden vollständig ganzzahlig berechnet.')
        _step(report, f'Nachkommastelle {i+1}',
              f'Den bisherigen Rest mit 10 multiplizieren und durch den positiven Nenner teilen. '
              f'Die nächste Ziffer ist {trace[i][1]}; rechts steht der neue Rest.', formula)
        last = i
    if last < len(trace) - 1:
        _step(report, 'Divisionsschritte zusammengefasst',
              f'{len(trace)-last-1} weitere berechnete Zwischenschritte werden aus Platzgründen nicht einzeln angezeigt.')
    report.update(division_steps=len(trace), shown_division_steps=len(selected))


def solve_fraction_decimal(text, max_digits=MAX_DIGITS):
    report = {'title': 'Solver · Bruch → Dezimalzahl', 'status': 'unsolved',
              'complete': False, 'steps': []}
    try:
        n, d = parse_fraction(text)
        if type(max_digits) is not int or not 1 <= max_digits <= MAX_DIGITS:
            raise ValueError('Die Berechnungsgrenze muss zwischen 1 und 2000 Nachkommastellen liegen.')
    except ValueError as exc:
        report['status'] = 'invalid'
        _step(report, 'Eingabe prüfen', str(exc))
        return report

    value = Fraction(n, d)
    N, D = value.numerator, value.denominator
    sign = -1 if N < 0 else 1
    magnitude = abs(N)
    common = gcd(abs(n), abs(d))
    _step(report, 'Bruch lesen', 'Der Bruch wird ohne Gleitkomma-Rundung verarbeitet.',
          ('x=' + _frac(n, d), f'x = {n}/{d}'))
    _step(report, 'Vorzeichen normieren und kürzen',
          'Das Vorzeichen vor den Bruch ziehen und Zähler und Nenner durch ihren größten gemeinsamen Teiler teilen. '
          'Der gekürzte Nenner ist positiv.',
          (rf'g=\operatorname{{ggT}}({abs(n)},{abs(d)})={common}', f'g = ggT({abs(n)}, {abs(d)}) = {common}'),
          (rf'\sigma={sign},\qquad x=\sigma\frac{{|N|}}{{D}}=' + _frac(N, D),
           f'sigma = {sign}; x = {N}/{D}'))

    whole, remainder = divmod(magnitude, D)
    initial_remainder = remainder
    _step(report, 'Ganzzahligen Anteil bestimmen',
          'Den Betrag des Zählers durch den Nenner teilen. Der Quotient liefert den Vorkommateil; der Rest startet die Nachkommastellen.',
          (rf'{magnitude}={whole}\cdot {D}+{remainder},\qquad 0\leq {remainder}<{D}',
           f'{magnitude} = {whole} * {D} + {remainder}; 0 <= {remainder} < {D}'))
    if remainder:
        _step(report, 'Schriftliche Division',
              'Für jede Nachkommastelle gilt 10·Rest = Ziffer·Nenner + neuer Rest. '
              'Rest 0 beendet die Division. Sobald ein früherer Rest wiederkehrt, wiederholen sich ab dort alle weiteren Ziffern.',
              (r'10r_{i-1}=d_iD+r_i,\qquad 0\leq d_i\leq9,\quad 0\leq r_i<D',
               '10*r_(i-1) = d_i*D + r_i; 0 <= d_i <= 9; 0 <= r_i < D'))

    digits, seen, trace = [], {}, []
    while remainder and remainder not in seen and len(digits) < max_digits:
        seen[remainder] = len(digits)
        previous = remainder
        digit, remainder = divmod(10 * remainder, D)
        digits.append(str(digit))
        trace.append((previous, digit, remainder))
    _division_trace(report, trace, D)
    prefix_sign = '-' if sign < 0 else ''
    report.update(numerator=N, denominator=D, fraction=str(value), computed_digits=len(digits))

    if remainder and remainder not in seen:
        prefix = prefix_sign + str(whole) + ',' + ''.join(digits)
        L = len(digits)
        T = int(str(whole) + ''.join(digits))
        _step(report, 'Berechnungsgrenze erreicht',
              f'Nach {L} Nachkommastellen ist noch kein Rest wiedergekehrt. '
              'Die vollständige Periode ist noch nicht bestimmt; die folgende Ziffernfolge ist nur der berechnete Anfang und kein vollständiges Ergebnis.',
              (r'\text{Anfang: }' + prefix_sign + str(whole) + r'{,}' + ''.join(digits) + r'\ldots',
               'Berechneter Anfang: ' + prefix + '…'))
        _step(report, 'Exakte Grenze des berechneten Anfangs',
              'T ist der Vorkommablock mit allen bisher berechneten Nachkommaziffern, ohne Komma. '
              'Der Rest gibt den noch fehlenden Anteil exakt an. Das Ergebnis wird ausdrücklich als unvollständig gekennzeichnet.',
              (rf'|x|=\frac{{T}}{{10^{{{L}}}}}+\frac{{{remainder}}}{{{D}\cdot10^{{{L}}}}},\qquad '
               rf'\frac{{T}}{{10^{{{L}}}}}\leq|x|<\frac{{T+1}}{{10^{{{L}}}}}',
               f'abs(x) = T/10^{L} + {remainder}/({D}*10^{L}); T = {T}'))
        report.update(decimal_prefix=prefix, remainder=remainder, limit=max_digits, solutions=[])
        return report

    if remainder == 0:
        nonperiod = ''.join(digits)
        period = None
        _step(report, 'Endliche Dezimalzahl erkennen',
              'Der Rest ist 0. Die Division endet; es gibt keinen nichtleeren Periodenblock.',
              (rf'r_{{{len(digits)}}}=0', f'r_{len(digits)} = 0'))
    else:
        start = seen[remainder]
        nonperiod, period = ''.join(digits[:start]), ''.join(digits[start:])
        _step(report, 'Periode am wiederkehrenden Rest erkennen',
              f'Der Rest nach {len(digits)} Stellen ist derselbe wie nach {start} Stellen. '
              f'Die ersten {start} Nachkommastellen bilden die Vorperiode; die folgenden {len(period)} Stellen bilden die Periode. '
              'Da dies die erste Restwiederholung ist, ist der ausgegebene Periodenblock minimal.',
              (rf'r_{{{start}}}=r_{{{len(digits)}}}={remainder}\ne0,\qquad j={start},\quad k={len(period)}',
               f'r_{start} = r_{len(digits)} = {remainder} != 0; j = {start}; k = {len(period)}'))

    decimal_text = prefix_sign + str(whole)
    decimal_tex = prefix_sign + str(whole)
    if nonperiod or period is not None:
        decimal_text += ',' + nonperiod
        decimal_tex += r'{,}' + nonperiod
    if period is not None:
        decimal_text += '(' + period + ')'
        decimal_tex += r'\overline{' + period + '}'

    j, k = len(nonperiod), len(period or '')
    V = int(str(whole) + nonperiod)
    if period is not None:
        P = int(period)
        recovered = Fraction(sign * (V * (10**k - 1) + P), 10**j * (10**k - 1))
        _step(report, 'Rückprobe als exakter Bruch',
              'V enthält den Vorkommablock und die Vorperiode ohne Komma. P ist der Zahlenwert des Periodenblocks. '
              'Die Rückumwandlung mit der geometrischen Reihe muss wieder den gekürzten Ausgangsbruch liefern.',
              (rf'V={V},\quad P={P},\quad j={j},\quad k={k}',
               f'V = {V}; P = {P}; j = {j}; k = {k}'),
              (r'\sigma\frac{V(10^k-1)+P}{10^j(10^k-1)}=' + _frac(N, D),
               f'sigma*(V*(10^k-1)+P)/(10^j*(10^k-1)) = {N}/{D}'))
    else:
        recovered = Fraction(sign * V, 10**j)
        _step(report, 'Rückprobe als exakter Bruch',
              'Das Dezimaltrennzeichen entfernen und durch 10^j teilen. Vollständiges Kürzen liefert wieder den Ausgangsbruch.',
              (rf'\sigma\frac{{V}}{{10^j}}=' + _frac(sign * V, 10**j) + '=' + _frac(N, D),
               f'sigma*V/10^j = {sign * V}/{10**j} = {N}/{D}'))
    if recovered != value:
        raise ArithmeticError('Die exakte Rückprobe ist fehlgeschlagen.')

    _step(report, 'Exakte Dezimaldarstellung',
          'Der überstrichene Block wiederholt sich unendlich; in kopierbarer Schreibweise steht er in Klammern.'
          if period is not None else 'Endliche Darstellung ohne Rundung. Ganze Zahlen benötigen keine Nachkommastellen.',
          (_frac(N, D) + '=' + decimal_tex, f'{N}/{D} = {decimal_text}'))
    report.update(status='solved', complete=True, decimal_text=decimal_text, solutions=[decimal_text],
                  kind='periodic' if period is not None else 'finite',
                  decimal={'sign': sign, 'whole': str(whole), 'nonperiod': nonperiod, 'period': period, 'j': j, 'k': k},
                  initial_remainder=initial_remainder, verified=True)
    return report
