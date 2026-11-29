"""Relabel single-omission witnesses using the star stabilizer. An uncovered
orbit from this test alone is not a negative certificate."""
from itertools import combinations
from pathlib import Path
V=set(range(9))
f=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6'
s=f.read_text().splitlines()[0];assert ord(s[0])-63==8
bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);base={(i,j) for j in range(8) for i in range(j) if bits[j*(j-1)//2+i]=='1'}
for k,mask in [(3,15),(4,7)]:
 edges=base|{(i,8) for i in range(8) if mask>>i&1};bad=[set(t) for r in (3,4) for t in combinations(sorted(V),r) if all((e in edges)==(r==3) for e in combinations(t,2))];assert len(bad)==1 and len(bad[0])==k
 for size in range(4,9):
    L=set(range(1,size+1));test=[(0 in t,len(L.intersection(t))) for t in combinations(V,k)];found=set()
    for c in V:
        for leaves in combinations(V-{c},size):
            if len({tuple(sorted((c,x))) in edges for x in leaves})==1:found.add((c in bad[0],len(bad[0].intersection(leaves))))
    print(k,size,sum(t in found for t in test),'of',len(test),'missing',sorted(set(test)-found))
