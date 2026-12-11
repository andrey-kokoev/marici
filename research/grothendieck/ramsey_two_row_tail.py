"""Compress the last two rows of a saturated finish by their union.

Run with no arguments to replay d=7 on all labeled sources with m<=4.
This evaluates the same one-arm coefficient as the direct counter, but
sums over obligation profiles of five rows, not seven-row boards.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, prod
import sys

from ramsey_fixed_outside_series import outside_graphs
from ramsey_fixed_outside_polynomials import finish_polynomial, load_basis
from ramsey_native_finish import graphs, independent_sets, orbit_size


def tail_count(independent, m, one, two):
    """Ordered row pairs: their union hits one, and each row hits two."""
    size=1<<m
    cumulative=[0]*size
    for row in independent:
        cumulative[row]=int(all(row & x for x in two))
    for v in range(m):
        bit=1<<v
        for s in range(size):
            if s & bit:
                cumulative[s]+=cumulative[s^bit]
    # The square counts two admissible rows whose union is contained in s.
    exact_union=[c*c for c in cumulative]
    for v in range(m):
        bit=1<<v
        for s in range(size):
            if s & bit:
                exact_union[s]-=exact_union[s^bit]
    return sum(c for s,c in enumerate(exact_union) if all(s & x for x in one))


def finish(independent, m, d):
    """Return the exact count and the number of retained multisets/profiles."""
    assert d>=2
    independent=tuple(sorted(independent,key=lambda x:(x.bit_count(),x)))
    if independent[-1].bit_count()>=d:
        return 0,0,0  # The root already violates the saturated bound.
    demands=tuple((x,x.bit_count()) for x in independent if x)
    profiles=Counter()
    multisets=0
    for prefix in combinations_with_replacement(independent,d-2):
        kept=[]
        for x,required in demands:
            deficit=required-sum(bool(x & row) for row in prefix)
            if deficit>2:
                break
            # Smaller sets come first. Hitting a smaller set at least as
            # often already implies this obligation on its superset.
            if deficit>0 and not any(y & x == y and k>=deficit for y,k in kept):
                kept.append((x,deficit))
        else:
            profile=tuple(tuple(x for x,k in kept if k==i) for i in (1,2))
            profiles[profile]+=factorial(d-2)//prod(factorial(n) for n in Counter(prefix).values())
            multisets+=1
    total=sum(weight*tail_count(independent,m,*p) for p,weight in profiles.items())
    return total,multisets,len(profiles)


def transfer(independent, m, d):
    """Merge equivalent obligations after every row, not only at the tail."""
    assert d>=2
    independent=tuple(sorted(independent,key=lambda x:(x.bit_count(),x)))
    if independent[-1].bit_count()>=d:
        return 0,()
    states={tuple((x,x.bit_count()) for x in independent if x):1}
    sizes=[1]

    @lru_cache(200_000)
    def advance(profile, row):
        next_profile=[]
        for x,k in profile:
            need=k-bool(x & row)
            if need and not any(y & x == y and n>=need for y,n in next_profile):
                next_profile.append((x,need))
        return tuple(next_profile)

    for i in range(d-2):
        following=Counter()
        for profile,weight in states.items():
            for row in independent:
                nxt=advance(profile,row)
                if all(k<=d-i-1 for x,k in nxt):
                    following[nxt]+=weight
        states=following
        sizes.append(len(states))
    total=sum(weight*tail_count(independent,m,*(tuple(x for x,k in p if k==i) for i in (1,2)))
              for p,weight in states.items())
    return total,tuple(sizes)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-size',type=int,help='read smaller graph6 sources from stdin')
    args=parser.parse_args()
    if args.source_size is not None:
        m=args.source_size
        total=multisets=profiles=0
        for g in graphs(sys.stdin.buffer,m):
            ind=independent_sets(g)
            count,p,q=finish(ind,m,7)
            assert count==transfer(ind,m,7)[0]
            total+=orbit_size(g)*count
            multisets+=p
            profiles+=q
        print(f'm={m}: {total} finishes; {multisets} prefix multisets -> {profiles} profiles')
        return
    basis=load_basis()
    for m in range(5):
        stats=[]
        for ind in outside_graphs(m):
            counter=finish(ind,m,7)
            assert counter[0]==transfer(ind,m,7)[0]
            stats.append(counter)
        count,multisets,profiles=map(sum,zip(*stats))
        assert count==finish_polynomial(basis,m,7)[7]
        print(f'm={m}: {count} finishes; {multisets} prefix multisets -> {profiles} profiles')


if __name__=='__main__':
    main()
