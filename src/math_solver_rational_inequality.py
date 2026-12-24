"""Stage 857: exact rational sign charts, including cancelled domain holes."""
import re
import sympy as s
from math_solver_engine import Parser, CONSTANTS, InputError, _step, _eq, _term_estimate

OPS={'<':s.Lt,'<=':s.Le,'>':s.Gt,'>=':s.Ge}


def _sample(left,right):
    if left is -s.oo:return s.S.Zero if right is s.oo else s.floor(right)-1
    if right is s.oo:return s.ceiling(left)+1
    scale=1
    for _ in range(4096):
        candidate=(s.floor(left*scale)+1)/s.Integer(scale)
        if candidate<right:return candidate
        scale*=2
    raise NotImplementedError


def solve_rational_inequality(text, _set_sink=None):
    report={'title':'Solver · Bruchungleichung','status':'unsolved','complete':False,'steps':[]}
    try:
        if not isinstance(text,str) or not text.strip() or len(text)>512:
            raise InputError('Bitte eine Bruchungleichung mit höchstens 512 Zeichen eingeben.')
        source=text.replace('≤','<=').replace('≥','>=')
        parts=re.split(r'(<=|>=|<|>)',source)
        if len(parts)<3 or len(parts)%2!=1 or any(not p.strip() for p in parts) or len(parts)>9:
            raise InputError('Vergleiche <, <=, > oder >= verwenden; höchstens vier verkettete Vergleiche, z. B. 0 < 1/x <= 2.')
        variable=next((v for v in re.findall('[A-Za-z]',text) if v not in CONSTANTS),'x')
        x=s.Symbol(variable,real=True)
        def polynomial(expr):
            _term_estimate(expr)
            poly=s.Poly(expr,x,domain=s.QQ)
            if poly.degree()>32:raise InputError('Die beteiligten Polynome dürfen höchstens Grad 32 besitzen.')
            return poly
        def roots(poly):
            return s.S.EmptySet if poly.is_zero else s.FiniteSet(*(r for r,m in poly.real_roots(multiple=False)))
        pairs=[]
        for i in range(1,len(parts),2):
            parser=Parser(parts[i-1].strip()+'='+parts[i+1].strip(),variable,'real')
            if any(k in ('function','constant') for k,v in parser.tokens):
                raise InputError('Nur rationale Terme mit einer reellen Variablen und rationalen Zahlenkoeffizienten; keine Funktionen oder reservierten Konstanten.')
            p=parser.parse()
            if (p.lhs.free_symbols|p.rhs.free_symbols)-{x}:
                raise InputError('Nur eine reelle Unbekannte verwenden. Weitere Buchstaben bitte durch Zahlen ersetzen.')
            for side in (p.lhs,p.rhs):
                _term_estimate(side)
                if any(v.is_Pow and v.exp.is_Integer is not True for v in s.preorder_traversal(side)):
                    raise InputError('Nur ganzzahlige Exponenten sind erlaubt.')
            pairs.append((p,parts[i]))
        total=s.S.Reals;all_excluded=s.S.EmptySet;all_conditions=[]
        for p,op in pairs:
            _step(report,'Ursprüngliche Bruchungleichung','Alle Teile einer Vergleichskette gelten gleichzeitig. Die Ordnungsrelation wird über den reellen Zahlen betrachtet.',OPS[op](p.lhs,p.rhs,evaluate=False))
            excluded=s.S.EmptySet;conditions=[]
            for divisor in p.denominators:
                divisor=s.cancel(divisor);n,d=s.fraction(divisor)
                if n==0 or divisor.has(s.nan,s.zoo,s.oo,-s.oo):
                    raise InputError('Ein ursprünglicher Nenner oder Divisor ist identisch 0. Die Ungleichung ist nicht definiert.')
                excluded=s.Union(excluded,roots(polynomial(n)))
                for factor,multiplicity in s.factor_list(n,x)[1]:
                    cond=s.Ne(factor,0)
                    if cond is not s.true and cond not in conditions:conditions.append(cond)
            allowed=s.Complement(s.S.Reals,excluded)
            _step(report,'Ursprünglicher Definitionsbereich','Alle ursprünglichen Nenner und Divisoren müssen ungleich 0 sein. Auch weggekürzte Nennerstellen bleiben ausgeschlossen.',*conditions,s.Contains(x,allowed,evaluate=False))
            raw=s.Add(p.lhs,-p.rhs,evaluate=False)
            expr=s.cancel(raw)
            N,D=s.fraction(expr)
            if expr.has(s.nan,s.zoo,s.oo,-s.oo):raise InputError('Die Eingabe enthält eine nicht definierte Division.')
            pn,pd=polynomial(N),polynomial(D)
            _step(report,'Auf eine Seite bringen und faktorisieren',
                  'Die rechte Seite subtrahieren und den rationalen Term zusammenfassen. Nicht mit einem variablen Nenner unbekannten Vorzeichens multiplizieren: Sonst könnte sich die Vergleichsrichtung ändern.',
                  OPS[op](expr,0,evaluate=False),_eq(expr,s.factor(expr)))
            zeros,poles=roots(pn),roots(pd)
            points=sorted(s.Union(zeros,poles,excluded))
            if len(points)>64:raise NotImplementedError
            _step(report,'Nullstellen, Polstellen und Definitionslücken',
                  'Zählernullstellen, verbliebene Nennernullstellen und alle ursprünglichen Ausschlüsse trennen die Zahlengerade in vorzeichenkonstante offene Intervalle.',
                  _eq(s.Symbol('Z'),zeros),_eq(s.Symbol('P'),poles),_eq(s.Symbol('A'),excluded))
            pieces=[]
            ends=[-s.oo,*points,s.oo]
            for left,right in zip(ends,ends[1:]):
                test=_sample(left,right)
                value=s.cancel(expr.subs(x,test))
                if value.is_Rational is not True:raise NotImplementedError
                truth=OPS[op](value,0)
                if truth not in (s.true,s.false):raise NotImplementedError
                interval=s.Interval.open(left,right)
                _step(report,'Vorzeichen in einem offenen Intervall',
                      'Dieser Bereich erfüllt die Ungleichung.' if truth is s.true else 'Dieser Bereich erfüllt die Ungleichung nicht.',
                      interval,_eq(s.Symbol('c'),test),_eq(s.Symbol('f_c'),value),_eq(s.Symbol('Vorzeichen'),s.sign(value)))
                if truth is s.true:pieces.append(interval)
            for point in points:
                forbidden=s.Union(excluded,poles).contains(point)
                if forbidden not in (s.true,s.false):raise NotImplementedError
                included=forbidden is s.false and op in ('<=','>=') and zeros.contains(point) is s.true
                _step(report,'Randpunkt prüfen',
                      'Ursprünglich ausgeschlossene Nennerstelle oder Polstelle: immer ausgeschlossen.' if forbidden is s.true else
                      'Zählernullstelle bei nichtstrengem Vergleich: eingeschlossen.' if included else
                      'Bei strengem Vergleich ist diese Zählernullstelle ausgeschlossen.',_eq(x,point))
                if included:pieces.append(s.FiniteSet(point))
            result=s.Intersection(s.Union(*pieces),allowed)
            _step(report,'Teillösungsmenge','Offene Grenzen sind ausgeschlossen; geschlossene Grenzen sind eingeschlossen. Ursprüngliche Nennerstellen werden niemals eingeschlossen.',result)
            total=s.Intersection(total,result)
            all_excluded=s.Union(all_excluded,excluded)
            all_conditions.extend(c for c in conditions if c not in all_conditions)
            if len(pairs)>1:_step(report,'Schnittmenge der Vergleichskette','Alle Einzelvergleiche und ihre ursprünglichen Definitionsbereiche müssen gleichzeitig erfüllt sein.',total)
        _step(report,'Endgültige Lösungsintervalle',
              'Keine Lösung.' if total is s.S.EmptySet else 'Die Vorzeichenprüfung auf allen offenen Intervallen und die separate Randpunktprüfung liefern diese exakte reelle Lösungsmenge.',
              s.Contains(x,total,evaluate=False))
        report.update(status='solved',complete=True,verified=True,solution_set=str(total),solution_set_plain=str(total),
                      solution_kind='none' if total is s.S.EmptySet else 'set',excluded_values=str(all_excluded),
                      conditions=[str(c) for c in all_conditions],comparisons=len(pairs))
        if _set_sink is not None:
            _set_sink.append((x,total,all_excluded,all_conditions))
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,RecursionError):
        _step(report,'Nicht vollständig gelöst','Diese rationale Ungleichung konnte nicht vollständig und exakt durch Vorzeichenanalyse behandelt werden. Bitte die Aufgabe vereinfachen.')
    return report
