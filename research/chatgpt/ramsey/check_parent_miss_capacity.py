"""Parent-only ranking: test 1,2,3 new vertices simultaneously missing v.
No order-24 completion, role pins, or finish rows. For pivot neighbors also
test if their common set can grow to the cap, and how many added points can
avoid membership in that common set at once (truncated at the batch size)."""
from itertools import combinations as K
from pysat.solvers import Solver
from check_finish_seat_necessity import parent,select
from collections import defaultdict

def solve_n(g,k):
    n=len(g);new=range(n,n+k);V=range(n+k);var={e:i for i,e in enumerate((e for e in K(V,2) if e[1]>=n),1)};cs=[]
    for size,b in [(4,True),(5,False)]:
        for q in K(V,size):
            edges=list(K(q,2));
            if all((j in g[i])==b for i,j in edges if j<n):cs.append([(-1 if b else 1)*var[e] for e in edges if e in var])
    return Solver(name='cadical195',bootstrap_with=cs),var,new

def audit(via):
    g=parent(via);n=len(g);c=select(g);p=c.p;miss=[0]*n;edge={q:[] for q in sorted(g[p])};old={q:len(g[p]&g[q]) for q in edge}
    for k in range(1, min(5,24-n)+1):
        s,var,new=solve_n(g,k)
        with s:
            for v in range(n):
                if miss[v]==k-1 and s.solve(assumptions=[-var[v,x] for x in new]):miss[v]=k
            for q in edge:
                poss=[]
                # Symmetry among new points: put the common ones first.
                gate=s.nof_vars()+1
                for t in range(k+1):
                    tag=gate+t
                    for x in new[t:]:s.add_clause([-tag,-var[p,x],-var[q,x]])
                    if s.solve(assumptions=[tag]+[var[v,x] for x in new[:t] for v in (p,q)]):poss.append(t)
                edge[q].append((min(poss),max(poss)))
    print(via,'pivot',p,'miss capacities',sorted((x,[i for i,m in enumerate(miss) if m==x]) for x in set(miss)))
    for q,ls in edge.items():print('neighbor',q,'old',old[q],'ranges',ls,'selected',q==c.q)
if __name__=='__main__':
    for via in [(3,5),(4,4)]:audit(via)
