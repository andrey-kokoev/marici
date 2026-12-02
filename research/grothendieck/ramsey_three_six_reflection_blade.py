"""One reflection-stable coordinate configuration (not the invariant linear subspace)."""
from itertools import combinations, combinations_with_replacement as multisets
from functools import reduce

V=set(range(13)); rho=lambda i:(2-i)%13
E={frozenset((i,j)) for i,j in combinations(sorted(V),2) if j-i in (1,5,8,12)}-{frozenset((5,10))}
def independent(t):return not any(e<=t for e in E)
fives=[set(t) for t in combinations(sorted(V),5) if independent(set(t))]
holes=reduce(set.intersection,fives); stable=[v for v in holes if rho(v)==v];print('hole candidates:',sorted(holes),'fixed:',stable)
assert stable==[1]; K=V-set(stable)
T=[frozenset(t) for r in range(6) for t in combinations(sorted(K),r) if independent(set(t))];assert max(map(len,T))==4
R=lambda s:frozenset(map(rho,s)); singles=[f for f in T if R(f)==f]; pairs=[(f,R(f)) for f in T if sorted(f)<sorted(R(f))]
for k in range(3):
    keep=[]
    for fixed in multisets(singles,4-2*k):
        for pp in multisets(pairs,k):
            arms=fixed+sum(pp,())
            if all(len(t)+sum(t.isdisjoint(f) for f in arms)<=5 for t in T):keep.append([sorted(f) for f in arms])
    print('paired orbits:',k,'survivors:',keep);assert len(keep)==int(k==1)
