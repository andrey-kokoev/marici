"""Verify the shared two-carry signature and the top-degree imbalance.
No cover rows needed. For the upper pin class one labeled profile suffices.
"""
from collections import Counter
from fractions import Fraction
from math import comb,factorial,prod
from ramsey_cover_union_mobius import independent_masks
from ramsey_two_carry_witness import profiles


def signature(graph,p,neighborhoods):
    assert len(neighborhoods)==len(graph)
    assert all(not (neighborhoods[i]&s) for j,s in enumerate(neighborhoods)
               for i in range(j) if graph[j]>>i&1)
    hits=[]
    for t in independent_masks(graph):
        union=0
        for i,s in enumerate(neighborhoods):
            if t>>i&1:union|=s
        assert union.bit_length()<=p
        hits.append(union.bit_count())
    return sorted(hits)


def mask(*labels):return sum(1<<(v-1) for v in labels)


def main():
    # Vertex order u,A,v,C,D (edge u-A, path C-v-D).
    X=(2,1,24,4,4)
    Y=(56,56,56,7,7,7)
    x=[mask(1),mask(3,4,15),mask(2),mask(5,6,7,14,15),mask(8,9,10,11,12,13,14,15)]
    y=[mask(1),mask(2,3),mask(4,5,6,7),mask(8),mask(*range(9,17)),mask(*range(11,21))]
    hits=signature(X,20,x)
    assert hits==signature(Y,20,y)==[0,1,1,*range(2,14)]
    exps=sorted(20-r for r in hits);a=sum(1<<e for e in exps);assert a==2621312 and a.bit_count()==13
    # All lower profiles on X hit every vertex (each has >=2 nonneighbors).
    # Splitting the top digit twice is then forced, hence this is their ONLY
    # exponent multiset. Count them on ONE fixed labeling for both weights.
    ts=independent_masks(X);ways=Counter();active_weights=Counter()
    for c in profiles(ts,exps):
        used=20-c.get(0,0)
        active_weights[used]+=factorial(used)//prod(factorial(v) for s,v in c.items() if s)
        ways['profiles']+=1;ways['weight']+=factorial(20)//prod(factorial(v) for v in c.values())
    assert ways=={'profiles':16,'weight':65703372134400}
    assert active_weights=={15:4237833600} and active_weights[15]*comb(20,15)==ways['weight']
    high={26:1,25:1,24:2,17:1,10:1,9:1,6:1,5:1,16:3,8:3,4:1,2:1,1:1,0:3}
    assert set(high)<=set(ts) and sum(high.values())==21
    assert sum(2**sum(n for x,n in high.items() if not x&t) for t in ts)==a
    w=factorial(21)//prod(factorial(v) for v in high.values())
    assert w==118266069841920000 and w>15*21*ways['weight']
    # The uniform 15-used-pin bound is proved in the note. Thus the lower
    # list at 20 already contains every core that can occur anywhere later.
    upper_core=w//comb(21,18)
    assert upper_core*comb(21,18)==w
    # After canceling binom(p+1,18) against (p+1)*binom(p,15), only
    # (p-15)*(p-16) remains in the denominator. Check the exact constant.
    assert Fraction(15*18*17*16*active_weights[15],upper_core)==Fraction(7,2)
    print('Ratio bound at p >= 20: 7 / (2*(p-15)*(p-16)) <= 7/40')
    print('Shared hit counts:',hits,'; a =',a)
    print('Fixed five-vertex labeling: W20 =',ways['weight'],'; W21 >=',w)


if __name__=='__main__':main()
