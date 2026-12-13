"""Legal grade-one cuts for private rows and prescribed shared pairs."""
from collections import Counter
from itertools import combinations

from check_profile_future import bounds, covered, initial
from check_profile_joint import classify, feed, incidence, start
from check_partner_sets import maximal
from check_profile_probes import solve


def cycle(k):
    assert k >= 3
    links = [(1 << i) | (1 << ((i+1) % k)) for i in range(k)]
    if k == 3:
        # Replace the link R0--L0 by a detour, but also keep the old link.
        links[0] |= 8
        links.append(9)
    return links


def realize(k, pairs):
    # A cyclic list of left labels. Each gap has one right label.
    h = 2*k + len(pairs)
    ring = [x for i in range(k) for x in (i, k+i)] + list(range(2*k, h))
    links = [(1 << x) | (1 << y) for x, y in zip(ring, ring[1:]+ring[:1])]
    for j, pair in enumerate(pairs):
        links[2*k-1+j] |= pair
    return links


def expected(k, pairs):
    # A bit of a signature denotes a singleton suffix; bit k denotes empty.
    return set(pairs) | {1 << i for i in range(k+1)}


def projected(k, links):
    h = len(links)
    left, target = (1 << h)-1, (1 << k)-1
    sigs = {x & target for x in links if x != left}
    for x in links:
        for y in links:
            if x | y != left:  # a left core endpoint can avoid both
                sigs.add(y & ~x & target)
    sigs.discard(0)
    return sigs


def check_graph(k, links, pairs):
    # Enumerate all possible N edges after adding one site. A legal new
    # site must avoid N triangles and meet every old Y clique of size h.
    h = len(links)
    n = 2*h
    left, full = (1 << h)-1, (1 << n)-1
    right = full ^ left
    edges = {x | (1 << (h+j)) for j, row in enumerate(links)
             for x in (1 << i for i in range(h)) if x & row}
    independent = {x for x in range(full+1) if not any(x & e == e for e in edges)}
    assert {x for x in independent if x.bit_count() >= h} == {left, right}
    assert all(e & left and e & right for e in edges)
    legal = {x for x in independent if x & left and x & right}
    cores = sorted(x for x in legal if not any(x ^ (1 << i) in legal for i in range(n) if x >> i & 1))
    assert set(cores) == {1 << i | 1 << j for i in range(h) for j in range(h, n)} - edges
    # Add the last right site. For two Y-linked rows their common Y sites
    # must contain no independent set of size h-1 in the N graph.
    apex = 1 << (n-1)
    old = apex-1
    rows = [x for x in independent if x <= old and x & left]
    large = [x for x in independent if x <= old and x.bit_count() == h-1]
    two = {old ^ (x | y) for x, y in combinations(rows, 2)
           if all(z & (x | y) for z in large)}
    parent = {(1, 1): maximal(set(rows)), (0, 1): maximal({old ^ x for x in rows}),
              (0, 2): maximal(two)}
    # Only grade-one outputs are read. They use grades one and two only.
    parent.update({(0, j): frozenset() for j in range(3, h)})
    upper = bounds(n-1, parent, links[-1], (h+1, 3))
    assert upper is not None
    assert set(cores) == {full ^ x for x in upper[0, 1] if covered(full ^ x, upper[1, 1])}
    assert all(covered(x, upper[1, 1]) for x in legal)
    assert all(x in independent for x in upper[1, 1])
    words = initial(full, upper, 1, 1, cores)
    target = (1 << k)-1
    groups = {}
    for d, counts in words:
        suffix = d & target
        assert suffix.bit_count() <= 1
        key = (d & ~target, counts)
        groups[key] = groups.get(key, 0) | (suffix or (1 << k))
    signatures = Counter(groups.values())
    assert set(signatures) == expected(k, pairs)
    assert projected(k, links) == set(signatures) - {1 << k}
    # Feed the live prefixes directly. Avoid a sweep over earlier cuts with
    # all 2h demand bits unread. The explicit words above give prefix mass.
    prefix = tuple(range(n, n+len(cores))) + tuple(range(k, n))
    terms = incidence(n, cores, {(0, e, 1) for e in edges})
    candidates = Counter()
    for d, counts in groups:
        past, state = 0, start(terms, 1)
        for i in prefix:
            state = feed(n, terms, past, state, i, counts[i-n] if i >= n else d >> i & 1)
            past |= 1 << i
        candidates[state] += 1
    cut = classify(n, terms, 1, past, candidates, prefix, tuple(range(k)))
    assert cut.pairs() == len(words)
    assert sorted(w for _, w in cut.rows) == sorted(signatures.values())
    assert len(cut.cols) == k+1 and all(w == 1 for w in cut.cols.values())
    assert cut.dead_cols == 2**k-k-1
    assert Counter(m.bit_count() for m in cut.cols) == Counter(
        sum(bool(sig & (1 << i)) for sig in signatures) for i in range(k+1))
    forced, answers = solve(len(cut.rows), cut.cols)
    assert forced == (1 << (k+1))-1 and answers == {forced}
    print('targets, sites, cores, rows, probes, accepted words:', k, n, len(cores),
          len(cut.rows), len(cut.cols), len(words))


def check():
    for k in range(3, 7):
        pairs = {(1 << i) | (1 << ((i+1) % k)) for i in range(k)}
        check_graph(k, cycle(k), pairs)
    check_graph(2, realize(2, [3]), [3])
    checked = 0
    for k in range(2, 6):
        possible = [(1 << i) | (1 << j) for i, j in combinations(range(k), 2)]
        for mask in range(1 << len(possible)):
            pairs = [p for j, p in enumerate(possible) if mask >> j & 1]
            links = realize(k, pairs)
            assert projected(k, links) == expected(k, pairs) - {1 << k}
            checked += 1
    print('prescribed graphs checked by projection:', checked)


if __name__ == '__main__':
    check()
