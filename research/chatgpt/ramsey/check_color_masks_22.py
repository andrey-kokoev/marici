"""Bit-parallel check of all mutual colorings for up to six incoming occurrences."""
from functools import lru_cache, reduce
from itertools import combinations
from operator import and_


@lru_cache(None)
def patterns(n):
    assert 2 <= n <= 6
    edges = list(combinations(range(n),2))
    # Bit j denotes coloring j of the complete graph on n occurrences.
    full = (1 << (1 << len(edges))) - 1
    y = {e: full // ((1 << (1 << k))+1) for k,e in enumerate(edges)}
    return full, [(q,reduce(and_,(full ^ y[e] for e in combinations(q,2))),
                     reduce(and_,(y[e] for e in combinations(q,2))))
                  for k in range(2,min(n,5)+1) for q in combinations(range(n),k)]


class ColorMasks:
    def __init__(self,inv):
        self.inv = inv
        self.old = (1<<inv.p.n)-1
        self.edges = [sum(1<<i for i in inv.p.g[j]) for j in range(inv.p.n)]

    @lru_cache(65536)
    def has_edge(self,bits,c):
        while bits:
            low = bits & -bits
            bits ^= low
            adj = self.edges[low.bit_length()-1]
            if bits & (adj if c else ~adj):
                return True
        return False

    def legal(self,xs):
        possible,tests = patterns(len(xs))
        for q,n,y in tests:
            if len(q)==2:
                a,b = self.inv.masks[xs[q[0]]]
                c,d = self.inv.masks[xs[q[1]]]
                if a & c:
                    possible &= ~n
                if b & d:
                    possible &= ~y
            elif len(q)==5:
                possible &= ~(n|y)
            else:
                for color,mask in enumerate((n,y)):
                    if not possible & mask:
                        continue
                    common = self.old
                    for j in q:
                        common &= xs[j] if color else ~xs[j]
                    if common and (len(q)==4 or self.has_edge(common,color)):
                        possible &= ~mask
            if not possible:
                return False
        return True


if __name__=='__main__':
    from random import Random
    from check_signature_22 import Inventory
    from check_catalogue_bound import rejection_depth
    inv = Inventory()
    tester = ColorMasks(inv)
    rng = Random(22)
    for n in range(2,7):
        tested = 0
        for _ in range(500):
            q = rng.choices(list(inv.host.values())+list(inv.repeat)*2,k=n)
            if all(inv.pair(x,y) for x,y in combinations(q,2)):
                assert tester.legal(q)==(rejection_depth(inv.p,q,tuple(range(n))) is None)
                tested += 1
        print(n,tested,flush=True)
