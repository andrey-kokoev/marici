"""Exact conference matrix test for nested prefixes and all subsets of the final batch."""
from collections import Counter
from itertools import combinations
from math import factorial

from check_diagonal_55_filter import family


def gram(g, keep):
    # The diagonal entries of the signed adjacency matrix S are zero.
    s = [[0 if i == j else 1 if j in g[i] else -1 for j in keep] for i in keep]
    return [[1 + sum(x*y for x,y in zip(a,b)) for b in s] for a in s]


def passes(m, order):
    # Exact PSD test of order*I - (S^2+J) by fraction-free Schur complements.
    a = [[order*(i == j)-v for j,v in enumerate(row)] for i,row in enumerate(m)]
    divisor = 1
    for k in range(len(a)):
        pivot = a[k][k]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(a[k][k+1:]):
                return False
            continue
        for i in range(k+1,len(a)):
            for j in range(i,len(a)):
                num = pivot*a[i][j]-a[i][k]*a[k][j]
                q, r = divmod(num, divisor)
                assert not r
                a[i][j] = a[j][i] = q
        divisor = pivot
    return True


def audit(g):
    outside = set(range(17,24))
    # The two rows force their mutual link in [4,5], but that link fails
    # the conference bound even without the other five new sites.
    pair = [*range(17), 17, 20]
    assert not passes(gram(g, pair), 49) and 20 in g[17]
    changed = {v: g[v].copy() for v in pair}
    changed[17].remove(20)
    changed[20].remove(17)
    assert passes(gram(changed, pair), 45)
    assert all(j not in changed[i] for i,j in combinations((1,4,5,17,20),2))
    prefixes = [5,8,*range(17,25)]
    floors = []
    for n in prefixes:
        m = gram(g, range(n))
        # Smallest integer upper limit on the largest eigenvalue.
        lo, hi = n-1, n*n
        while hi-lo > 1:
            mid = (lo+hi)//2
            if passes(m, mid):
                hi = mid
            else:
                lo = mid
        floors.append(hi)
    print('prefix orders:', prefixes, 'necessary integer bounds:', floors)
    for cap in (45,49):
        allowed = set()
        for k in range(8):
            for q in combinations(sorted(outside), k):
                if passes(gram(g, [*range(17), *q]), cap):
                    allowed.add(frozenset(q))
        # The test is hereditary. Count every ordering by the first failed subset.
        failed = Counter()
        for q in allowed:
            for v in outside-q:
                if q | {v} not in allowed:
                    failed[18+len(q)] += factorial(len(q))*factorial(6-len(q))
        assert sum(failed.values()) == factorial(7)
        print('cap', cap, 'first failure by order:', sorted(failed.items()))
        print('forbidden pairs over 17:', [q for q in combinations(sorted(outside), 2)
                                             if frozenset(q) not in allowed])
        print('after 20, rejected next sites:', sorted(v for v in range(20,24)
              if frozenset((17,18,19,v)) not in allowed))
        assert next(n for n,bound in zip(prefixes,floors) if bound > cap) == 21
        assert frozenset((17,18,19)) in allowed
        assert frozenset((17,18,19,20)) not in allowed


if __name__ == '__main__':
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    _, _, options = family(seed, (0,1))
    for label, g in options.items():
        print(label)
        audit(g)
