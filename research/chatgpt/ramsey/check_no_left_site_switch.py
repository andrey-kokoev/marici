"""A four-site obstruction to a fixed base sign switched at individual sites.
Keep N/gN free as in the two-preview rule. Test all 16 cycle assignments
at each indicated rational cut by exact clause refutation, without SAT tools.
"""
from itertools import combinations,product
from check_slant_hinges_free_cut import geom,observations,QQ
from check_free_cut_extensions import refute


def patterns(k):
    hs=(0,1,2);xs,t=observations(k,hs);p,g=geom(k);P,_,_,_,N=p
    def edge(x,y):return tuple(sorted((xs.index(x),xs.index(y))))
    pivot=edge(N,g(0,N));cycle=[g(0,P),g(1,P),g(0,N),g(1,N)]
    # dP coincides with tQ at one cut, but dP is its first history.
    assert len(set(cycle))==4
    es=[edge(x,y) for x,y in zip(cycle,cycle[1:]+cycle[:1])]
    assert all(t[e]==0 for e in [pivot,*es]);assert pivot not in es
    ids={e:i for i,e in enumerate(combinations(range(len(xs)),2),1)};cs=[]
    for f in combinations(range(len(xs)),4):
        q=[e for e in combinations(f,2) if e!=pivot]
        for c in (1,2):
            if not any(t[e]==c for e in q):cs.append(tuple((1 if c==1 else -1)*ids[e] for e in q if not t[e]))
    return [bs for bs in product((0,1),repeat=4) if not refute(cs+[(ids[e] if b else -ids[e],) for b,e in zip(bs,es)])]

if __name__=='__main__':
    for k,parity in ((QQ(1,2),1),(QQ(4,3),0)):
        bs=patterns(k);assert bs and {sum(b)%2 for b in bs}=={parity}
        print(k,'positive counts:',sorted({sum(b) for b in bs}),'patterns:',bs)
