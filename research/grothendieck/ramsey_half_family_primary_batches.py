"""Batch half-label stabilizer moments by prime powers of the multiplier group."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial, prod

from ramsey_half_family_moments import (
    counts_from_moments, half_orders, prime_powers, quotient_index, unit_axes,
)
from ramsey_half_family_relation_batches import relation_signatures


def primary_part(value, p):
    result = 1
    while value % p == 0:
        result *= p
        value //= p
    return result


def primary_axes(n, p, axes):
    return [(h,pow(g,size//h,n)) for size,g in axes if (h:=primary_part(size,p))>1]


def primary_units(n, p, axes):
    bases = primary_axes(n,p,axes)
    units = set()
    for exponents in product(*(range(h) for h,_ in bases)):
        u = prod(pow(g,k,n) for (_,g),k in zip(bases,exponents))%n
        units.add(min(u,n-u))
    return sorted(units)


def primary_signatures(p, units, orders, r):
    histogram = Counter()
    for us in combinations_with_replacement(units,r):
        signature = tuple(primary_part(quotient_index(q,tuple(sorted({min(u%q,-u%q) for u in us}))),p)
                          for q in orders)
        copies = factorial(r)//prod(factorial(c) for c in Counter(us).values())
        histogram[signature] += copies
    assert sum(histogram.values())==len(units)**r
    return histogram


def rank_signatures(n, p, units, orders, r):
    """Count batches directly for a cyclic part or an elementary part of rank two."""
    size = len(units)
    total = p**r
    full = tuple(primary_part(quotient_index(q,()),p) for q in orders)
    histogram = Counter({full:1})  # All r multipliers are the identity.
    identity = {1,n-1}
    generator = next((u for u in units if pow(u,size//p,n) not in identity),None)
    if generator is not None:
        order = p
        while order <= size:
            u = pow(generator,size//order,n)
            signature = tuple(primary_part(quotient_index(q,(min(u%q,-u%q),)),p) for q in orders)
            histogram[signature] += order**r-(order//p)**r
            order *= p
    elif size==p*p and all(pow(u,p,n) in identity for u in units):
        # A nontrivial proper kernel is a line. Only these lines affect the signature.
        kernels = [frozenset(u for u in units if u%q in (1,q-1)) for q in orders]
        lines = {K for K in kernels if len(K)==p}
        for line in lines:
            signature = tuple(s if len(K)==size or line==K else s//p for s,K in zip(full,kernels))
            histogram[signature] += total-1
        other_lines = p+1-len(lines)
        if other_lines:
            signature = tuple(s if len(K)==size else s//p for s,K in zip(full,kernels))
            histogram[signature] += other_lines*(total-1)
        signature = tuple(s//(size//len(K)) for s,K in zip(full,kernels))
        histogram[signature] += (total-1)*(total-p)
    else:
        return None
    assert sum(histogram.values()) == size**r
    return +histogram


def valuation_signatures(n, p, axes, orders, r):
    """Normalize successive unused row tails, weighting each by its valuation count."""
    bases = primary_axes(n,p,axes)
    histogram = Counter()
    representatives = 0

    def visit(i,columns,weight):
        nonlocal representatives
        if i==len(bases):
            reps = tuple(min(u,n-u) for u in columns)
            signature = tuple(primary_part(quotient_index(q,tuple(sorted({min(u%q,-u%q) for u in reps}))),p)
                              for q in orders)
            histogram[signature] += weight
            representatives += 1
            return
        h,g = bases[i]
        spare = r-len(columns)
        powers = [pow(g,k,n) for k in range(h)]
        for prefix in product(powers,repeat=len(columns)):
            updated = tuple(u*v%n for u,v in zip(columns,prefix))
            visit(i+1,updated,weight)  # Zero tail.
            if spare:
                v = 1
                while v<h:
                    tail_count = (h//v)**spare-(h//(v*p))**spare
                    visit(i+1,updated+(powers[v],),weight*tail_count)
                    v *= p

    visit(0,(),1)
    assert sum(histogram.values()) == prod(h for h,_ in bases)**r
    # Work above in the full units; each quotient tuple has two lifts per entry at p=2.
    copies = 2**r if p==2 and n>2 else 1
    assert all(w%copies==0 for w in histogram.values())
    return Counter({s:w//copies for s,w in histogram.items()}),representatives


def predict_axis_order(bases):
    """Leave one largest modulus last; order the rest by decreasing modulus."""
    if not bases:
        return []
    last = max(range(len(bases)),key=lambda i:(bases[i][0],i))
    return sorted(bases[:last]+bases[last+1:],key=lambda axis:-axis[0])+[bases[last]]


def batched_counts(n, *, reorder=False):
    axes = unit_axes(n)
    M = prod(size for size,_ in axes)//(2 if n>2 else 1)
    parts = []
    for p,_ in prime_powers(M):
        bases = primary_axes(n,p,axes)
        parts.append((p,primary_units(n,p,axes),predict_axis_order(bases) if reorder else bases))
    assert prod(len(units) for _,units,_ in parts)==M
    layers = half_orders(n)
    orders = sorted({q for layer in layers for q in layer})
    positions = {q:i for i,q in enumerate(orders)}
    moments = []
    for r in range(prod(e+1 for _,e in prime_powers(M))):
        combined = Counter({(1,)*len(orders):1})
        for p,units,bases in parts:
            local = rank_signatures(n,p,units,orders,r)
            if local is None:
                local,_ = relation_signatures(n,p,bases,orders,r)
            nxt = Counter()
            for a,w in combined.items():
                for b,v in local.items():
                    nxt[tuple(i*j for i,j in zip(a,b))] += w*v
            combined = nxt
        assert sum(combined.values())==M**r
        moments.append(sum(weight*sum(2**sum(indices[positions[q]] for q in layer)-1
                                      for layer in layers)
                           for indices,weight in combined.items()))
    return moments,counts_from_moments(M,moments)


if __name__=='__main__':
    from ramsey_half_family_moments import moments_and_counts
    from ramsey_half_family_stabilizers import family_counts
    for r in range(6):
        for n,p in ((24,2),(56,2),(56,3),(90,2)):
            units = primary_units(n,p,unit_axes(n))
            orders = sorted({q for layer in half_orders(n) for q in layer})
            assert rank_signatures(n,p,units,orders,r)==primary_signatures(p,units,orders,r)
    for n in (40,48,80,96):
        axes = unit_axes(n)
        units = primary_units(n,2,axes)
        orders = sorted({q for layer in half_orders(n) for q in layer})
        for r in range(5):
            computed,_ = valuation_signatures(n,2,axes,orders,r)
            assert computed==primary_signatures(2,units,orders,r)
    for n in [*range(2,25,2),40,48,56,60,70,80,90,96]:
        moments,counts = batched_counts(n)
        assert (moments,counts)==moments_and_counts(n)
        if n==56:
            assert counts==family_counts(n)
        if n in (40,48,80,96):
            assert (moments,counts)==batched_counts(n,reorder=True)
        if n in (24,40,56,90):
            print(n,moments,counts)
    print('All batched moments match direct tuple counts.')
