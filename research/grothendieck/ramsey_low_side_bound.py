"""Try bypassing contact rows by rooting at all low-degree sites. Two such
sites cannot be ends of two length-two paths (their common nonneighbors
would contain >=9 sites avoiding (3,4)). Enumerate just their induced graphs,
then bound high-to-low incidences with distance-two packings."""
from ramsey_r36_root_fractional import canonical
from itertools import combinations
from collections import Counter

def lows(n,lower):
 lev={()}
 for t in range(n):
    nxt=set()
    for g in lev:
        for s in range(1<<t):
            if s.bit_count()>4 or s.bit_count()+n-1-t<lower:continue
            if any(s>>i&1 and (g[i].bit_count()==4 or s&g[i]) for i in range(t)):continue
            if any((s&r).bit_count()>1 for r in g):continue
            h=tuple(r|(((s>>i)&1)<<t) for i,r in enumerate(g))+(s,)
            if min(r.bit_count() for r in h)+n-1-t<lower:continue
            nxt.add(canonical(h))
    lev=nxt
 return lev

def capacity(g,h):
 n=len(g);d=[x.bit_count() for x in g];I=[m for m in range(1<<n) if all(not m&r for i,r in enumerate(g) if m>>i&1)];
 if max(m.bit_count() for m in I)>5:return 'independent six'
 M=[s for s in I if all((s&r).bit_count()<=1 for r in g) and not any(s>>i&1 and d[i]==4 for i in range(n))];need=sum(4-v for v in d)
 if need>h*max(x.bit_count() for x in M):return 'total capacity'
 # A pair of low sites can occur in at most one high contact. Count pair
 # capacity, minimizing used pairs at the prescribed total incidence count.
 q,r=divmod(need,h);pairneed=h*q*(q-1)//2+r*q
 if pairneed>sum(any(s>>i&1 and s>>j&1 for s in M) for i,j in combinations(range(n),2)):return 'pair capacity'
 # Every independent low set S leaves few sites of the whole graph missed
 # by S: the residual graph is triangle-free, alpha <= 5-|S|.
 for s in I:
    k=s.bit_count()
    if k<3:continue
    missed=sum(not(s>>i&1 or s&v) for i,v in enumerate(g));cap={3:5,4:2,5:0}[k]-missed
    if sum(4-d[i] for i in range(n) if s>>i&1)<h-cap:return 'coverage capacity'
 return 'survives'
if __name__=='__main__':
 for m in (38,39):
    n=85-2*m;h=17-n;G=lows(n,40-m);print(m,len(G),Counter(capacity(g,h) for g in G),flush=True)
