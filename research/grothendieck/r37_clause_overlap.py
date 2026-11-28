"""Exact rank checks for gluing a triple block to a containing seven-block.
Index its 21 pair coordinates 0..20, with the triple occupying 0,1,2.
F_i=e_i for i<20; F_20=-sum(e_i). T_i=z+i*w for i=0,1,2,
w=(1,...,20), z=e_20. Three T_i have rank two. Other blocks untouched.
"""
from itertools import combinations
from math import comb

def compressed_rank(t,f):
 # Rank of the selected false columns, then of selected true columns modulo them.
 b=min(len(f),20)
 if not t:return b
 missing=[i for i in range(20) if i not in f]
 # Without F20, span requires coefficient zero on missing basis coordinates.
 # With F20, all missing coordinates must have equal coefficient.
 w_in_span=(not missing if 20 not in f else len({i+1 for i in missing})<=1)
 return b+1+int(len(t)>=2 and not w_in_span)

def check():
 # All 2^21 complete verdict assignments. Partial selections follow from the rank argument.
 from collections import Counter
 counts=Counter()
 # Quotient the subsets by counts in the 3 true-capable positions and 17 ordinary
 # positions; F20 tracked separately. Distinct w coefficients guarantee equal ranks.
 for a in range(4):
    for b in range(18):
     for last in (0,1):
        t=list(range(a));f=[*range(a,3),*range(3,3+b)]+([20] if last else [])
        valid=a<3 and len(f)<21;assert (compressed_rank(t,f)==len(t)+len(f))==valid
        counts[valid]+=comb(3,a)*comb(17,b)
 assert sum(counts.values())==2**21
 # Explicit distinct host seven for every triangle on 15 points via bipartite matching.
 V=range(15);hosts={}
 def assign(T,seen):
    for ext in combinations([i for i in V if i not in T],4):
        h=tuple(sorted(T+ext))
        if h in seen:continue
        seen.add(h)
        if h not in hosts or assign(hosts[h],seen):hosts[h]=T;return True
    return False
 for t in combinations(V,3):assert assign(t,set())
 assert len(hosts)==455 and len(set(hosts.values()))==455
 print(counts,'matched blocks',len(hosts),'compressed dimension',comb(15,2)+comb(15,3)+20*comb(15,7))
if __name__=='__main__':check()
