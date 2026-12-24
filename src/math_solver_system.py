"""Stage 847: educational systems solver using established SymPy operations.

Linear systems: exact Gauss-Jordan row operations. Nonlinear systems: reversible
substitutions, then univariate solving or lexicographic polynomial elimination.
No string evaluation; parsing is shared with the single-equation solver.
"""
import re
import sympy as s
from sympy.solvers.solveset import NonlinearError
from math_solver_engine import (CONSTANTS, InputError, parse_equation,
                                _eq, _restrictions, _step, _term_estimate)

MAX_EQUATIONS = 8
MAX_UNKNOWNS = 6
MAX_SYSTEM_INPUT = 4096
MAX_SOLUTIONS = 64


def solve_rational_system(text):
    """Dedicated Facts entry using the existing domain-preserving system solver."""
    title='Solver · Bruchgleichungssystem'
    try:
        parsed,_,_=parse_system(text,'x','real')
        symbols=set().union(*(p.lhs.free_symbols | p.rhs.free_symbols |
                              set().union(*(d.free_symbols for d in p.denominators)) for p in parsed))
        variables=sorted(symbols,key=str) or [s.Symbol('x',real=True)]
        if len(variables)>MAX_UNKNOWNS:
            raise InputError('Höchstens sechs reelle Unbekannte verwenden.')
        for p in parsed:
            for side in (p.lhs,p.rhs,*p.denominators):
                for expression in s.fraction(s.cancel(side)):
                    _term_estimate(expression)
                    poly=s.Poly(expression,*variables,domain=s.QQ)
                    if poly.total_degree()>32:
                        raise InputError('Polynome bis Gesamtgrad 32 verwenden.')
        report=solve_system(text,','.join(map(str,variables)),'real')
        report['title']=title
        return report
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed,ValueError,TypeError) as exc:
        report={'title':title,'status':'invalid','complete':False,'steps':[]}
        _step(report,'Eingabe prüfen','Rationale Bruchgleichungen mit reellen Buchstabenvariablen verwenden. '+str(exc))
        return report


def _tex_step(report, title, text, tex, plain):
    report['steps'].append({'title':title, 'text':text, 'tex':[tex], 'plain':[plain]})


def _system_step(report, title, text, equations):
    if not equations:
        _step(report,title,text)
        return
    _tex_step(report,title,text,
              r'\begin{cases}'+r'\\'.join(s.latex(e) for e in equations)+r'\end{cases}',
              '\n'.join(str(e) for e in equations))


def _substitute(expr, mapping):
    return s.simplify(expr.subs(mapping, simultaneous=True))


def parse_system(text, variables='x,y', domain='real'):
    if not isinstance(variables,str):
        raise InputError('Unbekannte durch Komma trennen, z. B. x,y,z.')
    names = re.split(r'[,;\s]+', variables.strip())
    if not 1<=len(names)<=MAX_UNKNOWNS or any(not re.fullmatch('[a-zA-Z]',n) or n in CONSTANTS for n in names):
        raise InputError('Bitte 1 bis 6 einzelne Buchstaben durch Komma trennen. e und i sind Konstanten.')
    if len(set(names)) != len(names):
        raise InputError('Jede Unbekannte darf in der Liste nur einmal vorkommen.')
    if not isinstance(text,str) or not text.strip():
        raise InputError('Bitte mindestens eine Gleichung eingeben, eine pro Zeile oder durch Semikolon getrennt.')
    if len(text)>MAX_SYSTEM_INPUT:
        raise InputError('Das Gleichungssystem darf höchstens 4096 Zeichen enthalten.')
    lines=[line.strip() for line in re.split(r'[;\r\n]+',text) if line.strip()]
    if not lines:
        raise InputError('Bitte mindestens eine Gleichung eingeben.')
    if len(lines)>MAX_EQUATIONS:
        raise InputError('Höchstens acht Gleichungen sind möglich.')
    parsed=[]
    for number,line in enumerate(lines,1):
        try:
            parsed.append(parse_equation(line,names[0],domain))
        except InputError as exc:
            raise InputError(f'Gleichung {number}: {exc}') from exc
    unknowns=tuple(s.Symbol(n,real=True) if domain=='real' else s.Symbol(n) for n in names)
    symbols=set(unknowns)
    for p in parsed:
        symbols.update(p.lhs.free_symbols|p.rhs.free_symbols)
    if len(symbols)>8:
        raise InputError('Bitte höchstens acht unterschiedliche Unbekannte und Parameter verwenden.')
    parameters=sorted(symbols-set(unknowns),key=str)
    return parsed,unknowns,parameters


def _matrix_step(report, title, text, matrix, operation=None):
    if operation is not None:
        tex,plain=operation
        _tex_step(report,title,text,tex,plain)
        _step(report,'Neue erweiterte Matrix','Die letzte Spalte ist die rechte Seite.',s.ImmutableMatrix(matrix))
    else:
        _step(report,title,text,s.ImmutableMatrix(matrix))


def _report_empty(report, text, incomplete=False):
    report['solution_kind']='none' if not incomplete else 'conditional'
    report['solutions']=[]
    report['complete']=not incomplete
    report['status']='solved' if not incomplete else 'conditional'
    _step(report,'Keine Lösung' if not incomplete else 'Keine Lösung im betrachteten Parameterfall',text,s.S.EmptySet)
    return report


def _conditions_for_values(parsed, unknowns, values, domain, extra=()):
    mapping=dict(zip(unknowns,values))
    conditions=list(extra)
    probes=[]
    for value in values:
        if value.has(s.nan,s.zoo,s.oo,-s.oo):
            return s.false,[]
        if domain=='real':
            if value.is_real is False:
                return s.false,[]
            if value.is_real is not True:
                conditions.append(s.Contains(value,s.S.Reals))
    for number,p in enumerate(parsed,1):
        for cond in _restrictions(p):
            conditions.append(_substitute(cond,mapping))
        left,right=_substitute(p.lhs,mapping),_substitute(p.rhs,mapping)
        residual=s.simplify(left-right)
        if residual.has(s.nan,s.zoo,s.oo,-s.oo) or residual.is_zero is False:
            return s.false,[]
        if residual!=0:
            conditions.append(s.Eq(residual,0))
        probes.append((number,_eq(left,right)))
    return s.simplify(s.And(*conditions)),probes


def _family(report, parsed, unknowns, values, free, domain, extra=(), incomplete=False):
    condition,probes=_conditions_for_values(parsed,unknowns,values,domain,extra)
    if condition is s.false:
        return _report_empty(report,'Die notwendigen Bedingungen oder die ursprünglichen Gleichungen sind widersprüchlich.',incomplete)
    base=s.S.Reals if domain=='real' else s.S.Complexes
    report['solutions']=[[str(v) for v in values]]
    report['conditions']=[str(condition)]
    report['free_parameters']=[str(v) for v in free]
    report['complete']=not incomplete
    report['solution_kind']='family' if free else 'unique'
    report['status']='conditional' if condition is not s.true or incomplete else 'solved'
    _system_step(report,'Lösung mit freien Parametern' if free else 'Lösung',
                 'Die Variablenreihenfolge ist '+', '.join(map(str,unknowns))+'.',
                 [_eq(v,value) for v,value in zip(unknowns,values)])
    if free:
        _step(report,'Freie Parameter','Jeder dieser Parameter darf einen Wert im gewählten Zahlenbereich annehmen, sofern die folgenden Bedingungen erfüllt bleiben.',
              *(s.Contains(t,base,evaluate=False) for t in free))
        tex=r'\mathcal{L}=\left\{'+s.latex(s.Tuple(*values))+r'\;\middle|\;'+r',\ '.join(s.latex(t) for t in free)+r'\in '+s.latex(base)
        if condition is not s.true:
            tex+=r',\ '+s.latex(condition)
        tex+=r'\right\}'
        _tex_step(report,'Lösungsmenge','Freie Parameter beschreiben eine Lösungsfamilie; die Bedingungen können die Menge ihrer zulässigen Belegungen einschränken.',tex,
                  '{'+str(s.Tuple(*values))+' | '+', '.join(map(str,free))+' in '+str(base)+'; '+str(condition)+'}')
    else:
        _step(report,'Lösungsmenge','Das Tupel gilt in der angegebenen Variablenreihenfolge.',s.FiniteSet(s.Tuple(*values)))
    if condition is not s.true:
        _step(report,'Bedingungen für diese Lösung','Die Bedingungen müssen gemeinsam gelten; andernfalls gehört die jeweilige Belegung nicht zur Lösungsmenge.',condition)
    _system_step(report,'Probe in allen ursprünglichen Gleichungen',
                 'Die Lösung beziehungsweise Lösungsfamilie einsetzen. Die Probe gilt unter den angegebenen Bedingungen.',[eq for _,eq in probes])
    return report


def _finite(report, parsed, unknowns, candidates, domain):
    candidates=list(dict.fromkeys(s.Tuple(*values) for values in candidates))
    if len(candidates)>MAX_SOLUTIONS:
        _step(report,'Nicht vollständig gelöst','Es wurden mehr als 64 Lösungskandidaten erzeugt. Bitte das System vereinfachen.')
        return report
    accepted=[]
    for values in candidates:
        condition,probes=_conditions_for_values(parsed,unknowns,values,domain)
        if condition is s.false:
            _step(report,'Kandidat ausgeschlossen','Der Kandidat verletzt den Zahlenbereich, eine Definitionsbedingung oder eine ursprüngliche Gleichung.',values)
            continue
        accepted.append((values,condition))
        _system_step(report,'Rückeinsetzen eines Lösungskandidaten','Alle Unbekannten gleichzeitig belegen.',[_eq(v,value) for v,value in zip(unknowns,values)])
        if condition is not s.true:
            _step(report,'Bedingungen für diesen Kandidaten','Nur unter diesen Bedingungen ist das Tupel gültig.',condition)
        _system_step(report,'Probe in allen ursprünglichen Gleichungen','Die Belegung in jede ursprüngliche Gleichung einsetzen.',[eq for _,eq in probes])
    if not accepted:
        return _report_empty(report,'Kein Kandidat erfüllt alle ursprünglichen Gleichungen und Definitionsbedingungen im gewählten Zahlenbereich.')
    report['solutions']=[[str(v) for v in values] for values,_ in accepted]
    report['conditions']=[str(cond) for _,cond in accepted]
    report['complete']=True
    report['solution_kind']='unique' if len(accepted)==1 else 'finite'
    report['status']='solved' if all(c is s.true for _,c in accepted) else 'conditional'
    if all(c is s.true for _,c in accepted):
        _step(report,'Lösungsmenge','Die Tupel sind in der Reihenfolge '+', '.join(map(str,unknowns))+' angegeben.',s.FiniteSet(*(v for v,c in accepted)))
    else:
        _step(report,'Lösungsmenge mit Bedingungen','Die oben angegebenen Tupel gehören jeweils unter ihrer zugehörigen Bedingung zur Lösungsmenge.')
    return report


def _linear(report, parsed, unknowns, parameters, domain, matrix, rhs):
    aug=matrix.row_join(rhs)
    _matrix_step(report,'Erweiterte Koeffizientenmatrix','Spaltenreihenfolge: '+', '.join(map(str,unknowns))+'; ganz rechts die Konstanten.',aug)
    pivot_row=0
    pivots=[]
    assumptions=[]
    incomplete=False
    for col in range(len(unknowns)):
        if pivot_row==aug.rows:
            break
        candidates=[r for r in range(pivot_row,aug.rows) if s.simplify(aug[r,col])!=0]
        if not candidates:
            continue
        row=next((r for r in candidates if aug[r,col].is_zero is False),candidates[0])
        if row!=pivot_row:
            aug.row_swap(row,pivot_row)
            _matrix_step(report,'Zeilen vertauschen','Eine Zeilenvertauschung verändert die Lösungsmenge nicht.',aug,
                         (rf'Z_{{{pivot_row+1}}}\leftrightarrow Z_{{{row+1}}}',f'Z{pivot_row+1} <-> Z{row+1}'))
        pivot=s.simplify(aug[pivot_row,col])
        if pivot.is_zero is None:
            assumptions.append(s.Ne(pivot,0))
            incomplete=True
            _step(report,'Bedingung für den Pivot','Der folgende Rechenweg gilt für einen von null verschiedenen Pivot. Sonderfälle mit verschwindendem Pivot werden hier nicht vollständig verzweigt; dafür Parameterwerte einsetzen.',s.Ne(pivot,0,evaluate=False))
        if pivot!=1:
            for j in range(aug.cols):
                aug[pivot_row,j]=s.cancel(aug[pivot_row,j]/pivot)
            _matrix_step(report,'Pivot auf eins normieren','Die gesamte Zeile durch denselben von null verschiedenen Wert dividieren.',aug,
                         (rf'Z_{{{pivot_row+1}}}\leftarrow \frac{{1}}{{{s.latex(pivot)}}}Z_{{{pivot_row+1}}}',f'Z{pivot_row+1} <- Z{pivot_row+1}/({pivot})'))
        for r in range(aug.rows):
            if r==pivot_row:
                continue
            factor=s.simplify(aug[r,col])
            if factor==0:
                continue
            for j in range(aug.cols):
                aug[r,j]=s.cancel(aug[r,j]-factor*aug[pivot_row,j])
            _matrix_step(report,'Variable aus einer anderen Zeile eliminieren','Ein Vielfaches der Pivotzeile von der gesamten anderen Zeile abziehen.',aug,
                         (rf'Z_{{{r+1}}}\leftarrow Z_{{{r+1}}}-\left({s.latex(factor)}\right)Z_{{{pivot_row+1}}}',f'Z{r+1} <- Z{r+1} - ({factor})*Z{pivot_row+1}'))
        pivots.append(col)
        pivot_row+=1
    _matrix_step(report,'Reduzierte Zeilenstufenform','Jede Pivotspalte besitzt genau eine führende Eins.',aug)
    consistency=[]
    for row in range(aug.rows):
        if all(aug[row,c]==0 for c in range(len(unknowns))):
            value=s.simplify(aug[row,-1])
            if value.is_zero is False:
                _step(report,'Widerspruchszeile','Links steht null, rechts ein von null verschiedener Wert.',_eq(0,value))
                return _report_empty(report,'Die Gleichungen widersprechen sich.' if not incomplete else 'Unter den oben genannten Pivotbedingungen sind die Gleichungen widersprüchlich. Andere Parameterfälle sind nicht vollständig berechnet.',incomplete)
            if value!=0:
                consistency.append(s.Eq(value,0))
    free_cols=[c for c in range(len(unknowns)) if c not in pivots]
    free=tuple(s.Symbol('t_'+str(i+1),real=True) if domain=='real' else s.Symbol('t_'+str(i+1)) for i in range(len(free_cols)))
    values=[s.S.Zero]*len(unknowns)
    for c,t in zip(free_cols,free):
        values[c]=t
    for row,col in enumerate(pivots):
        values[col]=s.factor(aug[row,-1]-sum(aug[row,c]*values[c] for c in free_cols))
    _step(report,'Rang und freie Unbekannte',f'Rang der Koeffizientenmatrix: {len(pivots)}. Anzahl der Unbekannten: {len(unknowns)}. Freie Unbekannte: {len(free)}.'+
          (' Diese Rangaussage gilt unter den Pivotbedingungen.' if incomplete else ''))
    if consistency:
        condition=s.simplify(s.And(*consistency))
        _step(report,'Verträglichkeitsbedingung','Die Zeilen 0 = Ausdruck sind genau dann verträglich, wenn diese Bedingungen gemeinsam gelten. Bei Nichterfüllung gibt es keine Lösung im betrachteten Pivotfall.',condition)
    result=_family(report,parsed,unknowns,tuple(values),free,domain,(*assumptions,*consistency),incomplete)
    if incomplete:
        _step(report,'Parameter-Sonderfälle nicht vollständig berechnet','Die angegebene Lösung gilt nur unter den Pivotbedingungen. Für Parameterwerte mit verschwindendem Pivot bitte die Werte einsetzen und das System erneut lösen.')
    return result


def _eliminate_linear_terms(report, equations, variables):
    """Only divide by known nonzero constants, never by another unknown."""
    equations=list(equations)
    remaining=list(variables)
    replacements=[]
    while remaining and equations:
        chosen=None
        for number,expr in enumerate(equations):
            for var in remaining:
                try:
                    poly=s.Poly(expr,var)
                except s.PolynomialError:
                    continue
                if poly.degree()!=1:
                    continue
                coeff=poly.nth(1)
                if coeff.free_symbols or coeff.is_zero is not False:
                    continue
                chosen=(number,var,s.cancel(-poly.nth(0)/coeff))
                break
            if chosen:
                break
        if not chosen:
            break
        number,var,value=chosen
        _step(report,'Nach einer Unbekannten auflösen','Eine Gleichung ist linear in dieser Unbekannten. Nur durch einen sicher von null verschiedenen konstanten Koeffizienten dividieren.',_eq(var,value))
        equations=[s.factor(_substitute(expr,{var:value})) for i,expr in enumerate(equations) if i!=number]
        equations=[expr for expr in equations if expr!=0]
        remaining.remove(var)
        replacements.append((var,value))
        _system_step(report,'In die übrigen Gleichungen einsetzen','Die aufgelöste Gleichung bleibt über die Rücksubstitution erhalten.',[_eq(expr) for expr in equations])
    return equations,remaining,replacements


def _reconstruct(unknowns, mapping, replacements):
    mapping=dict(mapping)
    for var,expr in reversed(replacements):
        mapping[var]=_substitute(expr,mapping)
    return tuple(mapping[v] for v in unknowns)


def _nonlinear(report, parsed, unknowns, parameters, domain, expressions):
    if parameters:
        _step(report,'Nicht vollständig gelöst','Nichtlineare Systeme mit zusätzlichen, nicht als Unbekannte ausgewählten Parametern werden derzeit nicht vollständig behandelt. Bitte Parameterwerte einsetzen oder die Variablenliste passend ergänzen.')
        return report
    expressions,remaining,replacements=_eliminate_linear_terms(report,expressions,unknowns)
    base=s.S.Reals if domain=='real' else s.S.Complexes
    if not expressions:
        free=tuple(s.Symbol('t_'+str(i+1),real=True) if domain=='real' else s.Symbol('t_'+str(i+1)) for i in range(len(remaining)))
        return _family(report,parsed,unknowns,_reconstruct(unknowns,dict(zip(remaining,free)),replacements),free,domain)
    for expr in expressions:
        if not expr.free_symbols and expr.is_zero is False:
            return _report_empty(report,'Nach dem Einsetzen bleibt eine widersprüchliche konstante Gleichung übrig.')
    if len(remaining)>1:
        if len(remaining)>4 or not all(expr.is_polynomial(*remaining) for expr in expressions):
            _step(report,'Nicht vollständig gelöst','Für das verbleibende nichtlineare System steht kein vollständiger Lösungsweg zur Verfügung. Unterstützt sind hier endliche Polynom-Systeme mit höchstens vier verbleibenden Unbekannten oder Systeme, die sich auf eine Unbekannte zurückführen lassen.')
            return report
        polys=[s.Poly(expr,*remaining) for expr in expressions]
        if any(p.total_degree()>6 or len(p.terms())>250 for p in polys):
            raise InputError('Nichtlineare Polynom-Systeme sind auf Gesamtgrad 6 und 250 Terme je Gleichung begrenzt.')
        basis=s.groebner(expressions,*remaining,order='lex')
        _system_step(report,'Polynomiale Elimination','Eine lexikographische Gröbnerbasis beschreibt dasselbe polynomiale Gleichungssystem über den komplexen Zahlen. Ursprüngliche Definitionsbedingungen und der gewählte Zahlenbereich gelten weiterhin.',[_eq(p.as_expr()) for p in basis.polys])
        if list(basis)==[1]:
            return _report_empty(report,'Die Elimination liefert 1 = 0. Das System ist widersprüchlich.')
        exprs,rest,substitutions=_eliminate_linear_terms(report,[p.as_expr() for p in basis.polys],remaining)
        expressions,remaining=exprs,rest
        replacements.extend(substitutions)
        if len(remaining)>1:
            if not basis.is_zero_dimensional:
                _step(report,'Nicht vollständig gelöst','Das verbleibende Polynom-System besitzt keine vom Solver darstellbare endliche Tupellösung. Es wird keine vollständige Lösungsmenge behauptet; dies ist keine Aussage, dass es keine Lösung gibt.')
                return report
            try:
                candidates=s.solve_poly_system(expressions,*remaining,strict=True)
            except (NotImplementedError,s.polys.polyerrors.UnsolvableFactorError):
                _step(report,'Nicht vollständig gelöst','Die algebraischen Lösungstupel konnten nicht vollständig explizit bestimmt werden.')
                return report
            return _finite(report,parsed,unknowns,[_reconstruct(unknowns,dict(zip(remaining,c)),replacements) for c in candidates or []],domain)
    if not remaining:
        values=_reconstruct(unknowns,{},replacements)
        return _finite(report,parsed,unknowns,[values],domain)
    var=remaining[0]
    roots=base
    for expr in expressions:
        if expr.is_polynomial(var):
            poly=s.Poly(expr,var)
            if poly.degree()>32:
                raise InputError('Die verbleibende Polynomgleichung überschreitet Grad 32.')
        part=s.solveset(expr,var,domain=base)
        _step(report,'Verbleibende Gleichung lösen','Die Unbekannte im gewählten Zahlenbereich bestimmen. Das Gesamtsystem benötigt die gemeinsamen Lösungen aller verbleibenden Gleichungen.',_eq(expr),s.Contains(var,part,evaluate=False))
        roots=s.Intersection(roots,part)
    if roots.has(s.ConditionSet):
        _step(report,'Nicht vollständig gelöst','Es verbleibt eine implizite Bedingungsmenge. Eine vollständige explizite Systemlösung konnte nicht ermittelt werden.')
        return report
    if roots==s.S.EmptySet:
        return _report_empty(report,'Die verbleibenden Gleichungen haben keine gemeinsame Lösung im gewählten Zahlenbereich.')
    if isinstance(roots,s.FiniteSet):
        return _finite(report,parsed,unknowns,[_reconstruct(unknowns,{var:root},replacements) for root in roots],domain)
    t=s.Symbol('t_1',real=True) if domain=='real' else s.Symbol('t_1')
    values=_reconstruct(unknowns,{var:t},replacements)
    # The univariate solution set already enforces the remaining equations.
    conds=[]
    mapping=dict(zip(unknowns,values))
    for p in parsed:
        conds.extend(_substitute(c,mapping) for c in _restrictions(p))
    if domain=='real':
        conds.extend(s.Contains(v,base) for v in values if v.is_real is not True)
    restricted=s.ConditionSet(t,s.simplify(s.And(*conds)),roots)
    result=s.ImageSet(s.Lambda(t,s.Tuple(*values)),restricted)
    if result==s.S.EmptySet:
        return _report_empty(report,'Keine Belegung erfüllt die ursprünglichen Definitionsbedingungen.')
    _step(report,'Lösungsmenge','Die vollständige Mengenlösung der verbleibenden Gleichung zurück in das ursprüngliche System einsetzen.',result)
    report.update(status='solved',complete=True,solution_kind='set',solution_set_plain=str(result),solutions=[])
    return report


def solve_system(text, variables='x,y', domain='real'):
    report={'title':'Solver · Gleichungssystem','status':'unsolved','complete':False,'steps':[]}
    try:
        parsed,unknowns,parameters=parse_system(text,variables,domain)
        report['unknowns']=[str(v) for v in unknowns]
        _system_step(report,'Eingabesystem','Unbekannte in dieser Reihenfolge: '+', '.join(map(str,unknowns))+'. Zahlenbereich: '+('reell' if domain=='real' else 'komplex')+
                     ('. Weitere Buchstaben sind Parameter: '+', '.join(map(str,parameters)) if parameters else '')+'. Terme ohne Gleichheitszeichen werden gleich null gesetzt.',[_eq(p.lhs,p.rhs) for p in parsed])
        restrictions=list(dict.fromkeys(c for p in parsed for c in _restrictions(p)))
        for cond in restrictions:
            if s.simplify(cond) is s.false:
                raise InputError('Eine Gleichung ist im gewählten Zahlenbereich nicht definiert, z. B. wegen Division durch null.')
        if restrictions:
            _step(report,'Ursprüngliche Definitionsbedingungen','Nenner dürfen nicht null werden. Auch nach Kürzen und Einsetzen bleiben diese Bedingungen erhalten.',*restrictions)
        expressions=[]
        for number,p in enumerate(parsed,1):
            _term_estimate(p.lhs)
            _term_estimate(p.rhs)
            raw=s.Add(p.lhs,s.Mul(-1,p.rhs,evaluate=False),evaluate=False)
            num,den=s.fraction(s.together(raw))
            if s.count_ops(num)>600:
                raise InputError('Eine normalisierte Gleichung ist zu umfangreich.')
            normalized=s.expand(num)
            expressions.append(normalized)
            _step(report,'Gleichung '+str(number)+' normalisieren','Rechte Seite subtrahieren und gleichartige Terme zusammenfassen.'+
                  (' Mit dem gemeinsamen Nenner multiplizieren, ausschließlich unter den Definitionsbedingungen.' if den!=1 else ''),_eq(normalized))
        try:
            matrix,rhs=s.linear_eq_to_matrix(expressions,unknowns)
        except NonlinearError:
            return _nonlinear(report,parsed,unknowns,parameters,domain,expressions)
        return _linear(report,parsed,unknowns,parameters,domain,matrix,rhs)
    except InputError as exc:
        report['status']='invalid'
        _step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,s.PolynomialError):
        _step(report,'Nicht vollständig gelöst','Für diese Systemform konnte kein vollständiger symbolischer Lösungsweg bestimmt werden.')
    except Exception:
        report['status']='error'
        _step(report,'Berechnung nicht abgeschlossen','Das Gleichungssystem konnte nicht zuverlässig ausgewertet werden. Bitte Eingabe und Variablenliste prüfen.')
    return report
