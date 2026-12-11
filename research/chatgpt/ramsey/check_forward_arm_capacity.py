"""Project the free extension CNF onto one pole-neighbour's seed counts."""
from itertools import combinations
from pysat.solvers import Solver
from ramsey_forward_constructor import forward_stages


def project(seed,target,n):
    old=range(len(seed));V=range(n);C=[i for i in old if len(seed[i])==3];U=list(set(old)-set(C));pole=len(seed);arm=pole+1
    E={q:v for v,q in enumerate(combinations(V,2),1)}
    with Solver(name='g4') as s:
        for i,j in combinations(old,2):s.add_clause([E[i,j] if j in seed[i] else -E[i,j]])
        for k,sign in zip(target,(-1,1)):
            for q in combinations(V,k):s.add_clause([sign*E[e] for e in combinations(q,2)])
        for i in C:s.add_clause([-E[i,pole]])
        s.add_clause([E[pole,arm]])
        # Sort anonymous remaining seed-contact masks (permutation symmetry only).
        aux=max(E.values());
        for j in range(arm+1,n-1):
            prefix=None
            for i in old:
                a,b=E[i,j],E[i,j+1];cond=[] if prefix is None else [-prefix];s.add_clause(cond+[-a,b]);aux+=1;z=aux
                s.add_clause(cond+[a,b,z]);s.add_clause(cond+[-a,-b,z]);prefix=z
        cols=[E[i,arm] for i in old];counts=set();masks=0
        while s.solve():
            M=set(s.get_model());row={i for i in old if E[i,arm] in M};counts.add((len(row.intersection(C)),len(row.intersection(U))));masks+=1;s.add_clause([-v if v in M else v for v in cols])
        return masks,counts

if __name__=='__main__':
    seed=list(forward_stages(3,4,2))[-1]
    for t,n in [((3,5),13),((4,4),17)]:print(t,project(seed,t,n),flush=True)
