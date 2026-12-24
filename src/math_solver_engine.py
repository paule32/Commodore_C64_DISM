"""Stage 846: bounded algebra parser and educational equation solver.

This module is used only by the disposable worker, never by the GUI thread.
No eval, sympify(string), or parse_expr: input is parsed by a small grammar.
"""
from dataclasses import dataclass, field
import re
import sympy as s
from sympy.calculus.util import continuous_domain

MODES = ('zero', 'equation', 'polynomial', 'division', 'system', 'inequality', 'inequality_system')
TITLES = {'zero': 'Nullstelle', 'equation': 'Gleichung', 'polynomial': 'Polynom', 'division': 'Division', 'system': 'Gleichungssystem'}
MAX_INPUT = 512
MAX_DEGREE = 32
FUNCTIONS = {'sqrt': s.sqrt, 'sin': s.sin, 'cos': s.cos, 'tan': s.tan,
             'exp': s.exp, 'log': s.log, 'ln': s.log, 'abs': s.Abs}
CONSTANTS = {'pi': s.pi, 'e': s.E, 'E': s.E, 'i': s.I, 'I': s.I}
TOKEN = re.compile(r'\s*(?:(\d+(?:\.\d+)?|\.\d+)|([a-zA-Z]+)|(\*\*|[+*/^()=\-]))')


class InputError(ValueError):
    pass


@dataclass
class Parsed:
    lhs: object
    rhs: object
    symbol: object
    denominators: list = field(default_factory=list)
    constraints: list = field(default_factory=list)
    explicit_equation: bool = False


class Parser:
    def __init__(self, text, variable='x', domain='real'):
        if not re.fullmatch('[a-zA-Z]', variable or '') or variable in CONSTANTS:
            raise InputError('Die Unbekannte muss ein einzelner Buchstabe sein; e und i sind Konstanten.')
        if not isinstance(text, str) or not text.strip():
            raise InputError('Bitte einen Term oder eine Gleichung eingeben.')
        if len(text) > MAX_INPUT:
            raise InputError(f'Die Eingabe darf höchstens {MAX_INPUT} Zeichen enthalten.')
        if domain not in ('real', 'complex'):
            raise InputError('Unbekannter Zahlenbereich.')
        self.real = domain == 'real'
        self.symbols = {}
        self.x = self.symbol(variable)
        self.denominators, self.constraints = [], []
        self.tokens = []
        self.pos = self.depth = 0
        text = text.strip().replace('−', '-').replace('×', '*').replace('·', '*').replace('÷', '/')
        end = 0
        while end < len(text):
            m = TOKEN.match(text, end)
            if not m:
                raise InputError(f'Nicht unterstütztes Zeichen an Position {end + 1}. Dezimalzahlen bitte mit Punkt schreiben.')
            number, name, op = m.groups()
            if number:
                if len(number) > 40:
                    raise InputError('Eine Zahl darf höchstens 40 Zeichen enthalten.')
                self.tokens.append(('number', number))
            elif name:
                if name in FUNCTIONS:
                    self.tokens.append(('function', name))
                elif name in CONSTANTS:
                    self.tokens.append(('constant', name))
                else:
                    # Conventional single-letter algebra: 3ab means 3*a*b.
                    self.tokens.extend(('constant' if c in CONSTANTS else 'symbol', c) for c in name)
            else:
                self.tokens.append((op.replace('**', '^'), op))
            end = m.end()
        if len(self.tokens) > 220:
            raise InputError('Die Eingabe enthält zu viele Bestandteile (höchstens 220).')
        self.tokens.append(('end', ''))

    def symbol(self, name):
        if name not in self.symbols:
            self.symbols[name] = s.Symbol(name, real=True) if self.real else s.Symbol(name)
        return self.symbols[name]

    def kind(self):
        return self.tokens[self.pos][0]

    def take(self, kind):
        if self.kind() != kind:
            raise InputError(f'Erwartet: {kind}; gefunden: {self.tokens[self.pos][1] or "Eingabeende"}.')
        value = self.tokens[self.pos][1]
        self.pos += 1
        return value

    def parse(self):
        lhs = self.sum()
        explicit = self.kind() == '='
        rhs = s.S.Zero
        if explicit:
            self.take('=')
            rhs = self.sum()
        self.take('end')
        if len(self.symbols) > 8:
            raise InputError('Bitte höchstens acht unterschiedliche Variablen und Parameter verwenden.')
        return Parsed(lhs, rhs, self.x, self.denominators, self.constraints, explicit)

    def sum(self):
        self.depth += 1
        if self.depth > 24:
            raise InputError('Die Klammerung ist zu tief (höchstens 24 Ebenen).')
        value = self.product()
        while self.kind() in ('+', '-'):
            op = self.kind()
            self.take(op)
            right = self.product()
            if op == '-':
                right = s.Mul(-1, right, evaluate=False)
            value = s.Add(value, right, evaluate=False)
        self.depth -= 1
        return value

    def product(self):
        value = self.unary()
        while self.kind() in ('*', '/', 'number', 'symbol', 'constant', 'function', '('):
            op = self.kind()
            if op in ('*', '/'):
                self.take(op)
            right = self.unary()
            if op == '/':
                self.denominators.append(right)
                right = s.Pow(right, -1, evaluate=False)
            value = s.Mul(value, right, evaluate=False)
        return value

    def unary(self):
        if self.kind() in ('+', '-'):
            op = self.kind()
            self.take(op)
            return s.Mul(-1, self.unary(), evaluate=False) if op == '-' else self.unary()
        base = self.atom()
        if self.kind() == '^':
            self.take('^')
            exponent = self.unary()
            # Keep even nested powers bounded before constructing huge integers.
            if exponent.is_number:
                exponent = s.simplify(exponent)
                if not exponent.is_real or abs(exponent) > MAX_DEGREE:
                    raise InputError(f'Numerische Exponenten müssen reell und zwischen -{MAX_DEGREE} und {MAX_DEGREE} liegen.')
                if exponent.is_negative:
                    self.denominators.append(base)
                if self.real and exponent.is_Rational and exponent.q % 2 == 0:
                    self.constraints.append(s.Ge(base, 0, evaluate=False))
            base = s.Pow(base, exponent, evaluate=False)
        return base

    def atom(self):
        kind = self.kind()
        if kind == 'number':
            return s.Rational(self.take(kind))
        if kind == 'symbol':
            return self.symbol(self.take(kind))
        if kind == 'constant':
            return CONSTANTS[self.take(kind)]
        if kind == '(':
            self.take('(')
            value = self.sum()
            self.take(')')
            return value
        if kind == 'function':
            name = self.take(kind)
            self.take('(')
            arg = self.sum()
            self.take(')')
            if name in ('log', 'ln'):
                self.constraints.append(s.Gt(arg, 0, evaluate=False) if self.real else s.Ne(arg, 0, evaluate=False))
            if name == 'sqrt' and self.real:
                self.constraints.append(s.Ge(arg, 0, evaluate=False))
            if name == 'tan':
                self.denominators.append(s.cos(arg))
            return FUNCTIONS[name](arg, evaluate=False)
        raise InputError('Zahl, Variable oder Klammer erwartet. Funktionen benötigen Klammern, z. B. sin(x).')


def parse_equation(text, variable='x', domain='real'):
    return Parser(text, variable, domain).parse()


def _term_estimate(expr):
    """Avoid an uncontrolled multinomial expansion before asking SymPy."""
    if expr.is_Add:
        count = sum(_term_estimate(a) for a in expr.args)
    elif expr.is_Mul:
        count = 1
        for a in expr.args:
            count *= _term_estimate(a)
            if count > 10000:
                break
    elif expr.is_Pow and expr.exp.is_Integer and 0 < expr.exp <= MAX_DEGREE:
        count = min(10001, _term_estimate(expr.base) ** int(expr.exp))
        # A univariate binomial power expands to n+1 terms, not 2**n.
        if len(expr.free_symbols) <= 1:
            count = min(count, MAX_DEGREE + 1)
    else:
        count = 1
    if count > 10000:
        raise InputError('Der Term würde zu viele Teilprodukte erzeugen. Bitte zuerst vereinfachen.')
    return count


def _step(report, title, text='', *expressions):
    report['steps'].append({'title': title, 'text': text,
                            'tex': [s.latex(v) for v in expressions],
                            'plain': [str(v) for v in expressions]})


def _eq(a, b=0):
    return s.Eq(a, b, evaluate=False)


def _restrictions(parsed):
    restrictions = [s.Ne(v, 0, evaluate=False) for v in parsed.denominators]
    restrictions += parsed.constraints
    return list(dict.fromkeys(restrictions))


def _low_degree_cases(a, b, c, domain, conditions=()):
    """All coefficient cases, including vanishing leading coefficients."""
    cases = []
    def add(cond, roots):
        condition = s.simplify(s.And(*conditions, *cond))
        if condition is not s.false:
            cases.append((condition, roots))
    if a != 0:
        d = s.factor(b*b-4*a*c)
        cond = [s.Ne(a, 0)]
        if domain == 'real':
            add(cond+[s.Ge(d, 0)], s.FiniteSet(s.simplify((-b-s.sqrt(d))/(2*a)), s.simplify((-b+s.sqrt(d))/(2*a))))
            add(cond+[s.Lt(d, 0)], s.S.EmptySet)
        else:
            add(cond, s.FiniteSet(s.simplify((-b-s.sqrt(d))/(2*a)), s.simplify((-b+s.sqrt(d))/(2*a))))
        if a.is_zero is False:
            return cases
        conditions = (*conditions, s.Eq(a, 0))
    if b != 0:
        add([s.Ne(b, 0)], s.FiniteSet(s.cancel(-c/b)))
        if b.is_zero is False:
            return cases
    base = s.S.Reals if domain == 'real' else s.S.Complexes
    add([s.Eq(b, 0), s.Eq(c, 0)], base)
    add([s.Eq(b, 0), s.Ne(c, 0)], s.S.EmptySet)
    return cases


def _divide_task(report, p):
    if p.explicit_equation:
        raise InputError('Für eine Divisionsaufgabe bitte einen Bruchterm ohne Gleichheitszeichen eingeben. Zum Lösen einer Bruchgleichung „Gleichung lösen“ wählen.')
    if not p.denominators:
        raise InputError('Bitte eine Division eingeben, z. B. (x^3-1)/(x-1) oder 12/3.')
    x=p.symbol
    num,den=s.fraction(s.together(p.lhs))
    conditional=False
    if num.is_polynomial(x) and den.is_polynomial(x):
        n,d=s.Poly(num,x),s.Poly(den,x)
        if max(n.degree(),d.degree())>MAX_DEGREE:
            raise InputError(f'Polynomdivision wird bis Grad {MAX_DEGREE} unterstützt.')
        if d.is_zero:
            raise InputError('Division durch null ist nicht definiert.')
        if d.LC().is_zero is None:
            conditional=True
            _step(report,'Parameterbedingung','Die folgende Polynomdivision gilt bei diesem von null verschiedenen Leitkoeffizienten. Für den Sonderfall null bitte den Parameterwert einsetzen und erneut rechnen.',s.Ne(d.LC(),0,evaluate=False))
        quotient=s.S.Zero
        remainder=n.as_expr()
        divisor=d.as_expr()
        for number in range(MAX_DEGREE+1):
            r=s.Poly(remainder,x)
            if r.is_zero or r.degree()<d.degree():
                break
            term=s.cancel(r.LC()/d.LC())*x**(r.degree()-d.degree())
            previous=remainder
            remainder=s.expand(s.cancel(remainder-term*divisor))
            quotient+=term
            product=s.Mul(term,divisor,evaluate=False)
            _step(report,'Divisionsschritt '+str(number+1),'Führende Terme dividieren, den Divisor mit diesem Teilquotienten multiplizieren und abziehen.',
                  _eq(s.Symbol('q_'+str(number+1)),term),_eq(previous,s.Add(product,remainder,evaluate=False)))
        quotient=s.factor(quotient)
        remainder=s.factor(remainder)
        _step(report,'Quotient und Rest','Dividend = Divisor · Quotient + Rest. Der Restgrad ist kleiner als der Divisorgrad.',
              _eq(s.Symbol('Q'),quotient),_eq(s.Symbol('R'),remainder),
              _eq(num,s.Add(s.Mul(divisor,quotient,evaluate=False),remainder,evaluate=False)))
        result=s.Add(quotient,s.Mul(remainder,s.Pow(divisor,-1,evaluate=False),evaluate=False),evaluate=False) if remainder!=0 else quotient
    else:
        result=s.cancel(p.lhs)
    _step(report,'Ergebnis der Division','Gültig unter allen ursprünglichen Definitionsbedingungen; ausgeschlossene Nennerwerte bleiben ausgeschlossen.',_eq(p.lhs,result))
    report['status']='conditional' if conditional else 'solved'
    return report


def solve_task(text, mode='equation', variable='x', domain='real', order=1, lower=None, upper=None, dependent='y', initial='', coordinate_depth=4, coordinate_budget=96):
    if mode=='adaptive_overlapping_rational_system':
        from math_solver_adaptive_rational import solve_adaptive_rational
        return solve_adaptive_rational(text,coordinate_depth,coordinate_budget)
    if mode=='multistage_overlapping_rational_system':
        from math_solver_multistage_rational import solve_multistage_rational
        return solve_multistage_rational(text,coordinate_depth)
    if mode=='higher_overlapping_rational_system':
        from math_solver_overlapping_rational import solve_higher_overlapping_rational
        return solve_higher_overlapping_rational(text)
    if mode=='rational_equation_system':
        from math_solver_system import solve_rational_system
        return solve_rational_system(text)
    if mode=='overlapping_rational_system':
        from math_solver_overlapping_rational import solve_overlapping_rational
        return solve_overlapping_rational(text)
    if mode=='independent_rational_system':
        from math_solver_independent_rational import solve_independent_rational
        return solve_independent_rational(text)
    if mode=='higher_rational_system':
        from math_solver_nonlinear_rational import solve_nonlinear_rational
        report=solve_nonlinear_rational(text)
        report['title']='Solver · Höhergradige Bruchungleichungssysteme'
        return report
    if mode=='nonlinear_rational_system':
        from math_solver_nonlinear_rational import solve_nonlinear_rational
        return solve_nonlinear_rational(text)
    if mode=='coupled_rational_system':
        from math_solver_coupled_rational import solve_coupled_rational
        return solve_coupled_rational(text)
    if mode=='rational_inequality_system':
        from math_solver_rational_inequality_system import solve_rational_inequality_system
        return solve_rational_inequality_system(text)
    if mode=='rational_inequality':
        from math_solver_rational_inequality import solve_rational_inequality
        return solve_rational_inequality(text)
    if mode=='rational_equation':
        from math_solver_rational_equation import solve_rational_equation
        return solve_rational_equation(text)
    if mode=='partial':
        from math_solver_partial import solve_partial
        return solve_partial(text)
    if mode=='rational':
        from math_solver_rational import solve_rational
        return solve_rational(text)
    if mode=='fractions':
        from math_solver_fractions import solve_fractions
        return solve_fractions(text)
    if mode=='fraction_decimal':
        from math_solver_fraction_decimal import solve_fraction_decimal
        return solve_fraction_decimal(text)
    if mode=='periodic':
        from math_solver_periodic import solve_periodic
        return solve_periodic(text)
    if mode=='ode':
        from math_solver_ode import solve_ode
        return solve_ode(text,variable,dependent,initial,domain)
    if mode in ('derivative','integral'):
        from math_solver_calculus import solve_calculus
        return solve_calculus(text,mode,variable,domain,order,lower,upper)
    if mode in ('inequality','inequality_system'):
        from math_solver_inequality import solve_inequality
        return solve_inequality(text,mode,variable,domain)
    if mode == 'system':
        from math_solver_system import solve_system
        return solve_system(text, variable, domain)
    report = {'title': 'Solver · '+TITLES.get(mode, 'Gleichung'), 'status': 'unsolved', 'steps': []}
    try:
        if mode not in MODES:
            raise InputError('Unbekannter Solver-Modus.')
        p = parse_equation(text, variable, domain)
        x = p.symbol
        base = s.S.Reals if domain == 'real' else s.S.Complexes
        params = sorted((p.lhs.free_symbols | p.rhs.free_symbols)-{x}, key=str)
        arithmetic = not p.explicit_equation and not p.lhs.free_symbols and mode == 'equation'
        _step(report, 'Eingabe', 'Unbekannte: '+str(x)+'. Zahlenbereich: '+('reell' if domain=='real' else 'komplex')+
              ('. Weitere Buchstaben sind '+('reelle' if domain=='real' else 'komplexe')+' Parameter: '+', '.join(map(str,params)) if params else '')+
              ('. Divisionsaufgabe.' if mode=='division' else '. Rechenaufgabe ohne Unbekannte.' if arithmetic else '. Term ohne Gleichheitszeichen wird gleich null gesetzt.' if not p.explicit_equation else '.'), p.lhs if arithmetic or mode=='division' else _eq(p.lhs,p.rhs))
        _term_estimate(p.lhs)
        _term_estimate(p.rhs)
        restrictions = _restrictions(p)
        for item in restrictions:
            if s.simplify(item) is s.false:
                raise InputError('Die Eingabe ist im gewählten Zahlenbereich nicht definiert (z. B. Division durch null).')
        if restrictions:
            _step(report, 'Definitionsbedingungen', 'Diese Bedingungen gelten vor und nach jedem Kürzen. Nenner dürfen nicht null werden.', *restrictions)
        if mode=='division':
            return _divide_task(report,p)
        if arithmetic:
            value = s.simplify(p.lhs)
            if value.has(s.zoo, s.nan, s.oo, -s.oo) or (domain=='real' and value.is_real is False):
                raise InputError('Die Rechenaufgabe ist im gewählten Zahlenbereich nicht definiert.')
            _step(report, 'Rechenaufgabe auswerten', 'Ohne Unbekannte wird der Zahlenwert berechnet. Brüche bleiben exakt.', _eq(p.lhs,value))
            if value.is_Rational and not value.is_Integer:
                _step(report, 'Dezimalwert', 'Gerundete Näherung.', _eq(value,s.N(value,12)))
            report['status'] = 'solved'
            return report
        raw = s.Add(p.lhs,s.Mul(-1,p.rhs,evaluate=False),evaluate=False)
        _step(report, 'Auf Nullform bringen', 'Die rechte Seite wird auf beiden Seiten subtrahiert.', _eq(raw))
        if mode == 'polynomial' and not (p.lhs.is_polynomial(x) and p.rhs.is_polynomial(x)):
            raise InputError('Dies ist keine Polynomgleichung in '+str(x)+'. Für Bruchterme und Funktionen bitte „Gleichung“ oder „Nullstelle“ wählen.')
        num, den = s.fraction(s.together(raw))
        if s.count_ops(num) > 600:
            raise InputError('Der normalisierte Term ist zu umfangreich.')
        # Preserve the original real domain even when the fraction cancels away.
        allowed = base
        if not params:
            if domain == 'real':
                try:
                    allowed = s.Intersection(continuous_domain(p.lhs,x,base),continuous_domain(p.rhs,x,base))
                except NotImplementedError:
                    pass  # solveset still checks the original expression below.
            for v in p.denominators:
                excluded = s.solveset(v,x,domain=base)
                allowed = s.Complement(allowed, excluded)
            for cond in p.constraints:
                try:
                    allowed = s.Intersection(allowed, cond.as_set())
                except (NotImplementedError, AttributeError):
                    pass
            if allowed != base:
                _step(report, 'Zulässiger Bereich', 'Ausgeschlossene Werte werden am Ende aus der Lösungsmenge entfernt.', s.Contains(x,allowed,evaluate=False))
        if den != 1:
            _step(report, 'Bruchgleichung', 'Unter den Definitionsbedingungen mit dem gemeinsamen Nenner multiplizieren. Dann muss der Zähler null sein.', s.Ne(den,0,evaluate=False), _eq(num))
        polynomial = num.is_polynomial(x)
        if polynomial:
            poly = s.Poly(num,x)
            degree = poly.degree()
            if degree is not s.S.NegativeInfinity and degree > MAX_DEGREE:
                raise InputError(f'Polynome werden bis Grad {MAX_DEGREE} unterstützt.')
            expanded = poly.as_expr()
            _step(report, 'Zusammenfassen', 'Gleichartige Potenzen sammeln. '+('Nullpolynom.' if poly.is_zero else 'Grad in '+str(x)+': '+str(degree)+'.'), _eq(expanded))
            if mode=='polynomial' and not poly.is_zero:
                _step(report,'Koeffizienten', 'Von der höchsten Potenz bis zum konstanten Glied.', s.Tuple(*poly.all_coeffs()))
            factored = s.factor(expanded)
            if factored != expanded:
                _step(report, 'Faktorisieren', 'Ein Produkt ist genau dann null, wenn mindestens ein Faktor null ist.', _eq(factored))
            if params and (poly.is_zero or degree <= 2):
                a,b,c = (poly.nth(i) for i in (2,1,0))
                if a != 0:
                    delta = s.factor(b*b-4*a*c)
                    _step(report,'Quadratische Formel', 'A, B und C sind die Koeffizienten von A·x²+B·x+C. Für A≠0 gilt die Lösungsformel. Über den reellen Zahlen muss Δ≥0 gelten.',
                          _eq(s.Symbol('A'),a),_eq(s.Symbol('B'),b),_eq(s.Symbol('C'),c),_eq(s.Symbol('Delta'),delta))
                    _step(report,'Lösungsformel einsetzen','Für A≠0; die Fallunterscheidung unten berücksichtigt auch verschwindende Koeffizienten.',_eq(x,(-b+s.sqrt(delta))/(2*a)),_eq(x,(-b-s.sqrt(delta))/(2*a)))
                elif b != 0:
                    _step(report,'Lineare Gleichung', 'Für einen von null verschiedenen Koeffizienten vor der Unbekannten durch diesen Koeffizienten dividieren.', _eq(b*x,-c),_eq(x,-c/b))
                for condition, roots in _low_degree_cases(a,b,c,domain):
                    if restrictions:
                        roots = s.ConditionSet(x,s.And(*restrictions),roots)
                    _step(report,'Parameterfall', 'Gültig unter dieser Bedingung; zusätzlich gelten die ursprünglichen Definitionsbedingungen auch für jeden Lösungswert.', condition, s.Contains(x,roots,evaluate=False))
                report['status']='conditional'
                return report
            if params:
                _step(report,'Nicht vollständig gelöst', 'Polynome mit Parametern oberhalb des zweiten Grades werden derzeit nur normalisiert und faktorisiert. Bitte Parameterwerte einsetzen; es wird keine vollständige Lösungsmenge behauptet.')
                return report
            if not poly.is_zero and 0 < degree <= 2:
                if degree==1:
                    b,c=poly.all_coeffs()
                    _step(report,'Lineare Gleichung lösen','Konstanten auf die rechte Seite bringen und durch den Koeffizienten dividieren.', _eq(b*x,-c),_eq(x,-c/b))
                else:
                    a,b,c=poly.all_coeffs()
                    delta=s.factor(b*b-4*a*c)
                    _step(report,'Diskriminante','Für A·x²+B·x+C=0 gilt Δ=B²−4AC.',_eq(s.Symbol('Delta'),delta))
                    if domain=='real' and delta.is_negative:
                        _step(report,'Keine reelle Nullstelle','Die Diskriminante ist negativ. Im Zahlenbereich „Komplex“ sind komplexe Lösungen möglich.')
                    else:
                        denominator=s.Mul(2,a,evaluate=False)
                        radical=s.Pow(s.Add(b*b,-4*a*c,evaluate=False),s.Rational(1,2),evaluate=False)
                        substituted=[s.Mul(s.Add(-b,s.Mul(sign,radical,evaluate=False),evaluate=False),s.Pow(denominator,-1,evaluate=False),evaluate=False) for sign in (-1,1)]
                        _step(report,'Quadratische Lösungsformel','Die Koeffizienten in x=(-B±√Δ)/(2A) einsetzen.',*(_eq(x,v) for v in substituted))
                        _step(report,'Werte berechnen','Bei Δ=0 fallen beide Lösungen zusammen.',_eq(x,s.simplify((-b-s.sqrt(delta))/(2*a))),_eq(x,s.simplify((-b+s.sqrt(delta))/(2*a))))
        if params:
            _step(report,'Nicht vollständig gelöst','Funktionsgleichungen mit weiteren Parametern können derzeit nicht allgemein behandelt werden. Bitte Parameter durch Zahlen ersetzen.')
            return report
        if polynomial and not poly.is_zero and poly.degree()>2:
            try:
                roots = poly.all_roots(multiple=False,radicals=False)
                exact=s.FiniteSet(*(r for r,m in roots))
                result=s.Intersection(exact,allowed)
                _step(report,'Nullstellen des Polynoms','Alle algebraischen Nullstellen bestimmen und mit dem zulässigen Bereich schneiden. CRootOf bezeichnet eine exakte, durch Polynom und Index bestimmte algebraische Zahl; dies ist keine Radikalformel.',s.Contains(x,result,evaluate=False))
                for root,multiplicity in roots:
                    if allowed.contains(root) is s.false:
                        continue
                    _step(report,'Nullstelle mit Vielfachheit '+str(multiplicity),'Exakter Wert und gerundete Näherung.',root,s.N(root,12))
            except (NotImplementedError, s.PolynomialError):
                result=s.solveset(raw,x,domain=allowed)
        else:
            result=s.solveset(raw,x,domain=allowed)
        _step(report,'Lösungsmenge','Die Menge enthält nur Werte aus dem ursprünglichen Definitionsbereich.',s.Contains(x,result,evaluate=False))
        if result.has(s.ConditionSet):
            _step(report,'Nicht vollständig gelöst','Die verbleibende Bedingungsmenge ist keine explizite Lösung. Für diese Gleichung konnte keine vollständige explizite Lösungsmenge ermittelt werden.')
            return report
        if result == s.S.EmptySet:
            _step(report,'Keine Lösung','Im gewählten Zahlen- und Definitionsbereich gibt es keine Lösung.')
        elif isinstance(result,s.FiniteSet):
            for root in result:
                # State a check only when the original equation actually verifies.
                if root.has(s.CRootOf):
                    continue  # Algebraic roots were isolated and approximated above.
                check=s.simplify(raw.subs(x,root))
                if check == 0:
                    _step(report,'Probe in der ursprünglichen Gleichung','Die exakte Lösung einsetzen und beide Seiten vergleichen.',_eq(x,root),_eq(s.simplify(p.lhs.subs(x,root)),s.simplify(p.rhs.subs(x,root))))
                if not root.is_Rational:
                    _step(report,'Näherung','Gerundeter Wert der exakten Lösung.',s.N(root,12))
        report['status']='solved'
    except InputError as exc:
        report['status']='invalid'
        _step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError, s.PolynomialError) as exc:
        _step(report,'Nicht gelöst','Für diese Gleichungsform steht kein vollständiger Lösungsweg zur Verfügung. Bitte die Eingabe vereinfachen oder Parameterwerte einsetzen.')
    except Exception:
        report['status']='error'
        _step(report,'Berechnung nicht abgeschlossen','Die Gleichung konnte nicht zuverlässig ausgewertet werden. Bitte Schreibweise und Definitionsbereich prüfen.')
    return report
