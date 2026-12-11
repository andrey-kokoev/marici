"""Read prospective exterior copy ends from batch A, before adding vertex 17."""
from check_batch_a_next_rows import g,p,H,N,V,legal,cs,mask,preserves_pairs
from check_cone_transversal import cones
from check_pivot_preparation import marks,prepare
from itertools import combinations
rims=cones(g,p);classes={frozenset(g[i]&N) for i in N}
for u in sorted(H):
    base=tuple(sorted(g[u]&H));rim=rims.get(base)
    if rim is None or {frozenset(g[i]&N) for i in rim}!=classes:continue
    # Miss pivot, meet u and its two exterior contacts only on the exterior.
    old=H|{p};contact=mask({u,*base});rows=[r for r in range(1<<17) if r&mask(old)==contact and all((r&t!=t if b else r&t!=0) for t,b in cs)]
    print('end/base',u,base,'legal',len(rows),'preserve pairs',sum(map(preserves_pairs,rows)),'catalogue',sorted(set(rows)&legal))
for r in sorted(legal):
    h=[s.copy() for s in g]+[{v for v in V if r>>v&1}];
    for v in h[-1]:h[v].add(17)
    found=list(marks(h))
    if not found:continue
    print('recognized',r,found)
    m,=found;free=set(range(18))-m.meet-m.miss;good=[]
    for j in range(len(free)+1):
        for add in combinations(sorted(free),j):
            row=m.meet|set(add)
            if all(not all((b in h[a])==c for a,b in combinations(q,2)) for k,c,s in [(3,True,row),(4,False,set(range(18))-row)] for q in combinations(s,k)):good.append(add)
    print('legal rows with marked contacts; optional adds',good)
    try:prepare(h)
    except AssertionError:print('prepare rejected its completed row')
