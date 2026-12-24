"""Stage 850: ordinary differential equations with rule traces and exact probes."""
import re
import sympy as s
from math_solver_engine import Parser,InputError,FUNCTIONS,CONSTANTS,_eq,_step,_term_estimate


def _names(variable,dependent):
    if any(not isinstance(n,str) or not re.fullmatch('[a-zA-Z]',n) or n in CONSTANTS for n in (variable,dependent)) or variable==dependent:
        raise InputError('Unabhängige Variable und gesuchte Funktion müssen verschiedene einzelne Buchstaben sein; e und i sind Konstanten.')


def parse_ode(text,variable='x',dependent='y'):
    _names(variable,dependent)
    if not isinstance(text,str) or not text.strip() or len(text)>512:
        raise InputError('Bitte eine gewöhnliche Differentialgleichung mit höchstens 512 Zeichen eingeben.')
    x=s.Symbol(variable,real=True);y=s.Function(dependent,real=True)(x)
    unused=[c for c in 'QRSTUVWXYZABCDEFGHIJKLMNOPqrstuvwxyzabcdefghijklmnop' if c not in text and c not in CONSTANTS and c not in (variable,dependent)]
    if len(unused)<5:raise InputError('Zu viele verschiedene Zeichen in der Eingabe.')
    names=unused[:5]
    mapping={s.Symbol(names[k],real=True):s.diff(y,x,k) if k else y for k in range(5)}
    pattern=re.escape(dependent)
    source=text.replace('′',"'").replace('″',"''")
    def function_call(m):
        if m['argument'].strip()!=variable:raise InputError('Die gesuchte Funktion und ihre Ableitungen dürfen nur die unabhängige Variable als Argument besitzen.')
        return names[len(m['d'])]
    source=re.sub(r'(?<![A-Za-z])'+pattern+r"(?P<d>'{0,4})\s*\((?P<argument>[^()]*)\)",function_call,source)
    if re.search(r'(?<![A-Za-z])'+pattern+r"'*\s*\(",source):
        raise InputError('Funktionsargument nicht unterstützt; bitte nur die unabhängige Variable angeben.')
    source=re.sub(r'(?<![A-Za-z])'+pattern+r"(?P<d>'{1,4})",lambda m:names[len(m['d'])],source)
    # Recognized mathematical function/constant names are left untouched.
    source=re.sub(r'[A-Za-z]+',lambda m:m[0] if m[0] in FUNCTIONS or m[0] in CONSTANTS else ''.join(names[0] if c==dependent else c for c in m[0]),source)
    p=Parser(source,variable,'real').parse()
    lhs=p.lhs.xreplace(mapping);rhs=p.rhs.xreplace(mapping)
    _term_estimate(lhs);_term_estimate(rhs)
    expression=s.together(lhs-rhs)
    if expression.has(s.I):raise InputError('Diese Ansicht unterstützt keine komplexen Koeffizienten in der DGL.')
    order=s.ode_order(expression,y)
    if not 1<=order<=4:
        raise InputError("Eine DGL der Ordnung 1 bis 4 eingeben, z. B. y' = y oder y'' + y = 0.")
    if expression.free_symbols-{x}:
        raise InputError('Bitte zusätzliche Parameter durch konkrete Zahlen ersetzen. Nur eine unabhängige Variable wird unterstützt.')
    conditions=[s.Ne(v.xreplace(mapping),0,evaluate=False) for v in p.denominators]
    conditions.extend(v.xreplace(mapping) for v in p.constraints)
    if any(s.simplify(c) is s.false for c in conditions):
        raise InputError('Die Eingabe enthält eine nicht definierte Operation.')
    return x,y,_eq(lhs,rhs),expression,order,conditions


def _number(text,variable):
    p=Parser(text,variable,'real').parse()
    if p.explicit_equation or p.lhs.free_symbols:
        raise InputError('Anfangsstellen und Anfangswerte müssen reelle Zahlen sein, ohne Parameter.')
    if any(s.simplify(s.Ne(v,0)) is s.false for v in p.denominators) or any(s.simplify(c) is s.false for c in p.constraints):
        raise InputError('Anfangsbedingung ist nicht reell definiert.')
    value=s.simplify(p.lhs)
    if value.is_real is not True or value.is_finite is not True:raise InputError('Nur endliche reelle Anfangsstellen und Werte verwenden.')
    return value


def parse_initial(text,x,y,order):
    if not isinstance(text,str) or len(text)>512:raise InputError('Anfangsbedingungen dürfen höchstens 512 Zeichen enthalten.')
    lines=[v.strip() for v in re.split(r'[;\n]+',text) if v.strip()]
    if len(lines)>order:raise InputError('Höchstens so viele Anfangsbedingungen wie die DGL-Ordnung angeben.')
    result=[];keys=set()
    for line in lines:
        match=re.fullmatch(re.escape(y.func.__name__)+r"(?P<d>'{0,3})\(\s*(?P<point>.+)\s*\)\s*=\s*(?P<value>.+)",line)
        if not match:raise InputError("Anfangsbedingungen z. B. als y(0)=1; y'(0)=0 eingeben.")
        k=len(match['d'])
        if k>=order:raise InputError('Die Anfangsableitung muss eine kleinere Ordnung als die DGL besitzen.')
        point=_number(match['point'],str(x));value=_number(match['value'],str(x))
        if (k,point) in keys:raise InputError('Jede Anfangsbedingung nur einmal angeben.')
        keys.add((k,point));result.append((k,point,value))
    if len({point for k,point,v in result})>1:
        raise InputError('Diese Ansicht behandelt Anfangsbedingungen an einer gemeinsamen Stelle. Randwertprobleme sind nicht implementiert.')
    return result


def _linear_data(expr,x,y,order):
    unknowns=[y]+[s.diff(y,x,k) for k in range(1,order+1)]
    try:
        poly=s.Poly(s.expand(expr),*unknowns)
        if poly.total_degree()>1:return None
        coeffs=[s.simplify(poly.coeff_monomial(v)) for v in unknowns]
        constant=s.simplify(poly.coeff_monomial(1))
        if any(c.has(y) for c in coeffs) or constant.has(y):return None
        return coeffs,-constant
    except s.PolynomialError:return None


def _initial_solutions(report,candidate,initial,x,y):
    if not initial:return [candidate]
    F=candidate.rhs
    constants=sorted(F.free_symbols-{x},key=str)
    equations=[]
    for k,point,value in initial:
        actual=s.simplify(s.diff(F,x,k).subs(x,point))
        _step(report,'Anfangsbedingung einsetzen','Die Lösung bzw. ihre Ableitung an der gemeinsamen Anfangsstelle auswerten.',_eq(actual,value))
        equations.append(s.Eq(actual,value))
    if any(eq is s.false for eq in equations):return []
    equations=[eq for eq in equations if eq is not s.true]
    if not equations:return [candidate]
    if not constants:return []
    assignments=s.solve(equations,constants,dict=True)
    if not assignments:
        _step(report,'Konstanten in dieser Familie nicht bestimmt','Für diese Familie wurde keine passende Konstantenbelegung gefunden. Andere Familien und Gleichgewichtslösungen werden weiterhin geprüft.')
        return []
    _step(report,'Integrationskonstanten bestimmen','Die aus den Anfangswerten entstandenen Gleichungen lösen.',*(s.Dict(m) for m in assignments))
    return [_eq(y,s.simplify(F.subs(m,simultaneous=True))) for m in assignments]


def solve_ode(text,variable='x',dependent='y',initial='',domain='real'):
    report={'title':'Solver · Differentialgleichung','status':'unsolved','complete':False,'steps':[]}
    try:
        if domain!='real':raise InputError('Diese DGL-Ansicht behandelt reelle Funktionen einer reellen Variablen.')
        x,y,equation,expr,order,restrictions=parse_ode(text,variable,dependent)
        initials=parse_initial(initial,x,y,order)
        _step(report,'Differentialgleichung',f'Gewöhnliche DGL der Ordnung {order}. Gesucht ist {y}; unabhängig ist {x}.',equation)
        if initials:
            _step(report,'Anfangsbedingungen','Alle Bedingungen gelten an derselben Stelle.',*(_eq(s.diff(y,x,k).subs(x,a),b) for k,a,b in initials))
        if restrictions:_step(report,'Ursprüngliche Definitionsbedingungen','Diese Bedingungen gelten für alle Lösungskandidaten und werden auch nach Kürzen beibehalten.',*restrictions)
        if initials:
            initial_map={x:initials[0][1]}
            initial_map.update({s.diff(y,x,k) if k else y:value for k,point,value in initials})
            if any(s.simplify(cond.xreplace(initial_map).doit()) is s.false for cond in restrictions):
                raise InputError('Anfangsstelle oder Anfangswert verletzt eine ursprüngliche reelle Definitionsbedingung.')
        _step(report,'Normalform','Alle Terme auf eine Seite bringen.',_eq(expr))
        linear=_linear_data(expr,x,y,order)
        recognized=False;general=None;equilibria=[];nonlinear=False
        if linear:
            coeffs,forcing=linear
            lead=coeffs[-1]
            _step(report,'Lineare DGL erkennen','Die gesuchte Funktion und ihre Ableitungen treten nur linear auf. Der Leitkoeffizient muss auf dem betrachteten Intervall ungleich null sein.',s.Ne(lead,0,evaluate=False))
            for k,point,value in initials:
                if s.simplify(lead.subs(x,point))==0:
                    raise InputError('Die Anfangsstelle ist eine singuläre Stelle des Leitkoeffizienten. Eine gesonderte Untersuchung ist erforderlich; dies ist keine Aussage, dass keine Lösung existiert.')
            if order==1:
                P=s.cancel(coeffs[0]/lead);Q=s.cancel(forcing/lead)
                _step(report,'Auf die lineare Standardform bringen',"y' + P(x)y = Q(x).",_eq(s.diff(y,x)+P*y,Q))
                primitive=s.integrate(P,x);mu=s.simplify(s.exp(primitive))
                _step(report,'Integrierenden Faktor bestimmen',"Ein nicht verschwindender Faktor μ mit μ′=Pμ macht die linke Seite zu einer Produktableitung.",_eq(s.Symbol('mu'),s.exp(s.Integral(P,x))),_eq(s.Symbol('mu'),mu))
                _step(report,'Produktregel rückwärts verwenden','Mit dem integrierenden Faktor multiplizieren.',_eq(s.Derivative(mu*y,x,evaluate=False),mu*Q))
                J=s.integrate(mu*Q,x)
                _step(report,'Integrieren und nach der Funktion auflösen','Eine Integrationskonstante hinzufügen.',_eq(mu*y,J+s.Symbol('C1')))
                general=_eq(y,s.simplify((J+s.Symbol('C1'))/mu));recognized=True
            elif all(not c.has(x) for c in coeffs):
                r=s.Symbol('r');characteristic=sum(c*r**k for k,c in enumerate(coeffs))
                _step(report,'Charakteristische Gleichung','Für den homogenen Anteil den Ansatz exp(r*x) einsetzen.',_eq(characteristic))
                roots=s.roots(characteristic,r)
                for root,multiplicity in roots.items():
                    _step(report,'Charakteristische Nullstelle',f'Vielfachheit {multiplicity}: exp(r*x) mit 1, x, … bis x^(m−1) multiplizieren. Konjugierte komplexe Exponentialanteile lassen sich zu reellen Sinus-/Kosinusanteilen zusammenfassen.',_eq(r,root),*(x**j*s.exp(root*x) for j in range(multiplicity)))
                if forcing!=0:_step(report,'Inhomogenen Anteil behandeln','SymPy bestimmt zusätzlich eine partikuläre Lösung; hier werden keine internen CAS-Einzelschritte behauptet.',_eq(sum(c*s.diff(y,x,k) for k,c in enumerate(coeffs)),forcing))
                recognized=True
        else:
            nonlinear=True
            try:
                dy=s.diff(y,x);p=s.Poly(expr,dy)
                if p.degree()==1:
                    Y=s.Symbol('Y',real=True)
                    slope=s.cancel(-p.nth(0)/p.nth(1))
                    separated=s.separatevars(slope.subs(y,Y),symbols=(x,Y),dict=True)
                    if separated:
                        g=separated.get('coeff',1)*separated.get(x,1);h=separated.get(Y,1)
                        _step(report,'Trennbare Form erkennen','Die Ableitung als Produkt eines x-Anteils und eines Funktionsanteils schreiben.',_eq(dy,g*h.subs(Y,y)))
                        _step(report,'Variablen trennen und integrieren','Nur für h(y)≠0 dividieren. Gleichgewichtslösungen h(y)=0 sind getrennt zu prüfen.',s.Ne(h,0,evaluate=False),_eq(s.Integral(1/h,Y),s.Integral(g,x)+s.Symbol('C1')))
                        if h!=0:
                            L=s.integrate(1/h,Y);R=s.integrate(g,x)+s.Symbol('C1')
                            real_logs=lambda e:e.replace(lambda v:v.func==s.log and v.args[0].is_real is True,lambda v:s.log(s.Abs(v.args[0])))
                            _step(report,'Getrennte Integrale auswerten','Auf geeigneten Intervallen integrieren. Reelle Logarithmusausdrücke benötigen Beträge; ausgeschlossene Funktionswerte gesondert prüfen.',_eq(real_logs(L),real_logs(R)))
                            zeros=s.Union(s.solveset(h,Y,domain=s.S.Reals),s.solveset(p.nth(1).subs(y,Y),Y,domain=s.S.Reals))
                            _step(report,'Gleichgewichtslösungen prüfen','Die beim Trennen eventuell ausgeschlossenen konstanten Lösungen im ursprünglichen Ausdruck prüfen.',s.Contains(Y,zeros,evaluate=False))
                            if isinstance(zeros,s.FiniteSet):equilibria=[_eq(y,c) for c in zeros]
            except (s.PolynomialError,NotImplementedError,ValueError):pass
        if general is None:
            methods=s.classify_ode(equation,y)
            if not methods:raise NotImplementedError('Keine Lösungsmethode gefunden')
            _step(report,'Symbolische Lösungsmethode',
                  'SymPy-Methode: '+str(methods[0])+'. Die Bibliothek führt die verbleibende symbolische Integration aus; nicht protokollierte interne Umformungen werden nicht als Einzelschritte ausgegeben.')
            general=s.dsolve(equation,y)
        candidates=list(general) if isinstance(general,(list,tuple)) else [general]
        candidates+=equilibria
        verified=[];implicit=False
        for candidate in candidates:
            if not isinstance(candidate,s.Equality):continue
            _step(report,'Allgemeine Lösung / Kandidat','Die Form gilt nur auf geeigneten reellen Definitionsintervallen.',candidate)
            if candidate.lhs!=y or candidate.rhs.has(y):
                implicit=True
                _step(report,'Implizite Lösung','Die gesuchte Funktion ist noch nicht explizit isoliert. Eine vollständige explizite Anfangswertlösung wird nicht behauptet.')
                continue
            if candidate.rhs.has(s.Integral,s.Derivative):
                implicit=True;_step(report,'Nicht vollständig explizit gelöst','Es verbleiben Integrale oder Ableitungen in der Lösung.');continue
            for result in _initial_solutions(report,candidate,initials,x,y):
                F=result.rhs
                if F.has(s.nan,s.zoo,s.oo,-s.oo):continue
                mapping={s.diff(y,x,k):s.diff(F,x,k) for k in range(order,0,-1)};mapping[y]=F
                conditions=[s.simplify(cond.xreplace(mapping).doit()) for cond in restrictions]
                if any(c is s.false for c in conditions):continue
                if initials and any(s.simplify(c.subs(x,initials[0][1])) is s.false for c in conditions):continue
                if any(s.simplify(s.diff(F,x,k).subs(x,a)-b)!=0 for k,a,b in initials):continue
                ok,residual=s.checkodesol(equation,result,func=y)
                _step(report,'Probe in der ursprünglichen DGL','Die Funktion und alle benötigten Ableitungen in die ursprüngliche Differentialgleichung einsetzen.',result,*(_eq(s.diff(y,x,k),s.simplify(s.diff(F,x,k))) for k in range(1,order+1)),_eq(residual,0))
                if ok is not True:
                    implicit=True;_step(report,'Probe nicht abgeschlossen','Der Rest konnte nicht als identisch null nachgewiesen werden. Der Kandidat wird nicht als verifizierte Lösung ausgegeben.');continue
                if conditions:_step(report,'Bedingungen dieser Lösung','Die ursprünglichen Definitionsbedingungen auch für diese Funktion beachten.',*conditions)
                if result not in verified:verified.append(result)
        if not verified:
            if implicit:raise NotImplementedError('Keine explizit verifizierte Lösung')
            _step(report,'Keine passende Lösung der berechneten Familien','Kein berechneter Kandidat erfüllt alle Anfangs- und Definitionsbedingungen. Dies beweist bei nichtlinearen oder unvollständig behandelten Fällen nicht die allgemeine Unlösbarkeit.')
            report.update(status='unsolved',solutions=[]);return report
        _step(report,'Verifizierte Lösung'+('en' if len(verified)>1 else ''),'Die Probe liefert für jede ausgegebene Funktion identisch null. Konstanten dürfen nur so gewählt werden, dass die Funktion im betrachteten Intervall reell und ausreichend differenzierbar ist.',*verified)
        _step(report,'Gültigkeitsintervalle','Lokale Lösungsformeln: Nullstellen von Nennern, Logarithmus-/Wurzelbedingungen und singuläre Leitkoeffizienten sind zu beachten. Maximale Existenzintervalle werden nicht automatisch vollständig bestimmt.')
        if nonlinear or not recognized or implicit:
            _step(report,'Vollständigkeit nicht allgemein bewiesen','Die verifizierten Familien und Gleichgewichtslösungen sind gültige Kandidaten auf passenden Intervallen. Bei nichtlinearen bzw. weiteren symbolischen Methoden wird keine vollständige Aufzählung aller Zweige und singulären Lösungen behauptet.')
        report.update(status='conditional' if nonlinear or not recognized or implicit else 'solved',complete=recognized and not nonlinear and not implicit,solutions=[str(v) for v in verified],order=order)
    except InputError as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,s.PolynomialError):
        _step(report,'Nicht vollständig gelöst','Für diese Differentialgleichung oder die Anfangsbedingungen konnte kein vollständiger explizit verifizierter Lösungsweg bestimmt werden.')
    except Exception:
        report['status']='error';_step(report,'Berechnung nicht abgeschlossen','Bitte DGL, Funktionsname, Variable und Anfangsbedingungen prüfen.')
    return report
