"""Stage 848: exact real inequalities, sign analysis and linear system projection."""
import re
import sympy as s
from sympy.calculus.util import continuous_domain,periodicity
from math_solver_engine import parse_equation,InputError,CONSTANTS,_eq,_step,_restrictions,_term_estimate
from math_solver_system import _tex_step

OPS={'<':s.Lt,'<=':s.Le,'>':s.Gt,'>=':s.Ge,'=':s.Eq,'!=':s.Ne}


def _parse(text,variables,system):
    if not isinstance(text,str) or not text.strip() or len(text)>4096:
        raise InputError('Bitte eine Eingabe mit höchstens 4096 Zeichen verwenden.')
    names=re.split(r'[,;\s]+',variables.strip())
    if not 1<=len(names)<=6 or len(set(names))!=len(names) or any(not re.fullmatch('[a-zA-Z]',n) or n in CONSTANTS for n in names):
        raise InputError('Bitte 1 bis 6 verschiedene einzelne Buchstaben durch Komma trennen; e und i sind Konstanten.')
    if not system and len(names)!=1:
        raise InputError('Für mehrere Unbekannte bitte „Ungleichungssystem“ wählen.')
    unknowns=tuple(s.Symbol(n,real=True) for n in names)
    lines=[line.strip() for line in re.split(r'[;\r\n]+',text) if line.strip()]
    if not lines or len(lines)>8 or (not system and len(lines)!=1):
        raise InputError('Eine Ungleichung bzw. bis zu acht Systemzeilen eingeben.')
    pairs=[]
    for line in lines:
        if len(line)>512:
            raise InputError('Eine Zeile darf höchstens 512 Zeichen enthalten.')
        parts=re.split(r'(<=|>=|!=|<|>|=)',line.replace('≤','<=').replace('≥','>=').replace('≠','!='))
        if len(parts)<3 or len(parts)%2!=1 or any(not p.strip() for p in parts):
            raise InputError('Vergleichszeichen erwartet: <, <=, >, >=, = oder !=. Verkettung: 0 < x <= 3.')
        for i in range(1,len(parts),2):
            p=parse_equation(parts[i-1].strip()+'='+parts[i+1].strip(),names[0],'real')
            _term_estimate(p.lhs);_term_estimate(p.rhs)
            if (p.lhs.free_symbols|p.rhs.free_symbols)-set(unknowns):
                raise InputError('Bitte alle gesuchten Buchstaben in die Unbekanntenliste aufnehmen oder Parameterwerte einsetzen.')
            pairs.append((p,parts[i]))
    if len(pairs)>16:
        raise InputError('Höchstens 16 einzelne Vergleiche nach Auflösen der Ketten sind möglich.')
    return unknowns,pairs


def _domain(p,x):
    allowed=s.Intersection(continuous_domain(p.lhs,x,s.S.Reals),continuous_domain(p.rhs,x,s.S.Reals))
    for den in p.denominators:
        allowed=s.Complement(allowed,s.solveset(den,x,domain=s.S.Reals))
    for cond in p.constraints:
        allowed=s.Intersection(allowed,cond.as_set())
    return allowed


def _single(report,p,op,x):
    raw=s.Add(p.lhs,s.Mul(-1,p.rhs,evaluate=False),evaluate=False)
    expr=s.cancel(raw)
    allowed=_domain(p,x)
    num,den=s.fraction(s.together(raw))
    if num.is_polynomial(x) and den.is_polynomial(x) and max(s.degree(num,x),s.degree(den,x))>32:
        raise InputError('Polynomgrade bis 32 werden unterstützt.')
    relation=OPS[op](expr,0,evaluate=False)
    _step(report,'Auf eine Seite bringen','Auf beiden Seiten denselben Term subtrahieren; die Vergleichsrichtung bleibt erhalten.',relation)
    _step(report,'Definitionsbereich','Ursprüngliche Nenner- und Funktionsbedingungen bleiben auch nach Kürzen erhalten.',s.Contains(x,allowed,evaluate=False))
    if not expr.has(x):
        truth=s.simplify(relation)
        if truth not in (s.true,s.false):
            raise NotImplementedError()
        result=allowed if truth is s.true else s.S.EmptySet
    elif op=='=':
        result=s.Intersection(s.solveset(raw,x,domain=s.S.Reals),allowed)
    elif op=='!=':
        result=s.Complement(allowed,s.solveset(raw,x,domain=s.S.Reals))
    else:
        trig=any(atom.has(x) for atom in expr.atoms(s.sin,s.cos,s.tan))
        period=periodicity(expr,x) if trig else None
        if trig and (period is None or period.is_positive is not True):
            raise NotImplementedError('Nichtperiodische trigonometrische Ungleichung')
        part=s.solve_univariate_inequality(relation,x,relational=False)
        if period:
            n=s.Dummy('k',integer=True);t=s.Dummy('t',real=True)
            _step(report,'Periodische Fortsetzung','Die Funktionsanalyse liefert zunächst einen Grundbereich. Diesen um alle ganzzahligen Vielfachen der Periode verschieben.',_eq(s.Symbol('T'),period),part)
            part=s.ImageSet(s.Lambda((n,t),n*period+t),s.S.Integers,part)
        result=s.Intersection(part,allowed)
    if result.has(s.ConditionSet):
        raise NotImplementedError()
    num,den=s.fraction(s.together(raw))
    if num.is_polynomial(x) and den.is_polynomial(x):
        if max(s.degree(num,x),s.degree(den,x))>32:
            raise InputError('Polynomgrade bis 32 werden unterstützt.')
        factored=s.factor(expr)
        _step(report,'Faktorisieren','Bei einem Bruch niemals ohne Vorzeichenprüfung mit einem variablen Nenner multiplizieren.',OPS[op](factored,0,evaluate=False))
        if den==1 and s.degree(num,x)==1:
            a=s.expand(num).coeff(x);b=s.expand(num).subs(x,0)
            if a.is_positive or a.is_negative:
                finalop={'<':'>','<=':'>=','>':'<','>=':'<='}.get(op,op) if a.is_negative else op
                _step(report,'Durch den Koeffizienten dividieren',
                      'Division durch eine negative Zahl: Das Vergleichszeichen wird umgekehrt.' if a.is_negative else 'Division durch eine positive Zahl: Das Vergleichszeichen bleibt erhalten.',OPS[finalop](x,-b/a,evaluate=False))
        boundaries=s.Union(s.solveset(num,x,domain=s.S.Reals),s.solveset(den,x,domain=s.S.Reals))
        if isinstance(boundaries,s.FiniteSet) and len(boundaries)<=32:
            points=sorted(boundaries)
            _step(report,'Nullstellen und Polstellen','Diese Punkte zerlegen die Zahlengerade in Bereiche mit konstantem Vorzeichen.',s.FiniteSet(*points))
            ends=[-s.oo,*points,s.oo]
            for left,right in zip(ends,ends[1:]):
                sample=right-1 if left==-s.oo and right!=s.oo else left+1 if right==s.oo and left!=-s.oo else (left+right)/2 if left!=-s.oo else s.S.Zero
                sign=s.sign(expr.subs(x,sample))
                _step(report,'Vorzeichen in einem offenen Intervall','Einen inneren Testwert einsetzen. Endpunkte werden separat und mit den Definitionsbedingungen geprüft.',s.Interval.open(left,right),_eq(s.Symbol('c'),sample),_eq(s.Symbol('Vorzeichen'),sign))
            for point in points:
                included=s.simplify(result.contains(point))
                _step(report,'Randpunkt prüfen','Enthalten.' if included is s.true else 'Nicht enthalten (strenger Vergleich, Polstelle oder Definitionsbereich).',_eq(x,point))
    else:
        _step(report,'Funktionsungleichung lösen','Die unterstützte symbolische Funktionsanalyse liefert eine exakte Mengenlösung; es wird kein interner CAS-Rechenweg erfunden.')
    _step(report,'Teillösungsmenge','Offene Intervallgrenzen sind ausgeschlossen, geschlossene eingeschlossen.',result)
    return result


def _linear_region(report,pairs,variables):
    # Each row represents expr <= 0 or expr < 0. No unknown-sign division.
    rows=[]
    for p,op in pairs:
        if any(s.simplify(c) is not s.true for c in _restrictions(p)):
            raise NotImplementedError('Gekoppelte Bruch-/Funktionssysteme')
        expr=s.expand(p.lhs-p.rhs)
        poly=s.Poly(expr,*variables)
        if poly.total_degree()>1 or any(c.is_real is not True for c in poly.coeffs()):
            raise NotImplementedError('Nichtlinear oder nicht reell')
        if op=='!=':
            raise NotImplementedError('Mehrdimensionale Ausschlussbedingung')
        if op in ('>','>='):
            expr=-expr
        if op=='=':
            rows.extend([(expr,False),(-expr,False)])
        else:
            rows.append((expr,op in ('<','>')))
    levels=[]
    for var in variables:
        lower=[];upper=[];independent=[]
        for expr,strict in rows:
            a=s.expand(expr).coeff(var)
            rest=s.expand(expr-a*var)
            if a==0:
                independent.append((rest,strict))
            elif a.is_positive:
                upper.append((s.cancel(-rest/a),strict))
            elif a.is_negative:
                lower.append((s.cancel(-rest/a),strict))
            else:
                raise NotImplementedError('Vorzeichen unbekannt')
        bounds=[(s.Gt if strict else s.Ge)(var,value,evaluate=False) for value,strict in lower]
        bounds += [(s.Lt if strict else s.Le)(var,value,evaluate=False) for value,strict in upper]
        _step(report,'Nach '+str(var)+' ordnen','Nur durch Konstanten mit bekanntem Vorzeichen dividieren. Bei negativen Koeffizienten den Vergleich umkehren.',*(bounds or [s.Contains(var,s.S.Reals,evaluate=False)]))
        levels.append((var,bounds))
        projected=list(independent)
        for lo,ls in lower:
            for hi,hs in upper:
                projected.append((s.expand(lo-hi),ls or hs))
        if len(projected)>128:
            raise InputError('Die Elimination würde mehr als 128 Bedingungen erzeugen. Bitte das System vereinfachen.')
        rows=[]
        for expr,strict in dict.fromkeys(projected):
            if not expr.free_symbols:
                truth=s.simplify((s.Lt if strict else s.Le)(expr,0))
                if truth is s.false:
                    _step(report,'Widerspruch','Eine notwendige Bedingung ist falsch. Daher hat das gesamte System keine Lösung.',(s.Lt if strict else s.Le)(expr,0,evaluate=False))
                    report.update(status='solved',complete=True,solution_kind='none',solution_set_plain='EmptySet')
                    return
                if truth is s.true:
                    continue
            rows.append((expr,strict))
        _step(report,'Variable '+str(var)+' eliminieren',
              'Jede untere Grenze muss mit jeder oberen Grenze verträglich sein. Ist mindestens eine Grenze streng, ist auch der Vergleich der Grenzen streng. Ohne Gegengrenze entsteht keine zusätzliche Projektionsbedingung.',
              *((s.Lt if strict else s.Le)(expr,0,evaluate=False) for expr,strict in rows))
    ordered=[bound for var,bounds in reversed(levels) for bound in bounds]
    condition=s.And(*ordered)
    # Keep displayed triangular bounds unevaluated; they retain dependencies.
    tex=r'\mathcal{L}=\left\{'+s.latex(s.Tuple(*variables))+r'\in\mathbb{R}^{'+str(len(variables))+r'}\;\middle|\;'+s.latex(condition)+r'\right\}'
    _tex_step(report,'Lösungsbereich','Wahlreihenfolge: '+', '.join(str(v) for v,_ in reversed(levels))+'. Zuerst die zuletzt eliminierte Unbekannte wählen, dann die vorherigen. Alle angegebenen Bedingungen gelten gemeinsam.',tex,str(condition))
    report.update(status='solved',complete=True,solution_kind='region',solution_set_plain=str(condition),variable_order=[str(v) for v,_ in reversed(levels)])


def solve_inequality(text,mode='inequality',variables='x',domain='real'):
    report={'title':'Solver · '+('Ungleichungssystem' if mode=='inequality_system' else 'Ungleichung'),'status':'unsolved','complete':False,'steps':[]}
    try:
        if domain!='real':
            raise InputError('Ordnungsungleichungen werden über den reellen Zahlen gelöst; komplexe Zahlen besitzen keine entsprechende Ordnung.')
        unknowns,pairs=_parse(text,variables,mode=='inequality_system')
        report['unknowns']=[str(v) for v in unknowns]
        _step(report,'Eingabe','Alle Vergleiche eines Systems gelten gleichzeitig (UND). Verkettete Vergleiche werden in einzelne Bedingungen zerlegt.',*(OPS[op](p.lhs,p.rhs,evaluate=False) for p,op in pairs))
        # Separable systems have an exact Cartesian product of univariate sets.
        coupled=any(len((p.lhs.free_symbols|p.rhs.free_symbols)&set(unknowns))>1 for p,op in pairs)
        if coupled:
            _linear_region(report,pairs,unknowns)
            return report
        sets={v:s.S.Reals for v in unknowns}
        for p,op in pairs:
            restrictions=_restrictions(p)
            if any(s.simplify(c) is s.false for c in restrictions):
                raise InputError('Eine Bedingung ist nicht definiert, z. B. wegen Division durch null.')
            var=next(iter((p.lhs.free_symbols|p.rhs.free_symbols)&set(unknowns)),unknowns[0])
            part=_single(report,p,op,var)
            sets[var]=s.Intersection(sets[var],part)
            _step(report,'Schnittmenge bilden','Die bisherige Lösungsmenge mit der neuen Teillösungsmenge schneiden.',s.Contains(var,sets[var],evaluate=False))
        result=sets[unknowns[0]] if len(unknowns)==1 else s.ProductSet(*(sets[v] for v in unknowns))
        _step(report,'Lösungsmenge','Keine Lösung.' if result==s.S.EmptySet else 'Alle Bedingungen sind gemeinsam erfüllt; Variablenreihenfolge: '+', '.join(map(str,unknowns))+'.',result)
        report.update(status='solved',complete=True,solution_kind='none' if result==s.S.EmptySet else 'set',solution_set_plain=str(result))
    except InputError as exc:
        report['status']='invalid'
        _step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,s.PolynomialError,ValueError,TypeError):
        _step(report,'Nicht vollständig gelöst','Für diese Form konnte keine vollständige reelle Lösungsmenge bestimmt werden. Unterstützt sind einvariable bzw. separierbare Systeme und gekoppelte lineare Systeme mit Zahlenkoeffizienten. Parameterwerte bitte einsetzen.')
    except Exception:
        report['status']='error'
        _step(report,'Berechnung nicht abgeschlossen','Die Eingabe konnte nicht zuverlässig ausgewertet werden. Bitte Schreibweise und Definitionsbereich prüfen.')
    return report
