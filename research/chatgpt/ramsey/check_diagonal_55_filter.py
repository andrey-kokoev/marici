"""Compare three 24-site parents under identical [5,5] extension tests."""
from itertools import combinations
from random import Random
from pysat.solvers import Solver

from check_diagonal_contact_family import completions
from check_diagonal_forcing import monochrome, rows
from check_diagonal_single_path import decode
from check_diagonal_unmarked_replay import descend, scramble, verify_replay
from check_frontier_diagonal_full_tour import graph, state, up


def family(seed, mark):
    a = up(state(seed, mark, None))
    b = up(a)
    choices, *_ = completions(list(graph(b).values()), set(seed), set(a.sites))
    return graph(a), graph(b), dict(zip('ABC', (choices[1, 0], choices[0, 0], choices[0, 1])))


def joined(g):
    # A new independent block can have at most four vertices. All cross links are Y.
    new = set(range(len(g), len(g)+4))
    return {v: ns | new for v, ns in g.items()} | {v: set(g) for v in new}


def read_parent(child):
    # In any [4,5] parent, the deleted sites must hit every Y four-clique.
    # Check uniqueness without using the labels, degrees or new links.
    def cuts(left, budget):
        if not left:
            assert budget == 0
            yield frozenset()
        elif budget:
            for v in left[0]:
                for tail in cuts([q for q in left if v not in q], budget-1):
                    yield tail | {v}
    drop, = set(cuts(list(monochrome(child, child, True, 4)), len(child)-24))
    return {v: ns-drop for v, ns in child.items() if v not in drop}


def replay(child, seed, grow):
    old = read_parent(child)
    try:
        five, mark, (eight, h, _) = descend(old)
    except ValueError:
        mark, five, eight, h = decode(old)
    walk = list(mark)
    while len(walk) < 5:
        nxt, = five[walk[-1]] - set(walk)
        walk.append(nxt)
    a, b, options = family(seed, (0, 1))
    # The two contact bits must be read before discarding the 24-site stage.
    # Match the earlier stages, then identify the outside rows as an unordered set.
    names = dict(enumerate(walk))
    verify_replay(names, [a, b], (eight, h))
    actual = {frozenset(old[v] & set(h)) for v in set(old)-set(h)}
    label, = [k for k, g in options.items() if actual ==
              {frozenset(names[w] for w in g[v] if w in b) for v in set(g)-set(b)}]
    g = options[label]
    verify_replay(names, [g], [old])
    rebuilt = grow(g)
    if len(child) == 29:
        verify_replay(names, [rebuilt], [child])
    else:
        names.update(zip(set(rebuilt)-set(g), set(child)-set(old)))
    assert all({names[w] for w in ns} == child[names[v]] for v, ns in rebuilt.items())
    return label


def pentagon_test(g, cycle, step, trace):
    # A new pentagon has no monochromatic triples. Check only 1+4 and 2+3 splits.
    def bit(i, v):
        if not trace:
            return 1 + i*len(g) + v
        if v in cycle:
            return 33 + (cycle.index(v)-i) % 5
        return 1 + sum(1 << k for k in range(5) if v in g[cycle[(i+k)%5]])
    clauses = []
    for n in (1, 2):
        for color in (False, True):
            groups = list(monochrome(g, g, color, 5-n))
            for q in combinations(range(5), n):
                if n == 2 and ((q[1]-q[0] in (step, 5-step)) != color):
                    continue
                clauses.extend([(-1 if color else 1)*bit(i, v) for i in q for v in t]
                               for t in groups)
    return clauses


def pentagon_rule(options):
    cs = [clause for g in options.values() for clause in pentagon_test(g, [], 1, False)]
    with Solver(bootstrap_with=cs) as sat:
        assert sat.solve()
        # Use the lexicographically first shared matrix, not a solver-specific model.
        chosen = []
        for var in range(1, 121):
            chosen.append(-var if sat.solve(assumptions=chosen+[-var]) else var)
        assert sat.solve(assumptions=chosen)
    def grow(g):
        child = {v: ns.copy() for v, ns in g.items()}
        for i in range(5):
            ns = {v for v in g if chosen[i*24+v] > 0}
            for v in ns:
                child[v].add(24+i)
            child[24+i] = ns | {24+(i+d)%5 for d in (-1,1)}
        return child
    return grow


def run():
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    rng = Random(5524)
    for i in seed:
        for j in sorted(seed[i]):
            _, _, options = family(seed, (i,j))
            for label, g in options.items():
                child = joined(g)
                assert next(rows(child, (5,5)), None) is None
                assert replay(scramble(child, rng), seed, joined) == label
            if (i,j) == (0,1):
                for step in (1,2):
                    for label, g in options.items():
                        with Solver(bootstrap_with=pentagon_test(g, list(seed), step, True)) as sat:
                            assert not sat.solve()
                print('Both cyclic trace rules infeasible for each parent.')
                grow = pentagon_rule(options)
                for label, g in options.items():
                    child = grow(g)
                    print('29 sites', label, 'saturated:', next(rows(child, (5,5)), None) is None)
                    assert replay(scramble(child, rng), seed, grow) == label
    print('10 marks x A/B/C: saturated 28, unique 24, relabeled descent and replay passed.')


if __name__ == '__main__':
    run()
