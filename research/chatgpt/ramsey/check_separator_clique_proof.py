"""Prove same-color seats impossible from forbidden cliques, without listing legal rows."""
from itertools import combinations,product
from check_fourth_contact_seats import predict,graph,state,up


def clauses(g):
    n=len(g);V=range(n+2);edges={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e[1]>=n)};cs=[]
    for k,b in [(4,True),(5,False)]:
        for q in combinations(V,k):
            es=list(combinations(q,2))
            if all((j in g[i])==b for i,j in es if j<n):cs.append(tuple((-1 if b else 1)*edges[e] for e in es if e in edges))
    return edges,cs


def reduce(cs,facts):
    while True:
        remain=[];units=set()
        for c in cs:
            if any(t in facts for t in c):continue
            r=tuple(t for t in c if -t not in facts)
            if not r:return None
            if len(r)==1:units.add(r[0])
            else:remain.append(r)
        if any(-t in units for t in units):return None
        if not units:return remain
        facts=units;cs=remain


def proof(cs,facts):
    rs=reduce(cs,facts)
    if rs is None:return 0,1
    if not rs:raise AssertionError('consistent assignment')
    # Branch on an edge from a shortest remaining forbidden-clique clause.
    from collections import Counter
    k=min(map(len,rs));freq=Counter(abs(v) for c in rs if len(c)==k for v in c)
    t=max(freq,key=freq.get);branches=[proof(rs,{s*t}) for s in (-1,1)]
    return 1+max(d for d,l in branches),sum(l for d,l in branches)


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            h=graph(up(up(up(state(seed,(i,j),None)))));order=tuple(range(20));flip,sep=predict({v:h[v]&set(order) for v in order},order,(i,j));V=set(range(21));g=[h[v]&V for v in range(21)];e,cs=clauses(g)
            from pysat.solvers import Solver
            with Solver(bootstrap_with=cs) as solver:
                before=[solver.solve(assumptions=[s*e[sep,21],s*e[sep,22],t*e[21,22]]) for s,t in product((-1,1),repeat=2)]
            assert before==[False,False,False,True]
            g[flip].remove(20);g[20].remove(flip)
            e,cs=clauses(g);stats=[proof(cs,{s*e[sep,21],s*e[sep,22],t*e[21,22]}) for s,t in product((-1,1),repeat=2)]
            print((i,j),sep,stats)

if __name__=='__main__':run()
