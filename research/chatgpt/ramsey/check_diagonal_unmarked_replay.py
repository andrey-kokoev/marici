"""Start at an unmarked, relabeled 24. Descend and rebuild twice."""
from random import Random

from check_frontier_diagonal_full_tour import graph, state, up
from diagonal_return import parent, unmarked_parent


def descend(child):
    seventeen, mark = unmarked_parent(child)
    eight, tag = parent(seventeen, mark)
    five, _ = parent(eight, mark, tag)
    return five, mark, (eight, seventeen, child)


def rebuild(five, mark):
    # The directed edge determines a traversal of the actual recovered cycle.
    walk = list(mark)
    while len(walk) < 5:
        nxt, = five[walk[-1]] - set(walk)
        walk.append(nxt)
    index = {v: i for i, v in enumerate(walk)}
    dense = {index[v]: {index[w] for w in ns} for v, ns in five.items()}
    s = state(dense, (0, 1), None)
    stages = []
    for _ in range(3):
        s = up(s)
        stages.append(graph(s))
    return dict(enumerate(walk)), stages


def rename(g, names):
    return {names[v]: {names[w] for w in ns} for v, ns in g.items()}


def replay(child):
    five, mark, expected = descend(child)
    names, stages = rebuild(five, mark)
    return verify_replay(names, stages, expected)


def verify_replay(names, stages, expected):
    # Only the verifier sees the larger graphs. Match each added site by its
    # contacts with the preceding stage, then check every edge, including new links.
    for actual, target in zip(stages, expected, strict=True):
        old = set(names.values())
        added = set(target) - old
        by_row = {frozenset(target[v] & old): v for v in added}
        assert len(by_row) == len(added)
        new = {v: by_row[frozenset(names[w] for w in actual[v] if w in names)]
               for v in actual if v not in names}
        names.update(new)
        assert len(set(names.values())) == len(names) == len(target)
        assert rename(actual, names) == target
    return stages[-1]


def scramble(g, rng):
    order = list(g)
    rng.shuffle(order)
    names = {v: f'site-{i}' for i, v in enumerate(order)}
    rng.shuffle(order)
    return rename({v: g[v] for v in order}, names)


def run():
    rng = Random(4428)
    seed = {i: {(i-1) % 5, (i+1) % 5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            child = graph(up(up(up(state(seed, (i, j), None)))))
            for _ in range(2):
                child = replay(scramble(child, rng))
    print('10 starting marks, 20 unmarked cycles: all 60 stage isomorphisms passed.')


if __name__ == '__main__':
    run()
