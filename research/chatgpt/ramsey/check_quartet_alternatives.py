"""Two legal 23-prefixes. On each, two forbidden cliques suffice beyond
all two-anchor tests, and no single forbidden clique suffices. Direct
witness checks and signed implications only; no catalogue or SAT solver.
"""
from itertools import combinations
from check_three_edge_obstruction import base,matrix,legal,constraints


def host(double=False):
    rows=[(4,6,7,8,12,13),(4,5,7,8,9,10,11,15),(2,3,5,7,8,11),
          (1,2,4,10,11,12,16,17),(1,2,4,7,8,9,10,15,17),
          (1,2,3,5,7,10,12,14),(0,1,5,6,9,15,17,18,19,20),
          (0,1,2,4,5,6,8,9,11,12,20)]
    if double:
        rows=[(3,5,6,7,10,12,13),(1,2,4,6,7,11,12,14),(1,2,4,5,9,12,15),
              (1,2,4,5,7,8,9,10),(1,2,3,5,6,8,11,12,17,18),
              (0,2,3,5,8,9,10,11,12,15,16),(0,2,3,5,7,11,16,17),
              (0,1,7,8,9,10,11,12,17,21)]
    f=matrix(base()[0]);f[7,14]=False;f[12,14]=not double
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    return f


def check(double):
    from check_companion_side_growth import implications
    f=host(double);legal(f,23);u=23;V=range(u);E=[(i,u) for i in V]
    assert f[13,14] and not f[7,14] and f[12,14]==(not double)
    assert all(f[i,14] for i in (5,8,9,11))
    if double:
        trial={0,1,3,6,9,15,16,17,18,19};pivot=17
        hit=(19,1);miss=(13,16,18)
    else:
        trial={0,2,3,6,7,9,11,15,16,18,19};pivot=16
        hit=(7,15);miss=(13,17,20)
    assert not (f[13,pivot] or f[14,pivot]) and f[5,pivot] and f[9,pivot]
    # Two possible last rows, not simultaneous writes. The first-only
    # failures of the second trial are disjoint from the second-only
    # failures of the core trial. Both pass every two-anchor check.
    for row,size in [(set(range(13)),5),(trial,4)]:
        m={**f,**{e:e[0] in row for e in E}}
        bad=[q for cl,q in constraints(range(24),m)]
        assert bad and all(len(q)==size and q[-1]==u and q[1]>=15 for q in bad)
    # Derive the sign-dependent contacts without fixing a trial row.
    cs=[(cl,q) for cl,q in constraints(range(24),f) if q[1]<15]
    for b,forced in [(True,hit),(False,miss)]:
        known={(pivot,u):b}
        for i in forced:
            assert implications(cs,E,{**known,(i,u):not b}) is None
            known[i,u]=b
        q=sorted((pivot,)+forced)
        assert all(f[e]==b for e in combinations(q,2))
        print('12 hit',not double,'pivot',pivot,'sign',b,'clique',q+[u])

if __name__=='__main__':
    check(False);check(True)
