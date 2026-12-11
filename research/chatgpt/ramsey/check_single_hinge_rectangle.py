"""Construct both completions for any single mirror. No SAT or stored models.
Check only rectangles between the two open three-vertex paths: each copy
is a pentagon with no uniform triangle. See PGA_SINGLE_HINGE_RECTANGLE.md.
"""
from itertools import combinations
from check_hinge_pivots import family


def audit():
    for h,a in ((0,4),(1,4),(2,1),(3,1)):
        rows=family((h,))
        for row,n,idx in rows:
            edges=list(combinations(range(n),2)); pivot=idx[a,a,h]
            assert pivot is not None and not row[pivot]
            signs=[v or 2 for v in row]
            if h==1:
                boost=idx[1,1,h] # Q and its image
                assert row[boost] in (0,1);signs[boost]=1
            def at(x,y):return signs[edges.index(tuple(sorted((x,y))))]
            axis={(h+1)%5,(h+2)%5}; inside=set(range(5))-axis
            outside=set(range(5,n)); copy=outside|axis
            assert len(outside)==3
            for c in (1,2):
                signs[pivot]=c
                for pent in (range(5),copy):
                    assert all(len({at(x,y) for x,y in combinations(tri,2)})==2 for tri in combinations(pent,3))
                for i,j in combinations(inside,2):
                    for k,l in combinations(outside,2):
                        assert len({at(x,y) for x,y in combinations((i,j,k,l),2)})==2
        print('hinge',h,'checked',len(rows),'cases')

if __name__=='__main__':audit()
