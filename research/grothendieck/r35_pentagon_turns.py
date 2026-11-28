"""Classify turn words and test the single-window blind spot by a quarter-turn."""
from itertools import permutations
from r35_decode_from_walk import key,shapes,inverse
seen={}
for w in set(permutations((1,1,1,5,5))):
    x=0;P=set()
    for step in w:P.add(x);x=(x+step)%13
    assert len(P)==5 and x==0
    turns=sum(i!=j for i,j in zip(w,w[1:]+w[:1]));
    for a in (1,5,8,12):
        t=key([(a*i)%13 for i in P]);assert seen.setdefault(t,turns)==turns
assert set(seen)==shapes
for t,turns in sorted(seen.items()):
    P=set(t);directions=[s for s in range(1,7) if any(P=={(i+j*s)%13 for j in range(5)} for i in range(13))];center=next(i for i in range(13) if {(2*i-j)%13 for j in P}==P);Q={(5*(j-center)+center)%13 for j in P};hist=sorted(len(Q&{(u+b)%13 for u in P}) for b in range(13));print(t,turns,directions,inverse(sum(1<<i for i in t))[0].bit_count(),hist)
