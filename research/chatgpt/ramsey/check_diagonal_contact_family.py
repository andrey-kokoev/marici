"""Enumerate the shared partial chart, then test the full legal one-flip component."""
from itertools import combinations
from pysat.solvers import Solver

from check_diagonal_forcing import flips, rows
from check_diagonal_single_path import construct, decode, prepare_chart
from check_frontier_diagonal_full_tour import graph, state, up
from check_pivot_reservation_write import chart_pins, constraints
from diagonal_return import unmarked_parent


def completions(source, seed, eight):
    h, chart, site = prepare_chart(source, seed, eight)
    vertices, fixed = chart_pins(h, chart)
    # Do not commit the disputed contact with the first new site. No other
    # batch contact is released or fixed beyond what the shared chart says.
    entry = len(source)
    del fixed[site, entry]
    free = [e for e in combinations(vertices, 2) if e not in fixed]
    ids = {e: i for i, e in enumerate(free, 1)}
    clauses = [[ids[e] if bit else -ids[e] for e, bit in clause]
               for clause, _ in constraints(vertices, fixed)]
    results = {}
    with Solver(bootstrap_with=clauses) as solver:
        assert solver.nof_vars() == len(ids)
        for model in solver.enum_models():
            yes = set(model)
            matrix = fixed | {e: k in yes for e, k in ids.items()}
            g = {v: set() for v in vertices}
            for (i, j), bit in matrix.items():
                if bit:
                    g[i].add(j)
                    g[j].add(i)
            key = matrix[site, entry], matrix[site, vertices[-1]]
            assert key not in results
            results[key] = g
    return results, site, entry, vertices[-1], len(free)


def audit(seed, mark):
    a = up(state(seed, mark, None))
    b = up(a)
    h = graph(b)
    args = list(h.values()), set(seed), set(a.sites)
    family, v, first, last, count = completions(*args)
    assert set(family) == {(True, False), (False, False), (False, True)}
    A, B, C = family[True, False], family[False, False], family[False, True]
    assert A == graph(up(b)) and B == construct(*args)
    assert unmarked_parent(A) == (h, mark)
    for g in (B, C):
        assert decode(g) == (mark, seed, graph(a), h)
    # Test all pairs, including those inside the old source, without chart pins.
    for g, neighbors in [(A, [B]), (B, [A, C]), (C, [B])]:
        assert next(rows(g, (4, 5)), None) is None
        changes = [out for _, out in flips(g, {}, (4, 5))]
        assert len(changes) == len(neighbors) and all(out in changes for out in neighbors)
    assert len({tuple(sorted(map(len, g.values()))) for g in (A, B, C)}) == 3
    # Both optional edges together would close a Y clique with each witness.
    witnesses = B[v] & B[first] & B[last]
    assert last in B[first] and len(witnesses) == 2
    return count, tuple(sum(map(len, g.values())) // 2 for g in (A, B, C))


if __name__ == '__main__':
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    stats = {audit(seed, (i, j)) for i in seed for j in seed[i]}
    assert stats == {(70, (123, 122, 123))}
    print('10 marks: 70 free pairs, 3 chart completions, full flip component A-B-C.')
    print('All saturated, distinct degree profiles, same recovered marked route.')
