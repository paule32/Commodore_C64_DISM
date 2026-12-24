"""Exact local compaction of certified polynomial coordinate chains."""
import sympy as s


def _composition(chain,variables):
    forward=dict(zip(variables,variables));inverse=dict(forward)
    for kind,f,g,basis in chain:
        forward={v:s.expand(value.subs(forward,simultaneous=True)) for v,value in f.items()}
        inverse={v:s.expand(value.subs(g,simultaneous=True)) for v,value in inverse.items()}
    return forward,inverse


def _identity(f,g):
    old=tuple(g);new=tuple(f)
    return all(s.expand(f[t]-v)==0 for v,t in zip(old,new)) and all(s.expand(g[v]-t)==0 for v,t in zip(old,new))


def _shear_index(f,g):
    old=tuple(g);new=tuple(f);changed=[]
    for i,(v,t) in enumerate(zip(old,new)):
        delta=s.expand(f[t]-v)
        if delta!=0:
            if v in delta.free_symbols:return None
            changed.append(i)
    return changed[0] if len(changed)==1 else None


def _linear(f,g):
    return all(s.Poly(value,*tuple(g)).total_degree()<=1 for value in f.values()) and all(s.Poly(value,*tuple(f)).total_degree()<=1 for value in g.values())


def _metrics(chain):
    return {'stages':len(chain),'operations':sum(int(s.count_ops(value)) for k,f,g,b in chain for value in (*f.values(),*g.values()))}


def optimize_coordinate_chain(chain,variables):
    from math_solver_overlapping_rational import _verify_bijection
    original=list(chain);result=list(chain);before=_metrics(chain)
    counts={'linear_merges':0,'shear_merges':0,'identity_merges':0}
    try:
        old_f,old_g=_composition(original,variables)
        index=0
        while index+1<len(result):
            k1,f1,g1,b1=result[index];k2,f2,g2,b2=result[index+1]
            identity=_identity(f1,g1) or _identity(f2,g2)
            linear=_linear(f1,g1) and _linear(f2,g2)
            i1=_shear_index(f1,g1);i2=_shear_index(f2,g2)
            shear=i1 is not None and i1==i2
            if not (identity or linear or shear):
                index+=1;continue
            f={v:s.expand(value.subs(f1,simultaneous=True)) for v,value in f2.items()}
            g={v:s.expand(value.subs(g2,simultaneous=True)) for v,value in g1.items()}
            if any(s.Poly(value,*tuple(g)).total_degree()>16 for value in f.values()) or any(s.Poly(value,*tuple(f)).total_degree()>16 for value in g.values()):
                index+=1;continue
            if not _verify_bijection(tuple(g),tuple(f),f,g):
                index+=1;continue
            if _linear(f,g):
                basis=s.Matrix([g[v] for v in g]).jacobian(tuple(f))
                if basis.det()==0:raise ValueError('Singulärer Optimierungsvorschlag.')
                kind='rational_linear_coordinates'
            else:
                basis=None;kind='polynomial_shear_coordinates'
            result[index:index+2]=[(kind,f,g,basis)]
            counts['identity_merges' if identity else 'linear_merges' if linear else 'shear_merges']+=1
            index=max(0,index-1)
        new_f,new_g=_composition(result,variables)
        if set(new_f)!=set(old_f) or set(new_g)!=set(old_g):raise ValueError('Koordinatenwechsel bei Optimierung.')
        if any(s.expand(new_f[v]-old_f[v])!=0 for v in old_f) or any(s.expand(new_g[v]-old_g[v])!=0 for v in old_g):
            raise ValueError('Optimierter Pfad ist nicht äquivalent.')
        if not _verify_bijection(variables,tuple(new_f),new_f,new_g):raise ValueError('Umkehrprobe der Optimierung fehlgeschlagen.')
        return result,dict(enabled=True,verified=True,before=before,after=_metrics(result),**counts)
    except (ValueError,TypeError,s.PolynomialError,NotImplementedError):
        return original,dict(enabled=True,verified=False,before=before,after=before,
                             linear_merges=0,shear_merges=0,identity_merges=0)

