"""Exact minimum number of six-set hit requirements for the fixed 21-vertex parent.

Upper certificate: six neighborhood rows, checked by independent hitting sets.
Lower certificate: dual residual-cover recurrence, integer bit masks, no new graphs.
"""
from functools import lru_cache
from ramsey_21_seven_hit_certificate import RECORD, decode, finish
from ramsey_gain_antichain import independent, facets

CENTERS = (0, 7, 10, 11, 13, 19)


def main():
    g = decode(RECORD)
    six = tuple(g[i] for i in CENTERS)
    assert len(set(six)) == 6
    for t in six:
        assert t.bit_count() == 6 and not any(row & t for i,row in enumerate(g) if t>>i & 1)
    remaining, counts = finish(g, six)
    assert not remaining
    print('neighborhood test centers:', CENTERS, 'prefix counts:', counts)

    supports = independent(g)
    tests = sorted(t for t in supports if t.bit_count()==6)
    maxima = facets(supports)
    # If an independent support survives, every independent superset survives.
    # Thus it is enough to reject all inclusion-maximal independent supports.
    raw = {sum(1<<j for j,t in enumerate(tests) if not t&s) for s in maxima}
    demands = []
    for r in sorted(raw, key=lambda x:(x.bit_count(),x)):
        if not any(p&r==p for p in demands): demands.append(r)
    assert all(demands)
    full = (1<<len(demands))-1
    covers = [sum(1<<i for i,r in enumerate(demands) if r>>j & 1) for j in range(len(tests))]
    print('supports, maximal supports, tests, irredundant demands:',
          len(supports),len(maxima),len(tests),len(demands))
    assert (len(supports),len(maxima),len(tests),len(demands))==(1907,131,112,119)

    @lru_cache(None)
    def possible(u,k):
        if not u: return True
        if k==0 or k*max((u&c).bit_count() for c in covers)<u.bit_count(): return False
        first=u&-u
        # Any solution has some test covering first. For equal cost retain
        # only inclusion-minimal residuals; a larger residual cannot be easier.
        children={u&~c for c in covers if first&c}
        small=[]
        for v in sorted(children,key=lambda x:(x.bit_count(),x)):
            if any(w&v==w for w in small):continue
            if possible(v,k-1):return True
            small.append(v)
        return False

    assert not possible(full,5)
    print('at most five tests: impossible; residual states:',possible.cache_info().misses)
    print('minimum number of original tests: 6')


if __name__=='__main__':main()
