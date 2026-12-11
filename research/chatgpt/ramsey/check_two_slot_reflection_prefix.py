"""Enumerate blank rows. Check reflection on the boundary and after either first insertion."""
from itertools import combinations,product
from collections import Counter


def audit():
    V=set(range(5));adj=lambda i,j:(i-j)%5 in (1,4)
    # Both slots meet the centre and miss each other. Rim conditions below
    # exclude first triangles and second fours involving the two slots.
    rows=[frozenset(r) for k in range(6) for r in combinations(V,k) if not any(adj(*e) for e in combinations(r,2))]
    stats=Counter()
    for tail,step in product(V,(1,-1)):
        a,h,n,b,w=[(tail+i*step)%5 for i in range(5)];s={a:b,b:a,h:n,n:h,w:w}
        reflect=lambda r:frozenset(s[i] for i in r)
        for A,B in product(rows,repeat=2):
            if not all(adj(*e) for e in combinations(V-A-B,2)):continue
            if {reflect(A),reflect(B)}!={A,B}:continue
            # With just one new point, extending the old reflection must fix it.
            prefixes=sum(reflect(r)==r for r in (A,B))
            common=any({a,b}<=r for r in (A,B))
            stats[prefixes,common]+=1
    print(stats);assert stats=={(2,True):20,(0,False):20}

if __name__=='__main__':audit()
