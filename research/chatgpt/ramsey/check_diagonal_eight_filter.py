"""Separate induced containment in the reference 17 from marked route return."""
from collections import Counter
from itertools import combinations, permutations

from check_diagonal_contact_components import all_eights, component, edges
from check_diagonal_forcing import rows
from check_frontier_diagonal_full_tour import graph, state, up
from diagonal_return import parent, unmarked_parent


def embeddings(h, family):
    # Every embedding gives a pentagon and an ordered path with center 5.
    # Test all images of the pentagon, without assuming transitivity of h.
    counts = Counter()
    for p in combinations(h, 5):
        pent = set(p)
        if not all(len(h[v] & pent) == 2 for v in p):
            continue
        paths = [(v, x, y) for v in set(h)-pent for x, y in permutations(h[v]-pent, 2)
                 if x not in h[y] and len(h[v] & pent) <= 1]
        for start in p:
            for nxt in h[start] & pent:
                walk = [start, nxt]
                while len(walk) < 5:
                    w, = (h[walk[-1]] & pent) - set(walk)
                    walk.append(w)
                for path in paths:
                    key = frozenset((i, j) for i, v in enumerate(walk)
                                    for j, w in enumerate(path, 5) if w in h[v])
                    if key in family:
                        counts[key] += 1
    return counts


def run():
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    a = up(state(seed, (0, 1), None))
    keys = component(graph(a), seed, (3, 4))
    family = {frozenset((i,j) for i,j in edges(g) if i < 5 <= j): g
              for g in all_eights(seed) if edges(g) in keys}
    assert len(family) == len(keys) == 50
    assert all(len(g[5] & set(seed)) <= 1 for g in family.values())
    counts = embeddings(graph(up(a)), family)
    print('States by (Y edges, labeled embeddings):',
          Counter((len(edges(g)), counts[key]) for key, g in family.items()))
    assert len(counts) == 20
    for i in seed:
        for j in sorted(seed[i]):
            mark = i, j
            ref = up(state(seed, mark, None))
            assert ref.tag == 5 and edges(graph(ref)) in keys
            passed = []
            for key in counts:
                g = family[key]
                # Necessary conditions of parent() and select_band().
                if g[ref.tag] & set(seed) or len(g[i]) != 3 or len(g[j]) != 2:
                    continue
                b = up(state(g, mark, ref.tag))
                h = graph(b)
                assert next(rows(h, (4, 4)), None) is None
                assert parent(h, mark) == (g, ref.tag)
                assert parent(g, mark, ref.tag) == (seed, None)
                assert unmarked_parent(graph(up(b))) == (h, mark)
                passed.append(g)
            assert len(passed) == 2 and graph(ref) in passed
            swap = {v: 13-v if v in (6,7) else v for v in range(8)}
            assert {swap[v]: {swap[w] for w in ns} for v, ns in passed[0].items()} == passed[1]
            if mark == (0,1):
                print('Surviving cross contacts:', [sorted((u,v) for u,v in edges(g) if u < 5 <= v) for g in passed])
    print('All 10 marks: two labeled returns per mark, one up to exchanging path ends.')


if __name__ == '__main__':
    run()
