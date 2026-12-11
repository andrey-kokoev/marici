"""Check fixed low-contact restorations of K6 minus the matching 03,15,24."""
from itertools import combinations

V=range(6)
E=set(combinations(V,2))- {(0,3),(1,5),(2,4)}

def verify(hubs,outs):
    masks=sorted(E); c=18
    edges={(i,6+j) for i in V for j,p in enumerate(masks) if i not in p}
    edges.update((i,c) for i in hubs)
    edges.update((6+masks.index(p),c) for p in outs)
    adj=[set() for _ in range(19)]
    for i,j in edges:adj[i].add(j);adj[j].add(i)
    assert all(not adj[i]&adj[j] for i,j in edges)
    assert min(map(len,adj))>=3 and len(set(map(frozenset,adj)))==19
    seen={0}
    for _ in adj:seen|=set.union(*(adj[i] for i in seen))
    assert len(seen)==19
    # Match seven distinct outsiders to six hubs plus c, certifying alpha <= 12.
    used=set()
    for i in [c,*V]:
        used.add(min((adj[i]&set(range(6,18)))-used))
    assert len(used)==7

moves=[]
for p in E:moves.append((frozenset(p),frozenset([p])))
for p,q in combinations(E,2):
    if set(p)&set(q):moves.append((frozenset(set(p)&set(q)),frozenset([p,q])))
for h,o in moves:verify(h,o)
for j in range(6):
    r=lambda i:(j-i)%6
    if {tuple(sorted(map(r,p))) for p in E} != E:continue
    fixed=[(h,o) for h,o in moves if {r(i) for i in h}==h and {tuple(sorted(map(r,p))) for p in o}==o]
    print(j,[sum(len(o)==s for h,o in fixed) for s in (1,2)])
    if j==0:print(sorted((sorted(h),sorted(o)) for h,o in fixed))
