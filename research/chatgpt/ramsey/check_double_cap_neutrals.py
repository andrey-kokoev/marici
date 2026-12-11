"""Upper bound with three hits at y. Leave y--12 free. Also check the
stronger pair obstruction when both interiors are missed and two hit p.
No part of this audit is a construction rule."""
from itertools import combinations
from check_missed_interior_caps import base,matrix,legal
from check_companion_side_growth import constraints


def y_frame():
    h,p=base();f=matrix(h);f[7,14]=False;del f[12,14]
    for j in (15,16,17):f[14,j]=True;f[p,j]=False
    for j in (15,16):f[5,j]=f[8,j]=False
    f[9,15]=f[11,16]=f[15,16]=True
    f[9,17]=f[11,17]=False;f[7,17]=f[12,17]=True
    return f


def double_frame():
    f=y_frame();p=13;f[12,14]=False
    for j in (18,19):
        f[0,j]=j==18;f[1,j]=j==19
        f[2,j]=f[14,j]=False;f[p,j]=f[7,j]=f[12,j]=True
    f[18,19]=False
    return f


def obstruction(pair_only):
    from check_preparation_rigidity import certified_unsat,lex_rows
    V=range(24)
    if pair_only:
        f=double_frame();cut=20
        f.update({(i,j):False for i in (13,14) for j in V[cut:]})
    else:
        f=y_frame();cut=18
    ids={e:k+1 for k,e in enumerate(e for e in combinations(V,2) if e not in f)}
    cs=[]
    for clause,q in constraints(V,f):
        later=sum(i>=cut for i in q)
        if later>(2 if pair_only else len(q)-2):continue
        cs.append([(1 if v else -1)*ids[e] for e,v in clause])
    if not pair_only:
        cs.extend([[-ids[14,j]] for j in V[cut:]])
        lex_rows(cs,ids,cut,24,len(ids))  # only name the six interchangeable rows
    return certified_unsat(cs)


def double_rows():
    return [(0,2,3,6,7,9,14),(0,1,4,7,10,11,12,14,15),(1,2,3,5,7,10,12,14),
            (3,4,5,6,7,9,10,11,12,13),(1,2,4,7,8,9,10,15),(0,2,3,4,5,7,8,11,16),
            (0,1,4,5,6,8,9,12,17,20),(0,1,2,5,6,11,12,17,19),
            (2,8,9,10,11,12,15,16,18,22)]


def controls():
    single=[(0,2,3,6,9,14),(1,2,4,10,11,14,15),(0,1,3,5,7,10,12,14),
            (2,3,4,5,7,8,9,11,12),(1,3,5,6,7,8,11,13,15),
            (1,2,4,8,9,12,15,17,19),(0,4,5,7,8,9,10,13,16),(0,2,5,6,8,11,12,16,17,21)]
    for hit,rows in [(True,single),(False,double_rows())]:
        m=matrix(base()[0]);m[7,14]=False;m[12,14]=hit
        for j,r in enumerate(rows,15):m.update({(i,j):i in r for i in range(j)})
        assert all(m[e]==v for e,v in y_frame().items())
        assert [j for j in range(15,15+len(rows)) if m[14,j]]==[15,16,17]
        legal({e:v for e,v in m.items() if e[1]<23},23)
        if not hit:
            # The ninth row passes every first-four test and every test
            # using at most two of 18..23. Only two second fives fail.
            assert constraints(range(24),m)==[([], (6,17,19,20,23)),([], (13,17,19,20,23))]


if __name__=='__main__':
    controls()
    for pairs in (False,True):print('pair only',pairs,'checked RUP additions',obstruction(pairs))
