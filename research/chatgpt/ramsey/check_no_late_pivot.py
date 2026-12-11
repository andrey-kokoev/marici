"""Direct order-23 witness where no late link is a pivot."""
from itertools import combinations
from check_double_cap_neutrals import base,matrix,legal,constraints,y_frame


def host():
    f=matrix(base()[0]);f[7,14]=False
    rows=[(0,2,3,6,7,9,14),(0,1,4,10,11,14,15),(1,2,3,5,7,10,12,14),
          (3,4,6,7,8,11,12,13),(4,5,6,7,9,10,11,15,16,18),
          (2,3,5,6,8,11,16),(1,2,4,5,7,8,9,10,15,18,20),
          (0,2,4,5,8,9,12,16,17,20)]
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    return f


def check():
    from check_companion_side_growth import implications
    f=host();legal(f,23);assert f[12,14] and not f[7,14]
    assert all(f[e]==v for e,v in y_frame().items())
    assert [j for j in range(15,23) if f[13,j]]==[18]
    u=23;E=[(i,u) for i in range(u)]
    rows=[{0,1,3,4,5,6,8,9,11,12,17},{0,1,2,3,6,8,9,10,11,12,19}]
    failures=[]
    for r in rows:
        m={**f,**{e:e[0] in r for e in E}};bad={w for cl,w in constraints(range(24),m)}
        assert bad and all(len(w)==5 and w[-1]==u and w[1]>=15 for w in bad)
        failures.append(bad)
    assert failures[0].isdisjoint(failures[1])
    # For any pivot: if either row hits it, that row passes every first-four
    # test. If both rows miss it, they have no common second-five failure.
    # Nevertheless one of these two second quartets must be missed.
    q=(13,15,17,20);s=(14,19,21,22)
    assert all(not f[e] for w in (q,s) for e in combinations(w,2))
    cs=[(cl,w) for cl,w in constraints(range(24),f) if w[1]<15]
    known={}
    for i in (13,14,15,20,21,22):
        assert implications(cs,E,{**known,(i,u):True}) is None
        known[i,u]=False
    # A hit at 17 requires a hit at 4; a hit at 19 requires a miss at 4.
    for i,b in [(17,False),(19,True)]:
        assert implications(cs,E,{(i,u):True,(4,u):b}) is None
    print('No single clique or opposite-class pivot. Missed quartet:',q,'or',s)

if __name__=='__main__':check()
