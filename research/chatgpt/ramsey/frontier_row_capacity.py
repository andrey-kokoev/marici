"""Can one site be added without increasing either live clique maximum? Partial decision."""
from itertools import combinations


def maximal_cliques(g):
    def visit(q,p,x):
        if not p and not x:yield frozenset(q);return
        pivot=max(p|x,key=lambda u:len(g[u]&p))
        for v in list(p-g[pivot]):
            yield from visit(q|{v},p&g[v],x&g[v]);p.remove(v);x.add(v)
    return list(visit(set(),set(g),set()))


def capacity(g):
    vertices=set(g);blue=maximal_cliques({v:vertices-{v}-ns for v,ns in g.items()})
    y=max(map(len,maximal_cliques(g)));n=max(map(len,blue));targets=[s for s in blue if len(s)==n]
    # A union of fewer than y N cliques cannot contain a Y clique of size y.
    for k in range(1,min(y-1,len(blue))+1):
        for cover in combinations(blue,k):
            row=frozenset.union(*cover)
            if all(row & s for s in targets):return 'continue',row,(y,n)
    # At y=2 every admissible row lies in one maximal N clique: exact here.
    return ('stop' if y==2 else 'unknown'),None,(y,n)
