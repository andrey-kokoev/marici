"""Sharp generic projection rank for all triangle clauses inside one seven-site host.
Enumerate true edge sets incrementally; reject a triangle on adding its last edge.
"""
from itertools import combinations
from collections import Counter
pairs=list(combinations(range(7),2));a=[0]*7;counts=Counter()
def enumerate_graphs(i,k):
    if i==len(pairs):counts[k]+=1;return
    enumerate_graphs(i+1,k);u,v=pairs[i]
    if not a[u]&a[v]:
        a[u]^=1<<v;a[v]^=1<<u;enumerate_graphs(i+1,k+1);a[u]^=1<<v;a[v]^=1<<u
enumerate_graphs(0,0);del counts[0] # forbidden all-false seven
r=max(21+4*k for k in counts);assert max(counts)==12 and r==69
print('legal assignments',sum(counts.values()),'max edges',max(counts),'full-rank witnesses',counts[12],'original dimension',20+2*35,'projected dimension',r)
