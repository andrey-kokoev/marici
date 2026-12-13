"""Compare a table-only update with direct [3,4] clique tests.

Sites are consecutive integers. A row is the bit mask of its Y neighbors.
The last site of the initial graph is the fresh observation z.
"""
from itertools import combinations, combinations_with_replacement


ORDERS = (4, 3)  # N, Y


def common(mask, rows, color):
    for row in rows:
        mask &= row if color else ~row
    return mask


def accepts(n, table, rows, edges):
    # edges[i] gives Y contacts to earlier fresh sites, not to old sites.
    mask = (1 << n) - 1
    for color, order in enumerate(ORDERS):
        for t in range(1, min(order, len(rows)) + 1):
            for block in combinations(range(len(rows)), t):
                if any((edges[j] >> i) & 1 != color for i, j in combinations(block, 2)):
                    continue
                hood = common(mask, (rows[i] for i in block), color)
                if t == order or (t == order - 1 and hood):
                    return False
                if t <= order - 2 and not any(hood & m == hood for m in table[color, t]):
                    return False
    return True


def maximal(sets):
    return frozenset(x for x in sets if not any(x != y and x & y == x for y in sets))


def summarize(n, legal):
    mask = (1 << n) - 1
    singles = [x for x in range(mask + 1) if legal((x,), (0,))]
    pairs = [xy for xy in combinations_with_replacement(singles, 2) if legal(xy, (0, 0))]
    return {(1, 1): maximal(singles), (0, 1): maximal([mask ^ x for x in singles]),
            (0, 2): maximal({common(mask, xy, 0) for xy in pairs})}


def update(n, table, p):
    if not accepts(n, table, (p,), (0,)):
        return None  # no partner, distinct from a legal terminal state
    mask = (1 << n) - 1

    def child(rows, edges):
        prefix_rows = (p,) + tuple(x & mask for x in rows)
        prefix_edges = (0,) + tuple((e << 1) | (x >> n) for x, e in zip(rows, edges))
        return accepts(n, table, prefix_rows, prefix_edges)

    return summarize(n + 1, child)


def direct(graph, z):
    # H differs by 01=Y. Test H without z; G without z is induced in graph.
    def legal(rows, edges):
        g = graph + tuple(x | (e << len(graph)) for x, e in zip(rows, edges))
        for j in range(len(graph), len(g)):
            for color, order in enumerate(ORDERS):
                neighbors = [i for i in range(j) if (g[j] >> i) & 1 == color]
                for q in combinations(neighbors, order - 1):
                    if all((g[b] >> a) & 1 == color for a, b in combinations(q, 2)):
                        return False
            if g[j] & 3 == 3:  # H gains triangle 01j. No new N clique on H.
                return False
        return True
    # z was already present before the first new site. Its triangle on H is ignored.
    assert graph[z] & 3 == 3 and all(x & 3 != 3 for x in graph[2:z])
    return legal


def check():
    count = passed = promoted = 0
    for graph in [(0, 0, 3), (0, 0, 0, 1, 3), (0, 0, 0, 1, 7),
                  (0, 0, 0, 6, 9, 4, 3), (0, 0, 0, 6, 9, 4, 35)]:
        n = len(graph)
        z = n - 1
        oracle = direct(graph, z)
        table = summarize(n, oracle)
        for p in range(1 << n):
            count += 1
            child = update(n, table, p)
            if not oracle((p,), (0,)):
                assert child is None
                continue
            passed += 1
            expected = summarize(n + 1, direct(graph + (p,), z))
            assert child == expected, (graph, p, child, expected)
            promoted += any((x % (1 << n)) not in table[key] for key in child for x in child[key])
    assert promoted
    print(f'{count} rows: {passed} legal updates, {count-passed} rejected, '
          f'{promoted} updates with a previously nonmaximal projection')


if __name__ == '__main__':
    check()
