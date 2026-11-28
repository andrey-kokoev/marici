"""Independent witness for each fate of two old branch supports when one marked site returns."""
from r36_patch_transfer import graphs,combinations
G=next(graphs());V=range(2,17)
def ind(t):return all(not (G[i]>>j&1) for i,j in combinations(t,2))
old=[frozenset(t) for k in range(6) for t in combinations(V,k) if ind(t) and all(set(t)&set(q) for q in combinations(V,5) if ind(q))];print('old',list(map(sorted,old)))
for x in (0,1):
 N={v for v in V if G[x]>>v&1};print('restore',x,'red sites',sorted(N))
 for S in old:
    free=set(V)-N-S
    quartets=[q for q in combinations(sorted(free),4) if ind(q)]
    common=S&N
    print('old support',sorted(S),'red blockers',sorted(common),'blue blockers',len(quartets),quartets[:1]);
    for b in (0,1):
        T=S|({x} if b else set());W=(*V,x);actual=ind(T) and all(set(q)&T for q in combinations(W,5) if ind(q));assert actual==(not common if b else not quartets)
