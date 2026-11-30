"""Two faces abc and abd. Check pairwise join vs complete four-label
continuations, including all 3^5 choices of already-known shared-union marks."""
from itertools import product,combinations
from collections import Counter
F=[s for s in product('+-',repeat=3) if s!=('+',)*3]
J={s+t[1:] for s,t in product(F,repeat=2) if s[0]==t[0]} # ab,ac,bc,ad,bd
edges=('ab','ac','bc','ad','bd','cd')
def fits(s,p):return all(y=='?' or x==y for x,y in zip(s,p))
def extend(s,k):
 ab,ac,bc,ad,bd=s
 return {v for v in '+-' if not(v=='+' and (ac==ad=='+' or bc==bd=='+')) and not(k==4 and v=='-' and all(x=='-' for x in s))}
for k in (6,4):
 direct=set()
 for s in product('+-',repeat=6):
    D=dict(zip(edges,s));
    if any(all(D[a+b]=='+' for a,b in combinations(t,2)) for t in combinations('abcd',3)):continue
    if k==4 and all(x=='-' for x in s):continue
    direct.add(s)
 for p in product('+-?',repeat=5):
    made={s+(v,) for s in J if fits(s,p) for v in extend(s,k)}
    assert made=={s for s in direct if fits(s,p)}
 print(k,len(F)**2,len(J),len(direct),Counter(''.join(sorted(extend(s,k))) for s in J))
