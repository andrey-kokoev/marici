"""Translation-invariant trials above 40 and unrestricted extensions of the signed double.
No catalogue input. Graph IDs use first=True. Requires python-sat.
"""
from itertools import combinations as K
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques,twice_step
from check_cross_route_return import induced_map

def rows(g):
    return [[(i+1)*(-1 if q[1] in g[q[0]] else 1) for i in q] for q in bad_cliques(g,4)]

def turns(n,layers,seed):
    V=range(n*layers);half=n//2
    def key(i,j):
        a,x=divmod(i,n);b,y=divmod(j,n)
        return 1+2*half+(y-x)%n if a!=b else a*half+min((y-x)%n,(x-y)%n)
    E={p:key(*p) for p in K(V,2)}
    # Translate a vertex from the lowest occupied layer to its coordinate 0.
    clauses=sorted({tuple(sorted({E[p] for p in K((r,)+q,2)})) for r in range(0,len(V),n) for q in K(range(r+1,len(V)),4)})
    with Solver(name='cadical195',bootstrap_with=[list(c) for c in clauses]+[[-i for i in c] for c in clauses]+[[1]]) as s:
        count=0;extend=0;embed=0;first=None
        while s.solve():
            m=s.get_model();on={i for i in m if i>0};g=[{j for j in V if i!=j and E[tuple(sorted((i,j)))] in on} for i in V];assert next(bad_cliques(g,5),None) is None
            with Solver(name='cadical195',bootstrap_with=rows(g)) as t:extend+=int(t.solve())
            embed+=int(induced_map(seed,[sum(1<<v for v in r) for r in g]) is not None)
            if first is None:first=sorted(on)
            count+=1;s.add_clause([-i for i in m])
    print(n,layers,'masks (first offset first)',count,'extend by 1',extend,'contain seed',embed,'example',first,flush=True)

if __name__=='__main__':
    sq={i*i%17 for i in range(1,17)};seed=[{j for j in range(17) if (j-i)%17 in sq} for i in range(17)]
    for twin in (False,True):
        h,_=twice_step(seed,5,twin);rs=[]
        with Solver(name='cadical195',bootstrap_with=rows(h)) as s:
            while s.solve():
                m=s.get_model();rs.append({i-1 for i in m if i>0});s.add_clause([-i for i in m])
        assert len(rs)==2 and set(range(17)) in rs and set(range(17,34)) in rs
        print('double',twin,'only the two layer rows',flush=True)
    for n,layers in [(41,1),(42,1),(21,2)]:turns(n,layers,seed)
