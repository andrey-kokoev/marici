"""External SAT diagnostic. Fix a pivot profile, not any constructor writes.
Apply degree inequalities in its two known red and blue neighborhoods.
"""
from itertools import combinations
from check_other_route_capacity import prefix,constraints
from pysat.solvers import Solver
from pysat.card import CardEnc
from pysat.formula import IDPool


def instance(a,b,internal=True):
    g=prefix(13);n=len(g);V=range(24);pool=IDPool();fresh=tuple(V[n:]);A=fresh[:a];B=fresh[a:a+b];base=[]
    f={p:p[1] in g[p[0]] for p in combinations(range(n),2)}
    for j in fresh:f[13,j]=j in A;f[14,j]=j in B
    edge=lambda i,j:tuple(sorted((i,j)))
    for q,_ in constraints(V,f):base.append([(1 if c else -1)*pool.id(p) for p,c in q])
    def bound(es,lo,hi):
        yes=sum(f.get(e) is True for e in es);ls=[pool.id(e) for e in es if e not in f];lo-=yes;hi-=yes
        if lo>len(ls) or hi<0:base.append([]);return
        for lits,maximum in [(ls,hi),([-l for l in ls],len(ls)-lo)]:
            if maximum<len(lits):base.extend(CardEnc.atmost(lits=lits,bound=maximum,vpool=pool).clauses)
    for p in (13,14):
        for color in (False,True):
            vs=[i for i in V if i!=p and f[edge(i,p)]==color]
            # Nred: degree at most 4 and nondegree at most 8.
            # Nblue: degree and nondegree at most 8.
            for i in vs:bound([edge(i,j) for j in vs if i!=j],len(vs)-9,4 if color else 8)
    # In the whole graph every red degree is in [6,13].
    for i in V:bound([edge(i,j) for j in V if i!=j],6,13)
    for group in (A,B,fresh[a+b:]):
        for i,j in combinations(group,2):
            # A lexicographically least adjacency matrix under permutations
            # within groups satisfies each of these transposition comparisons.
            keys=([k for k in fresh if k!=i and k!=j]+list(range(13)) if internal else list(range(13)))
            cond=[]
            for k in keys:
                x,y=pool.id(edge(i,k)),pool.id(edge(j,k));base.append(cond+[-x,y]);h=pool.id();base.extend([cond+[x,y,h],cond+[-x,-y,h]]);cond=[-h]
    return base,pool,f


def run(a,b,budget,internal=True):
    from check_live_contact_guard import bad
    base,pool,f=instance(a,b,internal)
    with Solver(name='cadical195',bootstrap_with=base) as s:
        s.conf_budget(budget);ans=s.solve_limited()
        if ans:
            model=set(s.get_model());g=[set() for _ in range(24)]
            for e in combinations(range(24),2):
                if f.get(e,pool.id(e) in model):i,j=e;g[i].add(j);g[j].add(i)
            assert bad(g,15) is None
            print('red rows',[sorted(r) for r in g],flush=True)
        print(a,b,'internal',internal,ans,s.accum_stats()['conflicts'],flush=True);return ans

if __name__=='__main__':
    import sys
    for a,b in [(2,1),(1,1),(0,1),(2,0),(1,0),(0,0)]:run(a,b,int(sys.argv[1]),'old' not in sys.argv)
