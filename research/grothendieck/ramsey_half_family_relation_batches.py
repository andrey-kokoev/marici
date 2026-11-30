"""Merge prime-power moment batches by their joint coefficient relations."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, prod

from ramsey_half_family_moments import prime_powers


def bezout(a,b):
    """Positive gcd and its coefficients (for a,b not both zero)."""
    x,y,u,v = 1,0,0,1
    while b:
        q,a,b = a//b,b,a%b
        x,y,u,v = u,v,x-q*u,y-q*v
    return (a,x,y) if a>0 else (-a,-x,-y)


def eliminate(B,i,j,a,b):
    d,x,y = bezout(a,b)
    u,v = B[i],B[j]
    B[i] = tuple(x*s+y*t for s,t in zip(u,v))
    B[j] = tuple((-b//d)*s+(a//d)*t for s,t in zip(u,v))
    return d


def normal_basis(B):
    """Canonical upper-triangular row basis for a full-rank integer lattice."""
    width = len(B[0])
    for i in range(width):
        for j in range(i+1,len(B)):
            if B[j][i]:
                eliminate(B,i,j,B[i][i],B[j][i])
        if B[i][i]<0:
            B[i] = tuple(-x for x in B[i])
        assert B[i][i]>0
        for j in range(i):
            q = B[j][i]//B[i][i]
            B[j] = tuple(s-q*t for s,t in zip(B[j],B[i]))
    return tuple(B[:width])


@lru_cache(maxsize=65536)
def impose(basis,row,modulus):
    checks = [sum(a*b for a,b in zip(v,row))%modulus for v in basis]
    if not any(checks):
        return basis
    B = list(basis)
    for j in range(1,len(B)):
        if checks[j]:
            checks[0] = eliminate(B,0,j,checks[0],checks[j])
    scale = modulus//gcd(checks[0],modulus)
    B[0] = tuple(scale*x for x in B[0])
    return normal_basis(B)


def extend(basis):
    return tuple(v+(0,) for v in basis)+((0,)*len(basis)+(1,),)


def identity_basis(width, scale=1):
    return tuple(tuple(scale if i==j else 0 for i in range(width)) for j in range(width))


@lru_cache(maxsize=65536)
def truncate(basis,period):
    if period==1:
        return identity_basis(len(basis))
    return normal_basis(list(basis+identity_basis(len(basis),period)))


@lru_cache(maxsize=65536)
def lattice_index(basis):
    return prod(v[i] for i,v in enumerate(basis))


def projected_order(g,h,p,q):
    while h>1 and pow(g,h//p,q)==1:
        h //= p
    return h


def relation_signatures(n,p,bases,orders,r):
    """Return final signature weights and numbers of live states after each axis."""
    local_moduli = [p0**e for p0,e in prime_powers(n)] if p==2 else []
    sign = [h//2 if any(q>2 and pow(g,h//2,q)==q-1 for q in local_moduli) else 0 for h,g in bases]
    assert prod(pow(g,s,n) for (_,g),s in zip(bases,sign))%n == (n-1 if p==2 else 1)
    masks = [tuple(projected_order(g,h,p,q) for q in orders) for h,g in bases]
    target_sizes = [prod(column) for column in zip(*masks)]
    periods = [(1,)*len(orders)]
    for moduli in reversed(masks):
        periods.append(tuple(map(max,zip(periods[-1],moduli))))
    periods.reverse()
    start = tuple((1,((1,),)) for _ in orders)
    states = Counter({(0,start):1})
    sizes = []
    for i,((h,_),s,moduli) in enumerate(zip(bases,sign,masks)):
        nxt = Counter()
        for (k,relations),weight in states.items():
            tails = [(False,0,1)]
            if k<r:
                v = 1
                while v<h:
                    tails.append((True,v,(h//v)**(r-k)-(h//(v*p))**(r-k)))
                    v *= p
            for prefix in product(range(h),repeat=k):
                for pivot,entry,copies in tails:
                    row = (s,)+prefix+((entry,) if pivot else ())
                    new = []
                    for (index,B),q,period in zip(relations,moduli,periods[i+1]):
                        old = extend(B) if pivot else B
                        refined = impose(old,tuple(x%q for x in row),q)
                        ratio,remainder = divmod(lattice_index(refined),lattice_index(old))
                        assert remainder==0
                        new.append((index*ratio,truncate(refined,period)))
                    nxt[k+int(pivot),tuple(new)] += weight*copies
        states = nxt
        sizes.append(len(states))

    result = Counter()
    for (_,relations),weight in states.items():
        indices = [index for index,_ in relations]
        assert all(s%i==0 for s,i in zip(target_sizes,indices))
        result[tuple(s//i for s,i in zip(target_sizes,indices))] += weight
    assert sum(result.values())==prod(h for h,_ in bases)**r
    lifts = 2**r if p==2 else 1
    assert all(w%lifts==0 for w in result.values())
    return Counter({key:w//lifts for key,w in result.items()}),sizes


if __name__=='__main__':
    from ramsey_half_family_primary_batches import (
        half_orders, primary_axes, primary_signatures, primary_units, unit_axes, valuation_signatures,
    )
    for n,p in ((24,2),(40,2),(48,2),(56,2),(56,3),(80,2),(96,2),(120,2)):
        axes = unit_axes(n)
        bases = primary_axes(n,p,axes)
        units = primary_units(n,p,axes)
        orders = sorted({q for layer in half_orders(n) for q in layer})
        for r in range(5):
            merged,states = relation_signatures(n,p,bases,orders,r)
            weighted,forms = valuation_signatures(n,p,axes,orders,r)
            assert merged==weighted==primary_signatures(p,units,orders,r)
        print(n,p,'tuple length',r,'states',states,'unmerged forms',forms,'final signatures',len(merged))
