"""Repeated reversed-cross doubling at one target; keep the input to each pass."""
from itertools import combinations
from collections import Counter


def bad_cliques(g,k):
    full=(1<<len(g))-1
    for first in (True,False):
        N=[sum(1<<j for j in r) for r in g]
        if not first:N=[full^r^(1<<i) for i,r in enumerate(N)]
        def visit(q,s):
            if len(q)==k:yield q;return
            while len(q)+s.bit_count()>=k:
                b=s&-s;s-=b;i=b.bit_length()-1
                yield from visit(q+(i,),s&N[i])
        yield from visit((),full)


def twice_step(g,k,twin):
    n=len(g);G=[set() for _ in range(2*n)]
    for i,j in combinations(range(2*n),2):
        a,b=i%n,j%n
        if (twin if a==b else (b in g[a])^((i<n)!=(j<n))):G[i].add(j);G[j].add(i)
    bad=list(bad_cliques(G,k));total=len(bad);removed=[]
    while bad:
        counts=Counter(v for q in bad for v in q if v>=n);v=min(counts,key=lambda v:(-counts[v],v));removed.append(v);bad=[q for q in bad if v not in q]
    vs=[v for v in range(2*n) if v not in removed];H=[{j for j,y in enumerate(vs) if y in G[x]} for x in vs];assert all(H[i]&set(range(n))==r for i,r in enumerate(g));assert next(bad_cliques(H,k),None) is None
    return H,total

if __name__=='__main__':
    for n,k in [(5,4),(17,5)]:
        sq={i*i%n for i in range(1,n)};g=[{j for j in range(n) if (j-i)%n in sq} for i in range(n)]
        for t in [False,True]:
            h,a=twice_step(g,k,t)
            for u in [False,True]:
                z,b=twice_step(h,k,u);print(n,t,u,len(h),a,len(z),b,flush=True)
