"""Unbounded (3,*) extensions summed over grades, at fixed bipartite new pattern.
Compare weak leaf flag probes with small bipartite pattern counts. No target order input.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from ramsey_parent_kernel_probe import rows,extend,canonical


def spectra(g):
    n=len(g);I=[t for t,_ in rows(g)[1]];full=(1<<n)-1
    alpha=[max(t.bit_count() for t in I if t&~s==0) for s in range(full+1)]
    @lru_cache(None)
    def leaf(s):
        if not s:return {'':1}
        ans=Counter()
        for i in range(n):
            if s>>i&1:
                t=s^(1<<i);bit=str(1+alpha[t]-alpha[s])
                for suffix,w in leaf(t).items():ans[bit+suffix]+=w
        return ans
    N=[sum(1<<i for i,t in enumerate(I) if not s&t) for s in I]
    # Reconstruct G from row-neighborhood containment, without consulting support labels.
    # Independent supports ordered by inclusion = neighborhoods ordered by reverse inclusion.
    top=max(N,key=int.bit_count);atoms=[x for x in N if x!=top and not any(x!=y!=top and x&y==x for y in N)]
    rec=tuple(sum(1<<j for j,y in enumerate(atoms) if x!=y and not any(z&x==z and z&y==z for z in N)) for x in atoms);assert canonical(rec)==canonical(g)
    D=[z.bit_count() for z in N];num=len(I)
    vals=[num,sum(D),sum(d*d for d in D),sum(d**3 for d in D),sum(D[i]*D[j] for i in range(num) for j in range(num) if N[i]>>j&1),sum((x&y).bit_count()**2 for x in N for y in N)]
    return tuple(sorted(leaf(full).items())),vals

def brute(g,edges,h):
    # Direct triangle check on the full graph, no disjointness matrix.
    n=len(g);total=0
    for w in product(range(1<<n),repeat=h):
        G=g
        for j,s in enumerate(w):G=extend(G,s|sum(1<<(n+i) for i in range(j) if (i,j) in edges))
        total+=not any(G[i]&G[j] for i,j in combinations(range(len(G)),2) if G[i]>>j&1)
    return total

if __name__=='__main__':
    for g in [(0,0),(2,1)]:
        _,vs=spectra(g);assert vs==[brute(g,E,h) for E,h in [(set(),1),({(0,1)},2),({(0,1),(0,2)},3),({(0,1),(0,2),(0,3)},4),({(0,1),(1,2),(2,3)},4),({(0,2),(0,3),(1,2),(1,3)},4)]]
    level=[()];first=True
    for n in range(8):
        data=[spectra(g) for g in level];print(n,len(level),'leaf flags',len({f for f,_ in data}),'bipartite probes cumulative',[len({tuple(v[:i]) for _,v in data}) for i in range(1,7)],flush=True)
        if first:
            for i,(f,v) in enumerate(data):
                match=next((j for j,(h,u) in enumerate(data[:i]) if f==h and u!=v),None)
                if match is not None:
                    j=match;print('leaf collision',level[i],level[j],v,data[j][1],flush=True);first=False;break
        if n<7:level=sorted({canonical(extend(g,s)) for g in level for s,_ in rows(g)[1]})
