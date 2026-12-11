"""Fill the existing 11 neighbors of 14 to a legal 13. First work inside
the neighborhood, then enumerate every lift of each pair to the marked 16."""
from itertools import combinations as K,combinations_with_replacement as KR
from collections import Counter
from check_cross_route_return import initial_pair,two_arm_step,run
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(16));sp=set(range(13));N={v for v in V-{14} if m[tuple(sorted((v,14)))]};mask=lambda s:sum(1<<v for v in s)
def cl(W,k,c):return [mask(q) for q in K(sorted(W),k) if all(m[e]==c for e in K(q,2))]
def rows(W,k,j):
    pos=cl(W,k-1,True);neg=cl(W,j-1,False)
    for l in range(len(W)+1):
        for q in K(sorted(W),l):
            r=mask(q)
            if all(r&t!=t for t in pos) and all(r&t for t in neg):yield r

def pairs(W,k,j,L):
    pos=cl(W,k-2,True);neg=cl(W,j-2,False)
    for a,b in KR(sorted(L),2):
        if all(a&b&t!=t for t in pos):yield a,b,True
        if all((a|b)&t for t in neg):yield a,b,False

def show(r):return [v for v in sorted(V) if r>>v&1]
local=list(pairs(N,3,5,list(rows(N,3,5))));print('old neighbors',sorted(N),'local pair completions',[(show(a),show(b),c) for a,b,c in local]);L=[r for r in rows(V,4,5) if r>>14&1];out=list(pairs(V,4,5,L));print('legal single rows meeting 14',len(L),'unordered full pairs',len(out));print('on the spoke',len(set((tuple(sorted((a&mask(sp),b&mask(sp)))),c) for a,b,c in out)));print('stars',Counter(any((r&mask(sp)) in {mask({u}|{v for v in sp if v!=u and m[tuple(sorted((u,v)))]}) for u in sp} for r in (a,b)) for a,b,c in out));
for a,b,c in out[:12]:print('lift',show(a),show(b),c)
