"""Delete a member of the sole failed demand to obtain a legal eight-site base.
Enumerate its extensions and every orbit of omission relative to a fixed star."""
from itertools import combinations
from pathlib import Path
V=set(range(9)); f=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6';found=set()
for s in f.read_text().splitlines():
 assert ord(s[0])-63==8;bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);P={(i,j) for j in range(8) for i in range(j) if bits[j*(j-1)//2+i]=='1'};I=[set(t) for t in combinations(range(8),3) if all(e not in P for e in combinations(t,2))];assert not any(set(combinations(t,2))<=P for t in combinations(range(8),3)) and not any(set(combinations(t,2)).isdisjoint(P) for t in combinations(range(8),4))
 for m in range(256):
    N={i for i in range(8) if m>>i&1};bad=[set(e)|{8} for e in P if set(e)<=N]+[t|{8} for t in I if not t&N];
    if len(bad)!=1:continue
    t=bad[0]; E=P|{(i,8) for i in N}
    for c in V:
        for value in [True,False]:
            partners=[x for x in V-{c} if (tuple(sorted((c,x))) in E)==value]
            for size in range(2,len(partners)+1):
                for L in combinations(partners,size):found.add((len(t),size,c in t,len(t.intersection(L))))
for size in range(2,6):
 L=set(range(1,size+1))
 for k in (3,4):
    cases=[(k,size,0 in t,len(L.intersection(t))) for t in combinations(V,k)];print(size,k,sum(x in found for x in cases),'of',len(cases),'missing',sorted(set(cases)-found))
