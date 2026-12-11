"""Restrict the repaired 43-position rule to nested marked prefixes.
Test the obstruction on the full Exoo42, without prescribing an embedding."""
from itertools import combinations
from check_spoke_to_exoo42 import CHART, FIRST, REPAIR
from check_cross_route_return import two_arm_step,initial_pair,shared_square,spoke_layer


def hit(i,j):
    i,j=sorted((i,j));return min(j-i,43-j+i) in FIRST and (i,j) not in REPAIR

def legal(v,a,b):
    for k,mark in [(a,True),(b,False)]:
        assert not any(all(hit(i,j)==mark for i,j in combinations(q,2)) for q in combinations(v,k))

def main():
    from pysat.card import CardEnc
    from pysat.solvers import Solver
    p,_=two_arm_step(initial_pair());s,c,u=shared_square(p,(0,1));t=spoke_layer(s,c,u)
    for g in (p,s,t):assert all((j in g[i])==hit(CHART[i],CHART[j]) for i,j in combinations(range(len(g)),2))
    stage=CHART+(4,7,13,24,30,33,36,41,42);diag=CHART[:8]+(4,24,30,33,42)
    assert set(diag)<=set(stage)
    for v,a,b in [(CHART[:5],3,3),(CHART[:8],3,4),(CHART,3,5),(diag,4,4),(stage,4,5)]:legal(v,a,b)
    V=list(range(1,43));clauses=[[-i for i in q] for q in combinations(V,4) if all(hit(i,j) for i,j in combinations(q,2))];assert len(clauses)==1148
    with Solver(name='cadical195',bootstrap_with=clauses+CardEnc.atleast(V,bound=23).clauses) as solver:assert not solver.solve()
    print('Verified both chains to 22. No 23-point first-four-free subset of Exoo42.')

if __name__=='__main__':main()
