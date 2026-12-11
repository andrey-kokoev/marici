"""Local theta surfaces vs global square closure. SAT is an audit of necessity,
not a constructor. The endpoints plus three common neighbours give K(2,3).
Filling its three two-path-pair squares makes a sphere with three lunes.
"""
from collections import Counter
from itertools import combinations
from pysat.solvers import Solver
from check_retained_witness_frontier import anchors
from check_local_square_double_return_36 import forward


def test_extension(g, n, restricted):
    old=set(g); V=range(n); edges=list(combinations(V,2)); var={e:i+1 for i,e in enumerate(edges)}
    with Solver(name='g4') as s:
        def forbid(pairs,sign):
            clause=[]
            for i,j in pairs:
                if i in old and j in old:
                    if (j in g[i])!=sign:return
                else:clause.append(var[min(i,j),max(i,j)]*(-1 if sign else 1))
            s.add_clause(clause)
        for size,sign in ((3,True),(6,False)):
            for q in combinations(V,size):forbid(combinations(q,2),sign)
        for u,v in restricted:
            for r in combinations(set(V)-{u,v},3):
                forbid(((i,j) for i in (u,v) for j in r),True)
        if not s.solve():return False
        model=set(s.get_model());G={i:set() for i in V}
        for (i,j),x in var.items():
            if (j in g[i] if i in old and j in old else x in model):G[i].add(j);G[j].add(i)
        assert all(not G[u]&G[v] for u in V for v in G[u])
        assert all(any(v in G[u] for u,v in combinations(q,2)) for q in combinations(V,6))
        assert all(len(G[u]&G[v])<=2 for u,v in restricted)
        return True


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for a in seed:
        for h in seed[a]:
            m=a,h;g=seed;t=None
            for expected in ((1,2),(1,2),(2,3)):
                rows=anchors(g,m,t);G,T=forward(g,m,t)
                assert all((len(g[u]&g[v]),len(G[u]&G[v]))==expected for u,v in rows)
                if expected==(2,3):
                    oldg=g;oldrows=rows
                g,t=G,T
            E={frozenset((u,v)) for u in g for v in g[u]}
            F={frozenset((u,v,x,y)) for u,v in combinations(g,2) for x,y in combinations(g[u]&g[v],2)}
            assert (len(g),len(E),len(F))==(17,40,33)
            assert Counter(sum(e<=f for f in F) for e in E)=={2:10,3:14,4:10,5:6}
            if m==(0,1):
                for name,pairs in [('none',[]),('all',list(combinations(g,2))),('all old pairs',list(combinations(oldg,2))),('old rings',[(u,v) for u,v in combinations(oldg,2) if len(oldg[u]&oldg[v])==2]),('four anchors',oldrows)]:
                    ok=test_extension(oldg,len(g),pairs);print('forbid triple witnesses at',name,':','SAT' if ok else 'UNSAT',flush=True)
    print('Ten marks: anchor witness counts 1->2, 1->2, 2->3. Whole final square complex: (17,40,33).')

if __name__=='__main__':audit()
