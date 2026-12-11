"""No induced copy of the previous boundary, even with arbitrary cross-links."""
from itertools import combinations
from check_tip_bank_walk import sites, red


def check():
    old = tuple(sites)
    # A triangle-free side of either color can hold at most eight old sites.
    for k in (False, True):
        tris = [sum(1<<x for x in t) for t in combinations(old,3)
                if all(red(i,j)==k for i,j in combinations(t,2))]
        for t in combinations(old,9):
            m=sum(1<<x for x in t)
            assert any(m & tri == tri for tri in tris)
        for p in old:
            side=[x for x in old if x!=p and red(p,x)==k]
            assert len(side)==8 and all(sum(red(i,j)==k for j in side if j!=i)==3 for i in side)

    n=len(old)-1  # cut the root out of its spanning walk
    corners=set(range(n)); spokes=set(range(n,2*n)); bank=corners|spokes
    def adj(i,j):
        a,b=sorted((i,j)); d=(b-a)%n
        if b<n:return d in (1,n-1)
        if a<n:return d==0
        return d in (2,n-2) or (a-n)^1 == b-n
    assert not any(all(adj(i,j) for i,j in combinations(t,2)) for t in combinations(bank,3))
    # In a cubic induced subgraph, a selected vertex of ambient degree
    # three forces all its neighbors. If any corner occurs, propagate on
    # corners; otherwise work in the induced spoke layer alone.
    for domain, seeds in ((bank,corners),(spokes,spokes)):
        for v in seeds:
            required={v}
            while True:
                more=set()
                for x in required:
                    nbr={y for y in domain if x!=y and adj(x,y)}
                    if len(nbr)==3:more.update(nbr)
                if more<=required:break
                required.update(more)
            assert len(required)>8
    print('both bank caps force the hub into the image; its cubic neighborhood cannot embed')

if __name__=='__main__':check()
