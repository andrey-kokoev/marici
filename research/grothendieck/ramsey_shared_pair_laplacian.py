"""Check the shared-pair weight and squared singular values on nine sites."""
from itertools import combinations
from math import comb
S=lambda k:list(map(frozenset,combinations(range(9),k)))
T,F,P=S(3),S(4),S(2)
W=[[comb(len(t&f),2) for f in F] for t in T]
assert all(w==sum(p<=t and p<=f for p in P) for t,row in zip(T,W) for f,w in zip(F,row))
assert set(map(sum,W))=={63} and set(map(sum,zip(*W)))=={42}
# G=WW^t acts as scalar s_i modulo lower-order inclusion vectors.
g=[sum(a*b for a,b in zip(W[0],row)) for row in W];values=[]
for i in range(4):
 h={}
 for u in S(i):
    k=len(T[0]&u);z=sum(x for t,x in zip(T,g) if u<=t);assert h.setdefault(k,z)==z
 values.append(sum((-1)**(i-k)*comb(i,k)*h[k] for k in range(i+1)))
assert values==[2646,540,50,0]
a,b=map(frozenset,[(0,1,2),(0,1,3)])
for f in map(frozenset,[(0,1,4,5),(0,2,3,4)]):
 print('shared pairs:',list(combinations(sorted(a&f),2)),list(combinations(sorted(b&f),2)))
print('weighted degrees: 63,42; squared singular values:',values)
