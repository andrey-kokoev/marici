"""Mine small forbidden partial assignments without templates for stars, degree
bounds, Ramsey thresholds or named catalogues. The declared search scope is
monochromatic supports, at most six pairs on at most seven occupied sites.
Test extendibility ON the occupied sites. Delete each edge and strip isolates
to test subgraph minimality. Generate isomorphism classes by edge augmentation."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
from ramsey_r36_root_fractional import canonical

def trim(g):
    v=[i for i,r in enumerate(g) if r];return tuple(sum(((g[i]>>j)&1)<<a for a,j in enumerate(v)) for i in v)

def hosts(j,k,N):
    levels=[{()}]
    for h in range(N):
        nxt=set()
        for g in levels[-1]:
            def cliques(r,c):
                return [sum(1<<i for i in s) for s in combinations(range(h),r) if all((g[a]>>b)&1==c for a,b in combinations(s,2))]
            true=cliques(j-1,1);false=cliques(k-1,0)
            for u in range(1<<h):
                if any(u&t==t for t in true) or any(not u&s for s in false):continue
                nxt.add(canonical(tuple(row|(((u>>i)&1)<<h) for i,row in enumerate(g))+(u,)))
        levels.append(nxt)
    return levels

def fits(g,H):
    # A subgraph embedding need not preserve non-edges.
    n=len(g);order=sorted(range(n),key=lambda i:-g[i].bit_count());pos=[]
    def visit(unused):
        s=len(pos)
        if s==n:return True
        i=order[s];v=unused
        for a,b in enumerate(pos):
            if g[i]>>order[a]&1:v&=H[b]
        while v:
            bit=v&-v;v^=bit;b=bit.bit_length()-1
            if H[b].bit_count()<g[i].bit_count():continue
            pos.append(b)
            if visit(unused^bit):return True
            pos.pop()
        return False
    return visit((1<<n)-1)

def run(j,k,N,M):
    host=hosts(j,k,N);level={()};bad={};found=[];tested=0
    for m in range(1,M+1):
        nxt=set()
        for g in level:
            L=g+(0,)*(min(len(g)+2,N)-len(g))
            for a,b in combinations(range(len(L)),2):
                if L[a]>>b&1:continue
                z=list(L);z[a]|=1<<b;z[b]|=1<<a;nxt.add(canonical(trim(z)))
        level=nxt;tested+=len(nxt)
        for g in level:
            n=len(g);parents=set()
            for a,b in combinations(range(n),2):
                if not g[a]>>b&1:continue
                z=list(g);z[a]^=1<<b;z[b]^=1<<a;parents.add(canonical(trim(z)))
            for c in (0,1):
                if any(bad.get((p,c),False) for p in parents):bad[g,c]=True;continue
                full=(1<<n)-1
                absent=not any(fits(g,H if c else tuple(full^(1<<i)^v for i,v in enumerate(H))) for H in host[n]);bad[g,c]=absent
                if absent:found.append((m,n,c,tuple(sorted((v.bit_count() for v in g),reverse=True)),g))
    print('support shapes tested:',tested,'minimal obstructions:',len(found));print('edge count, sites, verdict, degrees:')
    for m,n,c,ds,g in sorted(found):print(m,n,c,ds)
    return found
if __name__=='__main__':run(3,4,7,6)
