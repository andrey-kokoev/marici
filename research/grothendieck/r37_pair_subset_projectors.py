"""Exact commuting-bivector subalgebra in Cl(m,m). Coefficients stored up to positive scalar; XOR is multiplication of distinct commuting involutions. No path, port or input conflict pair."""
from itertools import combinations
from math import gcd
from functools import reduce
from collections import Counter
V=tuple(range(8));pairs=list(combinations(V,2));P={e:i for i,e in enumerate(pairs)}
clauses=[(t,bad) for k,bad in [(3,1),(7,-1)] for t in combinations(V,k)]
def normalize(a):
 a={k:v for k,v in a.items() if v};d=reduce(gcd,(abs(v) for v in a.values()),0);return {k:v//d for k,v in a.items()}
def mul(a,b):
 s=Counter()
 for i,x in a.items():
    for j,y in b.items():s[i^j]+=x*y
 return normalize(s)
def clause(t,bad,known):
 edges=list(combinations(t,2))
 if any(known.get(e)==-bad for e in edges):return {0:1}
 # 2^r minus the expanded product of (1+bad*J_e) over unresolved variables.
 ids=[1<<P[e] for e in edges if e not in known];q={0:1}
 for k in ids:q.update({j|k:v*bad for j,v in q.items()})
 q={j:-v for j,v in q.items()};q[0]+=1<<len(ids);return normalize(q)
def check(known):
 factors=[clause(t,b,known) for t,b in clauses];acc={0:1}
 for f in sorted(factors,key=len):acc=mul(acc,f)
 free=[e for e in pairs if e not in known];count=0
 for mask in range(1<<len(free)):
    a=known|{e:1 if mask>>i&1 else -1 for i,e in enumerate(free)};direct=all(any(a[e]!=bad for e in combinations(t,2)) for t,bad in clauses);neg=sum(1<<P[e] for e,v in a.items() if v==-1);value=sum(v*(-1)**((j&neg).bit_count()) for j,v in acc.items());assert (value!=0)==direct;count+=direct
 return count,[(clauses[i],clauses[j]) for i,j in combinations(range(len(factors)),2) if factors[i] and factors[j] and not mul(factors[i],factors[j])]
if __name__=='__main__':
 s=tuple(range(7));a={e:-1 for e in combinations(s,2) if e!=(0,1)}|{(0,7):1,(1,7):1}
 for drop in [None,(0,7),(1,7),(2,3)]:
    known=a.copy();
    if drop:del known[drop]
    n,conflicts=check(known);print(drop,n,conflicts);assert (n==0)==(drop is None)
