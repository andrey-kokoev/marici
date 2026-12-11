"""A 42-vertex gluing trial: cyclic [4,5] 24 -- apex -- Paley 17.
Old graphs are fixed. The apex hits the 24, misses the 17. Search all cross
links invariant under a simultaneous turn, or use order 1 for no turn."""
from itertools import combinations as K
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques

def glue(order,budget):
    D={1,2,4,8,9};sq={i*i%17 for i in range(1,17)};V=range(24);W=range(17);p=pow(9,8//order,17)
    h=[{j for j in V if min(abs(i-j),24-abs(i-j)) in D} for i in V];f=[{j for j in W if (j-i)%17 in sq} for i in W];E={};a=0
    for i in V:
        for j in W:
            if (i,j) in E:continue
            a+=1
            while (i,j) not in E:E[i,j]=a;i,j=(i+24//order)%24,j*p%17
    def mono(g,k,b):return [q for q in K(range(len(g)),k) if all((j in g[i])==b for i,j in K(q,2))]
    C=set()
    for b in (False,True):
        for k in range(1,5):
            bs=mono(f,5-k,b)
            for q in mono(h,k,b):
                for u in bs:C.add(tuple(sorted({E[i,j]*(-1 if b else 1) for i in q for j in u})))
    with Solver(name='cadical195',bootstrap_with=sorted(C)) as s:
        s.conf_budget(budget);z=s.solve_limited();print(order,z,s.accum_stats()['conflicts'],flush=True)
        if z:
            M=set(s.get_model());g=[r|{41} for r in h]+[{24+j for j in r} for r in f]+[set(V)]
            for (i,j),v in E.items():
                if v in M:g[i].add(j+24);g[j+24].add(i)
            assert next(bad_cliques(g,5),None) is None
            print('verified orbit marks',sorted(M),flush=True)

if __name__=='__main__':
    import sys
    for k in map(int,sys.argv[1:]):glue(k,200000)
