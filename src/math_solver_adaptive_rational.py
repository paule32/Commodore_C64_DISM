"""Stage 866: feedback-driven widening of certified polynomial coordinate paths.

Ranking and widening affect discovery only. Every returned region still relies
on exact inverses, preserved original domains and a complete reduced solution.
"""
import itertools
import sympy as s
from math_solver_engine import InputError, _step, _eq

PROFILES=((1,4),(4,16),(8,32))
MAX_DEPTH=6
MAX_BUDGET=256


def _explicit_linear_maps(pairs,variables,coordinates):
    """Independent rational linear forms written inside powers suggest a basis."""
    forms=[]
    for p,op in pairs:
        if len(forms)>=24:
            break
        for expression in (p.lhs,p.rhs,*p.denominators):
            if len(forms)>=24:
                break
            for node in itertools.islice(s.preorder_traversal(expression),512):
                if not node.is_Add:
                    continue
                try:
                    poly=s.Poly(node,*variables,domain=s.QQ)
                    if poly.total_degree()!=1 or len(node.free_symbols)<2:
                        continue
                    form=s.expand((poly.as_expr()-poly.coeff_monomial(1))/poly.LC())
                    if form not in forms:
                        forms.append(form)
                except (s.PolynomialError,ValueError,TypeError):
                    continue
                if len(forms)>=24:
                    break
    seen=set()
    for offset in range(min(4,len(forms))):
        rows=[];rank=0
        for form in forms[offset:]+forms[:offset]+list(variables):
            row=[form.coeff(v) for v in variables]
            new_rank=s.Matrix(rows+[row]).rank()
            if new_rank>rank:
                rows.append(row);rank=new_rank
            if rank==len(variables):
                break
        if rank!=len(variables):
            continue
        matrix=s.Matrix(rows)
        key=tuple(matrix)
        if key in seen or matrix==s.eye(len(variables)):
            continue
        seen.add(key)
        basis=matrix.inv()
        yield ('rational_linear_coordinates',dict(zip(coordinates,matrix*s.Matrix(variables))),
               dict(zip(variables,basis*s.Matrix(coordinates))),basis)


class AdaptiveCoordinateSearch:
    def __init__(self,max_depth,budget):
        self.max_depth=max_depth;self.budget=budget
        self.events=[];self.entered=False;self.last_optimization=None
        self.stats={'checks':0,'certified':0,'trials':0,'failed_trials':0,'duplicates':0,
                    'bridges':0,'widenings':0,'dominated_updates':0,'ranked_candidates':0,'max_depth_reached':0,'budget_exhausted':False}

    def _event(self,depth,width,scan,reason):
        if len(self.events)<24:
            self.events.append((depth,width,scan,reason))

    def optimize_chain(self,chain,variables):
        from math_solver_path_optimizer import optimize_coordinate_chain
        result,self.last_optimization=optimize_coordinate_chain(chain,variables)
        return result

    def steps(self):
        report={'steps':[]}
        _step(report,'Adaptive Suchsteuerung',
              'Die Suche startet schmal. Erst wenn geprüfte Reduktionen keinen vollständigen Abschluss liefern, werden Kandidatenzahl und Zweigbreite erhöht. Diese heuristischen Entscheidungen ersetzen keine algebraische Prüfung.',
              _eq(s.Symbol('D_max'),self.max_depth),_eq(s.Symbol('K_max'),self.budget))
        for depth,width,scan,reason in self.events:
            _step(report,'Suchentscheidung für Stufe '+str(depth),reason,
                  _eq(s.Symbol('B_'+str(depth)),width),_eq(s.Symbol('K_'+str(depth)),scan))
        _step(report,'Bisheriger Suchaufwand',
              'K zählt begonnene Transformationsprüfungen, T die an den exakten Abschluss übergebenen Kandidaten. Ein gescheiterter Kandidat liefert keine Teillösung.',
              _eq(s.Symbol('K'),self.stats['checks']),_eq(s.Symbol('T'),self.stats['trials']))
        if self.last_optimization is not None:
            opt=self.last_optimization
            _step(report,'Transformationspfad automatisch optimieren',
                  'Benachbarte rationale Basiswechsel, Identitätsstufen und geeignete Scherungen derselben Koordinate werden lokal zusammengefasst. Die gesamte Vorwärts- und Rückwärtsabbildung muss exakt unverändert bleiben. Eine global kürzeste Kette wird nicht behauptet.' if opt['verified'] else
                  'Der Optimierungsvorschlag wurde verworfen; die ursprüngliche geprüfte Kette bleibt erhalten.',
                  _eq(s.Symbol('N_vor'),opt['before']['stages']),_eq(s.Symbol('N_nach'),opt['after']['stages']))
        return report['steps']

    def trials(self,main,sources,pairs,variables,names,original_cost):
        from math_solver_overlapping_rational import (
            _coordinate_maps,_mixed_cost,_transport_polynomials,_verify_bijection)
        self.entered=True
        best={tuple(variables):(0,1,0)};counter=itertools.count()
        root={'cost':original_cost,'forward':dict(zip(variables,variables)),
              'inverse':dict(zip(variables,variables)),'coordinates':tuple(variables),
              'chain':[],'polys':main,'bridges':0}

        def visit(node):
            level=len(node['chain'])+1
            if level>self.max_depth or self.stats['checks']>=self.budget:
                if self.stats['checks']>=self.budget:
                    self.stats['budget_exhausted']=True
                return
            if level<=2:
                coordinates=tuple(s.Symbol(c,real=True) for c in names[(level-1)*len(variables):level*len(variables)])
            else:
                coordinates=tuple(s.Symbol('z_'+str(level)+'_'+str(i+1),real=True) for i in range(len(variables)))
            if len(coordinates)!=len(variables):
                return
            explicit=_explicit_linear_maps(pairs,variables,coordinates) if level==1 else ()
            maps=iter(itertools.chain(explicit,_coordinate_maps(node['polys'],sources if level==1 else node['polys'],node['coordinates'],coordinates)))
            pool=[];scanned=0;attempted=set();exhausted=False
            for profile,(width,scan_limit) in enumerate(PROFILES):
                if profile:
                    self.stats['widenings']+=1
                self._event(level,width,scan_limit,
                            'Schmaler Start mit den bestbewerteten geprüften Kandidaten.' if not profile else
                            'Die bisher versuchten Pfade lieferten keinen vollständigen Abschluss. Die Suche wird innerhalb des Gesamtbudgets verbreitert.')
                while scanned<scan_limit and not exhausted:
                    if self.stats['checks']>=self.budget:
                        self.stats['budget_exhausted']=True
                        break
                    try:
                        kind,f2,g2,basis=next(maps)
                    except StopIteration:
                        exhausted=True;break
                    scanned+=1;self.stats['checks']+=1
                    try:
                        if not _verify_bijection(node['coordinates'],coordinates,f2,g2):
                            continue
                        forward={v:s.expand(value.subs(node['forward'],simultaneous=True)) for v,value in f2.items()}
                        inverse={v:s.expand(value.subs(g2,simultaneous=True)) for v,value in node['inverse'].items()}
                        if any(s.Poly(value,*variables).total_degree()>16 for value in forward.values()):
                            continue
                        if any(s.Poly(value,*coordinates).total_degree()>16 for value in inverse.values()):
                            continue
                        key=tuple(forward.values())
                        degree=max([s.Poly(value,*variables).total_degree() for value in forward.values()]+[s.Poly(value,*coordinates).total_degree() for value in inverse.values()])
                        operations=sum(int(s.count_ops(value)) for value in (*forward.values(),*inverse.values()))
                        quality=(len(node['chain'])+1,int(degree),operations)
                        if key in best and quality>=best[key]:
                            self.stats['duplicates']+=1;continue
                        transported=_transport_polynomials(node['polys'],g2,coordinates)
                        cost=_mixed_cost(transported,coordinates)
                        bridge=cost>=node['cost']
                        # One bounded plateau/detour may connect two useful
                        # reductions. Both the step and the complete map must
                        # remain exact global bijections.
                        if bridge and (node['bridges']>=1 or cost>node['cost']+max(4,node['cost']//2)):
                            continue
                        if not _verify_bijection(variables,coordinates,forward,inverse):
                            continue
                        if key in best:self.stats['dominated_updates']+=1
                        best[key]=quality;self.stats['certified']+=1;self.stats['ranked_candidates']+=1
                        chain=node['chain']+[(kind,f2,g2,basis)]
                        child={'cost':cost,'forward':forward,'inverse':inverse,'coordinates':coordinates,
                               'chain':chain,'polys':transported,'bridges':node['bridges']+int(bridge),'key':key,'quality':quality}
                        pool.append(((int(bridge),cost,int(degree),operations,len(chain)),next(counter),child))
                    except (InputError,NotImplementedError,s.PolynomialError,ValueError,TypeError):
                        continue
                selected=[row for row in sorted(pool,key=lambda row:(row[0],row[1])) if row[1] not in attempted and best.get(row[2]['key'])==row[2]['quality']][:max(0,width-len(attempted))]
                for rank,number,child in selected:
                    bridge=rank[0];cost=child['cost']
                    attempted.add(number);self.stats['trials']+=1
                    self.stats['max_depth_reached']=max(self.stats['max_depth_reached'],level)
                    if bridge:self.stats['bridges']+=1
                    self._event(level,width,scan_limit,
                                'Eine exakt geprüfte, begrenzte Zwischenstufe ohne unmittelbare Strukturverbesserung wird erprobt.' if bridge else
                                'Die gemischte Monomstruktur verbessert sich; dieser zertifizierte Pfad erhält Vorrang.')
                    yield (cost,number,'adaptive_polynomial_coordinates',child['forward'],child['inverse'],None,
                           child['coordinates'],child['chain'])
                    self.stats['failed_trials']+=1
                    yield from visit(child)
                    if self.stats['checks']>=self.budget:
                        self.stats['budget_exhausted']=True
                        return
                if exhausted and len(attempted)>=len(pool):
                    return
        yield from visit(root)


def solve_adaptive_rational(text,max_depth=4,budget=96,_region_sink=None):
    title='Solver · Adaptive mehrstufige Koordinatentransformationen'
    if type(max_depth) is not int or not 1<=max_depth<=MAX_DEPTH or type(budget) is not int or not 16<=budget<=MAX_BUDGET:
        report={'title':title,'status':'invalid','complete':False,'steps':[]}
        _step(report,'Adaptive Suchgrenzen prüfen','Die Stufenzahl muss eine ganze Zahl von 1 bis 6 und das Suchbudget eine ganze Zahl von 16 bis 256 sein.')
        return report
    search=AdaptiveCoordinateSearch(max_depth,budget)
    from math_solver_overlapping_rational import solve_overlapping_rational
    report=solve_overlapping_rational(text,_region_sink=_region_sink,_coordinate_depth=max_depth,_adaptive_search=search)
    report['title']=title
    report['requested_coordinate_depth']=max_depth;report['requested_coordinate_budget']=budget
    report['adaptive_search']=dict(search.stats)
    report['adaptive_search']['used_existing_method']=not search.entered and report.get('complete') is True
    if report.get('complete') and search.last_optimization is not None:
        report['path_optimization']=search.last_optimization
    if report['status']=='unsolved':
        report['steps'].extend(search.steps())
        _step(report,'Adaptive Suche ohne vollständigen Abschluss',
              'Das Transformationsbudget wurde ausgeschöpft. Es wird keine vollständige Lösung behauptet.' if search.stats['budget_exhausted'] else
              'Die innerhalb der gewählten Grenzen erzeugten Pfade lieferten keinen vollständigen Abschluss. Daraus folgt nicht, dass die Lösungsmenge leer ist.')
    return report
