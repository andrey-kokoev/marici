"""One 2+2 prefix with disjoint first-four failures."""
from check_three_necessary import base,matrix,constraints,combinations,legal


def host():
    f=matrix(base()[0]);f[7,14]=False
    rows=[(0,3,5,7,10,12,14),(0,1,3,6,7,9,14),(4,7,8,9,10,12,13,16),
          (1,3,5,6,7,8,11,13,17),(1,2,6,7,8,9,10,16,18),
          (0,2,5,6,10,11,12,15,17),(0,2,3,4,5,6,7,8,10,11),
          (0,1,4,5,8,9,12,15,18,21)]
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    return f

TRIALS=[(1,2,3,4,9,11,12,16,19,20),(1,2,3,4,8,11,12,15,19,20),tuple(range(13))]


def check():
    from check_companion_side_growth import implications
    u=23;E=[(i,u) for i in range(u)]
    for b in (False,True):
        f=host();f[9,20]=b;legal(f,23)
        assert not f[7,14] and f[12,14]
        assert [j for j in range(15,23) if f[14,j]]==[15,16]
        assert [j for j in range(15,23) if f[13,j]]==[17,18]
        bad=[]
        for r in TRIALS:
            fail={q for cl,q in constraints(range(24),{**f,**{e:e[0] in r for e in E}})}
            assert all(q[-1]==u and q[1]>=15 for q in fail);bad.append(fail)
        assert bad[0]=={(1,16,19,u),(9,16,19,u)} and bad[1]=={(12,15,20,u)}
        assert bad[2] and all(len(q)==5 for q in bad[2]) and (13,15,16,21,u) in bad[2]
        # A forced miss must be missed by all three displayed trials.
        pool=set(range(u)).difference(*TRIALS)
        assert pool=={13,14,17,18,21,22}
        for q in combinations(sorted(pool),3):
            if any(f[e] for e in combinations(q,2)):continue
            assert sum(all(i!=j and not f[tuple(sorted((i,j)))] for j in q) for i in range(u))<=2
        # Only the starting tests, not the presence of either trial row,
        # force x to miss p and 21. To avoid the second five it must hit
        # 15 or 16. Each choice now completes its own first triangle.
        C=[c for c in constraints(range(24),f) if c[1][1]<15];known={}
        for i in (13,21):
            assert implications(C,E,{**known,(i,u):True}) is None
            known[i,u]=False
        for j,ends in [(15,(12,20)),(16,(1,19))]:
            for k in ends:assert implications(C,E,{**known,(j,u):True,(k,u):False}) is None
        print('9--20',b,'failure counts',list(map(len,bad)),'two first tests and one second test suffice.')

if __name__=='__main__':check()
