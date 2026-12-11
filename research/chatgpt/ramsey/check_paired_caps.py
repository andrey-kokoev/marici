"""Joint equality at p and y when only 7 is missed. Vertices 15..17
meet y, vertices 18..20 meet p. Name each triple by its forced role."""
from itertools import combinations
from check_missed_interior_caps import base, matrix, legal
from check_companion_side_growth import constraints, reduce_units, implications


def frame():
    h,p=base();f=matrix(h);f[7,14]=False
    # The diagonal count names 15,16 by the B end they hit. Vertex 17
    # misses B, so it hits 7 and 12. It hits A, but 8--y is already full.
    for j in (15,16,17):f[14,j]=True
    for j in (15,16):f[5,j]=f[8,j]=False
    f[9,15]=f[11,16]=f[15,16]=True
    f[9,17]=f[11,17]=False;f[5,17]=f[7,17]=f[12,17]=True
    z,_=reduce_units(constraints(range(18),f),{});assert z is not None
    f.update(z)
    for j,S in [(15,{3,6,9}),(16,{4,10,11}),(17,{3,5,10,12})]:
        assert all(f.get((i,j))==(i in S) for i in h[14]-{7})
    # Name 18,19 by the seed end they hit; 20 misses both ends.
    for j,S in [(18,{0,7}),(19,{1,7}),(20,{7})]:
        f.update({(i,j):i in S for i in (0,1,7)});f[p,j]=True;f[2,j]=f[14,j]=False
    f[18,19]=False;f[18,20]=f[19,20]=True
    return f


def check():
    f=frame();u=21;f[13,u]=f[14,u]=False
    cs=constraints(range(u+1),f)
    edges=[e for e in combinations(range(u+1),2) if e not in f]
    known={}
    for i,val in [(18,False),(19,False),(2,True),(6,True)]:
        known=implications(cs,edges,known);assert known is not None
        assert implications(cs,edges,{**known,(i,u):not val}) is None
        known[i,u]=val
    # Repeat the implication for ANY further vertex. A first link between
    # two of them completes a four on 2--6; a miss completes a second five.
    assert f[2,6] and all(not f[e] for e in combinations((14,18,19),2))
    # One neutral vertex does fit; check all cliques, not just its row.
    rows=[(0,2,3,6,9,14),(0,1,4,10,11,14,15),(0,2,3,5,7,10,12,14),
          (0,4,5,7,8,9,11,13,16),(1,3,5,7,8,9,11,13,15),
          (6,7,8,10,12,13,15,18,19),(1,2,5,6,8,9,10,11)]
    m=matrix(base()[0]);m[7,14]=False
    for j,r in enumerate(rows,15):m.update({(i,j):i in r for i in range(j)})
    legal(m,22);assert all(m[e]==b for e,b in f.items())
    print('Joint 3+3: a further vertex hits 2,6 and misses 14,18,19. Exact order 22.')

if __name__=='__main__':check()
