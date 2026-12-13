"""Exhaust the one-missed-class obstruction at alpha = 4, up to relabelling."""
from collections import Counter
from itertools import combinations_with_replacement

from check_profile_copies import inspect


def independent(adj):
    sets = [0]
    for i, a in enumerate(adj):
        sets += [s | (1 << i) for s in sets if not a & s]
    return sets


def extend(adj, s):
    return tuple(a | (((s >> i) & 1) << len(adj)) for i, a in enumerate(adj)) + (s,)


def outside(n):
    # Label a minimum-degree site last. Repeated isomorphic
    # representatives are harmless; no isomorphism heuristic is needed.
    if not n:
        yield ()
        return
    for old in outside(n-1):
        sets = independent(old)
        triples = [s for s in sets if s.bit_count() == 3]
        for s in sets:
            if any(not t & s for t in triples):
                continue  # The added site would extend a triple.
            adj = extend(old, s)
            if all(a.bit_count() >= s.bit_count() for a in adj):
                yield adj


def check():
    # Every larger outside graph would contain an induced nine-site one.
    assert next(outside(9), None) is None
    total = Counter()
    for n in range(6, 9):
        counts = Counter()
        for adj in outside(n):
            counts['outside'] += 1
            full = (1 << n)-1
            sets = independent(adj)
            triples = [s for s in sets if s.bit_count() == 3]
            # The three sites of D are interchangeable. Their neighbourhoods
            # cover the outside even if only a proper subset of D is a core.
            options = [a for a in sets if a]
            for a, b, c in combinations_with_replacement(options, 3):
                if a | b | c != full:
                    continue
                # Two sites of D cannot extend an outside triple.
                if any(not t & pair for pair in (a | b, a | c, b | c) for t in triples):
                    continue
                counts['extensions'] += 1
                graph = extend(extend(extend(adj, a), b), c)
                largest = [s for s in independent(graph) if s.bit_count() == 4]
                if not all(any(not s & t for t in largest) for s in largest):
                    continue
                counts['partners'] += 1
                result = inspect(graph)
                if result and not result[0]:
                    rows = result[4]
                    missed = 7 << n
                    # The outside must be a row, and no other row can
                    # distinguish or reject any of the three sites of D.
                    if full in rows and all(r & missed == missed for r in rows - {full}):
                        raise AssertionError((graph, result))
        print(n, dict(counts), flush=True)
        total.update(counts)
    assert total == Counter(outside=983, extensions=9188, partners=4196)
    print('No noncrown record misses just one class at h=4.')


if __name__ == '__main__':
    check()
