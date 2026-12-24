"""Stage 858: intersections and separable products of rational inequalities."""
import re
import sympy as s
from math_solver_engine import Parser, CONSTANTS, InputError, _step
from math_solver_rational_inequality import solve_rational_inequality


def solve_rational_inequality_system(text):
    report={'title':'Solver · Bruchungleichungssystem','status':'unsolved','complete':False,'steps':[]}
    try:
        if not isinstance(text,str) or not text.strip() or len(text)>4096:
            raise InputError('Bitte ein Bruchungleichungssystem mit höchstens 4096 Zeichen eingeben.')
        lines=[line.strip() for line in re.split(r'[;\r\n]+',text) if line.strip()]
        if not 1<=len(lines)<=8:raise InputError('Eine bis acht Bedingungen verwenden; eine pro Zeile oder durch Semikolon trennen.')
        parsed=[];symbols=set();count=0
        for number,line in enumerate(lines,1):
            if len(line)>512:raise InputError(f'Bedingung {number}: Höchstens 512 Zeichen pro Bedingung.')
            source=line.replace('≤','<=').replace('≥','>=')
            parts=re.split(r'(<=|>=|<|>)',source)
            if len(parts)<3 or len(parts)%2!=1 or any(not p.strip() for p in parts) or len(parts)>9:
                raise InputError(f'Bedingung {number}: <, <=, > oder >= und höchstens vier verkettete Vergleiche verwenden.')
            count+=(len(parts)-1)//2
            if count>16:raise InputError('Höchstens 16 Einzelvergleiche nach Auflösen der Ketten verwenden.')
            variable=next((v for v in re.findall('[A-Za-z]',line) if v not in CONSTANTS),'x')
            local=set()
            for i in range(1,len(parts),2):
                parser=Parser(parts[i-1].strip()+'='+parts[i+1].strip(),variable,'real')
                if any(k in ('function','constant') for k,v in parser.tokens):
                    raise InputError(f'Bedingung {number}: Nur rationale Terme ohne Funktionen oder reservierte Konstanten verwenden.')
                p=parser.parse();local|=p.lhs.free_symbols|p.rhs.free_symbols
            symbols|=local
            parsed.append((line,local))
        if len(symbols)>6:raise InputError('Höchstens sechs unterschiedliche reelle Buchstabenvariablen verwenden.')
        variables=sorted(symbols,key=str) or [s.Symbol('x',real=True)]
        _step(report,'Bruchungleichungssystem lesen','Alle Bedingungen gelten gleichzeitig (UND). Pro Bedingung ist höchstens eine Variable unterstützt. Bedingungen derselben Variablen werden geschnitten; getrennte Variablen ergeben ein kartesisches Produkt.')
        if any(len(local)>1 for line,local in parsed):
            from math_solver_coupled_rational import solve_coupled_rational
            return solve_coupled_rational(text)
        sets={v:s.S.Reals for v in variables}
        exclusions={v:s.S.EmptySet for v in variables}
        conditions=[];impossible=False
        for number,(line,local) in enumerate(parsed,1):
            _step(report,f'Systembedingung {number}',line)
            sink=[]
            part=solve_rational_inequality(line,_set_sink=sink)
            report['steps'].extend(part['steps'])
            if not part.get('complete') or not sink:
                report['status']=part['status']
                _step(report,'System nicht vollständig gelöst',f'Bedingung {number} konnte nicht vollständig gelöst werden. Es wird keine vollständige Systemlösung behauptet.')
                return report
            var,subset,excluded,extra=sink[0]
            if local:
                var=next(iter(local))
                sets[var]=s.Intersection(sets[var],subset)
                exclusions[var]=s.Union(exclusions[var],excluded)
            else:
                # A constant false constraint invalidates every coordinate.
                if subset is s.S.EmptySet:impossible=True
                elif subset!=s.S.Reals:raise NotImplementedError
            conditions.extend(c for c in extra if c not in conditions)
            current=s.S.EmptySet if impossible else sets[variables[0]] if len(variables)==1 else s.ProductSet(*(sets[v] for v in variables))
            _step(report,'Gemeinsamen Lösungsbereich aktualisieren',
                  'Die neue Bedingung mit allen bisherigen Bedingungen schneiden. Variablenreihenfolge: '+', '.join(map(str,variables))+'.',
                  *(s.Contains(v,sets[v],evaluate=False) for v in variables),current)
            if sum(len(t) for step in report['steps'] for key in ('tex','plain') for t in step[key])>170000:
                raise NotImplementedError
        result=s.S.EmptySet if impossible else sets[variables[0]] if len(variables)==1 else s.ProductSet(*(sets[v] for v in variables))
        _step(report,'Gemeinsame ursprüngliche Definitionsbedingungen','Alle ursprünglichen Nennerausschlüsse aus sämtlichen Systembedingungen bleiben erhalten.',*conditions)
        if len(variables)>1:
            _step(report,'Kartesisches Produkt der Teilbereiche','Weil keine Bedingung verschiedene Variablen koppelt, können die zulässigen Werte jeder Koordinate unabhängig gewählt werden. Tupelreihenfolge: '+', '.join(map(str,variables))+'.',result)
        _step(report,'Endgültige Systemlösungsmenge','Keine gemeinsame Lösung.' if result is s.S.EmptySet else 'Genau die Werte bzw. Tupel dieses Bereichs erfüllen alle Bedingungen und sämtliche ursprünglichen Nennerbedingungen.',result)
        report.update(status='solved',complete=True,verified=True,solution_set=str(result),solution_set_plain=str(result),
                      solution_kind='none' if result is s.S.EmptySet else 'product' if len(variables)>1 else 'set',
                      variables=[str(v) for v in variables],component_sets={str(v):str(s.S.EmptySet if impossible else sets[v]) for v in variables},constant_contradiction=impossible,
                      excluded_values={str(v):str(exclusions[v]) for v in variables},conditions=[str(c) for c in conditions],
                      system_conditions=len(lines),comparisons=count)
    except (InputError,s.PolynomialError,s.polys.polyerrors.CoercionFailed) as exc:
        report['status']='invalid';_step(report,'Eingabe prüfen',str(exc))
    except (NotImplementedError,ValueError,TypeError,RecursionError):
        _step(report,'Nicht vollständig gelöst','Für dieses System konnte kein vollständiger exakter Rechenweg erzeugt werden. Bitte in kleinere Teilaufgaben zerlegen.')
    return report
