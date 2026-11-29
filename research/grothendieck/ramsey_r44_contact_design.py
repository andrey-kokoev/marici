"""Necessary aggregate design on a fixed eight-site A. Columns are unnamed
four-sets with multiplicities. Discard columns inconsistent with a false four
using one B site. Recover demanded pair incidences from saturated degrees;
no cross matrix or B-internal edges supplied to the design solver."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
V=range(8);P=list(combinations(V,2));E=lambda i,j:(i-j)%8 in (1,4,7)
blocks=[s for s in combinations(V,4) if all(any(E(i,j) for i,j in combinations(t,2)) for t in combinations(set(V)-set(s),3))]
inc=[tuple(P.index(p) for p in combinations(s,2)) for s in blocks]
quotas=tuple(3-E(i,j)-sum(E(i,v) and E(j,v) for v in V) for i,j in P)
@lru_cache(None)
def decompose(q):
 if not any(q):return frozenset([()])
 legal=[b for b,z in enumerate(inc) if all(q[p] for p in z)]
 opts=min(([b for b in legal if p in inc[b]] for p,v in enumerate(q) if v),key=len)
 out=set()
 for b in opts:
    r=list(q)
    for p in inc[b]:r[p]-=1
    for t in decompose(tuple(r)):out.add(tuple(sorted(t+(b,))))
 return frozenset(out)
if __name__=='__main__':
 sol=decompose(quotas);print('blocks',len(blocks),'quotas',Counter(quotas),'designs',len(sol))
 for t in sol:
    assert len(t)==8 and all(sum(i in blocks[b] for b in t)==4 for i in V)
 print('distinct block counts',Counter(len(set(t)) for t in sol))
