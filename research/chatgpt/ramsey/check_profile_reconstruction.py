"""Reconstruct active [h+1,3] contacts from an oriented, intersecting table."""
from itertools import combinations

from check_profile_fano import overlap, transpose, two_cover
from check_profile_future import initial
from check_partner_sets import maximal


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def permitted(rows, q):
    # Rows are distinct nonempty bit masks on the q observation classes.
    full = (1 << q)-1
    cols = transpose(rows, q)
    assert len(cols) == q and len(set(rows)) == len(rows) and 0 not in rows
    assert full not in rows and (1 << len(rows))-1 not in cols
    assert overlap(rows) and overlap(cols)
    return [sum(1 << j for j in range(q) if i != j and
                all(r & ((1 << i) | (1 << j)) for r in rows)) for i in range(q)]


def passes(rows, graph):
    full = (1 << len(graph))-1
    # The complement of each row must be a maximal independent set.
    return all(graph[j] & (full ^ r) for r in rows for j in bits(r))


def witnesses(rows, q, limit, h=None):
    """Yield all lifts up to limit sites, in order of size. Counts on row side."""
    graph = permitted(rows, q)
    if not passes(rows, graph):
        return
    if h is not None:
        limit = min(limit, q*h)
    # Sorted class labels remove redundant permutations between classes.
    for n in range(q, limit+1):
        for cuts in combinations(range(1, n), q-1):
            ends = (0, *cuts, n)
            labels = [j for j in range(q) for _ in range(ends[j], ends[j+1])]
            full = (1 << n)-1
            lifted = {sum(1 << i for i, j in enumerate(labels) if r >> j & 1) for r in rows}
            if any((full ^ r).bit_count() < 2 for r in lifted):
                continue
            if h is not None and any((full ^ r).bit_count() > h for r in lifted):
                continue
            pairs = [(u, v) for u, v in combinations(range(n), 2)
                     if graph[labels[u]] >> labels[v] & 1]
            adj = [0]*n

            def search(pos):
                if pos < len(pairs):
                    u, v = pairs[pos]
                    yield from search(pos+1)
                    if not adj[u] & adj[v]:
                        adj[u] |= 1 << v
                        adj[v] |= 1 << u
                        yield from search(pos+1)
                        adj[u] ^= 1 << v
                        adj[v] ^= 1 << u
                    return
                if not passes(lifted, adj):
                    return
                independent = {s for s in range(full+1) if all(not adj[i] & s for i in bits(s))}
                alpha = max(map(int.bit_count, independent))
                if h is not None and alpha != h:
                    return
                largest = [s for s in independent if s.bit_count() == alpha]
                hits = {s for s in independent if all(s & t for t in largest)}
                cores = sorted(s for s in hits if not any(s ^ (1 << i) in hits for i in bits(s)))
                signatures = {sum(1 << i for i, a in enumerate(adj) if a & k) for k in cores}
                if signatures == lifted:
                    yield tuple(labels), tuple(adj), alpha, tuple(cores)

            yield from search(0)


def verify_words(rows, witness):
    # Independent check: compute actual grade-one N bounds and minimal
    # words rather than assuming that all the demands are singletons.
    labels, adj, h, cores = witness
    full = (1 << len(adj))-1
    independent = {s for s in range(full+1) if all(not adj[i] & s for i in bits(s))}
    legal = {s for s in independent if all(s & t for t in independent if t.bit_count() == h)}
    assert set(cores) == {s for s in legal if not any(t != s and t & s == t for t in legal)}
    words = initial(full, {(1, 1): maximal(legal)}, 1, 1, cores)
    assert all(d.bit_count() == sum(c) == 1 for d, c in words)
    groups = {}
    for d, c in words:
        groups[c] = groups.get(c, 0) | d
    assert set(groups.values()) == {sum(1 << i for i, j in enumerate(labels) if r >> j & 1)
                                    for r in rows}
    return len(words)


def check():
    bad = [3, 5, 9, 14]
    for rows in (bad, sorted(transpose(bad, 4))):
        assert two_cover(rows, 4) and two_cover(transpose(rows, 4), 4)
        assert all(a & b not in (a, b) for a, b in combinations(rows, 2))
        assert sorted(x.bit_count() for x in permitted(rows, 4)) == [1, 1, 1, 3]
        assert not passes(rows, permitted(rows, 4))
    print('four by four: two covers but no lift, either orientation')
    triangle = [3, 5, 6]
    found = list(witnesses(triangle, 3, 6))
    assert found and all(len(labels) == 6 and h == 3 and all(a.bit_count() == 2 for a in adj)
                         for labels, adj, h, cores in found)
    assert all(verify_words(triangle, w) == 12 for w in found)
    print('three by three: minimum 6 sites;', len(found), 'labelled lifts with sorted classes')
    assert next(witnesses(triangle, 3, 6, h=2), None) is None
    assert next(witnesses(triangle, 3, 6, h=3), None) is not None


if __name__ == '__main__':
    check()
