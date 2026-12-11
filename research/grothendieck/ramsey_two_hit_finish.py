"""Fixed named core, t=2: capped hit profiles versus direct labeled supports."""
from collections import Counter
from itertools import combinations, product
from ramsey_gain_antichain import independent


def profiles(g):
    supports = independent(g)
    h = max(s.bit_count() for s in supports)
    top = [s for s in supports if s.bit_count() == h]
    # A hit on a larger constraint does not imply a hit on a subset.
    near = [s for s in supports if s.bit_count() == h-1]
    tests = top + near
    signatures = Counter(sum(1 << i for i,x in enumerate(tests) if s & x)
                         for s in supports)
    return (1 << len(top))-1, (1 << len(tests))-1, signatures


def count(g,d):
    m,all_tests,sig = profiles(g)
    states = {(0,0):1}
    for _ in range(d):
        new = Counter()
        for (once,twice),v in states.items():
            for hit,n in sig.items():
                new[once|hit, twice|(once&hit&m)] += v*n
        states = new
    return states.get((all_tests,m),0)


def direct(g,d):
    supports = independent(g); h = max(x.bit_count() for x in supports)
    a = h+d-2
    return sum(all(x.bit_count()+sum(not (x&s) for s in rows)<=a for x in supports)
               for rows in product(supports,repeat=d))


if __name__ == '__main__':
    ntests = 0
    for n in range(2,5):
        pairs = list(combinations(range(n),2))
        for edges in range(1<<len(pairs)):
            g = [0]*n
            for k,(i,j) in enumerate(pairs):
                if edges>>k&1: g[i] |= 1<<j; g[j] |= 1<<i
            if any(g[i]&g[j] for i,j in pairs if g[i]>>j&1): continue
            for d in (3,4):
                assert count(g,d)==direct(g,d); ntests+=1
    g=(2,5,10,4); m,b,sig=profiles(g)
    def check_prefix(rows):
        tests = [x for x in independent(g) if x]
        state = tuple(min(x.bit_count(),sum(bool(x&r) for r in rows)) for x in tests)
        return state, sorted(s for s in independent(g) if all(v+bool(s&x)>=x.bit_count() for x,v in zip(tests,state)))
    first = check_prefix((0,9,10)); second = check_prefix((1,2,8))
    assert first == second and first[1] == [4,5]
    print('checks:',ntests,'; P4: support types',len(sig),'of',len(independent(g)),'; finishes',count(g,3))
