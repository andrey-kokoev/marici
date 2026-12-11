"""Catalogue-free recursion for fixed-start Ramsey counts.

Usage: python ramsey_forbidden_pattern_recursion.py L d a
Return the exact size-a coefficient; the only input is L, d, a.
For verification: pass --audit to compare with the saved prefix.
"""
import argparse
from csv import DictReader
from functools import lru_cache
from itertools import combinations
from pathlib import Path


def restrict(patterns, positive, negative):
    """Condition forbidden patterns on specified signs, leaving only unknown bits."""
    return tuple(sorted({(p & ~positive, n & ~negative) for p,n in patterns
                         if not (p & negative or n & positive)}))


@lru_cache(maxsize=200_000)
def ways(patterns):
    """Count legal sign assignments to the union of the bits in patterns."""
    if not patterns:
        return 1
    if patterns[0] == (0,0):
        return 0
    support = 0
    for p,n in patterns:
        support |= p | n
    # Disjoint branches: identify the first bit that disagrees with the
    # chosen forbidden pattern. Short patterns require fewer branches.
    p,n = min(patterns, key=lambda pn: (pn[0] | pn[1]).bit_count())
    required_p = p
    bits = p | n
    positive = negative = total = 0
    while bits:
        bit = bits & -bits
        bits ^= bit
        if bit & required_p:
            child = restrict(patterns, positive, negative | bit)
        else:
            child = restrict(patterns, positive | bit, negative)
        if not child or child[0] != (0,0):
            unseen = support & ~(positive | negative | bit)
            for u,v in child:
                unseen &= ~(u | v)
            total += ways(child) << unseen.bit_count()
        if bit & required_p:
            positive |= bit
        else:
            negative |= bit
    return total


def bounded(L,d,k):
    if not 0 <= d < L or d > k or k < 1:
        return 0
    pairs = {pair:1<<i for i,pair in enumerate(combinations(range(L),2))}
    positive = sum(pairs[0,v] for v in range(1,d+1))
    negative = sum(pairs[0,v] for v in range(d+1,L))
    def masks(size):
        return (sum(pairs[pair] for pair in combinations(s,2))
                for s in combinations(range(L),size))
    patterns = restrict([(m,0) for m in masks(3)] + [(0,m) for m in masks(k+1)],
                        positive,negative)
    unused = sum(pairs.values()) & ~(positive | negative)
    for p,n in patterns:
        unused &= ~(p | n)
    return ways(patterns) << unused.bit_count()


def exact(L,d,a):
    return bounded(L,d,a)-bounded(L,d,a-1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cell', nargs='*', type=int, metavar='N')
    parser.add_argument('--audit', action='store_true')
    args = parser.parse_args()
    if args.audit:
        with Path(__file__).with_name('ramsey_signed_exact6.csv').open(newline='') as f:
            for r in DictReader(f):
                L=int(r['labels'])
                if 6<=L<=8:
                    row=[exact(L,d,6) for d in range(7)]
                    assert row==[int(r[f'd{d}']) for d in range(7)]
                    print(L,*row)
    else:
        print(exact(*args.cell))
