"""Index-two kernel check for the eight-label mod-four reduction.
Mask bits 1,2,4 select swap parity at pair, half, and root level.
"""
from collections import Counter
from itertools import combinations

def check():
    group=[(tuple(range(8)),0)]
    for s in (1,2,4):
        for j in range(0,8,2*s):
            group += [(tuple(v^s if j<=v<j+2*s else v for v in p),h^s) for p,h in group]
    assert len(set(p for p,_ in group))==128
    for mask in range(8):
        perms=[p for p,h in group if not (mask&h).bit_count()%2];unseen=set(combinations(range(8),2));graphs=[set()]
        while unseen:
            i,j=next(iter(unseen));o={tuple(sorted((p[i],p[j]))) for p in perms};unseen-=o;graphs += [g|o for g in graphs]
        counts=Counter()
        for g in graphs[1:]:
            if any(set(combinations(t,2))<=g for t in combinations(range(8),3)):continue
            a=next(k for k in range(8,0,-1) if any(g.isdisjoint(combinations(t,2)) for t in combinations(range(8),k)))
            counts[a]+=1
        print(mask,len({p[0] for p in perms}),dict(counts))
        if mask!=4:assert len({p[0] for p in perms})==8 and counts=={4:7 if mask==2 else 3}
if __name__=='__main__':check()
