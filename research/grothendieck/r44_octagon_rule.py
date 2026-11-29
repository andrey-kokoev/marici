"""Small checks for the two-row derivation; no search over cross tables."""
from itertools import combinations
V=range(8);H=lambda i,j:(j-i)%8 in (1,4,7)
def shift(D,t):return frozenset((x+t)%8 for x in D)
def orbit(D):return {shift([s*x for x in D],t) for s in (-1,1) for t in V}
def corr(D,t):return len(D&shift(D,t))
D=frozenset([0,1,2,4]);rows=orbit(D)
P4=[frozenset(q) for q in combinations(V,4) if sorted(sum(H(i,j) for j in q) for i in q)==[1,1,2,2]]
assert {q for q in P4 if corr(q,2)==2 and corr(q,4)==2}==rows
lo,hi=shift(D,-1),shift(D,1)
pairs=[(l,r) for l in rows for r in rows if len(l&D)==len(r&D)==len(l&r)==2 and all((x in l)+(x in r)==(x in hi)+(x in lo) for x in V)]
assert set(pairs)=={(lo,hi),(hi,lo)}
def label(i,j):
 if i==0:return j<=8
 if j<=8:return H(i-1,j-1)
 if i>8:return not H(i-9,j-9)
 return (j-9-(i-1))%8 in D
assert all(len({label(i,j) for i,j in combinations(q,2)})==2 for q in combinations(range(17),4))
print(len(rows),'first rows;',len(pairs),'ordered neighboring-row pairs; all 2380 quadruples checked')
