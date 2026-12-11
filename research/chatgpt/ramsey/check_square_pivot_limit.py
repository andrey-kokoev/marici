"""Test whether the ninth-link switch must cover an edge of the exterior square."""
from itertools import combinations
from check_quartet_alternatives import base,matrix,legal,constraints


def example():
    f=matrix(base()[0]);f[7,14]=False
    rows=[(3,5,6,7,9,11,13),(1,2,4,5,8,9,12),(1,2,3,5,6,7,8,10,11,16),
          (0,2,5,6,7,10,11,12,16),(0,2,3,7,8,9,11,18),
          (0,2,3,6,9,10,12,15,16),(0,1,4,10,11,12,15,18,20),
          (0,1,4,6,7,8,12,17,19)]
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    return f


def check():
    from check_trace_switches import switches,traces,forced
    f=example();legal(f,23);u=23
    assert f[12,14] and not f[7,14] and all(f[i,14] for i in (5,8,9,11))
    tail=set(range(15,23));neutral={j for j in tail if not f[13,j] and not f[14,j]}
    cover={j for j in neutral if any(f[i,j] for i in (5,8)) and any(f[i,j] for i in (9,11))}
    assert cover=={16,17,18,19}
    # Both rows miss the whole cover, but no forbidden clique fails for
    # both. Thus the miss side of ANY cover-vertex test lacks a fixed clique.
    trial={7,8,9,10,11,12,15,20,21};core=set(range(13))
    for r,k in [(core,5),(trial,4)]:
        assert not r&cover
        bad=[q for cl,q in constraints(range(24),{**f,**{(i,u):i in r for i in range(u)}})]
        assert bad and all(len(q)==k and q[-1]==u and q[1]>=15 for q in bad)
    ds=list(traces(f));assert forced(ds)[1]&tail==cover|{22}
    S={15,20,21}
    for v in S:
        assert S<=forced(ds,(v,True))[0] and S<=forced(ds,(v,False))[1]
    possible=switches(f);assert set(possible)==S
    assert (10,20,21) in possible[20][0] and (13,17,18,20) in possible[20][1]
    print('Possible late hit sets: empty or',sorted(S),'; switches:',sorted(possible))

if __name__=='__main__':check()
