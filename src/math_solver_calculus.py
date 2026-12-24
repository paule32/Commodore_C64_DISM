"""Stage 849: rule traces for differentiation and real integration."""
import sympy as s
from sympy.calculus.util import continuous_domain
from math_solver_engine import parse_equation,InputError,_step,_eq,_restrictions,_term_estimate


def _D(expr,x):
    return s.Derivative(expr,x,evaluate=False)


def _I(expr,x):
    return s.Integral(expr,x)


def _differentiate(report,f,x,depth=0):
    result=s.diff(f,x)
    if depth>14 or len(report['steps'])>150:
        _step(report,'Weitere Ableitung','Den verbleibenden Teilterm symbolisch differenzieren.',_eq(_D(f,x),result))
        return result
    if not f.has(x):
        _step(report,'Konstantenregel','Andere Buchstaben werden bezüglich der gewählten Variablen als konstant behandelt.',_eq(_D(f,x),0))
    elif f==x:
        _step(report,'Ableitung der Variablen','Die Ableitung der gewählten Variablen ist eins.',_eq(_D(f,x),1))
    elif f.is_Add:
        _step(report,'Summenregel','Jeden Summanden einzeln ableiten.',_eq(_D(f,x),s.Add(*(_D(v,x) for v in f.args),evaluate=False)))
        for v in f.args:_differentiate(report,v,x,depth+1)
    elif f.is_Mul:
        constant,rest=f.as_independent(x,as_Add=False)
        if constant!=1:
            _step(report,'Faktorregel','Ein von der Variablen unabhängiger Faktor bleibt stehen.',_eq(_D(f,x),s.Mul(constant,_D(rest,x),evaluate=False)))
            _differentiate(report,rest,x,depth+1)
        else:
            num,den=s.fraction(f)
            if den!=1 and den.has(x):
                rhs=(_D(num,x)*den-num*_D(den,x))/den**2
                _step(report,'Quotientenregel','Zählerableitung mal Nenner minus Zähler mal Nennerableitung, geteilt durch Nennerquadrat.',_eq(_D(f,x),rhs))
                _differentiate(report,num,x,depth+1);_differentiate(report,den,x,depth+1)
            else:
                args=f.args
                rhs=s.Add(*(s.Mul(*(args[j] if j!=i else _D(args[j],x) for j in range(len(args))),evaluate=False) for i in range(len(args))),evaluate=False)
                _step(report,'Produktregel','Nacheinander jeweils einen Faktor ableiten; die übrigen bleiben stehen.',_eq(_D(f,x),rhs))
                for v in args:_differentiate(report,v,x,depth+1)
    elif f.is_Pow:
        u,v=f.args
        if not v.has(x):
            rhs=v*u**(v-1)*_D(u,x)
            _step(report,'Potenzregel mit Kettenregel','Exponent nach vorn ziehen, um eins vermindern und mit der inneren Ableitung multiplizieren.',_eq(_D(f,x),rhs))
            if u!=x:_differentiate(report,u,x,depth+1)
        elif not u.has(x):
            _step(report,'Exponentialregel mit Kettenregel','Die Basis bleibt erhalten; mit ihrem Logarithmus und der inneren Ableitung multiplizieren.',_eq(_D(f,x),f*s.log(u)*_D(v,x)))
            _differentiate(report,v,x,depth+1)
        else:
            _step(report,'Allgemeine Potenzregel','Auf geeigneten Definitionsintervallen logarithmisch differenzieren.',_eq(_D(f,x),f*(_D(v,x)*s.log(u)+v*_D(u,x)/u)))
            _differentiate(report,u,x,depth+1);_differentiate(report,v,x,depth+1)
    elif f.func in (s.sin,s.cos,s.tan,s.exp,s.log,s.Abs):
        u=f.args[0]
        outer={s.sin:s.cos(u),s.cos:-s.sin(u),s.tan:1/s.cos(u)**2,
               s.exp:s.exp(u),s.log:1/u,s.Abs:s.sign(u)}[f.func]
        _step(report,'Funktionsregel mit Kettenregel','Äußere Ableitung mal innere Ableitung; Übergangs- und Randstellen gegebenenfalls gesondert prüfen.',_eq(_D(f,x),outer*_D(u,x)))
        if u!=x:_differentiate(report,u,x,depth+1)
    else:
        _step(report,'Symbolisch ableiten','Verbleibenden Teilterm durch die symbolische Bibliothek differenzieren.',_eq(_D(f,x),result))
    _step(report,'Teilergebnis vereinfachen','',_eq(_D(f,x),result))
    return result


def _basic_primitive(f,u):
    if f==u:return u**2/2
    if f==1/u:return s.log(s.Abs(u))
    if f.is_Pow and f.base==u and f.exp.is_number and f.exp!=-1:
        return u**(f.exp+1)/(f.exp+1)
    if f==s.sin(u):return -s.cos(u)
    if f==s.cos(u):return s.sin(u)
    if f==s.exp(u):return s.exp(u)
    if f==s.tan(u):return -s.log(s.Abs(s.cos(u)))
    return None


def _primitive(report,f,x,depth=0):
    if depth>12 or len(report['steps'])>150:
        result=s.integrate(f,x)
        _step(report,'Symbolische Integration','Verbleibenden Teilterm durch SymPy integrieren; keine internen CAS-Schritte werden behauptet.',_eq(_I(f,x),result))
        return result
    if not f.has(x):
        result=f*x
        _step(report,'Konstantenregel','Eine Konstante wird mit der Integrationsvariablen multipliziert.',_eq(_I(f,x),result))
        return result
    if f.is_Add:
        _step(report,'Summenregel des Integrals','Summanden einzeln integrieren.',_eq(_I(f,x),s.Add(*(_I(v,x) for v in f.args),evaluate=False)))
        return s.Add(*(_primitive(report,v,x,depth+1) for v in f.args))
    c,g=f.as_independent(x,as_Add=False)
    if c!=1:
        _step(report,'Konstanten Faktor ausklammern','Der konstante Faktor bleibt vor dem Integral.',_eq(_I(f,x),s.Mul(c,_I(g,x),evaluate=False)))
        return c*_primitive(report,g,x,depth+1)
    direct=_basic_primitive(f,x)
    if direct is not None:
        _step(report,'Logarithmusregel' if f==1/x else 'Grundintegral / Potenzregel',
              'Für 1/x gilt im Reellen ln|x| auf Intervallen ohne null.' if f==1/x else 'Die bekannte Stammfunktion anwenden; die Integrationskonstante folgt am Ende.',_eq(_I(f,x),direct))
        return direct
    # Recognize f(u(x))*u'(x), with a factor independent of x.
    candidates=list(f.atoms(s.sin,s.cos,s.exp,s.tan))
    candidates += [p for p in f.atoms(s.Pow) if p.exp.is_number]
    for atom in sorted(candidates,key=str):
        u=atom.args[0] if atom.is_Function else atom.base
        if u==x or not u.has(x):continue
        t=s.Dummy('u',real=True)
        outer=atom.func(t) if atom.is_Function else t**atom.exp
        basic=_basic_primitive(outer,t)
        if basic is None:continue
        du=s.diff(u,x)
        if du==0:continue
        ratio=s.cancel(f/(atom*du))
        if ratio.has(x):continue
        denominator=s.denom(s.cancel(ratio))
        if denominator.free_symbols and denominator.is_zero is not False:continue
        result=ratio*basic.subs(t,u)
        _step(report,'Substitution','Eine innere Funktion wählen und ihre Ableitung als Substitutionsfaktor verwenden.',_eq(s.Symbol('u'),u),_eq(_D(u,x),du),_eq(_I(f,x),result))
        return result
    # A polynomial times exp/sin/cos of an affine argument.
    if f.is_Mul:
        for atom in f.atoms(s.exp,s.sin,s.cos):
            poly=s.cancel(f/atom)
            if not poly.is_polynomial(x):continue
            degree=s.degree(poly,x)
            u=atom.args[0];slope=s.diff(u,x)
            if not 0<degree<=8 or slope.has(x) or slope.is_zero is not False:continue
            t=s.Dummy('u',real=True)
            v=_basic_primitive(atom.func(t),t).subs(t,u)/slope
            remainder=s.expand(s.diff(poly,x)*v)
            _step(report,'Partielle Integration','u als Polynom wählen; ∫u·v′ = u·v − ∫u′·v. Der Polynomgrad sinkt.',_eq(s.Symbol('u'),poly),_eq(s.Symbol('v'),v),_eq(_I(f,x),poly*v-_I(remainder,x)))
            return poly*v-_primitive(report,remainder,x,depth+1)
    if f.is_rational_function(x):
        apart=s.apart(f,x)
        if apart!=f and apart.is_Add:
            _step(report,'Partialbruchzerlegung','Den rationalen Term in einfachere Summanden zerlegen.',_eq(f,apart))
            return _primitive(report,apart,x,depth+1)
    result=s.integrate(f,x)
    _step(report,'Symbolische Integration','SymPy bestimmt die verbleibende Stammfunktion. Spezialfunktionen sind möglich. Ein stehen gebliebenes Integral bedeutet keine vollständig explizite Stammfunktion.',_eq(_I(f,x),result))
    return result


def _bound(text,x):
    value=str(text).strip()
    if value in ('oo','inf','+oo','+inf','∞','+∞'):return s.oo
    if value in ('-oo','-inf','-∞'):return -s.oo
    p=parse_equation(value,str(x),'real')
    if p.explicit_equation or p.lhs.free_symbols:
        raise InputError('Integralgrenzen müssen reelle Zahlen oder oo/-oo sein, ohne Parameter.')
    v=s.simplify(p.lhs)
    if any(s.simplify(c) is s.false for c in _restrictions(p)) or v.is_real is not True or v.is_finite is not True:
        raise InputError('Die Integralgrenze ist nicht als endliche reelle Zahl definiert.')
    return v


def solve_calculus(text,mode,variable='x',domain='real',order=1,lower=None,upper=None):
    report={'title':'Solver · '+('Ableitung' if mode=='derivative' else 'Integral'),'status':'unsolved','complete':False,'steps':[]}
    try:
        if domain!='real':raise InputError('Diese Analysis-Solver behandeln reelle Funktionen und reelle Integrationswege.')
        p=parse_equation(text,variable,'real');x=p.symbol
        if p.explicit_equation:raise InputError('Bitte nur den Funktionsterm eingeben, keine Gleichung mit =.')
        _term_estimate(p.lhs)
        if any(s.simplify(c) is s.false for c in _restrictions(p)):
            raise InputError('Der Funktionsterm ist im Reellen nicht definiert.')
        f=s.simplify(p.lhs)
        if f.has(s.nan,s.zoo,s.oo,-s.oo):raise InputError('Der Funktionsterm ist nicht endlich definiert.')
        _step(report,'Funktion und Variable','Weitere Buchstaben werden als konstante reelle Parameter behandelt.',_eq(s.Function('f')(x),p.lhs))
        if _restrictions(p):_step(report,'Ursprüngliche Definitionsbedingungen','Diese Bedingungen bleiben auch nach Vereinfachung bestehen.',*_restrictions(p))
        for power in f.atoms(s.Pow):
            if power.exp.has(x) and not power.base.has(x):
                if power.base.is_positive is False:
                    raise InputError('Bei variablen Exponenten benötigt die reelle Analysis eine positive konstante Basis.')
                if power.base.is_positive is not True:
                    _step(report,'Bedingung der Exponentialregel','Für die reelle Formel muss die konstante Basis positiv sein.',s.Gt(power.base,0,evaluate=False))
        params=f.free_symbols-{x}
        allowed=None
        if not params:
            try:
                allowed=continuous_domain(p.lhs,x,s.S.Reals)
                for den in p.denominators:allowed=s.Complement(allowed,s.solveset(den,x,domain=s.S.Reals))
                _step(report,'Reeller Definitionsbereich','Formeln gelten nur auf geeigneten Teilintervallen dieses ursprünglichen Bereichs.',s.Contains(x,allowed,evaluate=False))
            except NotImplementedError:pass
        if mode=='derivative':
            if not isinstance(order,int) or isinstance(order,bool) or not 1<=order<=8:raise InputError('Ableitungsordnung zwischen 1 und 8 wählen.')
            current=f
            for k in range(1,order+1):
                _step(report,str(k)+'. Ableitung bilden','Regeln auf die vorherige Funktion anwenden.',_D(current,x))
                current=s.simplify(_differentiate(report,current,x))
                if allowed is not None:
                    try:
                        formula_domain=s.Intersection(allowed,continuous_domain(current,x,s.S.Reals)).interior
                        _step(report,'Bereich der Ableitungsformel','Sicherer offener Bereich; Randstellen sind gesondert zu prüfen.',s.Contains(x,formula_domain,evaluate=False))
                    except NotImplementedError:pass
                _step(report,'Ergebnis der '+str(k)+'. Ableitung','Symbolische Formel auf den differenzierbaren Teilbereichen.',_eq(s.Derivative(s.Function('f')(x),(x,k),evaluate=False),current))
            if current.has(s.Derivative):
                _step(report,'Nicht vollständig abgeleitet','Es verbleibt eine unevaluierte Ableitung.');return report
            critical=bool(f.has(s.Abs) or current.has(s.sign,s.DiracDelta,s.Heaviside) or f.has(s.Piecewise))
            if critical:
                _step(report,'Übergangsstellen gesondert prüfen','Bei Beträgen und stückweisen Ausdrücken ist die Formel nur abseits der Übergangsstellen zu verwenden. Werte einer sign- oder Distributionsdarstellung an solchen Stellen beweisen keine klassische Differenzierbarkeit. Eine vollständige Untersuchung dieser Stellen wird nicht behauptet.')
            report.update(status='conditional' if critical else 'solved',complete=not critical,result_plain=str(current))
            return report
        F=s.simplify(_primitive(report,f,x))
        definite=lower is not None or upper is not None
        if not definite:
            if F.has(s.Integral):
                _step(report,'Nicht vollständig integriert','Es verbleibt ein unevaluiertes Integral. Keine vollständig explizite Stammfunktion gefunden.');return report
            integration_constant=s.Symbol('C_0' if any(str(v)=='C' for v in f.free_symbols) else 'C')
            _step(report,'Stammfunktion mit Integrationskonstante',str(integration_constant)+' ist auf jedem zusammenhängenden Definitionsintervall beliebig; bei Parametern darf die Integrationskonstante von den anderen Parametern abhängen.',_eq(_I(p.lhs,x),F+integration_constant))
            probe_source=F.replace(lambda v:v.func==s.log and v.args[0].func==s.Abs,lambda v:s.log(v.args[0].args[0],evaluate=False))
            probe=s.simplify(s.diff(probe_source,x))
            _step(report,'Probe durch Ableiten','Die Stammfunktion zurück ableiten und mit dem Integranden vergleichen. Es gelten die ursprünglichen Definitionsbedingungen und gegebenenfalls die Bedingungen einer Piecewise-Ausgabe.',_eq(_D(F,x),probe),_eq(s.Function('f')(x),f))
            report.update(status='conditional' if F.has(s.Piecewise) else 'solved',complete=True,result_plain=str(F))
            return report
        if lower is None or upper is None:raise InputError('Für ein bestimmtes Integral beide Grenzen angeben.')
        if params:raise InputError('Für bestimmte Integrale bitte alle Parameter durch Zahlen ersetzen.')
        if allowed is None:raise NotImplementedError('Definitionsbereich unbekannt')
        a,b=_bound(lower,x),_bound(upper,x)
        if a==b:
            if not a.is_finite:raise InputError('Identische unendliche Grenzen sind nicht zulässig.')
            value=s.S.Zero
            _step(report,'Nullintervall','Bei identischen endlichen Grenzen ist das Integral null.',_eq(s.Integral(f,(x,a,b)),value))
        else:
            orientation=1
            if a>b:
                a,b=b,a;orientation=-1
                _step(report,'Grenzen vertauschen','Beim Vertauschen der Integrationsgrenzen wechselt das Vorzeichen.')
            missing=s.Complement(s.Interval.open(a,b),allowed)
            if not isinstance(missing,s.FiniteSet) and missing!=s.S.EmptySet:
                raise InputError('Der Integrand ist auf einem Teil des Integrationsintervalls nicht reell definiert oder der Bereich konnte nicht vollständig untersucht werden.')
            holes=sorted(missing) if isinstance(missing,s.FiniteSet) else []
            if len(holes)>24:raise InputError('Zu viele ausgeschlossene Stellen im Integrationsintervall.')
            cuts=[a,*holes,b];pieces=[]
            _step(report,'Intervall und mögliche uneigentliche Stellen','An jeder inneren ausgeschlossenen Stelle getrennt integrieren. Entgegengesetzte Divergenzen dürfen sich nicht zu einem vermeintlichen Wert aufheben.',s.Interval(a,b),s.FiniteSet(*holes))
            for left,right in zip(cuts,cuts[1:]):
                safe_primitive=not F.has(s.Integral)
                if safe_primitive:
                    try:
                        safe_primitive=s.Interval.open(left,right).is_subset(continuous_domain(F,x,s.S.Reals)) is True
                    except NotImplementedError:
                        safe_primitive=False
                if not safe_primitive:
                    piece=s.integrate(f,(x,left,right))
                    _step(report,'Bestimmtes Teilintegral','Direkte symbolische Auswertung: Eine auf dem gesamten Teilintervall geeignete stetige Stammfunktion konnte nicht nachgewiesen werden.',_eq(s.Integral(f,(x,left,right)),piece))
                else:
                    lo=s.limit(F,x,left,dir='+');hi=s.limit(F,x,right,dir='-')
                    _step(report,'Hauptsatz / einseitige Grenzwerte','Die Stammfunktion am rechten und linken Rand auswerten. Bei uneigentlichen Grenzen muss jeder beteiligte Grenzwert endlich sein.',_eq(s.Limit(F,x,left,dir='+'),lo),_eq(s.Limit(F,x,right,dir='-'),hi))
                    if lo.has(s.Limit) or hi.has(s.Limit):raise NotImplementedError('Grenzwert offen')
                    if lo.has(s.AccumBounds) or hi.has(s.AccumBounds) or lo.is_finite is False or hi.is_finite is False:
                        report.update(status='divergent',complete=True)
                        _step(report,'Uneigentliches Integral divergiert','Mindestens ein notwendiger einseitiger Grenzwert ist nicht endlich. Es wird kein Cauchy-Hauptwert als gewöhnlicher Integralwert ausgegeben.');return report
                    if lo.is_finite is not True or hi.is_finite is not True:raise NotImplementedError('Grenzwert nicht bestimmt')
                    piece=s.simplify(hi-lo)
                    _step(report,'Randwerte subtrahieren','Rechter Randwert minus linker Randwert.',_eq(s.Integral(f,(x,left,right)),piece))
                if piece.has(s.AccumBounds):
                    report.update(status='divergent',complete=True);_step(report,'Kein konvergenter Grenzwert','Das Teilintegral besitzt keinen eindeutigen endlichen Grenzwert.');return report
                if piece.is_real is False and piece.is_finite is True:raise NotImplementedError('Kein gesicherter reeller Integralwert')
                if piece.has(s.Integral,s.Limit) or piece.is_finite is None:raise NotImplementedError('Teilintegration offen')
                if piece.is_finite is False:
                    report.update(status='divergent',complete=True);_step(report,'Uneigentliches Integral divergiert','Kein endlicher gewöhnlicher Integralwert.');return report
                pieces.append(piece)
            value=s.simplify(orientation*sum(pieces))
            _step(report,'Wert des bestimmten Integrals','Die konvergenten Teilintegrale unter Berücksichtigung der Orientierung addieren.',value)
        report.update(status='solved',complete=True,result_plain=str(value))
    except InputError as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,s.PolynomialError):
        _step(report,'Nicht vollständig berechnet','Für diese Funktion beziehungsweise diese Grenzen konnte kein vollständiges zuverlässiges Ergebnis bestimmt werden.')
    except Exception:
        report['status']='error';_step(report,'Berechnung nicht abgeschlossen','Bitte Funktion, Variable und Grenzen prüfen.')
    return report
