"""Grow legal labeled (3,4) assignments, one representative per isomorphism
class. Signed union-mask update counts all choices of demands touching the new
site without visiting each family. Direct star assignments generate the next
parents and check the signed count. Stop at first empty level."""
from collections import defaultdict
from itertools import combinations, permutations,product,chain,count

def union_weights(blocks):
    w={0:1}
    for b in blocks:
        v=defaultdict(int,w)
        for u,c in w.items():v[u|b]-=c
        w={u:c for u,c in v.items() if c}
    return w

def extensions(g):
    n=len(g);red=[(1<<i)|(1<<j) for i,j in combinations(range(n),2) if g[i]>>j&1];blue=[sum(1<<i for i in t) for t in combinations(range(n),3) if not any(g[i]>>j&1 for i,j in combinations(t,2))]
    R,B=union_weights(red),union_weights(blue)
    total=sum(r*b*(1<<(n-(u|v).bit_count())) for u,r in R.items() for v,b in B.items() if not u&v)
    moves=[m for m in range(1<<n) if not any(m&t==t for t in red) and all(m&t for t in blue)];assert len(moves)==total
    return [tuple(g[i]|(((m>>i)&1)<<n) for i in range(n))+(m,) for m in moves]

def key(g):
    groups=defaultdict(list)
    for i,row in enumerate(g):groups[row.bit_count()].append(i)
    # Refine by neighbor degree histogram; enumerate ties only.
    parts=defaultdict(list)
    for d,vs in groups.items():
        for i in vs:parts[d,tuple(sum(g[i]>>j&1 for j in groups[e]) for e in sorted(groups))].append(i)
    n=len(g);pairs=list(combinations(range(n),2));best=None
    for blocks in product(*(permutations(parts[s]) for s in sorted(parts))):
        p=list(chain.from_iterable(blocks));val=sum(((g[p[i]]>>p[j])&1)<<h for h,(i,j) in enumerate(pairs));best=val if best is None else min(best,val)
    return best

if __name__=='__main__':
    level={0:((),1)}
    for n in count(1):
        nxt={};cache={}
        for g,w in level.values():
            for b in extensions(g):
                if b not in cache:cache[b]=key(b)
                k=cache[b];old,m=nxt.get(k,(b,0));nxt[k]=old,m+w
        print(n,len(nxt),sum(w for _,w in nxt.values()),flush=True)
        if not nxt:break
        level=nxt
