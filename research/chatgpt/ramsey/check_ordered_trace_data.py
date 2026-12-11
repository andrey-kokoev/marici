"""Audit ordered traces on a bisector, with the projected mark as affine frame."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations
from check_harmonic_mark_range import range_data, det, pencil_pairs
from check_mark_length_completion import V, setup, Solver


def signature(u,v,lines):
    x,y,a,b=range_data(u,v,V[:2],lines)
    if not det(y,x):return None
    def coordinate(p):
        if not p[1]:return (1,0) # point at infinity
        return (0,F(det(p,x)*y[1],det(y,x)*p[1]))
    return tuple(sorted(tuple(map(coordinate,t)) for t in (a,b)))


if __name__=='__main__':
    sites,_,ordered,metric=setup();lines=pencil_pairs(V)
    ids={e:k for k,e in enumerate(combinations(sites,2),1)}; groups=defaultdict(list)
    for u,v in ids:
        key=signature(u,v,lines);assert key==signature(v,u,lines);groups[key].append((u,v))
    print('collapsed:',len(groups.pop(None)))
    def simplify(e):return tuple(tuple(map(int,p)) for p in e)
    pins=ordered|metric;clauses=[[ids[e] if b else -ids[e]] for e,b in pins.items()]
    for f in combinations(sites,4):
        row=[ids[e] for e in combinations(f,2)];clauses.extend([row,[-k for k in row]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    mixed=0
    for key,edges in groups.items():
        if len({ids[e] in model for e in edges})==1:continue
        mixed+=1;print(key,[(simplify(e),ids[e] in model) for e in edges])
    print('distinct signatures:',len(groups),'mixed:',mixed)
