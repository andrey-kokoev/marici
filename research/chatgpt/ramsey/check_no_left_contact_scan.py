"""Scan the right-reflected seed, without a list of contact partners for dP."""
from itertools import combinations
from check_no_left_length_toggle import rows,first,pivot
from check_no_left_incident import FILE,choose,name,json
from check_no_left_force_sites import refute
from check_hinge_pivots import family


def scan(p,g):
    def square(x,y):return sum((a[0]-b[0])**2 for a,b in zip(x,y))
    P,Q,R,S,N=p
    return tuple(j for j,x in enumerate(p) if square(g(0,x),g(1,P))==square(P,Q))


def run():
    rule=json.loads(FILE.read_text());count=0;target=(1,11)
    for (hit,(r,n,_)),(bit,ns,t,contacts) in zip(family((0,1,2),tag=scan),rows(),strict=True):
        assert n==len(ns) and tuple(t.values())==r
        # Exclude the image endpoint of the free pair, not a named contact list.
        neg=any(j!=pivot[1]%5 for j in hit);vals={}
        for e,o in t.items():
            f={('+' if v==1 else '-')+name(z) for z,v in t.items() if v and z[1]<=e[1]}
            vals[e]=o or ((2 if neg else 1) if e==target else (1 if bit else 2) if e==first else choose(rule.get(name(e),2),f))
        for q in combinations(ns,4):assert {vals[e] for e in combinations(q,2) if e!=pivot}=={1,2}
        if hit!=(4,) or t[target]:continue
        count+=1;ids={e:i for i,e in enumerate(t,1)};cs=[]
        for q in combinations(ns,4):
            es=[e for e in combinations(q,2) if e!=pivot]
            for v,s in ((1,1),(2,-1)):
                if not any(t[e]==v for e in es):cs.append(tuple(s*ids[e] for e in es if not t[e]))
        assert not bit and not t[first]
        for a,b,ok in [(-1,-1,False),(-1,1,True),(1,-1,True)]:
            assert (not refute(cs+[(a*ids[first],),(b*ids[target],)]))==ok
    assert count==1
    print('Filtered scan works on all rows. At the gN-only contact, negative Q/dQ requires positive N/gP.')

if __name__=='__main__':run()
