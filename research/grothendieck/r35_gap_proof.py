"""Single-pentagon interval proof: two disjoint windows leave a straight triple."""
from itertools import combinations
P={0,1,2,3,8};n=13;shift=lambda S,t:{(x+t)%n for x in S};V=set(range(n));assert not P&shift(P,4) and V-(P|shift(P,4))=={9,10,11}
profiles={}
for S in map(set,combinations(range(n),5)):
    s=sorted(S);g=[(s[(i+1)%5]-s[i])%n for i in range(5)]
    if max(g)>3:continue
    starts=[i for i in range(n) if len(S&shift({0,1,2},i))==2];assert len(starts)==2
    dist=min((starts[0]-starts[1])%13,(starts[1]-starts[0])%13);profiles.setdefault(tuple(sorted(g)),set()).add(dist)
assert all(4 not in v for v in profiles.values());print(profiles)
