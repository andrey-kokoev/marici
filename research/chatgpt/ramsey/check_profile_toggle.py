"""Check the two marked toggle examples in profile_toggle.md. Requires python-sat."""
from collections import deque
from itertools import combinations
from pathlib import Path

from pysat.solvers import Solver


HERE = Path(__file__).resolve().parent


def graph(path, index):
    data = path.read_bytes().splitlines()[index]
    n = data[0] - 63
    assert n < 63 and len(data) == 1 + (n * (n - 1) // 2 + 5) // 6
    bits = ((b - 63) >> k & 1 for b in data[1:] for k in reversed(range(6)))
    pairs = ((i, j) for j in range(n) for i in range(j))
    return tuple(range(n)), frozenset(p for p, bit in zip(pairs, bits) if bit)


def cliques(sites, neighbors, size):
    if not size:
        yield ()
        return
    while len(sites) >= size:
        i, *sites = sites
        for rest in cliques([j for j in sites if j in neighbors[i]], neighbors, size - 1):
            yield (i,) + rest


def inspect(sites, edges, rule, *, moves_only=False):
    # Graph6 edges have color N. Positive row literals mean N.
    pairs = set(combinations(sites, 2))
    assert edges <= pairs
    moves = pairs.copy()
    clauses = []
    links = []
    for color, threshold, sign in ((pairs - edges, rule[0], 1), (edges, rule[1], -1)):
        adj = {i: set() for i in sites}
        for i, j in color:
            adj[i].add(j)
            adj[j].add(i)
        assert not any(cliques(sites, adj, threshold))
        # A common link clique blocks a toggle to this color.
        masks = []
        for q in cliques(sites, adj, threshold - 2):
            common = set.intersection(*(adj[i] for i in q))
            moves.difference_update(combinations(sorted(common), 2))
            if not moves_only:
                masks.append(sum(1 << i for i in q))
        if moves_only:
            continue
        links.append(masks)
        clauses.extend([sign * (i + 1) for i in q] for q in cliques(sites, adj, threshold - 1))
    if moves_only:
        return moves
    rows = set()
    with Solver(bootstrap_with=clauses) as solver:
        while solver.solve():
            model = set(solver.get_model())
            row = sum(1 << i for i in sites if i + 1 in model)
            rows.add(row)
            solver.add_clause([-(i + 1) if row >> i & 1 else i + 1 for i in sites])
    # If a pair can pass, one-row equality alone does not certify all plans.
    for x in rows:
        for y in rows:
            assert any(not (q & (x | y)) for q in links[0]), ('Y possible', x, y)
            assert any(q & x & y == q for q in links[1]), ('N possible', x, y)
    return moves, rows


def stopped():
    sites, edges = graph(HERE / 'pauli-realization-catalogues/r37_22.g6', 1)
    p = (0, 1)
    for state in (edges, edges ^ {p}):
        assert inspect(sites, state, (7, 3)) == ({p}, set())
    print('22 sites: both states admit only toggle', p, 'and no row')


def live():
    sites, edges = graph(HERE.parents[1] / 'grothendieck/r55_42some.g6', 39)
    omitted, p = 15, (17, 40)
    sites = tuple(i for i in sites if i != omitted)
    edges = frozenset(e for e in edges if omitted not in e)
    pending = deque([frozenset()])
    seen = set()
    q = (25, 39)
    assert {p, q} <= edges
    initial = {618410349490, 618410349554}
    witness = 582748474302
    for state in (edges, edges ^ {p}):
        moves, rows = inspect(sites, state, (5, 5))
        assert rows == initial and {p, q} <= moves
        _, changed = inspect(sites, state ^ {q}, (5, 5))
        assert (witness in changed) == (p in state)
    for clique, bit, state in [((3, 7, 25, 39), 1, edges),
                               ((6, 12, 17, 40), 0, edges ^ {p, q})]:
        assert all((witness >> i & 1) == bit for i in clique)
        assert all((pair in state) == bit for pair in combinations(clique, 2))
    print('41 sites: identical initial plans; row', witness, 'separates after', q)
    while pending:
        d = pending.popleft()
        if d in seen:
            continue
        seen.add(d)
        moves = inspect(sites, edges ^ d, (5, 5), moves_only=True)
        other = inspect(sites, edges ^ d ^ {p}, (5, 5), moves_only=True)
        assert moves == other and p in moves
        pending.extend(d ^ {e} for e in moves - {p})
    print('41 sites: identical toggle answers throughout', len(seen), 'pairs of states')


if __name__ == '__main__':
    stopped()
    live()
