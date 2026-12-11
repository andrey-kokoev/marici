"""Marked 13 -> 42 using Exoo's cyclic distances and sixteen repairs.
The coordinate chart is an embedding certificate, not a rule for selecting
Exoo's construction from the spoke graph. No old link is edited.
"""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,shared_square,spoke_layer
from check_diagonal_double_twice import bad_cliques

CHART=(1,14,6,19,16,10,8,40,23,12,27,38,25)
FIRST={1,2,7,10,12,13,14,16,18,20,21}
REPAIR={(i,i+1) for i in (4,5,6,7,13,14,15,16,23,24,30,33,39,40,41)}|{(11,32)}

def extend(g):
    assert len(g)==len(CHART)
    coord=CHART+tuple(sorted(set(range(1,43))-set(CHART)))
    def mark(i,j):
        a,b=sorted((coord[i],coord[j]));d=b-a
        return min(d,43-d) in FIRST and (a,b) not in REPAIR
    for i,j in combinations(range(13),2):
        assert tuple(sorted((coord[i],coord[j]))) not in REPAIR
        assert (j in g[i])==mark(i,j)
    h=[r.copy() for r in g];
    for j in range(13,42):
        r={i for i in range(j) if mark(i,j)};h.append(r)
        for i in r:h[i].add(j)
    assert all(h[i]&set(range(13))==r for i,r in enumerate(g))
    assert next(bad_cliques(h,5),None) is None
    return h

if __name__=='__main__':
    p,_=two_arm_step(initial_pair());s,c,u=shared_square(p,(0,1));h=extend(spoke_layer(s,c,u));print('verified 13 ->',len(h),'all 78 old marks preserved')
