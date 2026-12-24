"""Stage 853: bounded rational arithmetic parser and exact teaching trace."""
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, lcm
import re
from math_solver_periodic import _step, _frac

MAX_INPUT = 512
MAX_DEPTH = 32


@dataclass
class Node:
    op: str
    left: object
    right: object = None


class FractionParser:
    def __init__(self, source):
        if not isinstance(source, str) or not source.strip() or len(source) > MAX_INPUT:
            raise ValueError('Bitte eine Bruchaufgabe mit höchstens 512 Zeichen eingeben.')
        source = source.translate(str.maketrans({'−':'-', '×':'*', '·':'*', '÷':'/', ':':'/', '⁄':'/'}))
        if re.search(r'[^0-9+*/()\s-]', source):
            raise ValueError('Nur ganze Zahlen, +, -, *, / und Klammern verwenden. Brüche z. B. als 1/2 schreiben; keine Variablen oder Dezimalzahlen.')
        self.tokens = re.findall(r'[0-9]+|[^\s]', source)
        self.i = 0

    def take(self):
        token = self.peek()
        self.i += 1
        return token

    def peek(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else ''

    def parse(self):
        node = self.expression(0)
        if self.peek():
            raise ValueError('Unerwartetes Zeichen oder fehlendes Rechenzeichen. Zwischen Klammern ausdrücklich * schreiben; gemischte Zahlen z. B. als (1+1/2) eingeben.')
        return node

    def expression(self, depth):
        node = self.product(depth)
        while self.peek() in ('+', '-'):
            op = self.take()
            node = Node(op, node, self.product(depth))
        return node

    def product(self, depth):
        node = self.atom(depth)
        while self.peek() in ('*', '/'):
            op = self.take()
            node = Node(op, node, self.atom(depth))
        return node

    def atom(self, depth):
        if depth > MAX_DEPTH:
            raise ValueError('Klammern oder Vorzeichen sind zu tief verschachtelt (höchstens 32 Ebenen).')
        token = self.take()
        if token in ('+', '-'):
            return Node('sign', token, self.atom(depth+1))
        if token == '(':
            node = self.expression(depth+1)
            if self.take() != ')':
                raise ValueError('Eine schließende Klammer fehlt.')
            return Node('group', node)
        if token and token.isascii() and token.isdigit():
            return Node('number', int(token))
        raise ValueError('Hier wird eine ganze Zahl oder ein geklammerter Bruch erwartet.')


def _tex(node):
    if node.op == 'number':
        return str(node.left)
    if node.op == 'group':
        return r'\left(' + _tex(node.left) + r'\right)'
    if node.op == 'sign':
        return node.left + r'\left(' + _tex(node.right) + r'\right)'
    if node.op == '/':
        return _frac(_tex(node.left), _tex(node.right))
    return r'\left(' + _tex(node.left) + {'+':'+', '-':'-', '*':r'\cdot'}[node.op] + _tex(node.right) + r'\right)'


def _value_tex(value):
    return _frac(value.numerator, value.denominator)


def _evaluate(node, report):
    if node.op == 'number':
        return Fraction(node.left)
    if node.op == 'group':
        return _evaluate(node.left, report)
    if node.op == 'sign':
        operand = _evaluate(node.right, report)
        value = -operand if node.left == '-' else operand
        _step(report, 'Vorzeichen anwenden', 'Das Vorzeichen gilt für den gesamten folgenden Ausdruck.',
              (node.left + r'\left(' + _value_tex(operand) + r'\right)=' + _value_tex(value),
               f'{node.left}({operand}) = {value}'))
        return value
    A, B = _evaluate(node.left, report), _evaluate(node.right, report)
    a, b, c, d = A.numerator, A.denominator, B.numerator, B.denominator
    if node.op in ('+', '-'):
        common = lcm(b, d)
        u, v = common // b, common // d
        _step(report, 'Gemeinsamen Nenner bestimmen', 'Das kleinste gemeinsame Vielfache der positiven Nenner verwenden.',
              (rf'\operatorname{{kgV}}({b},{d})={common}', f'kgV({b}, {d}) = {common}'))
        _step(report, 'Brüche erweitern', 'Zähler und Nenner jedes Bruchs mit demselben Faktor multiplizieren.',
              (_frac(a,b) + '=' + _frac(rf'{a}\cdot {u}', rf'{b}\cdot {u}') + '=' + _frac(a*u,common),
               f'{A} = ({a}*{u})/({b}*{u}) = {a*u}/{common}'),
              (_frac(c,d) + '=' + _frac(rf'{c}\cdot {v}', rf'{d}\cdot {v}') + '=' + _frac(c*v,common),
               f'{B} = ({c}*{v})/({d}*{v}) = {c*v}/{common}'))
        numerator = a*u + c*v if node.op == '+' else a*u - c*v
        denominator = common
        title = 'Zähler addieren' if node.op == '+' else 'Zähler subtrahieren'
        _step(report, title, 'Bei gleichem Nenner werden nur die Zähler verrechnet.',
              (_frac(a*u,common) + node.op + r'\left(' + _frac(c*v,common) + r'\right)=' +
               _frac(f'{a*u}'+node.op+f'({c*v})', common) + '=' + _frac(numerator,denominator),
               f'{a*u}/{common} {node.op} ({c*v}/{common}) = {numerator}/{denominator}'))
    elif node.op == '*':
        numerator, denominator = a*c, b*d
        _step(report, 'Brüche multiplizieren', 'Zähler mit Zähler und Nenner mit Nenner multiplizieren.',
              (_value_tex(A) + r'\cdot\left(' + _value_tex(B) + r'\right)=' +
               _frac(rf'{a}\cdot({c})', rf'{b}\cdot {d}') + '=' + _frac(numerator,denominator),
               f'({A}) * ({B}) = ({a}*{c})/({b}*{d}) = {numerator}/{denominator}'))
    else:
        if B == 0:
            raise ValueError('Division durch 0: Der Divisor ergibt 0. Auch ein zusammengesetzter Nenner darf nicht 0 sein.')
        numerator, denominator = a*d, b*c
        _step(report, 'Durch einen Bruch dividieren', 'Der Divisor muss ungleich 0 sein. Durch ihn teilen bedeutet mit seinem Kehrwert multiplizieren.',
              (_value_tex(B) + r'\ne0,\qquad\frac{1}{' + _value_tex(B) + '}=' + _frac(d,c),
               f'Divisor {B} != 0; Kehrwert = {d}/{c}'),
              (_value_tex(A) + r'\div\left(' + _value_tex(B) + r'\right)=' +
               _value_tex(A) + r'\cdot' + _frac(d,c) + '=' + _frac(numerator,denominator),
               f'({A}) / ({B}) = ({a}/{b}) * ({d}/{c}) = {numerator}/{denominator}'))
    result = Fraction(numerator, denominator)
    divisor = gcd(abs(numerator), abs(denominator))
    _step(report, 'Kürzen und Vorzeichen normieren',
          'Zähler und Nenner durch ihren größten gemeinsamen Teiler teilen. Ein negatives Nenner-Vorzeichen in den Zähler ziehen.',
          (rf'g=\operatorname{{ggT}}({abs(numerator)},{abs(denominator)})={divisor}',
           f'g = ggT({abs(numerator)}, {abs(denominator)}) = {divisor}'),
          (_frac(numerator,denominator) + '=' + _value_tex(result),
           f'{numerator}/{denominator} = {result.numerator}/{result.denominator}'))
    # Bound report growth as well as input size; never silently omit operations.
    if sum(len(t) for step in report['steps'] for key in ('tex','plain') for t in step[key]) > 200000:
        raise OverflowError('Der vollständige Rechenweg ist für die Anzeige zu umfangreich. Bitte die Aufgabe in kleinere Teilaufgaben zerlegen.')
    return result


def solve_fractions(text):
    report = {'title':'Solver · Bruchrechnung', 'status':'unsolved', 'complete':False, 'steps':[]}
    try:
        tree = FractionParser(text).parse()
        _step(report, 'Bruchaufgabe und Reihenfolge',
              'Klammern zuerst, dann Multiplikation/Division, dann Addition/Subtraktion. Gleichrangige Operationen von links nach rechts. '
              'Ein Schrägstrich ist eine Division: 1/2/3 bedeutet (1/2)/3. Für die Division durch einen Bruch z. B. (1/2)/(3/4) eingeben.',
              (_tex(tree), text.strip()))
        result = _evaluate(tree, report)
        _step(report, 'Vollständig gekürztes Ergebnis', 'Exaktes Ergebnis ohne Gleitkomma-Rundung; der Nenner ist positiv und zu dem Zähler teilerfremd.',
              ('x=' + _value_tex(result) + ('=' + str(result.numerator) if result.denominator == 1 else ''),
               f'Ergebnis = {result.numerator}/{result.denominator}'))
        report.update(status='solved', complete=True, numerator=result.numerator, denominator=result.denominator,
                      fraction=str(result), solutions=[str(result)])
    except ValueError as exc:
        report['status']='invalid'
        _step(report, 'Eingabe prüfen', str(exc))
    except (OverflowError, RecursionError):
        _step(report, 'Rechenweg zu umfangreich', 'Bitte die Aufgabe in kleinere Teilaufgaben zerlegen. Es wird kein vollständiges Ergebnis behauptet.')
    return report
