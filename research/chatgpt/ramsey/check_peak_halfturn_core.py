"""Exact midpoint multiplicities on the two reflected-boundary peak geometries."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter


def add(p, q):
    return tuple(x+y for x, y in zip(p, q))


def scale(k, p):
    return tuple(k*x for x in p)


def dot(p, q):
    return sum(x*y for x, y in zip(p, q))


def maximal_external_core(old):
    # Rank external pair midpoints by the number of old pairs they exchange.
    # Keep ties visible. No target, reference center, or edge classes are used.
    counts = Counter(scale(F(1, 2), add(x, y)) for x, y in combinations(old, 2))
    best = max(n for c, n in counts.items() if c not in old)
    centers = [c for c, n in counts.items() if c not in old and n == best]
    print('max-core: old, core, tied centers, union without/with pole:',
          len(old), 2*best, len(centers), 2*len(old)-2*best, 2*len(old)-2*best+1)


# Frame p=(0,0), q=(2,0); false quarter-turn offset row.
row = [(0, 0), (0, -2), (1, -2), (2, -2), (2, 0)]
for h in row[1:3]:  # the two observed north hinges, not candidate centers
    def mirror(x):
        return add(scale(F(2*dot(x, h), dot(h, h)), h), scale(-1, x))
    eight = set(row) | {mirror(x) for x in row}
    assert len(eight) == 8
    maximal_external_core(set(row))
    maximal_external_core(eight)
    for f in sorted(x for x in eight if dot(x, x) == max(dot(v, v) for v in eight)):
        pole = scale(2, f)
        peak = eight | {pole} | {add(scale(2, pole), scale(-1, x)) for x in eight}
        assert len(peak) == 17
        maximal_external_core(peak)
        mids = Counter(scale(F(1, 2), add(x, y)) for x, y in combinations(peak, 2))
        hist = Counter(n for q, n in mids.items() if q not in peak)
        print('hinge', h, 'far', f, 'pair count -> number of external centers', sorted(hist.items()))
        centers = sorted(q for q, n in mids.items() if n == 5 and q not in peak)
        print('five-pair centers:', centers)
        for q in centers:
            def image(c, x):
                return add(scale(2, c), scale(-1, x))
            sites = peak | {image(q, x) for x in peak}
            assert len(sites) == 24
            maximal_external_core(sites)
            # Fixed motion: exchange the retained marked endpoints (0,0),(2,0).
            # One update is union with its image, without reading size or colors.
            mark_mid = (1, 0)
            for old in (set(row), eight, peak, sites):
                moved = {image(mark_mid, x) for x in old}
                grown = old | moved
                assert {image(mark_mid, x) for x in grown} == grown
                print('marked midpoint: old/core/union', len(old), len(old & moved), len(grown))
            # Repeat the earlier pole construction from the retained mark r=(0,0).
            # Try every farthest tie without consulting any target count.
            far_d2 = max(dot(x, x) for x in sites)
            for far in sorted(x for x in sites if dot(x, x) == far_d2):
                trial = scale(2, far)
                print('marked farthest rule:', trial, 'old partners:',
                      sum(image(trial, x) in sites for x in sites))
            counts = Counter(scale(F(1, 2), add(x, y)) for x, y in combinations(sites, 2))
            poles = [c for c, n in counts.items() if n == (3 if c in sites else 4)]
            for c in poles:
                assert len(sites | {c} | {image(c, x) for x in sites}) == 41
            print('24-site center', q, 'new poles', sum(c not in sites for c in poles),
                  'old poles', sum(c in sites for c in poles), 'examples',
                  [next((c for c in sorted(poles) if (c in sites) == old), None) for old in (False, True)])
