"""Relabel a legal h-site assignment uniformly on each h-subset of n sites.
Restriction laws agree on every overlap (uniform injections compose), but a
global root degree must have nonnegative variance. Compute its first two
moments using only true pairs and pairs of true pairs sharing one site."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

def degree_moments(g,n):
 h=len(g);d=[r.bit_count() for r in g];p=Q(sum(d),h*(h-1));q=Q(sum(t*(t-1) for t in d),h*(h-1)*(h-2));m=(n-1)*p;v=m+(n-1)*(n-2)*q-m*m
 return p,q,m,v
if __name__=='__main__':
 h=8;g=[sum(1<<j for j in range(h) if (i-j)%h in (1,4,7)) for i in range(h)];assert all(not all((g[i]>>j)&1==bit for i,j in combinations(t,2)) for k,bit in [(3,1),(4,0)] for t in combinations(range(h),k));p,q,m,v=degree_moments(g,9);print(p,q,m,v);assert v==Q(-16,49)
 for n in range(h,h+6):
    assert degree_moments(g,n)[-1]==(n-1)*p*(1-p)*Q(h-n,h-2)
