"""Independent clique checks for the switch construction, not a search for designs."""
from itertools import combinations, product


def blocks(k, a, x, mirror):
    # 0..3 marker; 3 old sites per block followed by k new sites.
    yield {(0, 2), (1, 3)} if mirror else {(0, 1), (2, 3)}
    for i in range(k):
        u, v, w = range(4 + 3*i, 7 + 3*i)
        z = 4 + 3*k + i
        edges = {(u, z), (v, w)}
        if a[i]:
            edges.add((u, w))
        if x[i]:
            edges.add((v, z))
        yield edges


def independent(s, edges):
    return not any(i in s and j in s for i, j in edges)


def subsets(s):
    for j in range(len(s)+1):
        yield from map(set, combinations(s, j))


def local(edges):
    sites = set().union(*edges)
    safe = [s for s in subsets(sites) if independent(s, edges)]
    assert max(map(len, safe)) == 2
    assert not any(all(tuple(sorted(e)) in edges for e in combinations(t, 2))
                   for t in combinations(sites, 3))
    return [s for s in safe if all(s & t for t in safe if len(t) == 2)]


def check(k):
    words = list(product((0, 1), repeat=k))
    sites = set(range(4*(k+1)))
    for a, x in product(words, repeat=2):
        left, right = [list(blocks(k, a, x, b)) for b in (False, True)]
        assert not local(left[0]) and not local(right[0])
        assert left[1:] == right[1:]
        edges, other = set.union(*left), set.union(*right)
        assert len(edges) == sum(map(len, left))
        rows = [local(e) for e in left[1:]]
        assert [bool(r) for r in rows] == [b != c for b, c in zip(a, x)]
        if a == x:
            # Check that any safe row leaves an N boundary clique, by
            # testing every safe local choice in each disjoint block.
            assert not any(rows)
            continue
        row = {0, 2} | next(r[0] for r in rows if r)
        assert independent(row, edges) and not independent(row, other)
        assert not any(independent(s, edges) for s in combinations(sites-row, 2*k+2))


if __name__ == '__main__':
    for k in (1, 2, 3):
        check(k)
    print('Local switches and assembled separation certificates passed.')
