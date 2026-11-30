"""First two sizes of the direct pair-side and star-side generalizations of 4372."""
from itertools import combinations, permutations
from collections import Counter


def compare(r):
    n=2*r; sizes=[s.bit_count() for s in range(1<<n)]; hist=Counter()
    def grow(i,ind,edges):
        if i<n:
            for row in ind:
                extra=[s|1<<i for s in ind if not row&s]
                if all(sizes[s]<=r for s in extra):grow(i+1,ind+extra,edges+sizes[row])
            return
        maximum=[s for s in ind if sizes[s]==r]
        # Root plus an independent set in the core has size at most r+1.
        # With both neighbors 1,2, a forbidden set exists iff X|Y misses an r-set.
        hist[edges]+=sum(all(s&(x|y) for s in maximum) for x in maximum for y in maximum)
    grow(0,[0],0)
    perms=[sum(1<<(r*i+j) for i,j in enumerate(p)) for p in permutations(range(r))]
    matrices=sum(any(m&p==p for p in perms) for m in range(1<<(r*r)))
    return sum(hist.values()),matrices,2*(r+1)**2*matrices,dict(sorted(hist.items()))

if __name__=='__main__':
    for r in (2,3):print(r,compare(r))
