"""Cross-neighborhood polarity, graded clique counts, single-link freedom at root 26."""
from collections import Counter
from itertools import combinations as K
from check_window_chain_45 import hit

V=set(range(1,43));H=sorted(v for v in V-{26} if hit(v,26));M=sorted(V-{26}-set(H))

def cliques(W,b):
    return sorted(((len(q),sum(1<<j for j in q)) for k in range(1,5) for q in K(range(len(W)),k)
                   if all(hit(W[i],W[j])==b for i,j in K(q,2))),reverse=True)

for b in (True,False):
    ns=[sum(1<<j for j,v in enumerate(M) if hit(i,v)==b) for i in H];bs={(1<<len(M))-1}
    for n in ns:bs|={x&n for x in bs}
    left,right=cliques(H,b),cliques(M,b);hist=Counter()
    for B in bs-{0}:
        A=sum(1<<i for i,n in enumerate(ns) if n&B==B)
        if A:hist[next(k for k,q in left if q&A==q)+next(k for k,q in right if q&B==q)]+=1
    print('first?',b,'maximal rectangles by clique sum',hist)
    assert max(hist)==4
print('first clique basis on H by degree:',Counter(k for k,q in cliques(H,True)))
free=[]
for u in H:
    for v in M:
        c=not hit(u,v);N=[w for w in V-{u,v} if hit(w,u)==hit(w,v)==c]
        if not any(all(hit(i,j)==c for i,j in K(q,2)) for q in K(N,3)):free.append((u,v))
assert free==[(33,32)] and hit(33,32)
print('only legal one-link change across the root split:',free)
