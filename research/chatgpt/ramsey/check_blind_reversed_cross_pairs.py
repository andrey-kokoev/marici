"""Two-copy restrictions of the reversed-cross doubling rule. Only use source
vertices other than 2,21: the input rows and mutual link never read 2--21.
Classify all pairs before selecting either setting of the marked link."""
from collections import Counter
from itertools import combinations
from check_six_spoke_row_origins import h
from check_diagonal_double_twice import bad_cliques

V=set(range(22));sources=V-{2,21}
for twin in (False,True):
    count=Counter(); examples={};single=set();both_blocked=0
    for i,j in combinations(sorted(sources),2):
        rows=[(V-h[v]-{v})|({v} if twin else set()) for v in (i,j)]
        outcomes=[];blocks=[]
        for flip in (False,True):
            g=[s.copy() for s in h]+[r.copy() for r in rows];assert 21 not in g[2]
            if flip:g[2].add(21);g[21].add(2)
            for x,r in enumerate(rows,22):
                for v in r:g[v].add(x)
            if j in h[i]:g[22].add(23);g[23].add(22)
            qs=list(bad_cliques(g,5));q=next(iter(qs),None);outcomes.append(q is None);blocks.append(q)
            if not flip:
                both_blocked+=any(not {2,21}<=set(t) for t in qs)
                for x,v in [(22,i),(23,j)]:
                    if not any(45-x not in t for t in qs):single.add(v)
        key=tuple(outcomes);count[key]+=1;examples.setdefault(key,(i,j,blocks))
    print('single-row sources legal with second',sorted(single),'pairs with a blocker independent of 2--21',both_blocked)
    print('twin',twin,'(second legal,first legal)',count,'examples',examples)
