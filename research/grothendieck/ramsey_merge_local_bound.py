"""Count distinct omissions forcing each class on or off, by its incidence shape."""
from itertools import combinations
from ramsey_one_group_shapes import shapes,edges,safe
from ramsey_merge_greedy import P,tables
from collections import defaultdict

def parts(n,k,lo=1):
 if not k:
    if not n:yield ()
    return
 for i in range(lo,min(5,n//k)+1):
    for t in parts(n-i,k-1,i):yield (i,)+t

def coeff(p,t):
 a=[1]+[0]*t
 for w in p:
    for j in range(t,w-1,-1):a[j]+=a[j-w]
 return a[t]
if __name__=='__main__':
 cases=list(tables(3))+list(tables(4)); req=defaultdict(list)
 for s in shapes(9):
    g=edges(s)
    if not g or not safe(cases,g):continue
    forced=[0]*4
    for j,(a,b) in enumerate(cases):
        one=zero=a
        for i in g:one&=b[i];zero&=a^b[i]
        shift=0 if j<84 else 2
        forced[shift]+=not zero;forced[shift+1]+=not one
    req[len(g)].append(forced)
 for k in range(11,16):
    weight=local=0
    for p in parts(36,k):
        if coeff(p,15)<84 or coeff(p,14)<126:continue
        weight+=1
        for w in set(p):
            rest=list(p);rest.remove(w);cap=[coeff(rest,t) for t in (15-w,15,14-w,14)]
            if not any(all(a<=b for a,b in zip(profile,cap)) for profile in req[w]):break
        else:local+=1
    print(k,weight,local)
    if local:break
