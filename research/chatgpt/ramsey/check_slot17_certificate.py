"""Verify a fixed implication certificate. No SAT solver or candidate rows."""
from itertools import combinations
from check_frontier_pivot_saturation import prefix,frontier_row


def verify():
    g=prefix(17);row,_=frontier_row(g,set(range(5)),set(range(8)),(4,4),(4,5));g.append(row)
    for i in row:g[i].add(19)
    # A positive clause requires a red link to at least one listed old vertex.
    def clause(q,red,extra=()):
        assert all((j in g[i])!=red for i,j in combinations(q,2))
        assert len(q)+len(extra)==(4 if red else 3)
        return set(q),red
    def infer(q,red,v,R,B,extra=()):
        if extra:assert red and all(i in Sblue for i in q) and extra==('S',)
        C,_=clause(q,red,extra);assert v in C and C-{v}<=(B if red else R)
        (R if red else B).add(v)
    R={18,19};B={17};infer((3,18,19),False,3,R,B)
    for v in (5,6):
        # Missing v would require 1 and 4, forbidden together with 18.
        for u in (1,4):clause((3,17,u,v),True)
        clause((1,4,18),False);R.add(v)
    for q,red,v in [((5,6,8),False,8),((3,4,8,17),True,4),((1,4,18),False,1),((5,7,19),False,7),((1,2,7,17),True,2),((2,4,10),False,10),((5,12,19),False,12),((2,4,15),False,15),((5,6,14),False,14)]:infer(q,red,v,R,B)
    Sblue=B;R={18,19};B=set();infer((3,18,19),False,3,R,B)
    # For either other slot T, suppose 17 blue.
    r=R.copy();b=B|{17}
    for v in (1,8):infer((v,3,17),True,v,r,b,('S',))
    for q,red,v in [((0,1,8),False,0),((1,8,9),False,9),((1,4,18),False,4),((0,2,9,17),True,2),((3,4,6,17),True,6)]:infer(q,red,v,r,b)
    assert clause((2,6,8),False)[0]<=r;R.add(17)
    # If T takes 14 red, T must miss all of a blue triple missed by S.
    for v in (10,12,15):infer((v,14,17),False,v,R|{14},B)
    assert clause((10,12,15),True,('S',))[0]<=B&Sblue
    # Thus S and both other slots miss 3 and 14. All five links classes agree.
    assert {3,14}<=Sblue and 14 not in g[3]

if __name__=='__main__':verify();print('Every reserved slot requires first-class contact 17.')
