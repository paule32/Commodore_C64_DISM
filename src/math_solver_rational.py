"""Stage 854: rational polynomial expressions with original domain exclusions."""
import re
import sympy as s
from math_solver_engine import Parser, InputError, CONSTANTS, _step, _eq, _term_estimate


def _fraction(n, d):
    return s.Mul(n, s.Pow(d, -1, evaluate=False), evaluate=False)


def solve_rational(text):
    report={'title':'Solver · Bruchterme vereinfachen','status':'unsolved','complete':False,'steps':[]}
    try:
        if not isinstance(text,str) or not text.strip() or len(text)>512:
            raise InputError('Bitte einen Bruchterm mit höchstens 512 Zeichen eingeben.')
        names=re.findall('[A-Za-z]',text) if isinstance(text,str) else []
        variable=next((v for v in names if v not in CONSTANTS),'x')
        parser=Parser(text,variable,'real')
        if any(kind in ('function','constant') for kind,value in parser.tokens):
            raise InputError('Nur rationale Bruchterme mit reellen Buchstabenvariablen und rationalen Zahlenkoeffizienten verwenden. Funktionen und reservierte Konstanten wie e, i und pi sind hier nicht unterstützt.')
        parsed=parser.parse()
        if parsed.explicit_equation:
            raise InputError('Einen Bruchterm ohne Gleichheitszeichen eingeben. Dieser Solver vereinfacht Terme; er löst keine Gleichung.')
        expr=parsed.lhs
        for power in s.preorder_traversal(expr):
            if power.is_Pow and power.exp.is_Integer is not True:
                raise InputError('Exponenten müssen ganze Zahlen sein; Wurzeln und variable Exponenten sind nicht unterstützt.')
        _term_estimate(expr)
        _step(report,'Ursprünglicher Bruchterm','Alle Buchstaben sind reelle Variablen. Definitionsbedingungen gelten auch nach dem Kürzen weiter.',expr)
        conditions=[]
        for divisor in parsed.denominators:
            _term_estimate(divisor)
            rational=s.cancel(divisor)
            numerator,denominator=s.fraction(rational)
            if rational.has(s.nan,s.zoo,s.oo,-s.oo) or numerator==0:
                raise InputError('Ein ursprünglicher Nenner oder Divisor ist identisch 0. Der Term ist nicht definiert.')
            # Nested denominators are already recorded separately by Parser.
            factors=s.factor_list(numerator)[1]
            for factor,multiplicity in factors:
                condition=s.Ne(factor,0)
                if condition is s.false:
                    raise InputError('Der ursprüngliche Term ist nicht definiert.')
                if condition is not s.true and condition not in conditions:
                    conditions.append(condition)
        if conditions:
            _step(report,'Ursprüngliche Definitionsbedingungen','Kein ursprünglicher Nenner und kein Divisor darf 0 werden. Bei einem Bruch als Divisor muss zusätzlich dessen Zähler ungleich 0 sein.',*conditions)
        else:
            _step(report,'Definitionsbereich','Es bestehen keine zusätzlichen Nennerausschlüsse für die reellen Variablen.')
        symbols=sorted(expr.free_symbols,key=str)
        combined=s.together(expr)
        N,D=s.fraction(combined)
        if combined.has(s.nan,s.zoo,s.oo,-s.oo):
            raise InputError('Der Term enthält eine nicht definierte Division.')
        for polynomial in (N,D):
            _term_estimate(polynomial)
            if symbols:
                poly=s.Poly(polynomial,*symbols,domain=s.QQ)
                if poly.total_degree()>32:
                    raise InputError('Zähler und Nenner dürfen beim Zusammenfassen höchstens Gesamtgrad 32 besitzen.')
            elif polynomial.is_Rational is not True:
                raise InputError('Nur rationale Zahlenkoeffizienten sind unterstützt.')
        if s.count_ops(combined)>4000:
            raise NotImplementedError
        if expr.is_Add:
            parts=[s.fraction(s.together(term)) for term in expr.args]
            L=s.lcm_list([den for num,den in parts])
            _step(report,'Gemeinsamen Nenner bestimmen','Ein kleinstes gemeinsames Vielfaches der polynomialen Nenner verwenden; konstante Faktoren werden rational normiert.',_eq(s.Symbol('L'),s.factor(L)))
            for term,(num,den) in zip(expr.args,parts):
                multiplier=s.cancel(L/den)
                _step(report,'Teilbruch erweitern','Zähler und Nenner mit demselben Faktor multiplizieren.',_eq(s.Symbol('F'),s.factor(multiplier)),_eq(term,_fraction(s.expand(num*multiplier),L)))
        _step(report,'Nenner zusammenfassen','Summen auf einen Nenner bringen. Bei Division durch einen Bruch wird dessen Kehrwert verwendet. Diese Umformung gilt unter den ursprünglichen Definitionsbedingungen.',_eq(expr,combined))
        fn,fd=s.factor(N),s.factor(D)
        _step(report,'Zähler und Nenner faktorisieren','Die Polynome in Faktoren zerlegen. Gekürzt werden gemeinsame Faktoren, keine einzelnen Summanden.',_eq(N,fn),_eq(D,fd),_fraction(fn,fd))
        common=s.gcd(s.expand(N),s.expand(D))
        simplified=s.factor(s.cancel(combined))
        if common not in (1,-1):
            _step(report,'Gemeinsamen Faktor kürzen','Den gemeinsamen Faktor aus Zähler und Nenner entfernen. Seine ursprünglich ausgeschlossenen Nullstellen bleiben ausgeschlossen.',_eq(s.Symbol('g'),s.factor(common)),_eq(_fraction(fn,fd),simplified))
        else:
            _step(report,'Kürzbarkeit prüfen','Zähler und Nenner besitzen keinen gemeinsamen nichtkonstanten polynomialen Faktor. Zahlenfaktoren und Vorzeichen normieren.',_eq(combined,simplified))
        residual=s.cancel(expr-simplified)
        if residual!=0:
            raise NotImplementedError
        _step(report,'Algebraische Probe','Die Differenz aus ursprünglichem und vereinfachtem Term ist auf dem ursprünglichen Definitionsbereich identisch 0.',_eq(s.Add(expr,-simplified,evaluate=False),0))
        _step(report,'Vereinfachter Bruchterm','Das Ergebnis gilt ausschließlich auf dem ursprünglichen Definitionsbereich.',simplified,*conditions)
        excluded=None
        if len(symbols)==1:
            x=symbols[0]
            excluded=s.Union(*(s.solveset(c.lhs,x,domain=s.S.Reals) for c in conditions)) if conditions else s.S.EmptySet
            _step(report,'Ausgeschlossene Werte','Diese Werte bleiben auch dann ausgeschlossen, wenn das Ergebnis keinen Nenner mehr enthält.',s.Not(s.Contains(x,excluded,evaluate=False),evaluate=False) if excluded is not s.S.EmptySet else s.Eq(s.Symbol('D'),s.S.Reals,evaluate=False))
            # Contains is used only to display membership in the excluded set.
        report.update(status='conditional' if conditions else 'solved',complete=True,
                      result=str(simplified),result_tex=s.latex(simplified),conditions=[str(c) for c in conditions],
                      conditions_tex=[s.latex(c) for c in conditions],solutions=[str(simplified)],verified=True)
        if excluded is not None:report['excluded_values']=str(excluded)
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,RecursionError,ValueError,TypeError):
        _step(report,'Nicht vollständig vereinfacht','Dieser Term konnte innerhalb der unterstützten rationalen Form nicht vollständig vereinfacht werden. Bitte in kleinere Teilaufgaben zerlegen.')
    return report
