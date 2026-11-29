"""Audit the five formerly unsplit zeros. Peel forced triangles, choose a
five-clique, then group exterior covers by precisely what they cover on the
clique. The signed result is a dot product with the SAME marked K5 table."""
from itertools import combinations,permutations
from collections import Counter
from ramsey_forced_boundary_audit import reduce,or_,bits,split,peel,sieve,solve

def unions(T):
 w={0:1}
 for t in T:
    v=Counter(w)
    for m,c in w.items():v[m|t]-=c
    w={m:c for m,c in v.items() if c}
 return w

def audit(P,orbits,weights):
 mask=lambda t:sum(1<<P.index(e) for e in combinations(t,2));cs=[mask(t) for t in combinations(range(7),3)];cores=[mask(t) for t in combinations(range(7),5)];found=0
 for G,w in weights.items():
    if w or sieve(G,cs)!='survives':continue
    T=[t for t in cs if t&G==t];sg,R=peel(T,True)
    if not sg or split(T) or split(R):continue
    F=[t for t in T if any(sum(bool(h&p) for h in T)==1 for p in bits(t))];pre=reduce(or_,F,0);rest=[t for t in T if t not in F];Q=reduce(or_,rest,0);K=next(h for h in cores if h&Q==h);I=[t for t in rest if t&K==t];assert len(I)==10;E=[t for t in rest if t not in I];inside=unions(I);outside=Counter()
    for s,z in unions(E).items():
        if (s|pre|K)&G==G:outside[(s|pre)&K]+=z*(-1)**len(F)
    contributions=Counter();zero_entries=0
    for f,z in outside.items():
        if not z:continue
        val=sum(v for u,v in inside.items() if u|f==K);contributions[z*val]+=1;zero_entries+=not val
    total=sum(z*n for z,n in contributions.items());assert total==w
    print(G.bit_count(),len(F),Q.bit_count(),len(E),sorted(contributions.items()));found+=1
 assert found==5
if __name__=='__main__':solve(7,3,4,audit)
