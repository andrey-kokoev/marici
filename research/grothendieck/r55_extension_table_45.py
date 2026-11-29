"""A flag-incidence counterfeit for pooled counts; not a rooted 45-point model."""
from collections import Counter
from itertools import combinations
from math import comb

N=45
base=tuple(range(5))
def label(i,j):return (i-j)%5 in (1,4)

def shape(verts):
    # Order is retained: these are ordered positions of a sorted subset.
    return tuple(label(i,j) for i,j in combinations(verts,2))

def check():
    weights={k:comb(N,k)//comb(5,k) for k in range(2,6)}
    for k,w in weights.items():assert w*comb(5,k)==comb(N,k)
    for r in (2,3):
        for k in (r+1,r+2):
            inc=Counter(); target=Counter()
            for big in combinations(base,k):
                for root in combinations(big,r):inc[root]+=weights[k]
            for root in combinations(base,r):target[root]=weights[r]*comb(N-r,k-r)
            assert inc==target
    # Path independence down a 5 -> 4 -> 3 chain: each five has two intermediate fours per triple.
    assert all(len([s for s in combinations(base,4) if set(t)<=set(s)])==2 for t in combinations(base,3))
    assert not any(len(set(shape(t)))==1 for t in combinations(base,3))
    assert len(set(shape(base)))==2
    # At one named point, the convex degree bound contradicts zero uniform triples.
    lower=comb(N,3)-N*max(d*(N-1-d) for d in range(N))//2
    assert lower==3300
    print(weights,'forced uniform triples at 45:',lower)

if __name__=='__main__':check()
