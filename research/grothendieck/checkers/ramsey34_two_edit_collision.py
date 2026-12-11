"""Find a named two-edit collision among all legal small labelled parents."""
from itertools import combinations


def search(n, exact):
    pairs = list(combinations(range(n), 2))
    triangles = [sum(1 << pairs.index(e) for e in combinations(t, 2))
                 for t in combinations(range(n), 3)]
    fours = [sum(1 << pairs.index(e) for e in combinations(t, 2))
             for t in combinations(range(n), 4)]
    masks = [sum(1 << i for i in e) for e in pairs]
    tri_mask = [sum(1 << i for i in t) for t in combinations(range(n), 3)]
    first = 1 << pairs.index((0, 1))
    seen = {}
    cache = {}

    def rows(g):
        if g not in cache:
            edges = [m for i, m in enumerate(masks) if g >> i & 1]
            blue = [m for b, m in zip(triangles, tri_mask) if not b & g]
            cache[g] = frozenset(r for r in range(1 << n)
                                 if all(r & e != e for e in edges) and all(r & t for t in blue))
        return cache[g]

    for g in range(1 << len(pairs)):
        if g & first or any(not g & f for f in fours): continue
        h = g | first
        if any(h & t == t for t in triangles): continue
        before, after = rows(g), rows(h)
        if not after - before: continue
        degrees = tuple(sum(bool(g >> j & 1) for j,e in enumerate(pairs) if v in e) for v in range(n))
        for e in [(0, 2), (2, 3)]:
            second = 1 << pairs.index(e)
            if h & second or any((h | second) & t == t for t in triangles): continue
            gain = rows(h | second) - after
            key = (e, degrees, before, after) if exact else (e, degrees, len(before), len(after), len(after-before))
            prev = seen.get(key)
            if prev is not None and bool(prev[1]) != bool(gain):
                def edges(x): return [e for j,e in enumerate(pairs) if x >> j & 1]
                print(n,e,degrees,'first counts',len(before),len(after),len(after-before),'parents/gains',edges(prev[0]), sorted(prev[1]),edges(g),sorted(gain),'second totals',len(rows(prev[0]|first|second)),len(rows(h|second)));return True
            seen[key] = g,gain
    return False


if __name__ == '__main__':
    for exact in (True, False):
        print('exact named row sets:',exact)
        if not any(search(n,exact) for n in (4,5,6)): print('no collision through six')
