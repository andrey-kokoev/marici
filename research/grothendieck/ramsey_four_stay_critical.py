"""Four-stay critical ranks. Shuffle products represent signed combinations of
actual disjoint unions. All rank certificates are modulo p; no shape catalogue.
"""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations
from math import factorial,comb,prod
from fractions import Fraction as F
from ramsey_three_stay_strip import orders as three_orders,five_cycle,nested
p=1009

def compositions(d,r):
    if r==1:yield (d,);return
    for j in range(d+1):
        for tail in compositions(d-j,r-1):yield (j,)+tail

@lru_cache(None)
def density_word(w,exact=False):
    gaps=tuple(map(len,w.split('S')));r=len(gaps)-1
    den=prod(map(factorial,gaps));z=(F(1,den) if exact else pow(den,-1,p))*(-1)**gaps[-1];out={}
    for j in product(*(range(k+1) for k in gaps[1:-1])):
        idx=list(gaps[:-1]);idx[-1]+=gaps[-1]
        for i,t in enumerate(j):idx[i]+=t;idx[i+1]-=t
        u=tuple(idx);v=z*prod((-1)**t*comb(k,t) for t,k in zip(j,gaps[1:-1]));den=prod(i+1 for i in u);out[u]=v/den if exact else v*pow(den,-1,p)%p
    return out


def critical(row,exact=False):
    K=Counter()
    for w,h in row.items():
        for i,v in density_word(w,exact).items():K[i]+=h*v
    return {i:v for i,v in K.items() if v} if exact else {i:v%p for i,v in K.items() if v%p}


def pivot(row,piv):
    v=dict(row)
    while v:
        k=min(v);b=v[k]%p
        if not b:del v[k];continue
        if k not in piv:
            f=pow(b,-1,p);piv[k]={i:n*f%p for i,n in v.items() if n%p};return True
        for i,n in piv[k].items():
            x=(v.get(i,0)-b*n)%p
            if x:v[i]=x
            elif i in v:del v[i]
    return False


def shuffle(U,V):
    out=Counter()
    for a,x in U.items():
        for b,y in V.items():
            for inds in combinations(range(len(a)+len(b)),len(a)):
                g=iter(a);h=iter(b);out[tuple(next(g) if k in inds else next(h) for k in range(len(a)+len(b)))]+=x*y
    return out


def products(d):
    for j in range(1,d-2):
        vs=([critical(three_orders(nested(3,b,c))[1]) for b in (2,3) for c in range(1,b+1)] if d-j==3 else ({t:1} for t in compositions(d-j,3) if t[0]>=1 and sum(t[:2])>=2))
        for V in vs:
            yield shuffle({(j,):1},V)
    for j in range(2,d-1):
        for a in range(1,j+1):
            for b in range(1,d-j+1):yield shuffle({(a,j-a):1},{(b,d-j-b):1})


def order_counter(types,edges=()):
    r=4;allowed=[t for t in range(16) if not any(t&e==e for e in edges)]
    @lru_cache(None)
    def rec(mask,ns):
        if not mask and not any(ns):return 0,{'':1}
        a=max(t.bit_count()+sum(v for m,v in zip(types,ns) if not m&t) for t in allowed if not t&~mask);out=Counter()
        def add(child,w):
            b,z=child;s='I' if a>b else 'S'
            for u,h in z.items():out[u+s]+=w*h
        for i in range(r):
            if mask>>i&1:add(rec(mask^(1<<i),ns),1)
        for i,v in enumerate(ns):
            if v:add(rec(mask,ns[:i]+(v-1,)+ns[i+1:]),v)
        return a,dict(out)
    return rec


def check(n):
    d=n-4;P={};target=comb(n-2,3)-d-1
    for row in products(d):pivot(row,P)
    rp=len(P);rec=order_counter((1,3,7,15))
    for ns in compositions(d,4):
        if min(ns[3],sum(ns[2:])-1,sum(ns[1:])-2)<1:continue
        a,z=rec(15,ns);assert a==d;pivot(critical(z),P)
    rec.cache_clear();bp=len(P);assert n==8 or bp==target-2,(n,bp,target)
    cycle=critical(three_orders(*five_cycle(5))[1]);odd=critical(three_orders([0,1,0,0,0,1,1,0],(3,))[1]);
    for j,V in ((d-2,cycle),(d-3,odd)):assert pivot(shuffle({(j,):1},V),P)
    assert n==8 or len(P)==target;return rp,bp,len(P),target

def prefix_cert():
    from itertools import combinations_with_replacement
    w={(3,0,0):-9,(2,1,0):2,(1,2,0):3,(2,0,1):-5};rows={};cnt=0
    for cols in combinations_with_replacement(range(8),3):
        a,words=three_orders(tuple(cols.count(i) for i in range(8)))
        if a!=3:continue
        K=critical(words,True);assert all(u.endswith('S') for u in words);assert sum(w.get(i,0)*v for i,v in K.items())==0;cnt+=1;pivot({i:v.numerator*pow(v.denominator,-1,p)%p for i,v in K.items()},rows)
    assert len(rows)==4
    cycle=critical(three_orders(*five_cycle(5))[1],True);odd=critical(three_orders([0,1,0,0,0,1,1,0],(3,))[1],True)
    assert cycle=={(2,0,0):-10,(1,1,0):15} and sum(w.get(i,0)*v for i,v in odd.items())==-30
    print('six-prefix bipartite cases/rank, odd response:',cnt,len(rows),-30)

if __name__=='__main__':
    import sys
    prefix_cert()
    for n in map(int,sys.argv[1:]):print(n,check(n),flush=True)
