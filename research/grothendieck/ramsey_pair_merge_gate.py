"""One pair identification at a time; all partial (3,4) families on nine sites.
For each possible omitted demand exhibit a legal coloring of every other demand
that gives the identified pair variables the same value. Equivariance reduces
the merge to the adjacent and disjoint cases.
"""
from itertools import combinations, permutations
from pathlib import Path

src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6'
s=src.read_text().splitlines()[0]; assert ord(s[0])-63==8
bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]); base={(i,j) for j in range(8) for i in range(j) if bits[j*(j-1)//2+i]=='1'}
V=range(9)
for r,mask in [(3,15),(4,7)]:
    edges=base|{(i,8) for i in range(8) if mask>>i&1}
    failed=[t for k in [3,4] for t in combinations(V,k) if all((e in edges)==(k==3) for e in combinations(t,2))]
    assert len(failed)==1 and len(failed[0])==r
    for q in [(0,2),(2,3)]:
        missing=set(combinations(V,r)); total=len(missing)
        for perm in permutations(V): # maps target labels to base labels
            if ((tuple(sorted((perm[0],perm[1]))) in edges) != (tuple(sorted(perm[i] for i in q)) in edges)):continue
            missing.discard(tuple(i for i in V if perm[i] in failed[0]))
            if not missing:break
        print('merge',(0,1),q,'omission size',r,'covered',total-len(missing),'of',total)
        assert not missing
