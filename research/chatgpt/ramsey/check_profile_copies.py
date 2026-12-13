"""Test copy bounds from complete independent-set and core families."""
from collections import Counter
from itertools import combinations

from check_profile_fano import overlap, transpose
from check_profile_reconstruction import bits, verify_words


def inspect(adj):
    n = len(adj)
    full = (1 << n)-1
    # Extend independent sets in site order. No matching or assumed form
    # of the maximum sets or transversals enters this calculation.
    independent = [0]
    for i, a in enumerate(adj):
        independent += [s | (1 << i) for s in independent if not s & a]
    h = max(map(int.bit_count, independent))
    largest = [s for s in independent if s.bit_count() == h]
    hits = {s for s in independent if all(s & m for m in largest)}
    cores = [s for s in hits if all(s ^ (1 << i) not in hits for i in bits(s))]
    rows = {sum(1 << i for i, a in enumerate(adj) if k & a) for k in cores}
    if not rows or 0 in rows or full in rows or not overlap(rows):
        return
    cols = transpose(rows, n)
    if (1 << len(rows))-1 in cols or not overlap(cols):
        return
    for row in rows:
        if any(not row & (1 << i) and a & ~row for i, a in enumerate(adj)):
            return  # A two-site demand survives.
    assert all(any(r >> i & 1 for r in rows) for i in range(n))
    reduced = transpose(cols, len(rows))
    crown = all(r.bit_count() == len(cols)-1 for r in reduced) and len(reduced) == len(cols)
    if len(largest) == 2 or any((full ^ r).bit_count() == 2 for r in rows):
        assert crown
    return crown, h, largest, cores, rows, reduced


def bipartite(adj):
    colour = {}
    for i in range(len(adj)):
        if i in colour:
            continue
        colour[i] = 0
        todo = [i]
        while todo:
            v = todo.pop()
            for w in bits(adj[v]):
                if w not in colour:
                    colour[w] = 1-colour[v]
                    todo.append(w)
                elif colour[w] == colour[v]:
                    return False
    return True


def graphs(n):
    # New neighbours must be an independent set in the old graph.
    if not n:
        yield ()
        return
    for old in graphs(n-1):
        for s in range(1 << (n-1)):
            if all(not s & old[i] for i in bits(s)):
                yield tuple(a | ((s >> i & 1) << (n-1)) for i, a in enumerate(old)) + (s,)


def check():
    counts = Counter()
    for n in range(1, 8):
        for adj in graphs(n):
            counts['graphs'] += 1
            result = inspect(adj)
            if result:
                counts['in scope'] += 1
                if bipartite(adj):
                    assert result[0] and len(result[2]) == 2
                    counts['bipartite in scope'] += 1
    print(dict(counts))
    # All balanced 4+4 graphs with a specified perfect matching.
    pairs = [(i, j) for i in range(4) for j in range(4) if i != j]
    passed = 0
    for mask in range(1 << len(pairs)):
        adj = [1 << (i ^ 4) for i in range(8)]
        for k in bits(mask):
            i, j = pairs[k]
            adj[i] |= 1 << (j+4)
            adj[j+4] |= 1 << i
        result = inspect(adj)
        if result:
            assert result[0] and len(result[2]) == 2
            passed += 1
    print('4096 matched bipartite graphs;', passed, 'in scope')
    # Petersen: sites are pairs of five labels, adjacency is disjointness.
    pairs = [sum(1 << i for i in pair) for pair in combinations(range(5), 2)]
    adj = [sum(1 << j for j, y in enumerate(pairs) if not x & y) for x in pairs]
    crown, h, largest, cores, rows, reduced = inspect(adj)
    assert not bipartite(adj) and not crown and h == 4
    stars = {sum(1 << j for j, y in enumerate(pairs) if y >> i & 1) for i in range(5)}
    assert set(largest) == set(cores) == stars
    assert len(reduced) == 5 and len(transpose(rows, 10)) == 10
    assert verify_words(rows, (range(10), adj, h, cores)) == 30
    print('Petersen: 5 records, 10 observations, 30 words')


if __name__ == '__main__':
    check()
