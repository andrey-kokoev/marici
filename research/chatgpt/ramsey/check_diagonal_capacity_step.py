"""Exact [5,5] contact updates. Compare pair capacity with legal one-site growth."""
from collections import Counter
from itertools import combinations
from math import comb

from check_diagonal_55_filter import family, joined, pentagon_rule
from check_diagonal_forcing import monochrome, rows


def capacity(g, size):
    cap = (None,24,13,4,0)[size]
    result = {}
    for color in (0,1):
        for q in monochrome(g, g, color, size):
            used = sum(all((v in g[i]) == color for i in q) for v in set(g)-set(q))
            result[color,q] = cap-used
    return result


def extend(g, bits):
    h = {v:ns.copy() for v,ns in g.items()}
    h[len(g)] = {i for i,b in enumerate(bits) if b}
    for v in h[len(g)]:
        h[v].add(len(g))
    return h


def loss(g, bits):
    # Begin with all N pairs. Remove N pairs incident to Y sites, then
    # restore each internal N pair and add each internal Y pair once.
    n = len(g)
    return (comb(n,2)-sum(map(len,g.values()))//2 + comb(sum(bits),2)
            - sum(n-1-len(g[i]) for i,b in enumerate(bits) if b))


def verify(g, bits):
    h = extend(g,bits)
    old, new = capacity(g,2), capacity(h,2)
    for (color,q),u in old.items():
        assert new[color,q] == u-all(bits[i] == color for i in q)
    used = loss(g,bits)
    assert sum(old.values())-sum(new[key] for key in old) == used
    assert sum(new.values()) == sum(old.values()) + 13*len(g)-3*used
    return h


def run():
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    _,_,options = family(seed,(0,1))
    grow = pentagon_rule(options)
    for label, parent in options.items():
        g = joined(parent)
        assert next(rows(g,(5,5)),None) is None
        # Try a fifth copy of the added row. It passes the lower levels only.
        bad = verify(g,(1,)*24+(0,)*4)
        minima = [min(capacity(bad,k).values()) for k in range(1,5)]
        assert minima == [0,2,-1,-1]
        print(label,'28 -> 29 rejected copy: minimum residuals',minima)
        g = grow(parent)
        counts = Counter()
        witnesses = {}
        for bits in rows(g,(5,5)):
            used = loss(g,bits)
            counts[used] += 1
            witnesses.setdefault(used,bits)
        for k in (min(counts), max(counts)):
            h = verify(g,witnesses[k])
            assert not any(monochrome(h,h,0,5)) and not any(monochrome(h,h,1,5))
            print(label,k,counts[k],'next step possible',next(rows(h,(5,5)),None) is not None)
        print(label,'legal rows',counts.total(),'initial U',sum(capacity(g,2).values()))


if __name__ == '__main__':
    run()
