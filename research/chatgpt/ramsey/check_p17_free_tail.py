"""Pinned old graph, completely free new vertices; conflict limit is UNKNOWN.
Write every five-clique clause according to its old monochromatic part.
Label the new rows in lexicographic order on the old graph (ties allowed).
"""
from itertools import combinations as K
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques


def base37():
    n=37;first=set((6,8,9,10,11,12,17,19,21,22,23,24,26,27,29,32,33,34,35,36));sq={x*x%17 for x in range(1,17)}
    t=[(3*i)%17 for i in range(17)]+[17+(i+1)%16 for i in range(16)]+[33+(i+1)%4 for i in range(4)];d={};a=0
    for i,j in K(range(n),2):
        if j<17:d[i,j]=(j-i)%17 in sq;continue
        if (i,j) in d:continue
        a+=1;b=a in first
        while (i,j) not in d:
            d[i,j]=b;i,j=sorted((t[i],t[j]));b=not b
        assert d[i,j]==b
    g=[{j for j in range(n) if i!=j and d[tuple(sorted((i,j)))]} for i in range(n)];assert next(bad_cliques(g,5),None) is None
    return g


def restrict(g,L):return [{j for j,b in enumerate(L) if b in g[a]} for a in L]


def trial(g,N,budget):
    n=len(g);V=range(N);new=V[n:];I={e:i+1 for i,e in enumerate(e for e in K(V,2) if e[1]>=n)};a=len(I)
    with Solver(name='cadical195') as s:
        for k in range(1,min(5,len(new))+1):
            for q in K(range(n),5-k):
                old={j in g[i] for i,j in K(q,2)}
                if len(old)>1:continue
                for js in K(new,k):
                    ids=[I[i,j] for i in q for j in js]+[I[e] for e in K(js,2)]
                    for b in (old or {True,False}):s.add_clause([-v for v in ids] if b else ids)
        for j in range(n,N-1):
            prev=[]
            for i in range(n):
                u,v=I[i,j],I[i,j+1];s.add_clause(prev+[-u,v]);a+=1;s.add_clause(prev+[u,v,a]);s.add_clause(prev+[-u,-v,a]);prev=[-a]
        s.conf_budget(budget);z=s.solve_limited();stats=s.accum_stats()['conflicts']
        if z:
            m=set(s.get_model());h=[r.copy() for r in g]+[set() for _ in new];
            for (i,j),v in I.items():
                if v in m:h[i].add(j);h[j].add(i)
            assert next(bad_cliques(h,5),None) is None
            print('tail',[[i for i in range(j) if i in h[j]] for j in new],flush=True)
        return z,stats

if __name__=='__main__':
    import sys
    g=base37();old=sorted(set(range(37))-set(map(int,sys.argv[3:])));print(trial(restrict(g,old),int(sys.argv[1]),int(sys.argv[2])),flush=True)
