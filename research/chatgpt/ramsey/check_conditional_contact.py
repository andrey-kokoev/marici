"""Conditional modes on the complete signed class from check_exchange."""
from collections import defaultdict
from itertools import product

from check_exchange import belongs, candidates


def cells(states, context, source, target):
    result = defaultdict(set)
    for g in states:
        key = tuple(int(e in g) for e in context)
        result[key].add((int(source in g), int(target in g)))
    return result


def check():
    states = [g for g in candidates() if belongs(g)]
    context = [(0, 1), (0, 2), (1, 4), (2, 4)]
    modes = cells(states, context, (1, 6), (0, 4))
    activity = {}
    for key, pairs in modes.items():
        assert len(dict(pairs)) == len(pairs)  # one output per realized input
        if len(pairs) == 2:
            activity[key] = dict(pairs)[0] ^ dict(pairs)[1]
    assert {k[:2] for k in activity} == set(product(range(2), repeat=2))
    assert all(v == int(not (k[0] or k[1])) for k, v in activity.items())
    for j in range(4):
        assert any({v for k, v in activity.items() if k[j] == bit} == {0, 1}
                   for bit in range(2))
    print('Joint control:', len(activity), 'two-input contexts of', len(modes))

    # Every parent has precisely the passing rows 45,456, and no passing
    # doubles. Swapping 1 and 6 fixes 45, so both children are legal and
    # terminal. Their complete future answers therefore coincide.
    g = {(0, 1), (0, 5), (0, 6), (1, 2), (1, 4), (2, 3), (2, 5), (3, 4), (3, 6)}
    swap = {1: 6, 6: 1}
    h = {tuple(sorted(swap.get(i, i) for i in e)) for e in g}
    assert g in states and h not in states
    query = ([(0, 1), (0, 4)], (2, 3), (1, 4))
    assert cells(states, *query)[1, 0] == {(0, 1), (1, 1)}
    assert cells([g, h], *query)[1, 0] == {(1, 0), (1, 1)}
    print('After row 45: same context and input, opposite outputs.')


if __name__ == '__main__':
    check()
