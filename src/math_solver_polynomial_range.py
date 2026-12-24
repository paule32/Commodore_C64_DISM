"""Stage 861: certified ranges for selected higher-degree real polynomials."""
import itertools
import sympy as s
from math_solver_engine import _step, _eq


def polynomial_range(q,variables):
    report={'steps':[]}
    poly=s.Poly(q,*variables,domain=s.QQ)
    if poly.total_degree()>16:raise NotImplementedError
    zero={v:0 for v in variables};constant=poly.coeff_monomial(1)
    terms=poly.terms();active=[(m,c) for m,c in terms if any(m)]
    if not active:return s.FiniteSet(constant),report['steps'],'constant'
    # Independent coordinates: the range is the Minkowski sum of intervals.
    if all(sum(e!=0 for e in m)<=1 for m,c in active):
        lower=upper=constant
        for i,v in enumerate(variables):
            expression=sum(c*v**m[i] for m,c in active if m[i])
            if expression==0:continue
            p=s.Poly(expression,v,domain=s.QQ);degree=p.degree()
            if degree%2:
                _step(report,'Ungerader unabhängiger Polynomanteil',
                      'Ein unabhängiger univariater Polynomanteil ungeraden Grades reicht von minus bis plus unendlich. Die übrigen Koordinaten können festgehalten werden; deshalb erreicht die gemeinsame Form alle reellen Werte.',expression)
                return s.S.Reals,report['steps'],'separable_odd_coordinate'
            derivative=p.diff()
            roots=[r for r,m in derivative.real_roots(multiple=False)]
            if not roots:raise NotImplementedError
            values=[s.simplify(p.eval(r)) for r in roots]
            if p.LC()>0:
                bound=s.Min(*values);a,b=bound,s.oo
            else:
                bound=s.Max(*values);a,b=-s.oo,bound
            if bound.has(s.Min,s.Max) or bound.is_real is not True:raise NotImplementedError
            _step(report,'Kritische Stellen eines unabhängigen Polynomanteils',
                  'Die Ableitung gleich 0 setzen und alle reellen kritischen Stellen exakt bestimmen.',expression,_eq(derivative.as_expr(),0),s.FiniteSet(*roots))
            _step(report,'Globalen Extremwert des Polynomanteils bestimmen',
                  'Bei geradem Grad bestimmt das Vorzeichen des Leitkoeffizienten das Verhalten an beiden Enden. Alle kritischen Werte vergleichen; der globale Randwert wird erreicht.',
                  *(_eq(s.Symbol('w_'+str(j+1)),value) for j,value in enumerate(values)),s.Interval(a,b))
            lower=lower+a;upper=upper+b
        if lower.has(s.nan) or upper.has(s.nan):raise NotImplementedError
        image=s.S.Reals if lower is -s.oo and upper is s.oo else s.Interval(lower,upper)
        _step(report,'Unabhängige Wertebereiche addieren',
              'Jede Koordinate ist unabhängig wählbar. Die Summe ihrer Intervalle ergibt den gesamten erreichbaren Wertebereich; endliche Extremwerte werden gleichzeitig erreicht.',image)
        return image,report['steps'],'separable_extrema'
    # Same-sign even monomials: every term is nonnegative/nonpositive and 0
    # is attained at the origin. The all-ones ray proves unboundedness.
    if all(all(e%2==0 for e in m) for m,c in active) and (all(c>0 for m,c in active) or all(c<0 for m,c in active)):
        positive=active[0][1]>0
        image=s.Interval(constant,s.oo) if positive else s.Interval(-s.oo,constant)
        _step(report,'Vorzeichen-Zertifikat der geraden Monome',
              'Alle nichtkonstanten Monome besitzen ausschließlich gerade Exponenten und Koeffizienten desselben Vorzeichens. Ihr gemeinsamer Randwert wird am Ursprung erreicht. Auf dem Strahl mit gleichen Koordinaten ist die Form in der entsprechenden Richtung unbeschränkt; Stetigkeit liefert alle Zwischenwerte.',
              _eq(q.subs(zero),constant),image)
        return image,report['steps'],'same_sign_even_monomials'
    degrees={sum(m) for m,c in active}
    if len(degrees)==1:
        degree=next(iter(degrees));homogeneous=s.expand(q-constant)
        if degree%2:
            _step(report,'Homogenität ungeraden Grades nutzen',
                  'Eine nicht verschwindende homogene Form ungeraden Grades wechselt bei Umkehr aller Koordinaten das Vorzeichen. Durch Skalierung erreicht sie beliebig große positive und negative Werte; die konstante Verschiebung ändert den Wertebereich R nicht.',homogeneous,s.S.Reals)
            return s.S.Reals,report['steps'],'odd_homogeneous'
        witnesses={}
        for point in itertools.product((-1,0,1),repeat=len(variables)):
            value=poly.eval(dict(zip(variables,point)))-constant
            if value!=0:witnesses[int(s.sign(value))]=(point,value)
            if len(witnesses)==2:break
        if len(witnesses)==2:
            _step(report,'Positive und negative homogene Richtung nachweisen',
                  'Die konstante-freie homogene Form nimmt an zwei exakt geprüften Richtungen verschiedene Vorzeichen an. Skalierung macht beide Richtungen unbeschränkt; zusammen mit Stetigkeit ist der erreichbare Wertebereich R.',
                  *(s.Tuple(s.Tuple(*point),value) for point,value in witnesses.values()),s.S.Reals)
            return s.S.Reals,report['steps'],'homogeneous_opposite_rays'
    raise NotImplementedError
