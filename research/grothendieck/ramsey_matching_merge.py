"""Candidate from site-disjoint pair nodes, chosen before testing assignments.
Check all single omissions by relabeling two independently verified witnesses.
"""
from itertools import combinations, permutations
from pathlib import Path
S=range(9)
M=((0,1),(2,3),(4,5),(6,7))
f=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6'
s=f.read_text().splitlines()[0];bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);assert ord(s[0])-63==8
base={(i,j) for j in range(8) for i in range(j) if bits[j*(j-1)//2+i]=='1'}
for k,mask in ((3,15),(4,7)):
 edges=base|{(i,8) for i in range(8) if mask>>i&1}
 bad=[t for r in (3,4) for t in combinations(S,r) if all((e in edges)==(r==3) for e in combinations(t,2))];assert len(bad)==1 and len(bad[0])==k
 need=set(combinations(S,k));total=len(need)
 for p in permutations(S):
    if len({tuple(sorted((p[i],p[j]))) in edges for i,j in M})!=1:continue
    need.discard(tuple(i for i in S if p[i] in bad[0]))
    if not need:break
 print(k,total-len(need),'/',total,'uncovered',sorted(need)[:5])
