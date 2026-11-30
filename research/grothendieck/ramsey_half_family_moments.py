"""Compute half-label multiplier family sizes from CRT and moments, without subgroups."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, gcd, prod


def prime_powers(n):
    result = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result.append((p,e))
        p += 1
    if n > 1:
        result.append((n,1))
    return result


@lru_cache(None)
def unit_axes(n):
    axes = []
    for p,e in prime_powers(n):
        q = p**e
        if p == 2:
            local = ([(2,-1)] if e >= 2 else []) + ([(2**(e-2),5)] if e >= 3 else [])
        else:
            size = (p-1)*p**(e-1)
            root = next(g for g in range(2,q) if gcd(g,q)==1 and
                        all(pow(g,size//r,q)!=1 for r,_ in prime_powers(size)))
            local = [(size,root)]
        embed = (n//q)*pow(n//q,-1,q)
        axes.extend((size,(1+(g-1)*embed)%n) for size,g in local)
    return tuple(axes)


@lru_cache(None)
def unit_coordinates(n):
    axes = unit_axes(n)
    sizes = tuple(size for size,_ in axes)
    logs = {prod(pow(g,k,n) for (_,g),k in zip(axes,v))%n:v
            for v in product(*(range(s) for s in sizes))}
    assert len(logs)==prod(sizes)
    return sizes,logs


def det(columns):
    a = [list(row) for row in zip(*columns)]
    sign = divisor = 1
    for i in range(len(a)-1):
        j = next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:
            return 0
        if j!=i:
            a[i],a[j] = a[j],a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k] = (a[j][k]*pivot-a[j][i]*a[i][k])//divisor
            a[j][i] = 0
        divisor = pivot
    return sign*a[-1][-1]


@lru_cache(None)
def quotient_index(q,residues):
    sizes,logs = unit_coordinates(q)
    if not sizes:
        return 1
    columns = [tuple(h if i==j else 0 for i in range(len(sizes))) for j,h in enumerate(sizes)]
    columns += [logs[u] for u in sorted({q-1,*residues})]
    return gcd(*(det(cols) for cols in combinations(columns,len(sizes))))


def half_orders(n):
    cap = n & -n
    m = n//cap
    return [[n//((1<<j)*b) for b in range(1,m+1) if m%b==0]
            for j in range(cap.bit_length()-1)]


def moments_and_counts(n):
    _,logs = unit_coordinates(n)
    units = sorted({min(u,n-u) for u in logs})
    M = len(units)
    orders = half_orders(n)
    divisors = [h for h in range(1,M+1) if M%h==0]
    moments = []
    for r in range(len(divisors)):
        moment = 0
        for us in combinations_with_replacement(units,r):
            copies = factorial(r)//prod(factorial(c) for c in Counter(us).values())
            fixed = sum(2**sum(quotient_index(q,tuple(sorted({min(u%q,-u%q) for u in us})))
                               for q in layer)-1 for layer in orders)
            moment += copies*fixed
        moments.append(moment)
    return moments,counts_from_moments(M,moments)


def counts_from_moments(M,moments):
    divisors = [h for h in range(1,M+1) if M%h==0]
    assert len(moments)==len(divisors)
    counts = {}
    for h in divisors:
        numerator = [1]
        denominator = 1
        for v in divisors:
            if v!=h:
                numerator = [-v*c+d for c,d in zip(numerator+[0],[0]+numerator)]
                denominator *= h-v
        total = sum(c*b for c,b in zip(numerator,moments))
        k = M//h
        assert total%(denominator*k)==0
        count = total//(denominator*k)
        assert count>=0
        if count:
            counts[k] = count
    return dict(sorted(counts.items()))


if __name__=='__main__':
    from ramsey_half_family_stabilizers import family_counts
    for n in [*range(2,25,2),40,60]:
        moments,counts = moments_and_counts(n)
        assert counts == family_counts(n)
        print(n,moments,counts)
