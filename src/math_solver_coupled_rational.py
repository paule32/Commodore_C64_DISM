"""Stage 859: affine-factor sign cells and exact strict Fourier-Motzkin."""
import itertools
import re
import sympy as s
from math_solver_engine import Parser, CONSTANTS, InputError, _step, _eq, _term_estimate
from math_solver_system import _tex_step


def _project(rows,variables):
    """Return feasibility, triangular bounds and exact projection trace."""
    trace=[];bounds=[]
    for x in variables:
        lower=[];upper=[];independent=[]
        for expr,strict in rows:
            expr=s.expand(expr);a=expr.coeff(x);rest=expr-a*x
            if a==0:independent.append((rest,strict))
            elif a>0:upper.append((s.cancel(-rest/a),strict))
            else:lower.append((s.cancel(-rest/a),strict))
        local=[(s.Gt if strict else s.Ge)(x,value,evaluate=False) for value,strict in lower]
        local += [(s.Lt if strict else s.Le)(x,value,evaluate=False) for value,strict in upper]
        bounds.extend(local)
        projected=independent+[(s.expand(lo-hi),ls or hs) for lo,ls in lower for hi,hs in upper]
        if len(projected)>128:raise NotImplementedError
        rows=[]
        for expr,strict in dict.fromkeys(projected):
            if not expr.free_symbols:
                if bool((s.Lt if strict else s.Le)(expr,0)) is False:
                    return False,[],trace+[(x,local,[(expr,strict)])]
            else:rows.append((expr,strict))
        trace.append((x,local,rows[:]))
    return True,bounds,trace


def _parse_data(text):
    if not isinstance(text,str) or not text.strip() or len(text)>4096:
        raise InputError('Bitte ein System mit höchstens 4096 Zeichen eingeben.')
    lines=[v.strip() for v in re.split(r'[;\r\n]+',text) if v.strip()]
    if not 1<=len(lines)<=8:raise InputError('Eine bis acht Bedingungen verwenden.')
    pairs=[];symbols=set();count=0
    for number,line in enumerate(lines,1):
        if len(line)>512:raise InputError('Höchstens 512 Zeichen pro Bedingung verwenden.')
        parts=re.split(r'(<=|>=|<|>)',line.replace('≤','<=').replace('≥','>='))
        if len(parts)<3 or len(parts)%2!=1 or any(not v.strip() for v in parts) or len(parts)>9:
            raise InputError('Vergleiche <, <=, >, >= verwenden; höchstens vier verkettete Vergleiche je Bedingung.')
        count+=(len(parts)-1)//2
        if count>16:raise InputError('Höchstens 16 Einzelvergleiche verwenden.')
        variable=next((v for v in re.findall('[A-Za-z]',line) if v not in CONSTANTS),'x')
        for i in range(1,len(parts),2):
            parser=Parser(parts[i-1].strip()+'='+parts[i+1].strip(),variable,'real')
            if any(k in ('function','constant') for k,v in parser.tokens):
                raise InputError('Nur rationale Terme ohne Funktionen oder reservierte Konstanten verwenden.')
            p=parser.parse()
            for side in (p.lhs,p.rhs):
                _term_estimate(side)
                if any(v.is_Pow and v.exp.is_Integer is not True for v in s.preorder_traversal(side)):
                    raise InputError('Nur ganzzahlige Exponenten verwenden.')
            symbols|=p.lhs.free_symbols|p.rhs.free_symbols
            pairs.append((p,parts[i]))
    variables=sorted(symbols,key=str) or [s.Symbol('x',real=True)]
    if len(variables)>6:raise InputError('Höchstens sechs reelle Buchstabenvariablen verwenden.')
    return pairs,variables


def solve_coupled_rational(text, _region_sink=None, _allow_nonlinear=True):
    report={'title':'Solver · Gekoppelte Bruchungleichungssysteme','status':'unsolved','complete':False,'steps':[]}
    try:
        pairs,variables=_parse_data(text)
        forms=[];domain=set();conditions=[]
        def factors(expr):
            _term_estimate(expr)
            poly=s.Poly(expr,*variables,domain=s.QQ)
            if poly.total_degree()>32:raise InputError('Polynome bis Gesamtgrad 32 verwenden.')
            coefficient,parts=s.factor_list(expr,*variables)
            powers={}
            for f,m in parts:
                pf=s.Poly(f,*variables,domain=s.QQ)
                if pf.total_degree()>1:
                    if f.is_positive is True:continue
                    if f.is_negative is True:
                        coefficient*=(-1)**m;continue
                    raise NotImplementedError
                lc=pf.LC();f=pf.monic().as_expr();coefficient*=lc**m
                if f not in forms:forms.append(f)
                powers[f]=powers.get(f,0)+m
            return int(s.sign(coefficient)),powers
        normalized=[]
        from math_solver_rational_inequality import OPS
        for p,op in pairs:
            _step(report,'Ursprüngliche Systembedingung','Alle Bedingungen gelten gemeinsam für reelle Variablen.',OPS[op](p.lhs,p.rhs,evaluate=False))
            for divisor in p.denominators:
                divisor=s.cancel(divisor);n,d=s.fraction(divisor)
                if n==0 or divisor.has(s.nan,s.zoo,s.oo,-s.oo):
                    raise InputError('Ein ursprünglicher Nenner oder Divisor ist identisch 0.')
                sign,powers=factors(n)
                for f in powers:
                    domain.add(f)
                    condition=s.Ne(f,0,evaluate=False)
                    if condition not in conditions:conditions.append(condition)
            expr=s.cancel(s.Add(p.lhs,-p.rhs,evaluate=False))
            n,d=s.fraction(expr)
            if expr.has(s.nan,s.zoo,s.oo,-s.oo):raise InputError('Nicht definierte Division.')
            ns,np=factors(n);ds,dp=factors(d)
            domain.update(dp)
            normalized.append((ns,np,ds,dp,op))
            _step(report,'Auf eine Seite bringen und faktorisieren',
                  'Die rechte Seite subtrahieren. Das Vergleichszeichen bleibt erhalten; nicht mit einem Nenner unbekannten Vorzeichens multiplizieren.',OPS[op](s.factor(expr),0,evaluate=False))
        if len(forms)>6:raise NotImplementedError
        _step(report,'Gemeinsame ursprüngliche Definitionsbedingungen','Alle ursprünglichen Nenner-/Divisorfaktoren bleiben ungleich 0, auch wenn sie gekürzt wurden.',*conditions)
        _step(report,'Vorzeichenfälle der linearen Faktoren',
              'Jede lineare Form ist negativ, null oder positiv. Für Nennerfaktoren entfällt der Nullfall. Potenzen berücksichtigen ihre Vielfachheit. Auf jedem so entstehenden linearen Teilbereich sind alle rationalen Vorzeichen festgelegt.',*forms)
        def value(sign,powers,assignment):
            for f,m in powers.items():sign*=assignment[f]**m
            return sign
        cases=[];rejected_sign=0;rejected_linear=0;tested=0
        choices=[(-1,1) if f in domain else (-1,0,1) for f in forms]
        for states in itertools.product(*choices):
            tested+=1;assignment=dict(zip(forms,states))
            if any(not bool(OPS[op](value(ns,np,assignment)*value(ds,dp,assignment),0)) for ns,np,ds,dp,op in normalized):
                rejected_sign+=1;continue
            rows=[];sign_conditions=[]
            for f,sign in assignment.items():
                if sign==0:
                    rows.extend([(f,False),(-f,False)]);sign_conditions.append(_eq(f,0))
                elif sign>0:
                    rows.append((-f,True));sign_conditions.append(s.Gt(f,0,evaluate=False))
                else:
                    rows.append((f,True));sign_conditions.append(s.Lt(f,0,evaluate=False))
            feasible,bounds,trace=_project(rows,variables)
            if not feasible:
                rejected_linear+=1
                if rejected_linear<=3:
                    _step(report,'Widersprüchlicher linearer Vorzeichenfall','Die Vorzeichen passen formal, aber die linearen Bedingungen widersprechen sich. Bei der Elimination entsteht eine falsche konstante Ungleichung.',*sign_conditions,
                          *((s.Lt if strict else s.Le)(expr,0,evaluate=False) for expr,strict in trace[-1][2]))
                continue
            if len(cases)>=64:raise NotImplementedError
            condition=s.And(*bounds)
            cases.append(condition)
            _step(report,f'Zulässiger Vorzeichenfall {len(cases)}','Diese Vorzeichen erfüllen alle ursprünglichen Vergleiche. Nun die linearen Teilbereiche exakt durch Fourier-Motzkin-Elimination ordnen.',*sign_conditions)
            for x,local,projected in trace:
                _step(report,'Nach '+str(x)+' ordnen und eliminieren',
                      'Nur durch rationale Konstanten teilen. Bei negativem Koeffizienten kehrt sich die Vergleichsrichtung um. Untere und obere Grenzen müssen vereinbar sein; eine strenge Grenze macht auch die Projektionsbedingung streng.',
                      *(local or [s.Contains(x,s.S.Reals,evaluate=False)]),
                      *((s.Lt if strict else s.Le)(expr,0,evaluate=False) for expr,strict in projected))
            _step(report,'Linearer Teilbereich','Diese Bedingungen beschreiben den gesamten zulässigen Teilbereich, einschließlich der abhängigen Grenzen.',condition)
            if sum(len(t) for step in report['steps'] for key in ('tex','plain') for t in step[key])>170000:raise NotImplementedError
        region=s.Or(*cases)
        if len(s.latex(region))>8500:raise NotImplementedError
        _step(report,'Vollständigkeit der Fallunterscheidung',
              f'Alle {tested} erlaubten Vorzeichenbelegungen wurden geprüft: {rejected_sign} verletzen einen Vergleich, {rejected_linear} sind linear widersprüchlich, {len(cases)} liefern zulässige Teilbereiche. Der Nullfall ursprünglicher Nenner ist bereits ausgeschlossen.')
        tex=r'\mathcal{L}=\left\{'+s.latex(s.Tuple(*variables))+r'\in\mathbb{R}^{'+str(len(variables))+r'}\;\middle|\;'+s.latex(region)+r'\right\}'
        _tex_step(report,'Vereinigung der gekoppelten Lösungsbereiche',
                  'ODER verbindet die zulässigen Vorzeichenfälle; innerhalb jedes Falls gelten alle Grenzen gemeinsam. Wahlreihenfolge für die abhängigen Grenzen: '+', '.join(map(str,reversed(variables)))+'.',tex,str(region))
        report.update(status='solved',complete=True,verified=True,solution_kind='none' if region is s.false else 'region',
                      solution_set_plain=str(region),region_condition=str(region),variables=[str(v) for v in variables],
                      variable_order=[str(v) for v in reversed(variables)],conditions=[str(c) for c in conditions],
                      feasible_cases=len(cases),tested_cases=tested,rejected_sign_cases=rejected_sign,rejected_linear_cases=rejected_linear)
        if _region_sink is not None:_region_sink.append((variables,region))
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,RecursionError):
        _step(report,'Gekoppeltes System nicht vollständig gelöst',
              'Unterstützt sind rationale Vorzeichenfälle mit höchstens sechs verschiedenen linearen Faktoren (sowie nachweislich strikt positiven/negativen Faktoren), sechs Variablen und 64 zulässigen Fällen. Nicht zerlegbare nichtlineare Faktoren oder zu große Eliminations-/Rechenwege werden nicht als vollständig gelöst ausgegeben.')
    if _allow_nonlinear and report['status']=='unsolved':
        from math_solver_nonlinear_rational import solve_nonlinear_rational
        return solve_nonlinear_rational(text,_try_affine=False,_region_sink=_region_sink)
    return report
