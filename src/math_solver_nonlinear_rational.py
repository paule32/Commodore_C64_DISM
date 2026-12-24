"""Stage 860: exact quadratic-invariant and bijective polynomial-shear reductions."""
import sympy as s
from math_solver_engine import InputError, CONSTANTS, _step, _eq, _term_estimate
from math_solver_coupled_rational import _parse_data, solve_coupled_rational
from math_solver_rational_inequality import solve_rational_inequality, OPS
from math_solver_system import _tex_step


def _invariant_polynomial(expr,q,T,variables):
    p=s.Poly(expr,*variables,domain=s.QQ);qp=s.Poly(q,*variables,domain=s.QQ)
    result=s.S.Zero
    qdegree=qp.total_degree()
    while p.total_degree()>=qdegree:
        degree=p.total_degree()
        if degree%qdegree:raise NotImplementedError
        k=degree//qdegree
        if p.monoms()[0]!=tuple(k*j for j in qp.monoms()[0]):raise NotImplementedError
        c=p.LC()/qp.LC()**k
        _term_estimate(s.Pow(q,k,evaluate=False))
        p=p-s.Poly(c*q**k,*variables,domain=s.QQ)
        if p.total_degree()>=degree:raise NotImplementedError
        result+=c*T**k
    if p.total_degree()>0:raise NotImplementedError
    return result+p.as_expr()


def _quadratic_range(q,variables):
    zero={v:0 for v in variables}
    A=s.hessian(q,variables)/2
    b=s.Matrix([s.diff(q,v).subs(zero) for v in variables])
    positive=A.is_positive_semidefinite;negative=(-A).is_positive_semidefinite
    if positive is False and negative is False:return s.S.Reals,A,None
    if positive is not True and negative is not True:raise NotImplementedError
    stationary=s.linsolve((2*A,-b))
    if stationary is s.S.EmptySet:return s.S.Reals,A,None
    point=next(iter(stationary))
    free=set().union(*(v.free_symbols for v in point))
    point=tuple(v.subs({f:0 for f in free}) for v in point)
    extremum=s.expand(q.subs(dict(zip(variables,point)),simultaneous=True))
    image=s.Interval(extremum,s.oo) if positive is True else s.Interval(-s.oo,extremum)
    return image,A,point


def _serialized(pairs,divisors,transform):
    lines=[]
    for p,op in pairs:
        lines.append(s.sstr(transform(p.lhs))+op+s.sstr(transform(p.rhs)))
    for divisor in divisors:
        transformed=transform(divisor)
        if transformed.is_number:
            if transformed==0:raise InputError('Ein ursprünglicher Divisor ist identisch 0.')
            continue
        line=s.sstr(transformed**2)+'>0'
        if line not in lines:lines.append(line)
    if any(len(line)>512 for line in lines) or len(lines)>32:raise NotImplementedError
    return lines


def _finish(report,variables,region,method,sink):
    if len(s.latex(region))>8500:raise NotImplementedError
    if sum(len(t) for step in report['steps'] for key in ('tex','plain') for t in step[key])>170000:raise NotImplementedError
    tex=r'\mathcal{L}=\left\{'+s.latex(s.Tuple(*variables))+r'\in\mathbb{R}^{'+str(len(variables))+r'}\;\middle|\;'+s.latex(region)+r'\right\}'
    _tex_step(report,'Nichtlinearer Lösungsbereich in Originalvariablen',
              'Die Rückübertragung berücksichtigt alle ursprünglichen Nennerbedingungen. Tupelreihenfolge: '+', '.join(map(str,variables))+'.',tex,str(region))
    report.update(status='solved',complete=True,verified=True,method=method,variables=[str(v) for v in variables],
                  solution_kind='none' if region is s.false else 'region',region_condition=str(region),solution_set_plain=str(region))
    if sink is not None:sink.append((variables,region))
    return report


def solve_nonlinear_rational(text,_try_affine=True,_region_sink=None,_allow_independent=True):
    title='Solver · Nichtlineare Bruchungleichungssysteme'
    report={'title':title,'status':'unsolved','complete':False,'steps':[]}
    try:
        pairs,variables=_parse_data(text)
        if _try_affine:
            affine=solve_coupled_rational(text,_region_sink=_region_sink,_allow_nonlinear=False)
            if affine['status']!='unsolved':
                affine['title']=title
                if affine.get('complete'):affine['method']='affine_factors'
                return affine
        T=next((s.Symbol(c,real=True) for c in 'tuvwzabcdefghjklmnopqrsXYZ' if c not in CONSTANTS and c not in {str(v) for v in variables}),None)
        if T is None:raise NotImplementedError
        divisors=[];polys=[]
        for p,op in pairs:
            _step(report,'Ursprüngliche nichtlineare Bedingung','Alle Bedingungen gelten gemeinsam für reelle Variablen.',OPS[op](p.lhs,p.rhs,evaluate=False))
            for d in p.denominators:
                value=s.cancel(d)
                if value==0 or value.has(s.nan,s.zoo,s.oo,-s.oo):raise InputError('Ein ursprünglicher Nenner oder Divisor ist identisch 0.')
                if d not in divisors:divisors.append(d)
            for obj in (p.lhs,p.rhs,*p.denominators):
                n,d=s.fraction(s.cancel(obj))
                for f in (n,d):
                    _term_estimate(f);poly=s.Poly(f,*variables,domain=s.QQ)
                    if poly.total_degree()>32:raise InputError('Polynome bis Gesamtgrad 32 verwenden.')
                    if poly.total_degree()>=2 and poly.as_expr() not in polys:polys.append(poly.as_expr())
                    for factor,m in s.factor_list(f,*variables)[1]:
                        fp=s.Poly(factor,*variables,domain=s.QQ)
                        if fp.total_degree()>=2 and fp.as_expr() not in polys:polys.append(fp.as_expr())
        _step(report,'Ursprüngliche Definitionsbedingungen','Alle ursprünglichen Nenner und Divisoren müssen ungleich 0 bleiben. Diese Bedingungen werden separat mittransformiert, selbst wenn ein Ausdruck gekürzt wird.',*(s.Ne(d,0,evaluate=False) for d in divisors))
        report['conditions']=[str(s.Ne(d,0,evaluate=False)) for d in divisors]
        # A common certified polynomial invariant reduces the entire system to one real coordinate.
        for candidate in polys[:32]:
            poly=s.Poly(candidate,*variables,domain=s.QQ)
            if not 2<=poly.total_degree()<=16:continue
            higher=poly.total_degree()>2
            constant=poly.coeff_monomial(1)
            q=s.expand((candidate-constant)/poly.LC())
            def transform(obj):
                n,d=s.fraction(s.cancel(obj))
                return s.cancel(_invariant_polynomial(n,q,T,variables)/_invariant_polynomial(d,q,T,variables))
            try:
                lines=_serialized(pairs,divisors,transform)
                if higher:
                    from math_solver_polynomial_range import polynomial_range
                    image,range_steps,certificate=polynomial_range(q,variables)
                    A=point=None
                else:
                    image,A,point=_quadratic_range(q,variables)
            except (NotImplementedError,s.PolynomialError,ValueError,TypeError):continue
            trial={'title':title,'status':'unsolved','complete':False,'steps':list(report['steps']),'conditions':report['conditions']}
            _step(trial,'Gemeinsame Polynomform höheren Grades substituieren' if higher else 'Gemeinsame quadratische Form substituieren','Jede Seite und jeder ursprüngliche Divisor ist exakt eine rationale Funktion dieser einen Größe. Die Identitäten werden symbolisch geprüft.',_eq(T,q))
            if any(s.cancel(transform(obj).subs(T,q)-obj)!=0 for p,op in pairs for obj in (p.lhs,p.rhs,*p.denominators)):raise NotImplementedError
            if higher:
                trial['steps'].extend(range_steps)
                trial['range_certificate']=certificate
                _step(trial,'Erreichbaren Wertebereich der Polynomform bestimmen','Das exakte Wertebereichs-Zertifikat sichert sowohl Erreichbarkeit als auch Vollständigkeit des Bereichs ab.',s.Contains(T,image,evaluate=False))
            else:
                _step(trial,'Erreichbaren Wertebereich bestimmen',
                      'Die symmetrische Matrix A beschreibt den quadratischen Anteil. Eine semidefinite Form mit stationärer Stelle besitzt ein erreichtes Minimum bzw. Maximum. Indefinite Formen oder eine lineare Richtung ohne stationäre Stelle erreichen alle reellen Werte.',s.ImmutableMatrix(A),s.Contains(T,image,evaluate=False))
                if point is not None:
                    zero={v:0 for v in variables}
                    b=s.Matrix([s.diff(q,v).subs(zero) for v in variables])
                    _step(trial,'Stationäre Stelle','Die Gleichung 2·A·u=−b lösen und den Funktionswert einsetzen.',
                          *(_eq(sum(2*A[i,j]*v for j,v in enumerate(variables))+b[i],0) for i in range(len(variables))),
                          s.Tuple(*point),_eq(T,q.subs(dict(zip(variables,point)),simultaneous=True)))
            allowed=image
            for number,line in enumerate(lines,1):
                _step(trial,'Reduzierte Bedingung '+str(number),'Originalvergleich bzw. separat erhaltene Nichtnullbedingung (d²>0) in der Hilfsvariablen: '+line)
                result=[];part=solve_rational_inequality(line,_set_sink=result)
                trial['steps'].extend(part['steps'])
                if not part.get('complete') or not result:raise NotImplementedError
                allowed=s.Intersection(allowed,result[0][1])
                _step(trial,'Mit erreichbaren Werten schneiden','Nur tatsächlich von der gemeinsamen Polynomform erreichbare Werte dürfen verbleiben.',allowed)
            region=allowed.as_relational(T).subs(T,q)
            trial.update(substitution=str(q),auxiliary=str(T),attainable_set=str(image),reduced_solution_set=str(allowed))
            _step(trial,'Exakte Rückübertragung','Alle Bedingungen hängen nur von der gemeinsamen Form ab. Jede zugelassene Hilfskoordinate im erreichbaren Wertebereich besitzt eine Urbildstelle; die Bereichsbedingung in Originalvariablen ist daher vollständig.',s.Contains(q,allowed,evaluate=False))
            return _finish(trial,variables,region,'polynomial_invariant' if higher else 'quadratic_invariant',_region_sink)
        # Polynomial shear: v = T + P(other coordinates), globally bijective.
        for candidate in polys[:32]:
            if s.Poly(candidate,*variables).total_degree()>16:continue
            for v in variables:
                a=s.diff(candidate,v)
                if a.is_Rational is not True or a==0:continue
                shift=s.expand(-(candidate-a*v)/a)
                if v in shift.free_symbols or s.Poly(shift,*variables).total_degree()<2:continue
                def transform(obj):return s.factor(s.cancel(obj.subs(v,T+shift)))
                try:
                    lines=_serialized(pairs,divisors,transform)
                    if len(lines)>8 or sum(len(line) for line in lines)>4000:continue
                    result=[];part=solve_coupled_rational(';'.join(lines),_region_sink=result,_allow_nonlinear=False)
                except (NotImplementedError,s.PolynomialError,ValueError,TypeError):continue
                if not part.get('complete') or not result:continue
                trial={'title':title,'status':'unsolved','complete':False,'steps':list(report['steps']),'conditions':report['conditions']}
                _step(trial,'Bijektive polynomiale Substitution','Für jede Wahl der übrigen Koordinaten besitzt die Hilfsvariable genau ein Urbild. Es gehen keine Bereiche oder Randfälle verloren.',_eq(T,v-shift),_eq(v,T+shift))
                if s.simplify((v-shift).subs(v,T+shift)-T)!=0:raise NotImplementedError
                for line in lines:_step(trial,'Transformierte Bedingung',line)
                trial['steps'].extend(part['steps'])
                region=part_region=result[0][1]
                region=region.subs(T,v-shift)
                _step(trial,'Rücksubstitution der linearen Teilbereiche','Die exakt gelösten affinen Vorzeichenbereiche mit der bijektiven Umkehrabbildung in die ursprünglichen Variablen zurückübertragen.',_eq(T,v-shift))
                trial.update(substitution=str(v-shift),inverse_substitution=str(T+shift),auxiliary=str(T),transformed_region=str(part_region))
                return _finish(trial,variables,region,'polynomial_shear',_region_sink)
        raise NotImplementedError
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,RecursionError):
        _step(report,'Nichtlineares System nicht vollständig gelöst','Unterstützt sind gemeinsame quadratische bzw. zertifizierbare höhergradige Polynomformen bis Grad 16 sowie geeignete bijektive polynomiale Scherungen bis Grad 16 auf den affinen Vorzeichen-Solver. Eine allgemeine nichtlineare mehrdimensionale Zerlegung wird nicht behauptet. Bitte andere Formen oder zu große Rechenwege in Teilaufgaben zerlegen.')
    if _allow_independent and report['status']=='unsolved':
        from math_solver_independent_rational import solve_independent_rational
        return solve_independent_rational(text, _region_sink=_region_sink, _try_existing=False)
    return report
