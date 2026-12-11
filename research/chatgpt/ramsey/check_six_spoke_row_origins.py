"""Are the six footprints already recorded on the spoke, up to a common frame?"""
from check_cross_route_return import initial_pair,two_arm_step,run
from itertools import combinations
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(13));g=[{j for j in V if j!=i and m[tuple(sorted((i,j)))]} for i in range(13)];old={v:frozenset(i for i in V if m[i,v]) for v in range(13,24)};new=[frozenset(i for i in V if r>>i&1) for r in (685,6930,7855,16717,44008,50707)]
def maps(ds,f):
    if not ds:yield f;return
    i=min(ds,key=lambda i:len(ds[i]));
    for j in ds[i]:yield from maps({k:{w for w in D if j!=w and ((i in g[k])==(j in g[w]))} for k,D in ds.items() if k!=i},{**f,i:j})
fs=list(maps({v:V for v in V},{}));img=lambda f,S:frozenset(f[i] for i in S)
for name,F in [('marked',[f for f in fs if img(f,range(5))==set(range(5)) and img(f,range(8))==set(range(8))]),('unmarked',fs)]:
    match=lambda f,r:[v for v,s in old.items() if img(f,s)==r];print(name,len(F),'row matches',[sorted({v for f in F for v in match(f,r)}) for r in new],'joint max',max(sum(bool(match(f,r)) for r in new) for f in F))
# Count compatible single footprints: [3,5] spoke has no first triangle;
# a proposed row must meet each second four to preserve [4,5].
needs=[set(q) for q in combinations(sorted(V),4) if all(j not in g[i] for i,j in combinations(q,2))];legal=[set(q) for k in range(14) for q in combinations(sorted(V),k) if all(set(q)&s for s in needs)]
print('second fours',len(needs),'eligible rows',len(legal),'by target sizes',[(k,sum(len(q)==k for q in legal)) for k in sorted(set(map(len,new)))]);assert all(r in legal for r in new)
# Give each missing row the strongest local context: retain the full 22 except
# its thirteen contacts to the spoke, even keeping contacts to the other five.
from ramsey_batch_links import wire_footprints
base=[{j for j in range(16) if j!=i and m[tuple(sorted((i,j)))]} for i in range(16)];rows=[{i for i in range(16) if r>>i&1} for r in (685,6930,7855,16717,44008,50707)];h,_=wire_footprints(base,rows,(4,5))
for v in range(16,22):
    U=set(range(22))-{v};req={}
    for k,b in ((3,True),(4,False)):
        fixed_opposite=(U-h[v] if b else h[v])-V
        req[b]=set(frozenset(q)&V for q in combinations(sorted(U-fixed_opposite),k) if all((j in h[i])==b for i,j in combinations(q,2)))
    pool=[r for r in legal if all(not t<=r for t in req[True]) and all(r&t for t in req[False])];assert h[v]&V in pool
    print('role',v,'completions',len(pool),'forced first',sorted(set.intersection(*pool)),'forced second',sorted(V-set.union(*pool)))
