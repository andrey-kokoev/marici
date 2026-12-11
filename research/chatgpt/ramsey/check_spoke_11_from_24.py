"""Recover the seven misses on the shared footprint without assuming column
11. Query only the first-row budget. For the future row use local clauses,
unit propagation, and at most one split per proposed contact."""
from itertools import combinations
from check_release_shadow_triangles import rowsolver,run

g=run((3,5),False);F=set.intersection(*g[24:]);V=set(range(28))
s,v=rowsolver(g,F,6)
with s:
    base=[-v[12]]
    assert s.solve(assumptions=base)
    core={i for i in F if not s.solve(assumptions=base+[-v[i]])}
    assert not s.solve(assumptions=base+[-v[24]])
    assert all(not s.solve(assumptions=base+[v[i]]) for i in (25,26,27))
def cliques(A,k,first):
    return [set(q) for q in combinations(sorted(A),k) if all((j in g[i])==first for i,j in combinations(q,2))]
# Z meets 24; XZ is first. No old first triangle in Z on F, no
# old second four missed by Z, no first pair met by Z on core.
forbidden_first=cliques(F,3,True)+cliques(core,2,True)
forbidden_second=cliques(F,4,False)
def clash(p,n):
    while True:
        old=len(p)+len(n)
        for group,meet,miss in ((forbidden_first,p,n),(forbidden_second,n,p)):
            for q in group:
                if q&miss:continue
                rem=q-meet
                if not rem:return True
                if len(rem)==1:miss.update(rem)
        if len(p)+len(n)==old:return False
print('first-row common contacts on F',sorted(core));known=set()
for i in (1,0,3,2,5,8,10):
    p={i};n=known.copy()
    if clash(p,n):print('reject',i,'by forced contacts')
    else:
        assert 21 not in p|n and clash(p|{21},n.copy()) and clash(p.copy(),n|{21});print('reject',i,'by both signs at 21')
    known.add(i)
# Check sharpness of these local deductions: one complete assignment on F
# that meets all remaining vertices. Only now identify the old column.
assert not clash(F-known,known.copy());print('matching columns',[u for u in V if F-g[u]==known]);assert [u for u in sorted(V) if F-g[u]==known]==[11]
