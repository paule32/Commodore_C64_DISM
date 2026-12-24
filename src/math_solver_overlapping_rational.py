"""Stage 863: certified coordinate reductions for overlapping polynomial forms.

A rational invertible linear change or a polynomial shear is a global real
bijection. All original comparisons and divisors are transported together;
the existing exact solvers then handle their shared coordinate dependencies.
Only a completely solved transformed problem is lifted back to the original.
"""
import itertools
import sympy as s
from math_solver_engine import CONSTANTS, InputError, _step, _eq, _term_estimate
from math_solver_coupled_rational import _parse_data
from math_solver_nonlinear_rational import _serialized, _finish
from math_solver_rational_inequality import OPS
from math_solver_system import _tex_step


def _polynomials(pairs, variables):
    main, sources, divisors = [], [], []
    for p, op in pairs:
        for d in p.denominators:
            value = s.cancel(d)
            if value == 0 or value.has(s.nan, s.zoo, s.oo, -s.oo):
                raise InputError('Ein ursprünglicher Nenner oder Divisor ist identisch 0.')
            if d not in divisors:
                divisors.append(d)
        for obj in (p.lhs, p.rhs, *p.denominators):
            for f in s.fraction(s.cancel(obj)):
                _term_estimate(f)
                poly = s.Poly(f, *variables, domain=s.QQ)
                if poly.total_degree() > 32:
                    raise InputError('Polynome bis Gesamtgrad 32 verwenden.')
                if poly.total_degree() and poly.as_expr() not in main:
                    main.append(poly.as_expr())
            # Explicit subexpressions also retain shifts written inside powers.
            for node in itertools.islice(s.preorder_traversal(obj), 512):
                if node.is_Add and len(sources) < 64:
                    try:
                        _term_estimate(node)
                        value = s.Poly(node, *variables, domain=s.QQ)
                        if 2 <= value.total_degree() <= 16 and value.as_expr() not in sources:
                            sources.append(value.as_expr())
                    except (s.PolynomialError, ValueError, TypeError):
                        pass
    if len(main) > 32:
        raise NotImplementedError
    return main, list(dict.fromkeys(main+sources))[:64], divisors


def _mixed_cost(polys, variables):
    return sum(sum(max(0, sum(e != 0 for e in monomial)-1)*sum(monomial)
                   for monomial in s.Poly(p, *variables, domain=s.QQ).monoms()) for p in polys)


def _domain_polynomials(divisors, variables):
    # a/b is defined and nonzero iff a and b are nonzero. All original
    # sub-divisors are supplied too, so cancellations never remove their holes.
    # Keep each whole square-free polynomial: splitting x*y into x and y would
    # unnecessarily destroy a useful representation in squared coordinates.
    result = []
    for divisor in divisors:
        for expression in s.fraction(s.cancel(divisor)):
            poly = s.Poly(expression, *variables, domain=s.QQ)
            if poly.total_degree():
                factor = poly.sqf_part().monic().as_expr()
                if factor not in result:
                    result.append(factor)
    return result


def _linear_bases(polys, variables):
    """QQ matrices whose columns express the old coordinates in new ones."""
    size = len(variables)
    identity = s.eye(size)
    # Rational generalized eigenspaces of two homogeneous quadratic parts.
    # This is just a candidate generator: invertibility, both compositions and
    # the complete transformed solution are checked separately below.
    matrices = []
    for p in polys:
        if s.Poly(p, *variables).total_degree() == 2:
            matrix = s.hessian(p, variables)/2
            if matrix not in matrices:
                matrices.append(matrix)
    if size <= 3:
        for a in matrices[:4]:
            if a.is_positive_definite is not True:
                continue
            for b in matrices[:4]:
                if b == a:
                    continue
                columns = []
                for eigenvalue, multiplicity, vectors in (a.inv()*b).eigenvects():
                    if eigenvalue.is_Rational is not True:
                        columns = []
                        break
                    orthogonal = []
                    for vector in vectors:
                        if not all(c.is_Rational is True for c in vector):
                            continue
                        w = vector
                        for u in orthogonal:
                            w = w-u*((u.T*a*w)[0]/(u.T*a*u)[0])
                        if any(c != 0 for c in w):
                            orthogonal.append(w)
                    columns.extend(orthogonal)
                if len(columns) == size:
                    yield s.Matrix.hstack(*columns)
    # Pair sum/difference coordinates also cover suitable higher-degree forms.
    for i, j in itertools.combinations(range(size), 2):
        basis = identity.copy()
        basis[i,i] = basis[j,i] = s.Rational(1,2)
        basis[i,j] = s.Rational(1,2); basis[j,j] = -s.Rational(1,2)
        yield basis
    # Completing a rational quadratic cross term gives a triangular basis.
    for a in matrices[:4]:
        for i, j in itertools.combinations(range(size), 2):
            if a[i,j] != 0 and a[i,i] != 0:
                basis = identity.copy(); basis[i,j] = -a[i,j]/a[i,i]
                yield basis


def _coordinate_maps(main, sources, variables, coordinates):
    seen = set()
    for basis in _linear_bases(main, variables):
        key = tuple(basis)
        if key in seen or basis.det() == 0:
            continue
        seen.add(key)
        inverse_vector = basis*s.Matrix(coordinates)
        forward_vector = basis.inv()*s.Matrix(variables)
        yield ('rational_linear_coordinates',
               dict(zip(coordinates, forward_vector)), dict(zip(variables, inverse_vector)), basis)
    seen_shifts = set()
    for expression in sources:
        for index, v in enumerate(variables):
            p = s.Poly(expression, v)
            degree = p.degree()
            if not 1 <= degree <= 16:
                continue
            leading = p.LC()
            # v = t - b/(degree*a) removes the next-highest coefficient.
            shift = s.cancel(-p.nth(degree-1)/(degree*leading))
            if shift == 0 or not shift.free_symbols or v in shift.free_symbols:
                continue
            try:
                shift = s.Poly(shift, *variables, domain=s.QQ).as_expr()
                if not 2 <= s.Poly(shift, *variables).total_degree() <= 16:
                    continue
            except s.PolynomialError:
                continue
            key = (v, shift)
            if key in seen_shifts:
                continue
            seen_shifts.add(key)
            forward = dict(zip(coordinates, variables))
            forward[coordinates[index]] = v-shift
            inverse = dict(zip(variables, coordinates))
            inverse[v] = coordinates[index]+shift.subs(dict(zip(variables, coordinates)), simultaneous=True)
            yield 'polynomial_shear_coordinates', forward, inverse, None
            if len(seen_shifts) >= 24:
                return


def _verify_bijection(variables, coordinates, forward, inverse):
    return (all(s.expand(forward[t].subs(inverse, simultaneous=True)-t) == 0 for t in coordinates)
            and all(s.expand(inverse[v].subs(forward, simultaneous=True)-v) == 0 for v in variables))


def _transport_polynomials(polys, inverse, coordinates):
    result=[]
    for expression in polys:
        raw=expression.subs(inverse,simultaneous=True)
        _term_estimate(raw)
        poly=s.Poly(raw,*coordinates,domain=s.QQ)
        if poly.total_degree()>32:
            raise NotImplementedError
        result.append(poly.as_expr())
    return result


def _trials(candidates, main, variables, coordinates, names, original_cost, depth):
    ordered=sorted(candidates,key=lambda row:row[:2])
    for row in ordered[:16]:
        yield (*row,coordinates,[])
    if depth<2:
        return
    final=tuple(s.Symbol(c,real=True) for c in names[len(variables):2*len(variables)])
    if len(final)!=len(variables):
        return
    composed=[];seen=set()
    for cost,number,kind,forward,inverse,basis in ordered[:4]:
        if cost==0:
            continue
        middle=_transport_polynomials(main,inverse,coordinates)
        for index,(kind2,f2,g2,basis2) in enumerate(_coordinate_maps(middle,middle,coordinates,final)):
            if index>=16:
                break
            try:
                if not _verify_bijection(variables,coordinates,forward,inverse):
                    continue
                if not _verify_bijection(coordinates,final,f2,g2):
                    continue
                f={v:s.expand(expr.subs(forward,simultaneous=True)) for v,expr in f2.items()}
                g={v:s.expand(expr.subs(g2,simultaneous=True)) for v,expr in inverse.items()}
                if any(s.Poly(expr,*variables).total_degree()>16 for expr in f.values()):
                    continue
                if any(s.Poly(expr,*final).total_degree()>16 for expr in g.values()):
                    continue
                key=tuple(f.values())
                if key in seen:
                    continue
                seen.add(key)
                # Normalize between stages to avoid expanding an unnecessarily
                # large composed expression before its cancellations occur.
                transported=_transport_polynomials(middle,g2,final)
                score=_mixed_cost(transported,final)
                if score>=cost or score>=original_cost:
                    continue
                chain=[(kind,forward,inverse,basis),(kind2,f2,g2,basis2)]
                composed.append((score,number*16+index,'composed_polynomial_coordinates',f,g,None,final,chain))
            except (InputError,NotImplementedError,s.PolynomialError,ValueError,TypeError):
                continue
    for row in sorted(composed,key=lambda row:row[:2])[:16]:
        yield row
    if depth>2 and composed:
        from math_solver_multistage_rational import extend_coordinate_trials
        yield from extend_coordinate_trials(composed,main,variables,original_cost,depth)


def solve_overlapping_rational(text, _region_sink=None, _try_existing=True, _coordinate_depth=2, _adaptive_search=None):
    title = 'Solver · Überlappende Polynomformen – Bruchungleichungssysteme'
    report = {'title': title, 'status': 'unsolved', 'complete': False, 'steps': []}
    try:
        pairs, variables = _parse_data(text)
        if _try_existing:
            from math_solver_independent_rational import solve_independent_rational
            old = solve_independent_rational(text, _region_sink=_region_sink, _allow_overlap=False)
            if old['status'] != 'unsolved':
                old['title'] = title
                return old
        main, sources, divisors = _polynomials(pairs, variables)
        for p, op in pairs:
            _step(report, 'Ursprüngliche überlappende Systembedingung',
                  'Alle Vergleiche gelten gleichzeitig in denselben reellen Originalkoordinaten.', OPS[op](p.lhs, p.rhs, evaluate=False))
        _step(report, 'Ursprüngliche Definitionsbedingungen',
              'Alle ursprünglichen Divisoren müssen definiert und ungleich 0 bleiben, auch nach Kürzen oder bei verschachtelter Division.',
              *(s.Ne(d, 0, evaluate=False) for d in divisors))
        report['conditions'] = [str(s.Ne(d, 0, evaluate=False)) for d in divisors]
        domain_polys = _domain_polynomials(divisors, variables)
        _step(report, 'Nichtnullbedingungen äquivalent normalisieren',
              'Ein rationaler Divisor a/b ist genau dann definiert und ungleich 0, wenn Zähler und Nenner ungleich 0 sind. Ursprüngliche Unterdivisoren bleiben ebenfalls erhalten. Rationale konstante Faktoren und positive Vielfachheiten ändern den Nullstellenausschluss nicht; identische normalisierte Polynome werden nur einmal geführt.',
              *(s.Ne(d, 0, evaluate=False) for d in domain_polys))
        original_cost = _mixed_cost(main, variables)
        if len(variables) < 2 or (original_cost == 0 and _adaptive_search is None):
            raise NotImplementedError
        names = [c for c in 'tuvwzabcdefghjklmnopqrsXYZ' if c not in CONSTANTS and c not in {str(v) for v in variables}]
        coordinates = tuple(s.Symbol(c, real=True) for c in names[:len(variables)])
        if _adaptive_search is not None:
            trials=_adaptive_search.trials(main,sources,pairs,variables,names,original_cost)
        else:
            candidates = []
            for number, (kind, forward, inverse, basis) in enumerate(_coordinate_maps(main, sources, variables, coordinates)):
                if number >= 64:
                    break
                try:
                    transformed_polys = _transport_polynomials(main,inverse,coordinates)
                    cost = _mixed_cost(transformed_polys, coordinates)
                    if cost >= original_cost:
                        continue
                    candidates.append((cost, number, kind, forward, inverse, basis))
                except (InputError, NotImplementedError, s.PolynomialError, ValueError, TypeError):
                    continue
            trials=_trials(candidates,main,variables,coordinates,names,original_cost,_coordinate_depth)
        for cost, number, kind, forward, inverse, basis, current_coordinates, chain in trials:
            try:
                if not _verify_bijection(variables, current_coordinates, forward, inverse):
                    continue
                # Deeper internal coordinates have unambiguous stage indices.
                # Only the final reduced parser needs fresh single-letter names.
                if _adaptive_search is not None:
                    chain=_adaptive_search.optimize_chain(chain,variables)
                aliases={}
                if len(chain)>2 or any(len(str(t))!=1 for t in current_coordinates):
                    final_names=names[2*len(variables):3*len(variables)]
                    if len(final_names)!=len(variables):
                        continue
                    final_coordinates=tuple(s.Symbol(c,real=True) for c in final_names)
                    aliases=dict(zip(current_coordinates,final_coordinates))
                    forward={aliases[t]:value for t,value in forward.items()}
                    inverse={v:s.expand(value.subs(aliases,simultaneous=True)) for v,value in inverse.items()}
                    current_coordinates=final_coordinates
                    if not _verify_bijection(variables,current_coordinates,forward,inverse):
                        continue
                def transform(obj):
                    raw=obj
                    for mapping in ([stage[2] for stage in chain] if chain else [inverse]):
                        raw=raw.subs(mapping,simultaneous=True)
                        _term_estimate(raw)
                        raw=s.factor(s.cancel(raw))
                    return raw.subs(aliases,simultaneous=True) if aliases else raw
                lines = _serialized(pairs, domain_polys, transform)
                if len(lines) > 8 or sum(map(len, lines)) > 4000:
                    continue
                if any(s.cancel(transform(obj).subs(forward, simultaneous=True)-obj) != 0
                       for p, op in pairs for obj in (p.lhs, p.rhs, *p.denominators)):
                    continue
                from math_solver_independent_rational import solve_independent_rational
                sink = []
                reduced = solve_independent_rational(';'.join(lines), _region_sink=sink, _allow_overlap=False)
                if not reduced.get('complete') or not sink:
                    continue
                trial = {'title': title, 'status': 'unsolved', 'complete': False,
                         'steps': list(report['steps']), 'conditions': report['conditions']}
                if _adaptive_search is not None:
                    trial['steps'].extend(_adaptive_search.steps())
                _step(trial, 'Gemeinsame Koordinaten statt unabhängiger Originalformen',
                      'Überlappende Formen teilen Variablen. Ihre Einzelwertebereiche dürfen nicht als frei kombinierbares Produkt behandelt werden. Alle Bedingungen werden deshalb gemeinsam durch eine global bijektive Koordinatentransformation transportiert.',
                      *(_eq(t, forward[t]) for t in current_coordinates))
                if chain:
                    for index,(step_kind,step_forward,step_inverse,step_basis) in enumerate(chain,1):
                        _step(trial,'Geprüfte Koordinatenstufe '+str(index),
                              'Diese globale Bijektion ist Teil der gemeinsamen Koordinatenkette. Jede Stufe und die gesamte Komposition werden in beiden Richtungen exakt geprüft.',
                              *(_eq(t,value) for t,value in step_forward.items()),
                              *(_eq(v,value) for v,value in step_inverse.items()),
                              *(_eq(s.expand(value.subs(step_inverse,simultaneous=True)),t) for t,value in step_forward.items()),
                              *(_eq(s.expand(value.subs(step_forward,simultaneous=True)),v) for v,value in step_inverse.items()))
                        if step_basis is not None:
                            _step(trial,'Rationale Basis der Koordinatenstufe',
                                  'Die Determinante ist von 0 verschieden.',s.ImmutableMatrix(step_basis),s.Ne(step_basis.det(),0,evaluate=False))
                    if aliases:
                        _step(trial,'Endkoordinaten eindeutig benennen',
                              'Die letzte Stufe wird ohne Bedeutungsänderung in freie einbuchstabige Hilfskoordinaten umbenannt. Die indizierten Zwischenkoordinaten bleiben je Stufe unterscheidbar.',
                              *(_eq(value,t) for t,value in aliases.items()))
                    count=len(chain)
                    f_order='∘'.join('F'+str(i) for i in reversed(range(1,count+1)))
                    g_order='∘'.join('G'+str(i) for i in range(1,count+1))
                    _step(trial,'Komposition der globalen Umkehrabbildungen',
                          'Für F='+f_order+' gilt G='+g_order+'. Die Umkehrungen werden in umgekehrter Stufenreihenfolge angewandt. Die ganze Abbildung bewahrt die gemeinsamen höhergradigen Abhängigkeiten und besitzt zu jedem reellen Punkt genau ein Urbild.',
                          *(_eq(t,forward[t]) for t in current_coordinates),*(_eq(v,inverse[v]) for v in variables))
                elif basis is not None:
                    _step(trial, 'Invertierbarer rationaler Basiswechsel',
                          'Die Spalten dieser Matrix drücken die Originalkoordinaten in den neuen Koordinaten aus. Ihre Determinante ist ungleich 0; der Basiswechsel gilt für alle reellen Punkte.',
                          s.ImmutableMatrix(basis), s.Ne(basis.det(), 0, evaluate=False))
                else:
                    _step(trial, 'Bijektive polynomiale Scherung',
                          'Eine Koordinate wird um ein Polynom der übrigen Koordinaten verschoben. Diese bleiben unverändert; die Verschiebung kann daher für jeden reellen Punkt eindeutig rückgängig gemacht werden.',
                          *(_eq(v, inverse[v]) for v in variables))
                _step(trial, 'Umkehrabbildung und beide Kompositionen prüfen',
                      'F(G(t))=t und G(F(x))=x werden komponentenweise exakt als Polynomidentitäten geprüft. Jeder transformierte Punkt besitzt damit genau ein Urbild; es gehen weder Bereiche noch Ränder verloren.',
                      *(_eq(v, inverse[v]) for v in variables),
                      *(_eq(s.expand(forward[t].subs(inverse, simultaneous=True)), t) for t in current_coordinates),
                      *(_eq(s.expand(inverse[v].subs(forward, simultaneous=True)), v) for v in variables))
                forms = []
                for p in main:
                    poly = s.Poly(p, *variables)
                    if 2 <= poly.total_degree() <= 16 and len(p.free_symbols) >= 2:
                        q = s.expand((p-poly.coeff_monomial(1))/poly.LC())
                        if q not in forms:
                            forms.append(q)
                forms = forms[:6]
                if forms:
                    transported = [transform(q) for q in forms]
                    _step(trial, 'Überlappende Formen in gemeinsamen Koordinaten',
                          'Diese Formwerte hängen gemeinsam von demselben Koordinatentupel ab. Die folgenden Identitäten bewahren genau diese Abhängigkeiten.',
                          *(_eq(s.Symbol('P_'+str(i+1)), q) for i, q in enumerate(forms)),
                          *(_eq(s.Symbol('P_'+str(i+1)), q) for i, q in enumerate(transported)))
                    vector = s.latex(s.ImmutableMatrix(transported))
                    tex = r'\mathcal{B}=\left\{'+vector+r'\;\middle|\;'+s.latex(s.Tuple(*current_coordinates))+r'\in\mathbb{R}^{'+str(len(current_coordinates))+r'}\right\}'
                    _tex_step(trial, 'Exakte gemeinsame Bildparametrisierung',
                              'Die vollständige gemeinsame Bildmenge wird durch ein einziges gemeinsames Koordinatentupel parametrisiert, nicht durch unabhängig gewählte Originalformwerte. Ihre Einschränkungen werden im nachfolgenden reduzierten System zusammen gelöst.',
                              tex, 'Gemeinsames Bild: '+str(s.Tuple(*transported))+' für '+str(current_coordinates)+' in R^'+str(len(current_coordinates)))
                for i, line in enumerate(lines, 1):
                    _step(trial, 'Gemeinsam transformierte Bedingung '+str(i), line)
                _step(trial, 'Originalausdrücke durch Rückeinsetzen prüfen',
                      'Jede Seite und jeder ursprüngliche Divisor wurde rücksubstituiert. Die Differenz zum Original ist exakt 0. Gesonderte Nichtnullbedingungen bewahren sämtliche ursprünglichen Definitionslücken.', _eq(s.Symbol('Delta'), 0))
                trial['steps'].extend(reduced['steps'])
                region = sink[0][1].subs(forward, simultaneous=True)
                _step(trial, 'Gekoppelte Bereiche gemeinsam zurückübertragen',
                      'Die gesamte boolesche Bereichsbedingung wird gleichzeitig zurücksubstituiert. Die bewiesene Bijektion und die erhaltenen Divisorbedingungen sichern Vollständigkeit und Äquivalenz zum Originalsystem.',
                      *(_eq(t, forward[t]) for t in current_coordinates))
                trial.update(coordinate_kind=kind, coordinate_certificate='two_sided_polynomial_inverse',
                             coordinate_depth=len(chain) if chain else 1,
                             coordinate_chain=[{'stage':i,'kind':k,'forward':{str(t):str(v) for t,v in f.items()},'inverse':{str(t):str(v) for t,v in g.items()},'verified':True} for i,(k,f,g,b) in enumerate(chain,1)],
                             forward_coordinates={str(t):str(forward[t]) for t in current_coordinates},
                             inverse_coordinates={str(v):str(inverse[v]) for v in variables},
                             overlapping_forms=list(map(str, forms)),
                             transformed_method=reduced.get('method'), transformed_region=str(sink[0][1]))
                method='multistage_overlapping_polynomial_coordinates' if len(chain)>2 else 'higher_overlapping_polynomial_coordinates' if chain else 'overlapping_polynomial_coordinates'
                if _adaptive_search is not None:
                    method='adaptive_multistage_polynomial_coordinates'
                return _finish(trial, variables, region, method, _region_sink)
            except (InputError, NotImplementedError, s.PolynomialError, ValueError, TypeError):
                continue
        raise NotImplementedError
    except (InputError, s.PolynomialError, s.polys.polyerrors.CoercionFailed) as exc:
        report['status'] = 'invalid'
        _step(report, 'Eingabe prüfen', str(exc))
    except (NotImplementedError, ValueError, TypeError, RecursionError):
        _step(report, 'Überlappendes System nicht vollständig gelöst',
              'Unterstützt sind geeignete überlappende Formen, deren gemeinsame Abhängigkeiten nach bis zu '+str(_coordinate_depth)+' exakt invertierbaren rationalen Basiswechseln bzw. polynomialen Scherungen vollständig mit den bisherigen Verfahren gelöst werden können. Bis sechs reelle Variablen, Formen und zusammengesetzte Koordinaten bis Grad 16, ursprüngliche/transformierte Polynome bis Grad 32. Die begrenzte Kandidatensuche ist keine allgemeine mehrdimensionale polynomiale Zerlegung; nicht zertifizierbare Fälle oder überschrittene Grenzen bleiben ausdrücklich unvollständig.')
    return report


def solve_higher_overlapping_rational(text,_region_sink=None):
    report=solve_overlapping_rational(text,_region_sink=_region_sink,_coordinate_depth=2)
    report['title']='Solver · Nichtlinear gekoppelt – Überlappend höheren Grades'
    return report
