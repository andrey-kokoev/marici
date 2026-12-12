"""Can an unmarked alternative encode the exact nested route, including direction?"""
from random import Random

from check_diagonal_abstractions import images
from check_diagonal_forcing import flips, grow, rows
from check_diagonal_unmarked_replay import rebuild, rename, verify_replay
from check_frontier_diagonal_full_tour import graph, state, up
from check_flag_square_entry import extend_source
from diagonal_return import entry_marks, parent, regular_parents, unique


def alternate(child, seventeen):
    # The standard final graph has just one legal source-preserving flip.
    (_, changed), = flips(child, seventeen, (4, 5))
    assert sum(map(len, changed.values())) == sum(map(len, child.values())) - 2
    return changed


def decode(child):
    keep = unique(regular_parents(child))
    h = {v: child[v] & keep for v in keep}
    assert not list(entry_marks(child, h))  # Standard decoder cannot read this graph.
    # Try all legal one-contact changes outside the parent. No original labels,
    # saved edge, or reference graph are available to the decoder.
    candidates = [(edge, mark) for edge, g in flips(child, h, (4, 5))
                  for mark in entry_marks(g, h)]
    (_, mark), = candidates
    eight, tag = parent(h, mark)
    five, _ = parent(eight, mark, tag)
    return mark, tag, five, eight, h


def symmetry_checks():
    s = state({i: {(i-1)%5, (i+1)%5} for i in range(5)}, (0, 1), None)
    for target in [(3, 4), (4, 4), (4, 5)]:
        old = graph(s)
        s = up(s)
        alt = grow(old, target, target == (4, 4))
        # A symmetry of the old graph extends by fixing every added site,
        # since each new site contacts either all or none of the old sites.
        assert all((alt[v] & set(old)) in (set(), set(old)) for v in set(alt)-set(old))
        orbit = images(old, set(), {s.mark[0]})
        assert len(orbit) > 1
        print(len(alt), 'sites: possible tails under old symmetries:', len(orbit))
        if len(old) == 5:
            counts = [len(images(h, set(), set(old))) for _, h in flips(graph(s), old, target)]
            assert len(counts) == 4 and min(counts) > 1
            print('8-site flips: possible seed counts under symmetry:', counts)


def run():
    symmetry_checks()
    rng = Random(4524)
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            a = up(state(seed, (i, j), None))
            b = up(a)
            original = graph(up(b))
            child = alternate(original, graph(b))
            # Supply the alternative entry directly, without changing the later rules.
            source = graph(b)
            changed, = [v for v in set(child)-set(source) if child[v] != original[v]]
            assert changed == len(source)
            try:
                extend_source(list(source.values()), set(seed), set(a.sites), (4, 4),
                              first_y=child[changed] & set(source))
            except ValueError as exc:
                if str(exc) != 'expected three path carriers':
                    raise
            else:
                raise AssertionError('Alternative entry unexpectedly passed the second step')
            assert next(rows(child, (4, 5)), None) is None
            labels = list(child)
            rng.shuffle(labels)
            names = {v: f'site-{k}' for k, v in enumerate(labels)}
            rng.shuffle(labels)
            live = rename({v: child[v] for v in labels}, names)
            mark, tag, five, eight, h = decode(live)
            assert mark == (names[i], names[j]) and tag == names[a.tag]
            assert (five, eight, h) == tuple(rename(g, names) for g in (seed, graph(a), graph(b)))
            mapping, stages = rebuild(five, mark)
            # Same recovered seed and direction, two different forward rules.
            verify_replay(mapping.copy(), stages, (eight, h, rename(original, names)))
            stages[-1] = alternate(stages[-1], stages[-2])
            again = verify_replay(mapping, stages, (eight, h, live))
            mark, _, five, eight, h = decode(again)
            mapping, stages = rebuild(five, mark)
            stages[-1] = alternate(stages[-1], stages[-2])
            verify_replay(mapping, stages, (eight, h, again))
    print('10 marks: B -> A with standard growth; B -> B -> B with final flip;')
    print('direct B entry fails the three-path condition in all 10 cases.')


if __name__ == '__main__':
    run()
