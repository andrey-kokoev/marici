"""Read the signs from the original control. No catalogue or SAT solver.
The transport lemma uses only vertices 0..16. The trial at 24 is a
counterexample to two named tests, not a legal order-24 extension.
"""
from itertools import combinations
from check_double_cap_neutrals import base,matrix,double_rows,y_frame,legal,constraints

FIVES=[(6,17,19,20,23),(13,17,19,20,23)]
SQUARE={5,8,9,11}


def recorded():
    f=matrix(base()[0]);f[7,14]=f[12,14]=False
    for j,row in enumerate(double_rows(),15):f.update({(i,j):i in row for i in range(j)})
    assert constraints(range(24),f)==[([],q) for q in FIVES]
    # Each pair in the shared four must miss, given these old hits:
    for (u,v),(a,b) in zip(combinations((17,19,20,23),2),
                           [(7,10),(5,7),(2,10),(2,4),(8,9),(8,11)]):
        assert f[a,b] and all(f[i,j] for i in (a,b) for j in (u,v))
    return f


def transport():
    # No row from 17 onwards, and no unfixed old trace of 15 or 16.
    f={e:b for e,b in y_frame().items() if e[1]<17};f[12,14]=True
    steps=[((3,16),(3,11,14,16)),((4,15),(4,9,14,15)),
           ((11,15),(11,14,15,16)),((4,16),(3,4,5,8,16)),
           ((12,16),(4,12,14,16)),((10,16),(3,5,10,12,16)),
           ((10,15),(10,14,15,16)),((6,15),(4,6,10,11,15)),
           ((12,15),(6,12,14,15))]
    for e,q in steps:
        bad=(len(q)==4);edges=set(combinations(q,2))
        assert e in edges and e not in f and all(f[h]==bad for h in edges-{e})
        f[e]=not bad
    assert not f[5,12]
    common=[i for i in range(17) if i not in (5,12) and all(
        f.get(tuple(sorted((i,j)))) is False for j in (5,12))]
    assert common==[0,1,2,3,10,13,15,16]
    # R(3,4)=9: this common-miss set can contain neither a first four
    # nor a second triple. A ninth common miss is impossible.
    print('Eight common misses of 5 and 12:',common)


def escape():
    f=recorded();assert not f[5,19] and not f[12,19]
    # Changes below are relative to the original double-miss matrix.
    g={**f,(12,14):True,(12,16):False,(12,19):True,(4,23):True,
       (10,23):False,(17,23):True,(18,23):False,(22,23):False}
    assert all(g[e]==v for e,v in f.items() if SQUARE.intersection(e))
    assert all(g[i,j]==f[i,j] for i in (13,14) for j in range(15,24))
    assert all(g[e]==f[e] for e in combinations((19,20,23),2))
    legal({e:v for e,v in g.items() if e[1]<23},23)
    bad=[q for cl,q in constraints(range(24),g)]
    assert g[17,23] and not set(bad).intersection(FIVES)
    assert bad and all(len(q)==5 and q[-1]==23 and sum(i>=18 for i in q)>=3 for q in bad)
    print('17 meets 23. Both named fives pass;',len(bad),'other second fives fail.')

if __name__=='__main__':
    transport();escape()
