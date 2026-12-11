"""Reduced-turn search on Paley17. Only the layer lengths, turn, and
optional old contacts are prescribed. Lex leaders name new cycles by their
trace on the 17 (ties allowed). Budgets return UNKNOWN. Cache is in temp.
"""
from itertools import combinations
import sys,pickle,tempfile
from pathlib import Path
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques

def problem(mult,layers):
    sq={x*x%17 for x in range(1,17)};t=[(i+1)%17 if mult==0 else mult*i%17 for i in range(17)];starts=[]
    for k in layers:
        n=len(t);starts.append(n);t.extend(n+(j+1)%k for j in range(k))
    V=range(len(t));E={};a=0
    for x,y in combinations(V,2):
        if y<17:E[x,y]=((y-x)%17 in sq);continue
        if (x,y) in E:continue
        a+=1;i,j=x,y
        while (i,j) not in E:E[i,j]=a;i,j=sorted((t[i],t[j]))
    cache=Path(tempfile.gettempdir())/('p17_even_cnf2_'+str(mult)+'_'+'_'.join(map(str,layers))+'.pkl')
    if cache.exists():cs=pickle.loads(cache.read_bytes())
    else:
        cs=set();reps=[];covered=set()
        for v in V:
            if v in covered:continue
            reps.append(v);u=v
            while u not in covered:covered.add(u);u=t[u]
        for root in reps:
            for rest in combinations([v for v in V if v!=root],4):
                es=[E[e] for e in combinations(sorted((*rest,root)),2)];fixed={v for v in es if type(v)==bool}
                if len(fixed)>1:continue
                u=sorted({v for v in es if type(v)!=bool});
                for b in fixed or {False,True}:cs.add(tuple(-v if b else v for v in u))
        cs=sorted(cs);cache.write_bytes(pickle.dumps(cs))
    def lex(x,y):
        nonlocal a
        guard=[]
        for u,v in zip(x,y):
            if u==v:continue
            cs.append(guard+[-u,v]);a+=1;cs.extend([guard+[u,v,a],guard+[-u,-v,a]]);guard=[-a]
    def trace(j):return [E[i,j] for i in range(17)]
    for j,k in zip(starts,layers):
        for v in range(j+1,j+k):lex(trace(j),trace(v))
    for i,k in enumerate(layers):
        if k in layers[:i]:lex(trace(starts[max(j for j in range(i) if layers[j]==k)]),trace(starts[i]))
    return cs,E,V,starts

def search(mult,layers,budget):
    cs,E,V,starts=problem(mult,layers)
    with Solver(name='cadical195',bootstrap_with=cs) as solver:
        solver.conf_budget(budget);z=solver.solve_limited();print(mult,layers,z,solver.accum_stats()['conflicts'],flush=True)
        if z:
            m=set(solver.get_model());g=[set() for _ in V]
            for (i,j),v in E.items():
                if v if type(v)==bool else v in m:g[i].add(j);g[j].add(i)
            assert next(bad_cliques(g,5),None) is None
            print('first orbits',sorted({v for v in E.values() if type(v)!=bool and v in m}),flush=True)
    return z

if __name__=='__main__':search(int(sys.argv[1]),tuple(map(int,sys.argv[3:])),int(sys.argv[2]))
