"""Test unrestricted single rows past 28. For each exact four-bit pattern
on the batch, minimize omitted inherited contacts using SAT assumptions.
Then try simple row sources from the four batch columns (also complements)."""
from itertools import combinations as K,product
from pysat.solvers import Solver
from check_55_recursive_common_misses import run

def trials(via):
    g=run(via,False);V=set(range(28));B=tuple(range(24,28));O=V-set(B);F=set.intersection(*(g[i] for i in B));cs=[]
    for q in K(sorted(V),4):
        cols={j in g[i] for i,j in K(q,2)}
        if len(cols)==1:cs.append([(-1 if True in cols else 1)*(v+1) for v in q])
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        ok=[]
        for bits in product((0,1),repeat=4):
            a=[(v+1)*(2*b-1) for v,b in zip(B,bits)]
            if s.solve(assumptions=a):ok.append(''.join(map(str,bits)))
        print(via,'admitted batch words',ok,'old common first',sorted(F));
        for k in range(len(F)+1):
            best=[q for q in K(sorted(F),k) if s.solve(assumptions=[i+1 for i in F-set(q)]+[-i-1 for i in q])]
            if best:print('minimum omissions from common first',k,'choices',best);break
        triangles=[set(t) for t in K(sorted(F),3) if all(j in g[i] for i,j in K(t,2))]
        for k in range(len(F)+1):
            covers=[q for q in K(sorted(F),k) if all(t.intersection(q) for t in triangles)]
            if covers:break
        if via==(4,4):assert set(covers)==set(best)
        else:assert all(set((14,15,21,22))<=set(q) for q in covers) and all(j not in g[i] for i,j in K((14,15,21,22),2))
        print('common triangles',len(triangles),'minimum cover size and count',k,len(covers))
        # Test transport of an actual stored column (no repair or optimization).
        for invert in (False,True):
            choices=[]
            for v in range(28):
                for self_first in (False,True):
                    r=((V-g[v]-{v}) if invert else g[v])|({v} if self_first else set());a=[j+1 if j in r else -j-1 for j in V]
                    if s.solve(assumptions=a):choices.append((v,self_first))
            print('inverted?',invert,'legal exact column copies',choices)
if __name__=='__main__':
    for via in ((3,5),(4,4)):trials(via)
