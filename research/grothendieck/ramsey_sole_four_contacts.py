"""Test the disjoint-contact prediction; remove a member of the only false four
and the remaining eight sites must be legal. Counts are extension records, not
isomorphism classes."""
from itertools import combinations
from collections import Counter
from pathlib import Path
S=range(9);P=list(combinations(S,2));tri=list(combinations(S,3));four=list(combinations(S,4))
f=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6';counts=Counter();ex=None
for idx,s in enumerate(f.read_text().splitlines()):
    assert ord(s[0])-63==8;bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);base={(i,j) for i,j in P if j<8 and bits[j*(j-1)//2+i]=='1'}
    for m in range(256):
        E=base|{(i,8) for i in range(8) if m>>i&1}
        if any(all(p in E for p in combinations(t,2)) for t in tri):continue
        bad=[t for t in four if all(p not in E for p in combinations(t,2))]
        if len(bad)!=1:continue
        F=bad[0]; assert 8 in F
        C={i:{j for j in F if tuple(sorted((i,j))) in E} for i in S if i not in F}
        H={p for p in combinations(C,2) if not C[p[0]]&C[p[1]]}; A=E&set(combinations(C,2)); assert A<=H
        counts[len(H-A)]+=1
        if A!=H and ex is None:ex=(idx,m,F,C,sorted(A),sorted(H-A))
print('missing permitted links -> extension records:',sorted(counts.items()));print('first counterexample:',ex)
