"""Keep the 17. One turn multiplies old coordinates by 3 (or 9 for
an even turn); each new cyclic layer advances by one. Solve orbit marks.
A conflict budget gives UNKNOWN, never an exclusion.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques


def trial(layers,odd=True,budget=40000):
    sq={i*i%17 for i in range(1,17)};t=[((3 if odd else 9)*i)%17 for i in range(17)];reps=[0,1] if odd else [0,1,3]
    for k in layers:
        n=len(t);reps.append(n);t.extend(n+(j+1)%k for j in range(k))
    V=range(len(t));edges={};a=0
    for x,y in combinations(V,2):
        if (x,y) in edges:continue
        if y<17:edges[x,y]=((y-x)%17 in sq);continue
        a+=1;i,j=x,y;lit=a
        while (i,j) not in edges:
            edges[i,j]=lit;i,j=sorted((t[i],t[j]));lit=-lit if odd else lit
        if edges[i,j]!=lit:return 'inconsistent action',0
    cs=set()
    for root in reps:
        # Every five-set can be turned to contain a representative. Both
        # signs are forbidden, so this reduction works for an odd turn too.
        for q in combinations([x for x in V if x!=root],4):
            ls=[edges[i,j] for i,j in combinations(sorted((*q,root)),2)]
            for b in (True,False):
                if any(type(l)==bool and l!=b for l in ls):continue
                c={-l if b else l for l in ls if type(l)!=bool}
                if all(-l not in c for l in c):cs.add(tuple(sorted(c)))
    with Solver(name='cadical195',bootstrap_with=sorted(cs)) as s:
        s.conf_budget(budget);z=s.solve_limited();stats=s.accum_stats();
        if z:
            M=set(s.get_model());G=[set() for _ in V]
            for (i,j),l in edges.items():
                if (l if type(l)==bool else l in M):G[i].add(j);G[j].add(i)
            assert next(bad_cliques(G,5),None) is None
            print('orbit first variables',sorted(x for x in M if x>0),flush=True)
            from check_turn_above_40 import rows
            with Solver(name='cadical195',bootstrap_with=rows(G)) as ext:
                print('admits one unrestricted row:',ext.solve(),flush=True)
    return z,stats['conflicts']

if __name__=='__main__':
    import sys
    print(trial(tuple(map(int,sys.argv[3:])),sys.argv[1]=='odd',int(sys.argv[2])),flush=True)
