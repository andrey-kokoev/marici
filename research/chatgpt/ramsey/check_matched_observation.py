"""Compare matched reachability with direct [3,m+1] clique tests."""
from itertools import combinations, product


def subsets(s):
    for k in range(len(s)+1):
        for t in combinations(s, k):
            yield set(t)


def independent(s, edges):
    return not any(i in s and j in s for i, j in edges)


def clique_test(sites, edges, m, row):
    return independent(row, edges) and not any(
        independent(t, edges) for t in combinations(sites-row, m))


def check_path(e):
    n = len(e)
    sites = set(range(2*n))
    edges = {(i, n+j) for i, js in enumerate(e) for j in js}
    for row in subsets(sites):
        reach = {i for i in range(n) if n+i in row}
        for _ in range(n):
            reach |= {j for i in reach for j in e[i]}
        passes = independent(row, edges) and bool(reach & row)
        assert passes == clique_test(sites, edges, n, row)


def switches(a, x, complete=True):
    # Pair 0 is u,z. Other pairs are v_i,w_i. Only column 0 is new.
    e = [{i} for i in range(len(a)+1)]
    active = {i for i, b in enumerate(a, 1) if b}
    e[0] |= active
    if complete:
        for i in active:
            e[i] |= active
    for i, b in enumerate(x, 1):
        if b:
            e[i].add(0)
    return e


def check_row(k):
    n = k+1
    m = n+2
    sites = set(range(2*m))
    p, q, r, s = range(2*n, 2*m)
    words = list(product((0, 1), repeat=k))
    for a in words:
        old = None
        for x in words:
            e = switches(a, x)
            edges = {(i, n+j) for i, js in enumerate(e) for j in js}
            fixed = {(u, v) for u, v in edges if v != n}
            if old is None:
                old = fixed
            assert fixed == old
            assert {u for u, v in edges if v == n} == {0} | {i for i, b in enumerate(x, 1) if b}
            left = edges | {(p, q), (r, s)}
            right = edges | {(p, r), (q, s)}
            for graph in (left, right):
                assert not any(all(pair in graph for pair in combinations(t, 2))
                               for t in combinations(sorted(sites), 3))
                assert not any(independent(t, graph) for t in combinations(sites, m+1))
            if a == x:
                # Matched classes are complete squares. Both markers add
                # only singleton squares. Check the switch directly as well.
                assert all(e[i] == e[j] for js in e for i in js for j in js)
                assert not any(clique_test(set(range(2*n)), edges, n, row)
                               for row in subsets(range(2*n)))
            else:
                for i, (ai, xi) in enumerate(zip(a, x), 1):
                    if ai == xi:
                        continue
                    row = {p, r} | ({i, n} if ai else {0, n+i})
                    assert clique_test(sites, left, m, row)
                    assert not clique_test(sites, right, m, row)


if __name__ == '__main__':
    # One-way arc, directed chain, symmetric chain and its completed square.
    check_path([{0, 1}, {1}])
    check_path([{0, 1}, {1, 2}, {2}])
    for complete in (False, True):
        e = switches((1, 1), (1, 1), complete)
        check_path(e)
        edges = {(i, 3+j) for i, js in enumerate(e) for j in js}
        assert clique_test(set(range(6)), edges, 3, {1, 5}) == (not complete)
    for k in (1, 2, 3):
        check_row(k)
    print('Path tests, shared-site interference and one-row certificates passed.')
