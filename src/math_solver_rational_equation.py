"""Stage 856: real univariate rational equations and original-domain probes."""
import re
import sympy as s
from math_solver_engine import Parser, CONSTANTS, InputError, _step, _eq, _term_estimate


def solve_rational_equation(text):
    report={'title':'Solver · Bruchgleichung','status':'unsolved','complete':False,'steps':[]}
    try:
        if not isinstance(text,str) or not text.strip() or len(text)>512:
            raise InputError('Bitte eine Bruchgleichung mit höchstens 512 Zeichen eingeben.')
        variable=next((v for v in re.findall('[A-Za-z]',text) if v not in CONSTANTS),'x')
        parser=Parser(text,variable,'real')
        if any(k in ('function','constant') for k,v in parser.tokens):
            raise InputError('Nur rationale Bruchgleichungen mit einer reellen Variablen und rationalen Zahlenkoeffizienten verwenden; keine Funktionen oder reservierten Konstanten.')
        p=parser.parse()
        if not p.explicit_equation:raise InputError('Bitte beide Seiten mit einem Gleichheitszeichen verbinden, z. B. 1/(x-1)=2.')
        symbols=p.lhs.free_symbols|p.rhs.free_symbols
        if len(symbols)>1:raise InputError('Eine Unbekannte verwenden. Weitere Buchstaben bitte durch konkrete Zahlen ersetzen.')
        x=next(iter(symbols),p.symbol)
        for side in (p.lhs,p.rhs):
            _term_estimate(side)
            if any(v.is_Pow and v.exp.is_Integer is not True for v in s.preorder_traversal(side)):
                raise InputError('Nur ganzzahlige Exponenten sind erlaubt.')
        _step(report,'Ursprüngliche Bruchgleichung','Gesucht sind reelle Werte. Jede spätere Umformung gilt nur unter den ursprünglichen Definitionsbedingungen.',_eq(p.lhs,p.rhs))
        denominators=[];conditions=[];excluded=[]
        def polynomial(expr):
            _term_estimate(expr)
            poly=s.Poly(expr,x,domain=s.QQ)
            if poly.degree()>32:raise InputError('Die beteiligten Polynome dürfen höchstens Grad 32 besitzen.')
            return poly
        for divisor in p.denominators:
            divisor=s.cancel(divisor)
            num,den=s.fraction(divisor)
            if num==0 or divisor.has(s.nan,s.zoo,s.oo,-s.oo):
                raise InputError('Ein ursprünglicher Nenner oder Divisor ist identisch 0. Die Gleichung ist nicht definiert.')
            polynomial(num)
            denominators.append(num)
            for factor,multiplicity in s.factor_list(num,x)[1]:
                condition=s.Ne(factor,0)
                if condition is not s.true and condition not in conditions:conditions.append(condition)
            excluded.extend(r for r,m in polynomial(num).real_roots(multiple=False))
        excluded=s.FiniteSet(*excluded)
        allowed=s.Complement(s.S.Reals,excluded)
        _step(report,'Ursprünglicher Definitionsbereich','Nenner und Divisoren dürfen nicht 0 werden. Bei Doppelbrüchen gelten auch alle inneren Nennerausschlüsse.',*conditions,s.Contains(x,allowed,evaluate=False))
        for side in (p.lhs,p.rhs):
            n,d=s.fraction(s.together(side));polynomial(n);polynomial(d);denominators.append(d)
        L=s.factor(s.lcm_list(denominators)) if denominators else s.S.One
        polynomial(L)
        _step(report,'Hauptnenner bestimmen','Ein gemeinsames polynomiales Vielfaches aller ursprünglichen Nenner-/Divisor-Zähler und der zusammengefassten Seitennenner verwenden.',_eq(s.Symbol('H'),L))
        _step(report,'Beide Seiten mit dem Hauptnenner multiplizieren','Auf dem ursprünglichen Definitionsbereich ist der Hauptnenner ungleich 0; nur dort ist diese Umformung äquivalent.',s.Ne(L,0,evaluate=False),_eq(s.Mul(L,p.lhs,evaluate=False),s.Mul(L,p.rhs,evaluate=False)))
        left,right=s.cancel(L*p.lhs),s.cancel(L*p.rhs)
        polynomial(left);polynomial(right)
        _step(report,'Nenner beseitigen und zusammenfassen','Beide Seiten ausmultiplizieren und alle Terme auf die linke Seite bringen.',_eq(s.expand(left),s.expand(right)))
        P=polynomial(s.expand(left-right))
        _step(report,'Entstandene Polynomgleichung','Die Nullstellen sind zunächst nur Kandidaten; ausgeschlossene Nennerstellen können durch die Multiplikation hinzugekommen sein.',_eq(P.as_expr(),0),_eq(P.as_expr(),s.factor(P.as_expr())))
        accepted=[];rejected=[]
        if P.is_zero:
            result=allowed;kind='all_admissible'
            _step(report,'Identität auf dem Definitionsbereich','Es entsteht 0=0. Jeder ursprünglich zulässige reelle Wert erfüllt die Gleichung; ausgeschlossene Stellen bleiben ausgeschlossen.',s.Contains(x,result,evaluate=False))
        elif P.degree()==0:
            result=s.S.EmptySet;kind='none'
            _step(report,'Widerspruch','Eine von 0 verschiedene Konstante kann nicht 0 sein. Es gibt keine Lösung.',_eq(P.as_expr(),0))
        else:
            if P.degree()==1:
                b,c=P.all_coeffs()
                _step(report,'Lineare Gleichung lösen','Konstanten auf die rechte Seite bringen und durch den Koeffizienten teilen.',_eq(b*x,-c),_eq(x,-c/b))
            elif P.degree()==2:
                a,b,c=P.all_coeffs();delta=s.factor(b*b-4*a*c)
                _step(report,'Quadratische Gleichung lösen','Diskriminante berechnen. Bei negativer Diskriminante gibt es keine reellen Kandidaten.',_eq(s.Symbol('Delta'),delta))
                if delta>=0:_step(report,'Quadratische Lösungsformel einsetzen','Die Koeffizienten einsetzen und beide Kandidaten berechnen.',_eq(x,(-b-s.sqrt(delta))/(2*a)),_eq(x,(-b+s.sqrt(delta))/(2*a)))
            else:
                _step(report,'Höhergradiges Polynom lösen','Alle reellen algebraischen Nullstellen exakt isolieren. CRootOf bezeichnet gegebenenfalls eine exakte algebraische Zahl, keine gerundete Näherung.')
            roots=P.real_roots(multiple=False,radicals=True)
            rawnum,rawden=s.fraction(s.together(s.Add(p.lhs,-p.rhs,evaluate=False)))
            for root,multiplicity in roots:
                _step(report,'Lösungskandidat',f'Nullstelle mit Vielfachheit {multiplicity}. Jetzt ursprüngliche Nenner und Gleichung prüfen.',_eq(x,root))
                t=s.Dummy('t')
                minimal=s.Poly(s.minpoly(root,t),t,domain=s.QQ).as_expr().subs(t,x)
                mp=polynomial(minimal)
                forbidden=any(s.gcd(mp,polynomial(d)).degree()>0 for d in denominators)
                if forbidden:
                    rejected.append(root)
                    _step(report,'Kandidat ausgeschlossen','Der Kandidat macht einen ursprünglichen Nenner oder Divisor 0 und gehört nicht zur Lösungsmenge.',_eq(x,root))
                    continue
                if s.rem(polynomial(rawnum),mp).as_expr()!=0 or s.gcd(mp,polynomial(rawden)).degree()>0:
                    raise NotImplementedError
                if root.has(s.CRootOf):
                    _step(report,'Exakte Probe der algebraischen Lösung','Alle ursprünglichen Nenner sind an dieser Zahl ungleich 0. Der Rest des Zählerpolynoms der ursprünglichen Seitendifferenz modulo dem Minimalpolynom ist 0; damit ist die ursprüngliche Gleichung exakt erfüllt.',_eq(s.Symbol('Rest'),0))
                else:
                    lv,rv=s.simplify(p.lhs.subs(x,root)),s.simplify(p.rhs.subs(x,root))
                    _step(report,'Probe in der ursprünglichen Gleichung','Den zulässigen Kandidaten in beide ursprünglichen Seiten einsetzen. Die Gleichheit ist zusätzlich algebraisch exakt geprüft.',_eq(x,root),_eq(lv,rv))
                accepted.append(root)
            result=s.FiniteSet(*accepted);kind='finite' if accepted else 'none'
        _step(report,'Endgültige Lösungsmenge','Nur Werte aus dem ursprünglichen Definitionsbereich werden übernommen.',s.Contains(x,result,evaluate=False))
        report.update(status='solved',complete=True,verified=True,solutions=[str(v) for v in accepted],
                      solution_kind=kind,solution_set=str(result),excluded_values=str(excluded),
                      conditions=[str(c) for c in conditions],rejected_candidates=[str(r) for r in rejected])
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,RecursionError):
        _step(report,'Nicht vollständig gelöst','Diese rationale Gleichung konnte nicht vollständig und exakt geprüft werden. Bitte die Aufgabe vereinfachen.')
    return report
