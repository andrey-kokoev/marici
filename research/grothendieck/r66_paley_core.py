"""Rooted certificate for the 101-point lower bound; test the next eligible prime too."""
from itertools import combinations
for p in (101,109):
    Q={x*x%p for x in range(1,p)};assert p-1 in Q and 2 not in Q
    C=sorted(x for x in Q if (x-1)%p in Q)
    def in_class(s):return all((x-y)%p in Q for x,y in combinations(s,2))
    for k in (3,4):
        good=[s for s in combinations(C,k) if in_class(s)]
        print(p,'candidates',len(C),'added',k,'count',len(good),'example',good[:1]);
        if p==101:assert len(good)=={3:144,4:0}[k]
        if p==109 and k==4:assert good
