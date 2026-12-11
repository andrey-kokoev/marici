"""One negative new pair already fixed; test loss of the pair supports at level three.
All three new labels mutually negative, alpha stays four. Bit i denotes old label i.
"""
from collections import Counter
from itertools import product
from ramsey_three_cover_levels import parents, rows, replay


def probe(g):
    a,R=rows(g);n=len(g);tau=n-a
    I=[s for s,gain in R if not gain]
    cost=[n-max(x.bit_count() for x,_ in R if not (u&x)) for u in range(1<<n)]
    pair={s:sum(1<<i for i,v in enumerate(I) if cost[s|v]>=tau+2) for s in I}
    triple={u:sum(1<<i for i,v in enumerate(I) if cost[u|v]>=tau+3) for u in range(1<<n)}
    fibers={}
    for s,t in product(I,repeat=2):
        if cost[s|t]>=tau+2:fibers[s,t]=pair[s]&pair[t]&triple[s|t]
    counts=Counter(fibers.values());total=sum(m.bit_count()*w for m,w in counts.items())
    assert total==replay(g)[0]
    print('prefixes, unions, named last-arm signatures, empty prefixes, triples:',len(fibers),len({s|t for s,t in fibers}),len(counts),counts[0],total)
    return I,cost,fibers


if __name__=='__main__':
    for j,g in enumerate(parents()):
        I,c,f=probe(g)
        if j:continue
        for s,t in [(1,6),(2,17),(2,5)]:
            u=s|t;print((s,t),'union',u,'cost',c[u],'hist',sorted(Counter(c[u|v] for v in I).items()),'legal',[v for i,v in enumerate(I) if f[s,t]>>i&1])
        assert [f[p].bit_count() for p in [(1,6),(2,17),(2,5)]]==[0,6,3]
