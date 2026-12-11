"""Propagate spoke-pair domains from the two boundary capacities; no target rows."""
from itertools import combinations,product
from ramsey_forward_constructor import forward_stages
from check_square_incidence_lift import Frame,lift,triangle_pole_audit


def audit():
    g=list(forward_stages(3,4,2))[-1];V=set(range(8));C={v for v in V if len(g[v])==3};U=V-C
    triangle_pole_audit(g,Frame(C,U,{}))
    mate={c:next(iter(g[c]&U)) for c in C};cs=tuple(C)
    pairs={frozenset(p) for p in combinations(U,2) if p[1] not in g[p[0]]}
    D={c:{p for p in pairs if mate[c] not in p} for c in C}
    assert all(len(v)==2 and len(set.intersection(*(set(r) for r in v)))==1 for v in D.values())
    solutions=[dict(zip(cs,rs)) for rs in product(*(D[c] for c in cs)) if len(set(rs))==4];assert len(solutions)==2
    for f in solutions:lift(g,Frame(C,U,f),(3,5))
    for c in C:
        for p in D[c]:
            opt={v:set(rows) for v,rows in D.items()};opt[c]={p};done={};trace=[]
            while opt:
                forced={v:next(iter(rows)) for v,rows in opt.items() if len(rows)==1};assert forced
                trace.append(len(forced));done.update(forced);opt={v:rows-set(forced.values()) for v,rows in opt.items() if v not in forced}
            assert done in solutions and trace==[1,1,1,1]
    print('pole implications passed; 2 choices per arm before a write; 1 shared spoke per domain; 2 fills; each of 8 single choices forces 3 more')

if __name__=='__main__':audit()
