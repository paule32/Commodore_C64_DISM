"""Stage 855: partial fractions over Q, with a coefficient/Gauss trace."""
import re
import sympy as s
from math_solver_engine import Parser, CONSTANTS, InputError, _step, _eq
from math_solver_rational import solve_rational, _fraction


def _guard(report):
    if sum(len(t) for step in report['steps'] for key in ('tex','plain') for t in step[key])>170000:
        raise NotImplementedError


def _gauss(report, equations, unknowns):
    A,b=s.linear_eq_to_matrix(equations,unknowns)
    M=A.row_join(b)
    if M.rows!=len(unknowns):raise NotImplementedError
    def row_step(i,text):
        expression=s.Add(*(M[i,j]*u for j,u in enumerate(unknowns)))
        _step(report,'Gauß-Schritt im Koeffizientensystem',text,_eq(expression,M[i,-1]))
        _guard(report)
    for col in range(len(unknowns)):
        pivot=next((i for i in range(col,M.rows) if M[i,col]!=0),None)
        if pivot is None:raise NotImplementedError
        if pivot!=col:
            M.row_swap(col,pivot)
            row_step(col,f'Zeile {col+1} mit Zeile {pivot+1} tauschen.')
        value=M[col,col]
        if value!=1:
            M.row_op(col,lambda v,j:v/value)
            row_step(col,f'Zeile {col+1} durch {value} teilen.')
        for i in range(M.rows):
            if i==col or M[i,col]==0:continue
            multiplier=M[i,col]
            M.row_op(i,lambda v,j:v-multiplier*M[col,j])
            row_step(i,f'Von Zeile {i+1} das {multiplier}-Fache von Zeile {col+1} abziehen.')
    return {u:M[i,-1] for i,u in enumerate(unknowns)}


def solve_partial(text):
    title='Solver · Partialbruchzerlegung'
    base=solve_rational(text)
    if not base.get('complete'):
        base['title']=title
        return base
    report={'title':title,'status':'unsolved','complete':False,'steps':list(base['steps'])}
    try:
        names=re.findall('[A-Za-z]',text)
        variable=next((v for v in names if v not in CONSTANTS),'x')
        parsed=Parser(text,variable,'real').parse()
        variables=sorted(parsed.lhs.free_symbols,key=str)
        if len(variables)>1:
            raise InputError('Die Partialbruchzerlegung unterstützt eine Variable und rationale Zahlenkoeffizienten. Weitere Buchstaben bitte durch konkrete Zahlen ersetzen.')
        x=variables[0] if variables else s.Symbol(variable,real=True)
        rational=s.cancel(parsed.lhs)
        N,D=s.fraction(rational)
        pn,pd=s.Poly(N,x,domain=s.QQ),s.Poly(D,x,domain=s.QQ)
        if pd.degree()>12:
            raise InputError('Der gekürzte Nenner darf für diesen Rechenweg höchstens Grad 12 besitzen.')
        _step(report,'Koeffizientenbereich der Zerlegung',
              'Zerlegung über den rationalen Zahlen (Q): Faktoren bleiben irreduzibel über Q. Beispielsweise wird x²−2 hier nicht in Faktoren mit irrationalen Koeffizienten zerlegt. Zählergrade der Teilbrüche liegen unter dem Grad ihres Nennerfaktors.')
        q,r=s.div(pn,pd)
        Q,R=q.as_expr(),r.as_expr()
        _step(report,'Polynomdivision und echter Bruch',
              'Zähler durch Nenner teilen. Der Rest besitzt einen kleineren Grad als der Nenner; der Quotient bleibt als Polynomanteil stehen.',
              _eq(N,s.Add(Q*D,R,evaluate=False)),_eq(rational,s.Add(Q,_fraction(R,D),evaluate=False)))
        if R==0:
            result=Q
            _step(report,'Kein echter Restbruch','Es bleibt nur ein Polynom. Eine weitere Partialbruchzerlegung ist nicht erforderlich.',result)
            mapping={}
        else:
            coefficient,factors=s.factor_list(D,x)
            _step(report,'Nenner über Q faktorisieren',
                  'Jeder irreduzible Faktor wird mit seiner Vielfachheit berücksichtigt.',_eq(D,s.factor(D)))
            terms=[];unknowns=[]
            for factor,multiplicity in factors:
                degree=s.degree(factor,x)
                for power in range(1,multiplicity+1):
                    cs=[s.Symbol('A_'+str(len(unknowns)+i+1)) for i in range(degree)]
                    unknowns.extend(cs)
                    numerator=sum(c*x**i for i,c in enumerate(cs))
                    terms.append((numerator,factor**power))
                    _step(report,'Teilbruch ansetzen',
                          f'Faktorgrad {degree}, Potenz {power} von {multiplicity}: Im Zähler ist ein allgemeines Polynom vom Grad höchstens {degree-1} nötig.',_fraction(numerator,factor**power))
            ansatz=s.Add(*(_fraction(a,b) for a,b in terms),evaluate=False)
            _step(report,'Vollständiger Ansatz',
                  'Bei mehrfachen Faktoren alle Potenzen von 1 bis zur Vielfachheit aufnehmen.',_eq(_fraction(R,D),ansatz))
            cleared=s.expand(sum(a*s.cancel(D/b) for a,b in terms))
            _step(report,'Mit dem Hauptnenner multiplizieren','Auf dem ursprünglichen Definitionsbereich den Nenner entfernen und ausmultiplizieren.',_eq(R,cleared))
            left,right=s.Poly(R,x),s.Poly(cleared,x)
            equations=[left.nth(i)-right.nth(i) for i in range(pd.degree())]
            _step(report,'Koeffizientenvergleich','Koeffizienten gleicher Potenzen gleichsetzen, beginnend mit der konstanten Potenz.',
                  *(_eq(left.nth(i),right.nth(i)) for i in range(pd.degree())))
            mapping=_gauss(report,equations,unknowns)
            _step(report,'Bestimmte Ansatzkoeffizienten','Die Gauß-Umformungen liefern diese eindeutigen rationalen Werte.',*(_eq(u,v) for u,v in mapping.items()))
            substituted=[s.factor(a.subs(mapping))/b for a,b in terms]
            result=s.Add(*([Q] if Q!=0 else []),*[t for t in substituted if t!=0],evaluate=False)
            _step(report,'Koeffizienten einsetzen','Die Werte in die Teilbrüche einsetzen und den Polynomanteil hinzufügen.',result)
        if s.cancel(parsed.lhs-result)!=0:raise NotImplementedError
        _guard(report)
        _step(report,'Probe der Partialbruchzerlegung',
              'Alle Teilbrüche zusammenfassen. Die Differenz zum ursprünglichen Term ist auf dessen Definitionsbereich identisch 0.',_eq(s.Add(parsed.lhs,-result,evaluate=False),0))
        _step(report,'Partialbruchzerlegung mit Definitionsbereich',
              'Vollständige Zerlegung über Q. Alle ursprünglichen Nennerausschlüsse gelten weiter.',result)
        # Conditions are already displayed in the retained original-domain steps.
        report.update(status=base['status'],complete=True,result=str(result),result_tex=s.latex(result),
                      conditions=base['conditions'],conditions_tex=base['conditions_tex'],
                      verified=True,coefficient_field='QQ',coefficients={str(u):str(v) for u,v in mapping.items()},solutions=[str(result)])
        if 'excluded_values' in base:report['excluded_values']=base['excluded_values']
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,RecursionError):
        _step(report,'Nicht vollständig zerlegt','Der vollständige Rechenweg konnte nicht bestimmt werden. Bitte den Term vereinfachen oder in Teilaufgaben zerlegen.')
    return report
