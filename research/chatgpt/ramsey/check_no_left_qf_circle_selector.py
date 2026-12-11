"""A fixed seed circle on the QR axis selects the two ++- cuts."""
from sympy import sqrt,expand,simplify
from check_slant_hinges_free_cut import geom,k,X
from check_hinge_pivots import family
from check_no_left_top_signs import data


def lengths(p,g):
    P,Q,R,S,N=p
    def sq(a,b):return sum((x[0]-y[0])**2 for x,y in zip(a,b))
    # In these coordinates the directed QR axis points up for every 0<k<2.
    r=R[1][0]-Q[1][0]
    one=r**0
    assert R[0]==Q[0] and sq(S,N)==one and sq(Q,S)==5*one
    return r


def run():
    r=lengths(*geom(k)).as_expr();assert r==2-X
    # Circle center at QS/2 on ray QR; radius QS/2-SN>0.
    power=expand((r-sqrt(5)/2)**2-(sqrt(5)/2-1)**2)
    assert simplify(power-(X-1)*(X-3+sqrt(5)))==0
    counts={4:0,6:0,None:0}
    for (r,_),(_,t) in zip(family((0,1,2),tag=lengths),data(),strict=True):
        # In 0<r<2, r+1 is positive, so squaring introduces no extra root.
        one=r**0;on=(r-one)*((r+one)**2-5*one);hit=on==on-on
        quarter=4*r==one  # Quarter point of QA, where QA=SN.
        assert not (quarter and hit)
        proof=4 if quarter else 6 if hit else None
        tag=tuple(t[1,j] for j in (10,11,14))
        assert proof=={(1,2,2):4,(1,1,2):6}.get(tag)
        counts[proof]+=1
    assert counts=={4:1,6:2,None:13};print(counts)

if __name__=='__main__':run()
