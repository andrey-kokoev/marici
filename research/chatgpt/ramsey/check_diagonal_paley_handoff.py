"""Test the direct quadratic-residue rule as an induced diagonal handoff.
Only prime fields need computation above 17: the subfield of order five
is a first five in the order-25 Paley graph. See the printed witnesses.
"""
from itertools import combinations
from check_cross_route_return import induced_map


def graph(p):
    squares={x*x%p for x in range(1,p)}
    return [{j for j in range(p) if (j-i)%p in squares} for i in range(p)]


def restrict(g,vs):
    return [{j for j,b in enumerate(vs) if b in g[a]} for a in vs]


if __name__=='__main__':
    g=graph(17);seed=(0,1,3,7,8)
    assert restrict(g,seed)==[{(i-1)%5,(i+1)%5} for i in range(5)]
    assert all(len({j in g[i] for i,j in combinations(q,2)})==2 for q in combinations(range(17),4))
    for p,k in [(29,8),(37,10)]:
        h=graph(p)
        # Translation sends a first five to one containing 0; scaling by a
        # nonsquare exchanges the two classes, so this tests both classes.
        assert not any(all(j in h[i] for i,j in combinations(q,2)) for q in combinations(h[0],4))
        bits=[sum(1<<v for v in row) for row in h]
        assert induced_map(restrict(g,range(k)),bits) is None
        print(p,'legal [5,5]; no induced copy of P17 restricted to',list(range(k)))
    h=graph(41);q=(0,1,2,10,33);assert all(j in h[i] for i,j in combinations(q,2));print(41,'first five:',q)
