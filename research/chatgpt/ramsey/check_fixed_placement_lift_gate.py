"""Test the universal fixed-placement lift on the actual first signed move.
Exact affine chart in R^3. Store coordinates (x,y,z/sqrt(35)) so the metric
has rational diagonal (1,1,35). Nothing in the signed seed fixes a metric chart.
"""
from fractions import Fraction as Q
from itertools import combinations
from check_local_square_double_return_36 import forward, certify


def audit():
    # Cycle a,h,n,b,w; w is the midpoint of a,b.
    p=[(1,0,0),(Q(2,5),Q(4,5),0),(-Q(3,10),Q(2,5),Q(1,10)),(-1,0,0),(0,0,0)]
    def sq(u,v):return sum(c*(x-y)**2 for c,x,y in zip((1,1,35),u,v))
    g={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for u,v in combinations(g,2):
        assert sq(p[u],p[v])>0 and (sq(p[u],p[v])==1)==(v in g[u])
    new,tag=forward(g,(0,1),None);certify(g,new,4)
    a,b,w=0,3,4
    old_common=g[a]&g[b];fresh=(new[a]&new[b])-g.keys()
    assert old_common=={w} and len(fresh)==1 and tag not in fresh
    assert sq(p[a],p[b])==4 and all(x+y==2*z for x,y,z in zip(p[a],p[b],p[w]))
    # For any common unit witness X the midpoint identity gives
    # |X-w|² = (|X-a|²+|X-b|²)/2 - |a-b|²/4 = 0. No fresh point exists.
    print('All ten old signs match. Legal first move requires a second common neighbour. The two unit spheres meet only at occupied w.')

if __name__=='__main__':audit()
