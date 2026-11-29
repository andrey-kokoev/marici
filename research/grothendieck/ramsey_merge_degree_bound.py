"""Necessary joint conditions for groups incident at one named site.
Enumerate how its eight pairs divide among groups (at most two per group).
Count group-bit assignments by edge weight and true degree at that site."""
from itertools import product,combinations_with_replacement
from collections import Counter
from functools import lru_cache
from ramsey_merge_local_bound import parts,coeff

@lru_cache(None)
def subsets(n):
 return [(m,m.bit_count()) for m in range(1<<n)]

def profiles(p):
 buckets=Counter(p)
 for block in product(*(list(combinations_with_replacement(range(min(2,w)+1),n)) for w,n in buckets.items())):
    d=sum(block,())
    if sum(d)==8:yield d

def survivors(p):
 M={t:[] for t in (14,15)}
 for m,_ in subsets(len(p)):
    w=sum(x for i,x in enumerate(p) if m>>i&1)
    if w in M:M[w].append(m)
 keep=[]
 for d in profiles(p):
    a=sum(1<<i for i,x in enumerate(d) if x);b=sum(1<<i for i,x in enumerate(d) if x==2)
    count={t:Counter((m&a).bit_count()+(m&b).bit_count() for m in ms) for t,ms in M.items()}
    u=count[15];v=count[14]
    if u[3]>=56 and u[4]>=28 and v[3]+v[4]>=126 and v[3]>=56:keep.append(d)
 return keep
if __name__=='__main__':
 for k in range(11,14):
    alive=[]
    for p in parts(36,k):
        if coeff(p,15)<84 or coeff(p,14)<126:continue
        d=survivors(p)
        if not d:continue
        for w,n in Counter(p).items():
            incident=[sum(deg for size,deg in zip(p,row) if size==w) for row in d]
            if not 9*min(incident)<=2*w*n<=9*max(incident):break
        else:alive.append(p)
    print(k,len(alive),alive[:4],flush=True)
    if alive:break
