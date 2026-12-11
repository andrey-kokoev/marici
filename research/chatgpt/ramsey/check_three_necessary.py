"""A legal 23 with one hit at y and two at p. Witness rows for 23
are alternatives on one host; do not join them to one another."""
from itertools import combinations
from check_double_cap_neutrals import matrix,base,legal,constraints


def host():
    f=matrix(base()[0]);f[7,14]=False
    rows=[(1,2,4,6,7,10,11,14),(3,6,7,8,10,12,13),(0,4,5,7,8,9,11,13,16),
          (1,2,3,4,5,9,12,16),(1,2,3,4,5,7,8,10,12),(0,2,5,6,11,12,18,19),
          (0,2,3,7,11,15,17,20),(0,1,3,5,6,8,9,11,16,19)]
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    return f


TRIALS=[(0,1,2,6,7,8,9,10,11,12,18,21),
        (0,1,2,3,4,7,8,9,10,11,12,20),
        (0,1,2,7,8,9,10,12,18,20,21)]


def force_spine(f):
    # Do not read any link between the eight late vertices. Test x on the
    # old 15, then test its link to each of six late vertices separately.
    from check_guard_row_pairs import masks,row_masks
    V=range(15);g=[{j for j in V if i!=j and f[tuple(sorted((i,j)))]} for i in V]
    edges=masks(g,2,True);triples=masks(g,3,False)
    ns={j:sum(1<<i for i in V if f[i,j]) for j in (15,16,17,19,21,22)}
    survivors=0
    for r in row_masks(g):
        miss={j for j,n in ns.items() if any((r&n&q)==q for q in edges)}
        hit={j for j,n in ns.items() if any(not ((r|n)&q) for q in triples)}
        if miss&hit:continue
        survivors+=1;assert not (r>>14&1) and {17,22}<=miss
    assert survivors==962


def check():
    f=host();legal(f,23);u=23;E=[(i,u) for i in range(u)]
    assert not f[7,14] and f[12,14] and all(f[i,14] for i in (5,8,9,11))
    assert [j for j in range(15,23) if f[14,j]]==[15]
    assert [j for j in range(15,23) if f[13,j]]==[16,17]
    bad=[]
    for r,k in zip(TRIALS,(5,5,4)):
        m={**f,**{e:e[0] in r for e in E}}
        failures={q for cl,q in constraints(range(24),m)}
        assert failures and all(len(q)==k and q[-1]==u and q[1]>=15 for q in failures)
        bad.append(failures)
    assert all(a.isdisjoint(b) for a,b in combinations(bad,2))
    # The missed triple has three common misses. The test with 2 is
    # already in the starting set (2 and y are old), so only the tests
    # with 18 and 20, and the first four, need to be added.
    force_spine(f)
    spine=(14,17,22);triangle=(2,18,20)
    common=[i for i in range(u) if i not in spine and all(not f[tuple(sorted((i,j)))] for j in spine)]
    assert common==list(triangle) and all(f[e] for e in combinations(triangle,2))
    tests=[tuple(sorted((*spine,i,u))) for i in (20,18)]+[(*triangle,u)]
    assert all(t in bs for t,bs in zip(tests,bad))
    assert all(not f[e] for e in combinations(spine,2))
    cs=[c for c in constraints(range(24),f) if c[1][1]<15]
    assert any(w==tuple(sorted((2,*spine,u))) for cl,w in cs)
    print('Disjoint failure counts:',[len(bs) for bs in bad]);print('Three sufficient tests:',tests)

if __name__=='__main__':check()
