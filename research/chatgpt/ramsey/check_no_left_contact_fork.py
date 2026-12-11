"""Compare all observed signs, not only the prefix, at k=4/3 and 7/4."""
from itertools import combinations, product
from check_no_left_force_sites import QQ, observations, refute
from check_slant_hinges_free_cut import geom,k


def check():
    hs=(0,1,2);p,g=geom(k);P,Q=p[:2];dP=g(1,P)
    def delta(y):return sum((a[0]-b[0])**2 for a,b in zip(dP,y))-4
    assert delta(g(0,P))==-4*(4*k-7)/(1+k*k)
    assert delta(g(2,Q))==4*k*(3*k-4)/(1+k*k)
    cuts=(QQ(4,3),QQ(7,4));tables=[]
    for v in cuts:
        xs,t=observations(v,hs);p,g=geom(v);P,Q,R,S,N=p
        assert xs==list(p)+[g(h,x) for h,zz in [(0,(P,S,N)),(1,(P,Q,N)),(2,(P,Q,R))] for x in zz]
        tables.append(t)
    a,b=tables;right=(5,8);top=(8,12);target=(1,9);pivot=(4,7)
    assert {e:(a[e],b[e]) for e in a if a[e]!=b[e]}=={right:(0,1),top:(1,0)}
    shared={e:a[e] if a[e]==b[e] else 0 for e in a};ids={e:i for i,e in enumerate(shared,1)};cs=[]
    for q in combinations(range(14),4):
        es=[e for e in combinations(q,2) if e!=pivot]
        for c in (1,2):
            if not any(shared[e]==c for e in es):cs.append(tuple((1 if c==1 else -1)*ids[e] for e in es if not shared[e]))
    allowed={s for s in product((1,-1),repeat=3) if not refute(cs+[(x*ids[e],) for x,e in zip(s,(right,top,target))])}
    assert allowed=={(1,-1,-1),(-1,1,1),(-1,-1,1),(-1,-1,-1)}
    print('Exactly two observed pairs differ. Verified all eight sign triples.')

if __name__=='__main__':check()
