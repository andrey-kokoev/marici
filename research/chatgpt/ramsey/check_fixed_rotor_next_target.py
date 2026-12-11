"""[3,6] controls: saturated two-chord chart vs arbitrary new incidences.
SAT here tests induced extensions, not the frontier writer or global maxima.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_fixed_rotor_frontier_chain import first_charts, boundary, extend, contact


def legal(g):
    for size, sign in ((3,True),(6,False)):
        assert all(not all((v in g[u]) == sign for u,v in combinations(q,2))
                   for q in combinations(g,size))


def free_extension(old,n,pole=False,two_contacts=False):
    m=len(old); pairs=lambda q: combinations(q,2)
    slots={e:i+1 for i,e in enumerate(e for e in pairs(range(n)) if e[1]>=m)}
    with Solver(name='g4') as s:
        for size,sign in ((3,True),(6,False)):
            for q in combinations(range(n),size):
                if any((j in old[i])!=sign for i,j in pairs(q) if j<m): continue
                s.add_clause([(-1 if sign else 1)*slots[i,j] for i,j in pairs(q) if j>=m])
        if pole:
            for i in range(m): s.add_clause([-slots[i,m]])
        if two_contacts:
            for j in range(m,n):
                for q in combinations(range(m),3): s.add_clause([-slots[i,j] for i in q])
        if not s.solve(): return None
        hits=set(s.get_model()); g={i:set(old[i]) if i<m else set() for i in range(n)}
        for (i,j),v in slots.items():
            if v in hits: g[i].add(j); g[j].add(i)
        legal(g); return g


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}; mark=(0,1)
    n0,*_=boundary(seed,4); (n,d,f,F),=first_charts(seed,mark,n0)
    near=contact(n,d)
    def graph(X): return {i:{j for j in X if near(t,X[j])} for i,t in X.items()}
    eight=graph(F); n1,*_=boundary(eight,5); H,=extend(eight,mark,len(seed),5,n1,n,near,F)
    g=graph(H); assert set(H.values())==set(range(n)) and {len(row) for row in g.values()}=={4}
    ind=next(q for q in combinations(g,4) if all(j not in g[i] for i,j in combinations(q,2)))
    print('old independent four:',ind)
    # Insert half-step sites in another coset. Chord lengths do not change.
    newpos={i:2*t for i,t in H.items()}; newpos[n]=1; newpos[n+1]=3
    bigger=lambda u,v:(u-v)%(2*n) in {2,2*d,2*n-2,2*n-2*d}
    G={i:{j for j in newpos if bigger(t,newpos[j])} for i,t in newpos.items()}
    assert G[n]=={n+1} and G[n+1]=={n} and all(G[i]==g[i] for i in g); legal(G)
    print('refined fixed-chord chart: legal order',len(G))
    for order,pole,two in ((17,False,False),(18,False,False),(17,True,False),(17,False,True)):
        witness=free_extension(g,order,pole,two)
        assert (witness is not None) == (order==17 and not pole and not two)
        print('induced extension',order,'pole required:',pole,'old contacts capped at two:',two, 'SAT' if witness is not None else 'UNSAT',flush=True)
        if witness is not None: print('outside rows',[(i,sorted(witness[i])) for i in range(n,order)])

if __name__=='__main__':audit()
