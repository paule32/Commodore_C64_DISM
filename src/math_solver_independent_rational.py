"""Stage 862: exact rational systems over independently attainable polynomial forms.

Disjoint coordinate blocks certify joint surjectivity onto the product of ranges.
Coefficient reduction and back-substitution certify every rational identity. The
reduced problem is solved by the existing bounded affine-factor sign-cell engine.
No numerical sampling or assumption of independence is used for completeness.
"""
import itertools
import sympy as s
from math_solver_engine import InputError, CONSTANTS, _step, _eq, _term_estimate
from math_solver_coupled_rational import _parse_data, solve_coupled_rational
from math_solver_nonlinear_rational import _invariant_polynomial, _quadratic_range, _serialized, _finish
from math_solver_polynomial_range import polynomial_range
from math_solver_rational_inequality import OPS


def _partitions(items):
    if not items:
        yield ()
        return
    head, *tail = items
    for parts in _partitions(tail):
        yield ((head,),) + parts
        for i in range(len(parts)):
            yield parts[:i] + ((head,) + parts[i],) + parts[i+1:]


def _coefficients(expr, block):
    outside = sorted(expr.free_symbols - set(block), key=str)
    if not outside:
        return [((), expr)], outside
    return s.Poly(expr, *outside, domain='EX').terms(), outside


def _block_choices(polys, block, auxiliary):
    coefficients = list(dict.fromkeys(c for p in polys for _, c in _coefficients(p, block)[0] if c.free_symbols))
    if len(coefficients) > 128:
        return []
    candidates = []
    for c in coefficients:
        poly = s.Poly(c, *block, domain=s.QQ)
        if not 2 <= poly.total_degree() <= 16:
            continue
        q = s.expand((c-poly.coeff_monomial(1))/poly.LC())
        if q.free_symbols == set(block) and q not in candidates:
            candidates.append(q)
    candidates.sort(key=lambda q: (s.Poly(q, *block).total_degree(), s.count_ops(q), str(q)))
    if len(block) == 1:
        candidates.append(block[0])
    result = []
    for q in candidates[:16]:
        try:
            for c in coefficients:
                _invariant_polynomial(c, q, auxiliary, block)
        except (NotImplementedError, s.PolynomialError, ValueError, TypeError):
            continue
        result.append(q)
        if len(result) == 3:
            break
    return result


def _map_polynomial(expr, forms):
    for block, q, auxiliary in forms:
        terms, outside = _coefficients(expr, block)
        expr = s.Add(*(_invariant_polynomial(c, q, auxiliary, block)
                       * s.prod(v**e for v, e in zip(outside, monomial))
                       for monomial, c in terms))
    return s.expand(expr)


def _range(q, block):
    report = {'steps': []}
    degree = s.Poly(q, *block).total_degree()
    if degree == 1:
        return s.S.Reals, [], 'free_coordinate'
    if degree == 2:
        image, matrix, point = _quadratic_range(q, block)
        _step(report, 'Wertebereich einer quadratischen Blockform',
              'Die symmetrische Matrix bestimmt die Definitheit. Semidefinite Formen besitzen bei einer stationären Stelle ein erreichtes Extremum; indefinite Formen bzw. freie lineare Richtungen erreichen alle reellen Werte.',
              s.ImmutableMatrix(matrix), image)
        if point is not None:
            b = s.Matrix([s.diff(q, v).subs(dict.fromkeys(block, 0)) for v in block])
            _step(report, 'Stationäre Stelle der Blockform',
                  '2 A u = -b lösen und den erreichten Randwert auswerten.',
                  *(_eq(sum(2*matrix[i,j]*v for j,v in enumerate(block))+b[i], 0) for i in range(len(block))),
                  s.Tuple(*point), q.subs(dict(zip(block, point)), simultaneous=True))
        return image, report['steps'], 'quadratic_range'
    return polynomial_range(q, block)


def solve_independent_rational(text, _region_sink=None, _try_existing=True, _allow_overlap=True):
    title = 'Solver · Unabhängige Polynomformen – Bruchungleichungssysteme'
    report = {'title': title, 'status': 'unsolved', 'complete': False, 'steps': []}
    try:
        pairs, variables = _parse_data(text)
        if _try_existing:
            from math_solver_nonlinear_rational import solve_nonlinear_rational
            old = solve_nonlinear_rational(text, _region_sink=_region_sink, _allow_independent=False)
            if old['status'] != 'unsolved':
                old['title'] = title
                return old
        divisors, polys = [], []
        for p, op in pairs:
            _step(report, 'Ursprüngliche Systembedingung',
                  'Alle Vergleiche gelten gleichzeitig über den reellen Zahlen.', OPS[op](p.lhs, p.rhs, evaluate=False))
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
                    if poly.total_degree() > 0 and poly.as_expr() not in polys:
                        polys.append(poly.as_expr())
        if len(polys) > 32 or len(variables) < 2:
            raise NotImplementedError
        report['conditions'] = [str(s.Ne(d, 0, evaluate=False)) for d in divisors]
        _step(report, 'Ursprüngliche Definitionsbedingungen',
              'Auch gekürzte Nenner und verschachtelte Divisoren müssen definiert und ungleich 0 bleiben. Ihre Bedingungen werden separat transformiert.',
              *(s.Ne(d, 0, evaluate=False) for d in divisors))
        names = [c for c in 'tuvwzabcdefghjklmnopqrsXYZ' if c not in CONSTANTS and c not in {str(v) for v in variables}]
        auxiliaries = [s.Symbol(c, real=True) for c in names[:4]]
        partitions = sorted((p for p in _partitions(variables) if 2 <= len(p) <= 4), key=len)
        choices_cache, ranges_cache = {}, {}
        attempts = 0
        for partition in partitions:
            choices = []
            for block, auxiliary in zip(partition, auxiliaries):
                if block not in choices_cache:
                    choices_cache[block] = _block_choices(polys, block, auxiliary)
                choices.append(choices_cache[block])
            if not all(choices):
                continue
            for selected in itertools.product(*choices):
                if all(s.Poly(q, *block).total_degree() == 1 for block, q in zip(partition, selected)):
                    continue
                attempts += 1
                if attempts > 256:
                    raise NotImplementedError
                forms = list(zip(partition, selected, auxiliaries))
                inverse = {a: q for block, q, a in forms}
                def transform(obj):
                    n, d = s.fraction(s.cancel(obj))
                    return s.cancel(_map_polynomial(n, forms)/_map_polynomial(d, forms))
                try:
                    lines = _serialized(pairs, divisors, transform)
                    # Check the rational identities in every original side and divisor.
                    if any(s.cancel(transform(obj).subs(inverse, simultaneous=True)-obj) != 0
                           for p, op in pairs for obj in (p.lhs, p.rhs, *p.denominators)):
                        continue
                    range_data = []
                    for block, q, auxiliary in forms:
                        key = (block, q)
                        if key not in ranges_cache:
                            try:
                                ranges_cache[key] = _range(q, block)
                            except (NotImplementedError, ValueError, TypeError):
                                ranges_cache[key] = None
                        data = ranges_cache[key]
                        if data is None:
                            raise NotImplementedError
                        image = data[0]
                        range_data.append(data)
                        if image is not s.S.Reals:
                            if image.start is not -s.oo:
                                lines.append(s.sstr(auxiliary)+'>='+s.sstr(image.start))
                            if image.end is not s.oo:
                                lines.append(s.sstr(auxiliary)+'<='+s.sstr(image.end))
                    lines = list(dict.fromkeys(lines))
                    if len(lines) > 8 or sum(map(len, lines)) > 4000:
                        continue
                    result = []
                    reduced = solve_coupled_rational(';'.join(lines), _region_sink=result, _allow_nonlinear=False)
                    if not reduced.get('complete') or not result:
                        continue
                    trial = {'title': title, 'status': 'unsolved', 'complete': False,
                             'steps': list(report['steps']), 'conditions': report['conditions']}
                    _step(trial, 'Unabhängige Polynomformen substituieren',
                          'Die Variablengruppen sind paarweise disjunkt. Jeder Originalausdruck wird exakt als rationale Funktion der Hilfsgrößen dargestellt und durch Rückeinsetzen geprüft.',
                          *(_eq(a, q) for block, q, a in forms),
                          *(s.Tuple(*block) for block, q, a in forms))
                    for (block, q, a), (image, steps, certificate) in zip(forms, range_data):
                        _step(trial, 'Wertebereich von '+str(a), 'Exakter Wertebereich der zugehörigen unabhängigen Variablengruppe.', _eq(a, q))
                        trial['steps'].extend(steps)
                        _step(trial, 'Erreichbare Hilfskoordinate',
                              'Jeder Wert dieses Intervalls wird angenommen; endliche Randwerte sind eingeschlossen.',
                              s.Contains(a, image, evaluate=False))
                    images = [data[0] for data in range_data]
                    _step(trial, 'Gemeinsame Erreichbarkeit beweisen',
                          'Wegen der getrennten Variablengruppen können Urbilder für alle Hilfskoordinaten gleichzeitig und unabhängig gewählt werden. Das gemeinsame Bild ist daher exakt das kartesische Produkt der einzelnen Wertebereiche. Bloße Verschiedenheit zweier Formen würde dafür nicht genügen.',
                          s.Contains(s.Tuple(*(a for block, q, a in forms)), s.ProductSet(*images), evaluate=False))
                    for number, line in enumerate(lines, 1):
                        _step(trial, 'Reduzierte gemeinsame Bedingung '+str(number), line)
                    _step(trial, 'Rationale Transformationsidentitäten geprüft',
                          'Die Differenz zwischen jeder rücksubstituierten rationalen Seite bzw. jedem Divisor und dem Original ist exakt 0. Die gesonderten Nichtnullbedingungen bewahren die ursprünglichen Definitionslücken.', _eq(s.Symbol('Delta'), 0))
                    trial['steps'].extend(reduced['steps'])
                    reduced_region = result[0][1]
                    region = reduced_region.subs(inverse, simultaneous=True)
                    _step(trial, 'Exakte Rückübertragung aller Polynomformen',
                          'Alle zulässigen Teilbereiche einschließlich ihrer Ränder zurücksubstituieren. Das Produkt-Zertifikat und die ursprünglichen Nennerbedingungen sichern die vollständige Äquivalenz.',
                          *(_eq(a, q) for block, q, a in forms))
                    trial.update(forms=[{'auxiliary': str(a), 'polynomial': str(q),
                                         'variables': list(map(str, block)), 'range': str(data[0]), 'certificate': data[2]}
                                        for (block, q, a), data in zip(forms, range_data)],
                                 independence_certificate='disjoint_coordinate_blocks',
                                 transformed_region=str(reduced_region),
                                 feasible_cases=reduced['feasible_cases'], tested_cases=reduced['tested_cases'],
                                 rejected_sign_cases=reduced['rejected_sign_cases'],
                                 rejected_linear_cases=reduced['rejected_linear_cases'])
                    return _finish(trial, variables, region, 'independent_polynomial_forms', _region_sink)
                except (NotImplementedError, s.PolynomialError, ValueError, TypeError):
                    continue
        raise NotImplementedError
    except (InputError, s.PolynomialError, s.polys.polyerrors.CoercionFailed) as exc:
        report['status'] = 'invalid'
        _step(report, 'Eingabe prüfen', str(exc))
    except (NotImplementedError, ValueError, TypeError, RecursionError):
        _step(report, 'System nicht vollständig gelöst',
              'Unterstützt sind bis zu vier unabhängig erreichbare Polynomformen über disjunkten Gruppen aus insgesamt höchstens sechs reellen Variablen, Formen bis Grad 16 und exakt zertifizierbare Wertebereiche. Das reduzierte System muss mit höchstens sechs linearen Faktoren und 64 zulässigen Vorzeichenfällen behandelbar sein. Überlappende Formen ohne bewiesene gemeinsame Erreichbarkeit, andere nichtlineare Restbedingungen oder überschrittene Rechengrenzen werden nicht als vollständige Lösung ausgegeben.')
    if _allow_overlap and report['status']=='unsolved':
        from math_solver_overlapping_rational import solve_overlapping_rational
        return solve_overlapping_rational(text, _region_sink=_region_sink, _try_existing=False)
    return report
