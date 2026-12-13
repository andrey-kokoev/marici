"""Fixed-contact certificate for profile_two.md. Python standard library only."""
from itertools import combinations, combinations_with_replacement

# Graph6, zero-based record 0 of research/grothendieck/r55_42some.g6.
RECORD = rb'i?Udjp^j}?W@`bIRhHgk\SY~ECeQS\CniuKP]RQLdsX~F?b|L?h_SvygSNziSVdZ`P|CxamFHKax[PhPyVEYxAqkY\_xCfYxNscNtb]k_uFsLruaJwr`nPMMc]\qGhwyhfLjTELQ}T]h@qtuW'
OLD = tuple(i for i in range(42) if i not in (29, 39))
HIDDEN = {(0, 1), (4, 5), (6, 7)}
OTHER = {(0, 24), (4, 14), (8, 10), (12, 38), (13, 26), (15, 23),
         (17, 31), (20, 22), (22, 31), (22, 38), (28, 32), (28, 36), (30, 41)}


def graph():
    assert len(RECORD) == 145 and RECORD[0] == 42 + 63
    bits = ((b - 63) >> d & 1 for b in RECORD[1:] for d in reversed(range(6)))
    order = ((i, j) for j in range(42) for i in range(j))
    return {p for p, bit in zip(order, bits) if bit}


def neighbors(sites, edges):
    adj = {i: set() for i in sites}
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def cliques(sites, adj, size):
    if size == 0:
        yield ()
        return
    while len(sites) >= size:
        i, *sites = sites
        for tail in cliques([j for j in sites if j in adj[i]], adj, size - 1):
            yield (i,) + tail


def mask(sites):
    return sum(1 << i for i in sites)


def candidate_rows(fixed):
    # Bit i is 1 for N. At the last label of each fixed four-clique,
    # reject precisely the assignments that give all four its color.
    last = {i: ([], []) for i in OLD}
    for color, adj in enumerate(fixed):
        for *prefix, i in cliques(OLD, adj, 4):
            last[i][color].append(mask(prefix))

    def visit(k, x):
        if k == len(OLD):
            yield x
            return
        i = OLD[k]
        y, n = last[i]
        if all(m & x for m in y):
            yield from visit(k + 1, x)
        if all(m & ~x for m in n):
            yield from visit(k + 1, x | (1 << i))

    return set(visit(0, 0))


def check():
    edges = graph()
    sites = tuple(range(42))
    for color in (edges, set(combinations(sites, 2)) - edges):
        assert not any(cliques(sites, neighbors(sites, color), 5))
    assert not (HIDDEN & edges) and (29, 39) not in edges
    pairs = set(combinations(OLD, 2))
    assert HIDDEN | OTHER <= pairs and HIDDEN.isdisjoint(OTHER)
    fixed_y = pairs - edges - HIDDEN - OTHER
    fixed_n = (pairs & edges) - HIDDEN - OTHER
    fixed = [neighbors(OLD, group) for group in (fixed_y, fixed_n)]
    for color, group in enumerate((fixed_y, fixed_n)):
        opposite = fixed[1 - color]
        for i, j in group:
            common = sorted(opposite[i] & opposite[j])
            assert any(cliques(common, opposite, 3)), (i, j)
    print(f'Fixed: {len(fixed_y)} Y and {len(fixed_n)} N. Hidden: {sorted(HIDDEN)}')

    rows = candidate_rows(fixed)
    full = neighbors(sites, edges)
    a, b = (mask(full[i].intersection(OLD)) for i in (29, 39))
    family = {b, b ^ (1 << 31), b ^ (1 << 38), b ^ (1 << 31) ^ (1 << 38)}
    assert a not in family and rows == family | {a}
    print(f'Candidate rows: A={a}, B={b}, B variants at 31 and 38')
    for color, adj in enumerate(fixed):
        def same(x):
            return x if color else mask(OLD) ^ x

        triangles = [mask(q) for q in cliques(OLD, adj, 3)]
        possible = {frozenset((x, y)) for x, y in combinations_with_replacement(rows, 2)
                    if not any(q & same(x) & same(y) == q for q in triangles)}
        expected = set() if color else {frozenset((a, y)) for y in family}
        assert possible == expected

        # Allow every nonfixed old pair to have this color, even together.
        # A five-clique through a hidden pair needs three more sites.
        upper = neighbors(OLD, pairs - (fixed_y if color else fixed_n))
        for i, j in HIDDEN:
            common = upper[i] & upper[j]
            assert not any(cliques(sorted(common), upper, 3))  # all old
            for x in rows:
                if same(x) & mask((i, j)) == mask((i, j)):
                    link = sorted(u for u in common if same(x) >> u & 1)
                    assert not any(cliques(link, upper, 2))  # one new
            for pair in possible:  # two new; no repeated row survived
                x, y = pair
                assert same(x) & same(y) & mask((i, j)) != mask((i, j))
    print('Only A with a B variant and mutual Y survives the fixed tests.')
    print('The source plan A,B passes. No hidden pair can complete a forbidden clique.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: the certificate uses assertions')
    check()
