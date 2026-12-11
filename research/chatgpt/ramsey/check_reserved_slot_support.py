"""Diagnostic: shrink an old vertex set that forces a reserved-slot contact.
No final vertex, endpoint, or links from a completion enter the clauses.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_frontier_pivot_saturation import prefix,frontier_row


def state():
    g=prefix(17);r,_=frontier_row(g,set(range(5)),set(range(8)),(4,4),(4,5));g.append(r)
    for i in r:g[i].add(19)
    return g


def problem(g):
    n=len(g);s=Solver(name='cadical195');link=lambda i,j:n+1+3*i+j
    for col,k in [(True,4),(False,5)]:
        for f in ([1] if col else [1,2,3]):
            for q in combinations(range(n),k-f):
                if not all((j in g[i])==col for i,j in combinations(q,2)):continue
                for t in combinations(range(3),f):
                    s.add_clause([-1-i for i in q]+[(-1 if col else 1)*link(i,j) for i in q for j in t])
    for i in [18,19]:
        for j in range(3):s.add_clause([link(i,j)])
    return s,link


def support(s,n,claim):
    vs=list(range(n)); assumptions=lambda vs:[i+1 for i in vs]+claim
    if s.solve(assumptions=assumptions(vs)):return None
    for i in vs.copy():
        sub=[j for j in vs if i!=j]
        if not s.solve(assumptions=assumptions(sub)):vs=sub
    return vs

if __name__=='__main__':
    g=state();s,L=problem(g)
    with s:
        for i in range(18):
            for f in (1,2,3):
                v=support(s,len(g),[-L(i,j) for j in range(f)])
                if v is not None:print(i,'cannot miss',f,'support',v);break
