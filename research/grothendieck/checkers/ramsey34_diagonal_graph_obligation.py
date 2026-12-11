"""Project all eight-header tables to edge colors, fixing the five seed names."""
from collections import defaultdict,Counter
from itertools import permutations,combinations
from ramsey34_signed_latin_branches import solve

P=list(combinations(range(8),2)); layouts=[(*range(5),*p) for p in permutations(range(5,8))];groups=defaultdict(set);counts=Counter()
for b in (1,3,4,5):
    extras=list(range(6 if b==5 else 5,8))
    for k in range(len(extras)+1):
        plus={0,2,*extras[:k]}
        def record(t):
            flag=t[4][4]==3
            g=min(tuple(int(t[a[i]][a[j]] in plus) for i,j in P) for a in layouts)
            groups[g].add((b,flag));counts[b,flag]+=1
        solve(8,plus,b,on_solution=record)
print('table counts (normalized label conventions)',counts)
print('graph classes by allowed outcomes:',Counter(tuple(sorted(v)) for v in groups.values()))
# Find a smallest positive certificate for the diagonal among conjunctions of edge-color tests.
# For each target graph, allow a naming of the three extras; negatives include all namings.
neg=[];pos=[]
for g,outcomes in groups.items():
    for perm in layouts:
        mask=sum((g[P.index(tuple(sorted((perm[i],perm[j]))))]<<h) for h,(i,j) in enumerate(P))
        if any(not v for b,v in outcomes):neg.append(mask)
        if any(v for b,v in outcomes):pos.append(mask)
for k in range(1,5):
    found=False
    for edges in combinations(range(28),k):
        m=sum(1<<j for j in edges);patterns={n&m for n in neg}
        for g in pos:
            if g&m not in patterns:
                print('least certificate:',[(P[j],(g>>j)&1) for j in edges]);found=True;break
        if found:break
    if found:break
