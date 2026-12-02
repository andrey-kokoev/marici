"""Test the unedited control and every one-edge/one-hole orbit on the cyclic precursor."""
from itertools import combinations as C, combinations_with_replacement as multisets
from collections import Counter
from functools import reduce
from operator import and_

V=set(range(13)); E={frozenset((i,j)) for i,j in C(sorted(V),2) if j-i in (1,5,8,12)}
e=frozenset((5,10)); x=1
assert {frozenset((a*v+b)%13 for v in e) for a in (1,5) for b in V}==E

def blades(U,edges,max_grade):
    return [frozenset(t) for k in range(1,max_grade+1) for t in C(sorted(U),k) if all(frozenset(p) not in edges for p in C(t,2))]

fives=[t for t in blades(V,E-{e},5) if len(t)==5];assert set.intersection(*(set(t) for t in fives))=={x,*e}
print('five-blade stems outside edited pair:',sorted(sorted(t-e) for t in fives))
for cut in (False,True):
    T=blades(V-{x},E-({e} if cut else set()),5);assert max(map(len,T))==4
    F=[s for s in T if not any(s<t for t in T)];counts=Counter()
    missing={g:[sum(1<<j for j,t in enumerate(T) if len(t)==g and not(t&s)) for s in F] for g in (2,3,4)}
    for arms in multisets(range(len(F)),4):
        for g,k in ((4,2),(3,3),(2,4)):
            if any(reduce(and_, (missing[g][i] for i in sub)) for sub in C(arms,k)):break
            counts[g]+=1
        else:counts['bridge',sum(e<=F[i] for i in arms)]+=1
    print('edited',cut,'maximal arms',len(F),'nested survivor counts',*[counts[g] for g in (4,3,2)],'one bridge',counts['bridge',1]);assert [counts[g] for g in (4,3,2)]==([15,11,9] if cut else [233,0,0]);assert counts['bridge',1]==counts[2]
