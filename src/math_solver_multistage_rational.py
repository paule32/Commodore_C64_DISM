"""Stage 865: bounded beam search for certified coordinate chains of depth 3–6.

Each node carries its entire polynomial inverse and the transported originals.
Only exact, improving, globally bijective steps survive. A candidate is yielded
to the existing solver; no failed candidate is ever used as a partial solution.
"""
import itertools
import sympy as s
from math_solver_engine import InputError

MAX_DEPTH=6
BEAM_WIDTH=4
MAPS_PER_NODE=16
TRIALS_PER_LEVEL=16


def extend_coordinate_trials(frontier, main, variables, original_cost, max_depth):
    from math_solver_overlapping_rational import (
        _coordinate_maps,_mixed_cost,_transport_polynomials,_verify_bijection)
    seen={tuple(row[3].values()) for row in frontier}
    for level in range(3,min(max_depth,MAX_DEPTH)+1):
        candidates=[]
        for node in sorted(frontier,key=lambda row:row[:2])[:BEAM_WIDTH]:
            cost,number,kind,forward,inverse,basis,coordinates,chain=node
            if cost==0:
                continue
            try:
                middle=main
                for step in chain:
                    middle=_transport_polynomials(middle,step[2],tuple(step[1]))
            except (InputError,NotImplementedError,s.PolynomialError,ValueError,TypeError):
                continue
            final=tuple(s.Symbol('z_'+str(level)+'_'+str(i+1),real=True) for i in range(len(variables)))
            maps=itertools.islice(_coordinate_maps(middle,middle,coordinates,final),MAPS_PER_NODE)
            for index,(kind2,f2,g2,basis2) in enumerate(maps):
                try:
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
                    transported=_transport_polynomials(middle,g2,final)
                    score=_mixed_cost(transported,final)
                    if score>=cost or score>=original_cost:
                        continue
                    if not _verify_bijection(variables,final,f,g):
                        continue
                    seen.add(key)
                    new_chain=chain+[(kind2,f2,g2,basis2)]
                    candidates.append((score,number*MAPS_PER_NODE+index,
                                       'multistage_polynomial_coordinates',f,g,None,final,new_chain))
                except (InputError,NotImplementedError,s.PolynomialError,ValueError,TypeError):
                    continue
        if not candidates:
            return
        frontier=sorted(candidates,key=lambda row:row[:2])[:TRIALS_PER_LEVEL]
        for node in frontier:
            yield node


def solve_multistage_rational(text,max_depth=4,_region_sink=None):
    from math_solver_engine import _step
    title='Solver · Mehrstufige Koordinatentransformationen'
    if type(max_depth) is not int or not 1<=max_depth<=MAX_DEPTH:
        report={'title':title,'status':'invalid','complete':False,'steps':[]}
        _step(report,'Koordinatentiefe prüfen','Die maximale Zahl der Koordinatenstufen muss eine ganze Zahl von 1 bis 6 sein.')
        return report
    from math_solver_overlapping_rational import solve_overlapping_rational
    report=solve_overlapping_rational(text,_region_sink=_region_sink,_coordinate_depth=max_depth)
    report['title']=title
    report['requested_coordinate_depth']=max_depth
    return report
