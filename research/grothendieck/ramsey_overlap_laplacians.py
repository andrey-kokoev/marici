"""Unweighted bipartite Laplacians on triples and fours of nine sites.
Diagonalize B B^t on the nested inclusion spaces U_i (span of indicators
of triples containing a fixed i-set). By inclusion-exclusion, the i-th
difference of the kernel action is its scalar on U_i modulo U_{i-1}.
"""
from itertools import combinations
from math import comb

def sets(k):return [sum(1<<i for i in t) for t in combinations(range(9),k)]
T,F=sets(3),sets(4)
for v in range(4):
 rows=[sum(1<<j for j,f in enumerate(F) if (t&f).bit_count()==v) for t in T]
 G=[(rows[0]&r).bit_count() for r in rows]; vals=[]
 for i in range(4):
    h={}
    for s in sets(i):
        k=(s&T[0]).bit_count();a=sum(g for t,g in zip(T,G) if t&s==s);assert h.setdefault(k,a)==a
    vals.append(sum((-1)**(i-k)*comb(i,k)*h[k] for k in range(i+1)))
 d=rows[0].bit_count();e=d*len(T)//len(F);assert sum(x*m for x,m in zip(vals,[1,8,27,48]))==len(T)*d
 print(v,d,e,vals)
