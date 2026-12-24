"""Stage 851: exact decimal fractions with an explicit repeating digit block.

Only bounded ASCII digit strings are parsed. No float, eval or expression parser
is used; leading zeroes are retained until their positional lengths are known.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
import re

MAX_INPUT = 512
_DECIMAL = re.compile(
    r'(?P<sign>[+-]?)(?P<whole>[0-9]+)'
    r'(?:[.,](?P<nonperiod>[0-9]*)(?:\((?P<period>[0-9]+)\))?)?'
)


@dataclass(frozen=True)
class DecimalParts:
    sign: int
    whole: str
    nonperiod: str
    period: str | None

    @property
    def j(self):
        return len(self.nonperiod)

    @property
    def k(self):
        return len(self.period or '')


def parse_decimal(text):
    if not isinstance(text, str) or not text.strip() or len(text) > MAX_INPUT:
        raise ValueError('Bitte eine Dezimalzahl mit höchstens 512 Zeichen eingeben, z. B. 1,2(34).')
    source = text.strip().replace('\N{MINUS SIGN}', '-')
    match = _DECIMAL.fullmatch(source)
    if not match or (match['nonperiod'] == '' and match['period'] is None):
        raise ValueError(
            'Format: 1,2(34), -0,(003) oder 12.34(56). Die Ziffern in Klammern '
            'bilden die Periode; Komma und Punkt sind Dezimaltrennzeichen. '
            'Endliche Dezimalzahlen und ganze Zahlen sind ebenfalls möglich. '
            'Keine Auslassungspunkte, Formeln oder Tausendertrennzeichen verwenden.'
        )
    return DecimalParts(-1 if match['sign'] == '-' else 1, match['whole'],
                        match['nonperiod'] or '', match['period'])


def _step(report, title, text, *formulas):
    """Use the existing report contract, with readable plain-text alternatives."""
    report['steps'].append({'title': title, 'text': text,
                            'tex': [tex for tex, plain in formulas],
                            'plain': [plain for tex, plain in formulas]})


def _frac(numerator, denominator):
    return r'\frac{' + str(numerator) + '}{' + str(denominator) + '}'


def solve_periodic(text):
    report = {'title': 'Solver · Periodische Dezimalzahl', 'status': 'unsolved',
              'complete': False, 'steps': []}
    try:
        p = parse_decimal(text)
    except ValueError as exc:
        report['status'] = 'invalid'
        _step(report, 'Eingabe prüfen', str(exc))
        return report

    V = int(p.whole + p.nonperiod)
    scale = 10 ** p.j
    sign_tex = '-' if p.sign < 0 else ''
    digits_tex = p.whole
    digits_plain = p.whole
    if p.nonperiod or p.period is not None:
        digits_tex += r'{,}' + p.nonperiod
        digits_plain += ',' + p.nonperiod
    if p.period is not None:
        digits_tex += r'\overline{' + p.period + '}'
        digits_plain += '(' + p.period + ')'
    _step(report, 'Dezimalzahl lesen',
          'Der überstrichene Ziffernblock wiederholt sich unendlich oft; '
          'die Eingabeklammern kennzeichnen ausschließlich diesen Periodenblock.'
          if p.period is not None else 'Endliche Dezimalzahl: Der Stellenwert bestimmt den Zehnerpotenz-Nenner.',
          ('x=' + sign_tex + digits_tex, 'x = ' + sign_tex + digits_plain))

    _step(report, 'Vorzeichen und Stellenwerte',
          'σ ist das Vorzeichen. j zählt die nichtperiodischen Nachkommastellen; '
          'k zählt alle Periodenziffern, einschließlich führender Nullen.'
          if p.period is not None else 'σ ist das Vorzeichen; j zählt sämtliche Nachkommastellen.',
          (rf'\sigma={p.sign},\quad j={p.j}' + (rf',\quad k={p.k}' if p.period is not None else ''),
           f'sigma = {p.sign}; j = {p.j}' + (f'; k = {p.k}' if p.period is not None else '')))
    _step(report, 'Nichtperiodischen Teil zusammenfassen',
          'V entsteht durch Entfernen des Dezimaltrennzeichens vor Beginn der Periode. '
          'Der Nenner 10^j berücksichtigt auch führende oder nachgestellte Nullen.',
          (rf'V={V},\qquad A=\frac{{V}}{{10^j}}=' + _frac(V, scale),
           f'V = {V}; A = V / 10^j = {V}/{scale}'))

    if p.period is not None:
        P = int(p.period)
        factor = 10 ** p.k - 1
        _step(report, 'Periodenblock als Zahl',
              f'Der Block „{p.period}“ hat {p.k} Stellen. Sein Zahlenwert ist P; '
              'die erste Kopie beginnt direkt nach den j nichtperiodischen Nachkommastellen.',
              (rf'P={P},\qquad B_0=\frac{{P}}{{10^{{j+k}}}}=' + _frac(P, 10 ** (p.j + p.k)),
               f'P = {P}; erster Periodenbeitrag = {P}/10^({p.j}+{p.k})'))
        _step(report, 'Geometrische Reihe aufstellen',
              'Jede weitere Kopie ist um k Stellen nach rechts verschoben. '
              'Deshalb wird jeder Beitrag mit q = 10^(−k) multipliziert.',
              (r'q=10^{-k}=10^{-'+str(p.k)+r'},\qquad 0<q<1',
               f'q = 10^(-{p.k}); 0 < q < 1'),
              (r'R=\frac{P}{10^{j+k}}\sum_{r=0}^{\infty}(10^{-k})^r',
               'R = P / 10^(j+k) * sum(r=0..infinity, (10^(-k))^r)'))
        _step(report, 'Unendliche Reihe auswerten',
              'Da |q| < 1 gilt, konvergiert die geometrische Reihe zu 1/(1−q).',
              (r'\sum_{r=0}^{\infty}q^r=\frac{1}{1-q}',
               'sum(r=0..infinity, q^r) = 1/(1-q)'),
              (r'R=\frac{P}{10^{j+k}}\frac{1}{1-10^{-k}}'
               r'=\frac{P}{10^j(10^k-1)}=' + _frac(P, scale * factor),
               f'R = P / (10^j * (10^k-1)) = {P}/{scale * factor}'))
        _step(report, 'Auf gemeinsamen Nenner bringen',
              'Nichtperiodischen Teil und Periodenanteil addieren und das Vorzeichen anwenden.',
              (r'x=\sigma\left(\frac{V}{10^j}+\frac{P}{10^j(10^k-1)}\right)'
               r'=\sigma\frac{V(10^k-1)+P}{10^j(10^k-1)}',
               'x = sigma * (V*(10^k-1)+P) / (10^j*(10^k-1))'),
              ('x=' + str(p.sign) + r'\cdot' + _frac(rf'{V} \cdot {factor} + {P}', rf'{scale} \cdot {factor}'),
               f'x = {p.sign} * ({V}*{factor}+{P}) / ({scale}*{factor})'))
        numerator = p.sign * (V * factor + P)
        denominator = scale * factor
    else:
        numerator, denominator = p.sign * V, scale
        _step(report, 'Endlichen Dezimalbruch bilden',
              'Das Vorzeichen auf den Zähler anwenden. Alle Stellen werden ganzzahlig verarbeitet.',
              (r'x=\sigma\frac{V}{10^j}=' + _frac(numerator, denominator),
               f'x = sigma * V / 10^j = {numerator}/{denominator}'))

    divisor = gcd(abs(numerator), denominator)
    N, D = numerator // divisor, denominator // divisor
    value = Fraction(N, D)
    _step(report, 'Bruch vollständig kürzen',
          'Zähler und Nenner durch ihren größten gemeinsamen Teiler teilen.'
          if divisor > 1 else 'Der größte gemeinsame Teiler ist 1; der Bruch ist bereits vollständig gekürzt.',
          (rf'g=\operatorname{{ggT}}({abs(numerator)},{denominator})={divisor}',
           f'g = ggT({abs(numerator)}, {denominator}) = {divisor}'),
          ('x=' + _frac(numerator, denominator) + '=' +
           _frac(rf'{numerator}\mathbin{{:}}{divisor}', rf'{denominator}\mathbin{{:}}{divisor}') + '=' + _frac(N, D),
           f'x = {numerator}/{denominator} = ({numerator}:{divisor})/({denominator}:{divisor}) = {N}/{D}'))

    # Independent subtraction identity: shift to align the repeated tails.
    if p.period is not None:
        full = int(p.whole + p.nonperiod + p.period)
        expected = p.sign * (full - V)
        actual = (10 ** (p.j + p.k) - scale) * value
        assert actual == expected
        _step(report, 'Exakte Probe durch Periodenverschiebung',
              'Bei 10^(j+k)·x und 10^j·x sind die unendlichen Nachkommateile gleich. '
              'Die Subtraktion hebt sie auf; der gekürzte Bruch muss dieselbe Differenz liefern.',
              (r'(10^{j+k}-10^j)x=\sigma(W-V),\qquad W=' + str(full),
               f'(10^(j+k)-10^j)*x = sigma*(W-V); W = {full}'),
              (rf'({10 ** (p.j + p.k)}-{scale})\cdot' + _frac(N, D) + rf'={expected}',
               f'({10 ** (p.j + p.k)}-{scale}) * ({N}/{D}) = {expected}'))
    else:
        assert value * scale == numerator
        _step(report, 'Exakte Probe', 'Mit 10^j multiplizieren; das Ergebnis muss wieder der vorzeichenbehaftete ganzzahlige Ziffernblock sein.',
              (str(scale) + r'\cdot' + _frac(N, D) + '=' + str(numerator),
               f'{scale} * ({N}/{D}) = {numerator}'))
    _step(report, 'Exakter Bruch',
          'Der Nenner ist positiv. Zähler und Nenner sind teilerfremd. '
          'Auch Nuller- und Neunerperioden sind damit exakt erfasst.',
          ('x=' + _frac(N, D) + ('=' + str(N) if D == 1 else ''),
           f'x = {N}/{D}' + (f' = {N}' if D == 1 else '')))
    report.update(status='solved', complete=True, numerator=N, denominator=D,
                  fraction=str(value), solutions=[str(value)],
                  decimal={'sign': p.sign, 'whole': p.whole, 'nonperiod': p.nonperiod,
                           'period': p.period, 'j': p.j, 'k': p.k})
    return report
