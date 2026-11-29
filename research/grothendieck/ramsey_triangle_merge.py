"""Test equality of the three edge values of a marked triangle. The omitted
set and marked triangle are classified up to renaming by intersection size.
"""
from itertools import combinations
from pathlib import Path
from collections import Counter
V=range(9); U=range(8); models=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6'
tri=list(combinations(V,3)); four=list(combinations(V,4)); found=set()
for s in models.read_text().splitlines():
    assert ord(s[0])-63==8
    bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]); base={(i,j) for i,j in combinations(U,2) if bits[j*(j-1)//2+i]=='1'}
    for m in range(256):
        E=base|{(i,8) for i in U if m>>i&1}
        reds=[t for t in tri if all(p in E for p in combinations(t,2))]
        blues=[t for t in four if all(p not in E for p in combinations(t,2))]
        if len(reds)+len(blues)!=1:continue
        bad=(reds+blues)[0]
        for t in tri:
            n=sum(p in E for p in combinations(t,2))
            if n in (0,3):found.add((len(bad),len(set(t)&set(bad)),n==3))
for demands in (tri,four):
    k=len(demands[0]);hist=Counter(len(set(t)&{0,1,2}) for t in demands)
    for j,num in sorted(hist.items()):print(k,j,num,[b for b in (False,True) if (k,j,b) in found])
