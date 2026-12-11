"""External finite audit of small future shapes. No order-24 target is input."""
from itertools import combinations,permutations
from pysat.solvers import Solver
from check_live_contact_guard import trial


def motifs(g,f,profile=None,pattern=None,old_vertices=None):
    n=len(g);new=list(range(n,n+f));e=list(combinations(new,2));ix={p:i for i,p in enumerate(e)}
    ids={p:i+1 for i,p in enumerate(p for p in combinations(range(n+f),2) if p[1]>=n)};cs=[]
    for size,red in ((4,True),(5,False)):
        for c in range(1,min(size,f)+1):
            for old in combinations(range(n) if old_vertices is None else old_vertices,size-c):
                if any((j in g[i])!=red for i,j in combinations(old,2)):continue
                for ns in combinations(new,c):cs.append([(-1 if red else 1)*ids[i,j] for i,j in combinations(old+ns,2) if j>=n])
    seen=set(); passed=[]
    with Solver(name='cadical195',bootstrap_with=cs) as solver:
        if profile is not None:
            units=[(1 if role&bit else -1)*ids[i,j] for j,role in zip(new,profile) for i,bit in ((17,1),(18,2))]
            return solver.solve(assumptions=units+[(1 if p in pattern else -1)*ids[p] for p in e])
        for m in range(1<<len(e)):
            if m in seen:continue
            links=[p for i,p in enumerate(e) if m>>i&1]
            for perm in permutations(new):seen.add(sum(1<<ix[tuple(sorted((perm[i-n],perm[j-n])))] for i,j in links))
            if solver.solve(assumptions=[(1 if m>>i&1 else -1)*ids[p] for i,p in enumerate(e)]):passed.append(m)
    return passed


def four_rows():
    G,_=trial(17);V=set(range(19));g=[s&V for s in G[:19]]
    for i in (1,6,8):g[18]^={i};g[i]^={18}
    for c in (False,True):
        for d in (False,True):
            h=[s.copy() for s in g]
            for i,value in ((3,c),(4,d)):
                if (i in h[18])!=value:h[18]^={i};h[i]^={18}
            yield (c,d),h

if __name__=='__main__':
    for key,g in four_rows():
        # First three newcomers meet both pivots, so their mutual links are second-class.
        x=motifs(g,4,[3,3,3,1],{(19,22),(20,22)})
        y=motifs(g,4,[3,3,3,2],{(19,22),(20,22),(21,22)})
        print(key,{n:motifs(g,n) for n in (2,3,4)},'separate rooted motifs',x,y,flush=True)
