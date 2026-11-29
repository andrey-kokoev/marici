"""Unlabeled edge-deletion transform. Each orbit carries one polynomial per
clique size; a deletion deck counts actual edges, not just distinct children.
No graph catalogue or table indexed by all labeled edge masks is needed."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,permutations,product,chain
from math import comb

def solve(n,j,k,audit=None):
    V=range(n);P=list(combinations(V,2));M=len(P);full=(1<<M)-1
    ix={p:i for i,p in enumerate(P)}
    @lru_cache(None)
    def canon(g):
        if g in (0,full):return g
        adj=[0]*n
        for i,(u,v) in enumerate(P):
            if g>>i&1:adj[u]|=1<<v;adj[v]|=1<<u
        cells=[list(V)]
        while True:
            masks=[sum(1<<v for v in cell) for cell in cells];new=[]
            for cell in cells:
                bins=defaultdict(list)
                for v in cell:bins[tuple((adj[v]&s).bit_count() for s in masks)].append(v)
                new.extend(bins[t] for t in sorted(bins))
            if len(new)==len(cells):break
            cells=new
        parts=[]
        for C in cells:
            # True/false twin cells admit every permutation without changing the graph.
            u=C[0];twins=all(not ((adj[u]^adj[v])&~((1<<u)|(1<<v))) for v in C)
            parts.append([C] if twins else permutations(C))
        best=None
        for blocks in product(*parts):
            p=list(chain.from_iterable(blocks));v=sum(((adj[p[x]]>>p[y])&1)<<i for i,(x,y) in enumerate(P));best=v if best is None else min(v,best)
        return best
    decks={};orbits={full:1};level=[full]
    for m in range(M,0,-1):
        incoming=Counter()
        for G in level:
            deck=Counter(canon(G^(1<<i)) for i in range(M) if G>>i&1);decks[G]=deck
            for H,mult in deck.items():incoming[H]+=orbits[G]*mult
        level=list(incoming)
        for H,t in incoming.items():assert t%(M-m+1)==0;orbits[H]=t//(M-m+1)
        assert sum(orbits[H] for H in level)==comb(M,m-1)
    decks[0]={}; keys=sorted(orbits,key=int.bit_count)
    def transform(r,z):
        cl=[sum(1<<ix[p] for p in combinations(t,2)) for t in combinations(V,r)];pol={};out={}
        for G in keys:
            a=[int(not any(G&h==h for h in cl))]+[0]*G.bit_count()
            for H,t in decks[G].items():
                for d,b in enumerate(pol[H],1):a[d]+=t*b
            for d in range(1,len(a)):assert a[d]%d==0;a[d]//=d
            pol[G]=a;out[G]=sum(b*z**d for d,b in enumerate(a))
        return out
    a=transform(j,-1)
    if audit is not None:audit(P,orbits,a)
    h=transform(k,1);ans=sum(orbits[G]*a[G]*h[canon(full^G)] for G in keys if a[G]);return len(keys),sum(bool(a[G]) for G in keys),sum(orbits[G] for G in keys if a[G]),ans
if __name__=='__main__':
 for n in range(4,8):print(n,*solve(n,3,4),flush=True)
