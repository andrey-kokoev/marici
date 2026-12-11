"""Contain the cyclic maximum [4,5] core, search for [5,5] via synchronized turns.
Advance by step on Z/24 and by one on each specified new cycle. All noncore
edge orbits are free. The induced rotation can have order larger than 24.
"""
from itertools import combinations as K
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques

def trial(step,layers,budget=100000):
    red={1,2,4,8,9};old=[{j for j in range(24) if min((j-i)%24,(i-j)%24) in red} for i in range(24)];assert not any(q[1] in old[q[0]] for q in bad_cliques(old,4)) and next(bad_cliques(old,5),None) is None
    n=24+sum(layers);t=[(i+step)%24 for i in range(24)];roots=[]
    for k in layers:
        r=len(t);roots.append(r);t.extend(r+(i+1)%k for i in range(k))
    E={};a=0
    for i,j in K(range(n),2):
        if j<24 or (i,j) in E:continue
        a+=1
        while (i,j) not in E:E[i,j]=a;i,j=sorted((t[i],t[j]))
    cs=set()
    for m in range(1,6):
        for o in K(range(24),5-m):
            c={j in old[i] for i,j in K(o,2)}
            if len(c)>1:continue
            for r in roots:
                for tail in K(range(r+1,n),m-1):
                    js=(r,)+tail;u=tuple(sorted({E[i,j] for i in o for j in js}|{E[e] for e in K(js,2)}))
                    if not c or True in c:cs.add(tuple(-i for i in u))
                    if not c or False in c:cs.add(u)
    def lex(s,v):
        nonlocal a
        h=[]
        for i in range(24):
            x,y=E[i,s],E[i,v]
            if x==y:continue
            cs.add(tuple(h+[-x,y]));a+=1;cs.add(tuple(h+[x,y,a]));cs.add(tuple(h+[-x,-y,a]));h=[-a]
    for j,(r,k) in enumerate(zip(roots,layers)):
        for v in range(r+1,r+k):lex(r,v)
        if k in layers[:j]:lex(roots[max(l for l in range(j) if layers[l]==k)],r)
    with Solver(name='cadical195',bootstrap_with=sorted(cs)) as s:
        s.conf_budget(budget);z=s.solve_limited();print(step,layers,z,s.accum_stats()['conflicts'],flush=True)
        if z:
            M=set(s.get_model());g=[v.copy() for v in old]+[set() for _ in range(n-24)];
            for (i,j),v in E.items():
                if v in M:g[i].add(j);g[j].add(i)
            assert next(bad_cliques(g,5),None) is None
            print('first orbit ids',sorted(M&set(E.values())),flush=True)
    return z

if __name__=='__main__':
    import sys
    trial(int(sys.argv[1]),tuple(map(int,sys.argv[3:])),int(sys.argv[2]))
