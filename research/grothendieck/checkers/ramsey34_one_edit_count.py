"""Verify the skipped-triple count on McKay's graph6 catalogues r34_3..8."""
from itertools import combinations
from urllib.request import urlopen


def legal(row, edges, triples):
    return not any(row & e == e for e in edges) and all(row & t for t in triples)


def incidence_count(t, outside, new, obligations):
    from collections import Counter
    from math import comb
    red = {e for e in new if not e & t}
    m = len(red)
    traces = {s & ~t for s in obligations}
    if 0 in traces:
        return 0
    d = {v: sum(bool(v & e) for e in red) for v in outside if v not in traces}
    h = Counter(d.values())
    # Initially treat all pairs as nonedges with no forbidden trace.
    pairs = sum(comb(h[a], 2) if a == b else h[a]*h[b]
                for a in h for b in h if a <= b and a+b == m)
    forbidden = {p for p in traces if p.bit_count() == 2}
    for p in red | forbidden:
        v = p & -p
        w = p ^ v
        if v not in d or w not in d:
            continue
        k = d[v] + d[w]
        pairs -= int(k == m)
        pairs += int(p not in forbidden and k - int(p in red) == m)
    return int(m == 0) + h[m] + pairs


def check(b):
    n = b[0] - 63
    full = (1 << n) - 1
    vertices = [1 << i for i in range(n)]
    pairs = [vertices[i] | vertices[j] for j in range(n) for i in range(j)]
    bits = ((c - 63) >> k & 1 for c in b[1:] for k in range(5, -1, -1))
    edges = {e for e in pairs if next(bits)}
    triples = [sum(t) for t in combinations(vertices, 3)]
    blue = {t for t in triples if not any(t & e == e for e in edges)}
    old = {r for r in range(full + 1) if legal(r, edges, blue)}
    edits = candidates = 0
    for e in set(pairs) - edges:
        new = edges | {e}
        if any(all(p in new for p in pairs if p & t == p) for t in triples):
            continue
        dead = sorted(t for t in blue if t & e == e)
        kept = blue - set(dead)
        count = direct = 0
        for j, t in enumerate(dead):
            outside = [v for v in vertices if not v & t]
            direct += incidence_count(t, outside, new, kept | set(dead[:j]))
            for size in range(3):
                for extras in combinations(outside, size):
                    skipped = t | sum(extras)
                    if any(s & skipped == s for s in dead[:j]):
                        continue
                    candidates += 1
                    count += legal(full ^ skipped, new, kept)
        truth = sum(legal(r, new, kept) for r in range(full + 1) if r not in old)
        assert direct == count == truth, (b, e, direct, count, truth)
        edits += 1
    return edits, candidates


if __name__ == '__main__':
    for n in range(3, 9):
        with urlopen(f'https://users.cecs.anu.edu.au/~bdm/data/r34_{n}.g6', timeout=10) as f:
            results = [check(b.strip()) for b in f if b.strip()]
        print(n, len(results), *map(sum, zip(*results)))
