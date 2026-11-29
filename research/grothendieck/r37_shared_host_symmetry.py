"""Obstruction to an S7-invariant kernel for the 69-dimensional host projection.
Natural action permutes literal occurrences (symmetric circuit per clause: quotient permutation space by the sum). The selected vectors for a K3,4 are independent, hence a permuted basis on its span.
"""
from itertools import combinations
V=range(7);A=set(range(3));F=[]
for u,v in combinations(V,2):
    if (u in A)!=(v in A):F.extend((u,v,w) for w in V if w!=u and w!=v)
    else:F.append((u,v,-1))
assert len(F)==len(set(F))==69
for i,j,expected in [(0,1,(7,12)),(3,4,(5,18))]:
    def p(x):return j if x==i else i if x==j else x
    def act(t):u,v,w=t;return (*sorted((p(u),p(v))),p(w))
    assert set(map(act,F))==set(F)
    fixed=[t for t in F if act(t)==t];parts=tuple(sum((t[2]<0)==b for t in fixed) for b in (True,False));assert parts==expected
    print((i,j),'fixed false/true',parts,'+/- eigenspaces',(69+len(fixed))//2,(69-len(fixed))//2)
