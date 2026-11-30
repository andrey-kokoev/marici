"""Two 16-component line sums in coordinates (start, offset). The rectangle
switch preserves both projections. Check legality after each alternating switch
that also preserves both raw sides; this is a bounded test, not injectivity."""
from itertools import combinations
from pathlib import Path
from collections import Counter
V=range(17); pairs=list(combinations(V,2)); masks={p:1<<i for i,p in enumerate(pairs)}
def mask(t): return sum(masks[p] for p in combinations(t,2))
tri=[mask(t) for t in combinations(V,3)]; six=[mask(t) for t in combinations(V,6)]
def profile(E):return (tuple(sum((i,j) in E for j in range(i+1,17)) for i in range(16)),tuple(sum((i,i+d) in E for i in range(17-d)) for d in range(1,17)))
path=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'; counts=Counter()
for k,s in enumerate(path.read_text().splitlines()):
 bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);E={(i,j) for i,j in pairs if bits[j*(j-1)//2+i]=='1'}; M=sum(masks[p] for p in E);assert not any(t&M==t for t in tri) and all(t&M for t in six)
 if k==0:
    p=list(V);p[1],p[2]=p[2],p[1];F={(i,j) for i,j in pairs if tuple(sorted((p[i],p[j]))) in E}; assert not any(i==0 or j-i==1 for i,j in E^F); print('offset 7 before/after',profile(E)[1][6],profile(F)[1][6]);assert (1,7) in E-F
 for i,j in combinations(range(1,16),2):
    for d,e in combinations(range(2,17-j),2):
        X={(i,i+d),(j,j+e)};Y={(i,i+e),(j,j+d)};D=X|Y
        if E&D not in (X,Y):continue
        G=E^D;assert profile(G)==profile(E);N=M^sum(masks[p] for p in D);counts['tested']+=1
        if not any(t&N==t for t in tri) and all(t&N for t in six):counts['legal']+=1
print(dict(counts),'legal',counts['legal'])
