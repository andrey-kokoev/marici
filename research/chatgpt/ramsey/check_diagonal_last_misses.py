"""Extract small clique-clause obstructions, then verify by splitting link
signs and unit propagation, without a SAT solver in the verification step.
No finish rows or chart pins: give k anonymous common seats and one outer row."""
from itertools import combinations as K
from collections import Counter
from pysat.solvers import Solver
from check_finish_seat_necessity import parent

def verify(clauses):
    def visit(cs):
        if not cs:raise ValueError('satisfying branch')
        if any(not c for c in cs):return (1,0)
        def take(x):return [c-{-x} for c in cs if x not in c]
        c=min(cs,key=len)
        if len(c)==1:return visit(take(next(iter(c))))
        v=max(Counter(abs(x) for c in cs for x in c),key=Counter(abs(x) for c in cs for x in c).get)
        a,d=visit(take(v));b,e=visit(take(-v));return a+b,1+max(d,e)
    return visit([set(c) for c in clauses])

def obstruction(g,k,i):
    outer=20+k;V=range(outer+1);f={e:e[1] in g[e[0]] for e in K(range(20),2)}
    for v in range(20,outer+1):f[18,v]=True;f[19,v]=v!=outer
    f[i,outer]=True
    ids={e:n for n,e in enumerate((e for e in K(V,2) if e not in f),1)};qs=[];clauses=[]
    for size,b in [(4,True),(5,False)]:
        for q in K(V,size):
            edges=list(K(q,2))
            if all(f.get(e,b)==b for e in edges):qs.append(q);clauses.append([(-1 if b else 1)*ids[e] for e in edges if e in ids])
    offset=len(ids)+1
    with Solver(name='cadical195',bootstrap_with=[[-(offset+j),*c] for j,c in enumerate(clauses)]) as s:
        sel=[offset+j for j in range(len(qs))]
        if s.solve(assumptions=sel):return None
        core=sorted(s.get_core());
        for t in core.copy():
            if t in core and not s.solve(assumptions=[w for w in core if w!=t]):core=sorted(s.get_core())
    ix=[t-offset for t in core];leaves,depth=verify([clauses[j] for j in ix]);return [qs[j] for j in ix],leaves,depth

if __name__=='__main__':
    g=parent((4,4))
    # Short proof for 10: meeting 11 or 12 would miss its indicated second four.
    # Missing both then requires meeting 4 AND 8, impossible together with 10.
    mono=lambda q,b:all((v in g[u])==b for u,v in K(q,2))
    for t,Q in [(11,(1,3,5,17)),(12,(1,2,5,17))]:
        assert mono(Q,False) and all(mono((10,t,u),True) for u in Q)
    assert all(mono((u,11,12,19),False) for u in (4,8)) and mono((4,8,10),True)
    for i in (10,15,13):
        for k in range(4):
            result=obstruction(g,k,i)
            if result:
                qs,leaves,depth=result;print('old contact',i,'first excluded at',k,'cliques',len(qs),'leaves/depth',leaves,depth,'sets',qs if len(qs)<12 else '',flush=True);break
