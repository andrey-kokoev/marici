"""Necessary local capacities in any 17-site completion without a uniform four.

No reference completion. No branching on unknown observations: saturate a
known capacity, then take the union of all deductions before the next pass.
"""
from itertools import combinations, product
from check_mark_view_trace import trace, edge


def step(sites, known):
    new = {}
    for (a, b), c in known.items():
        for i, j in product((False, True), repeat=2):
            cap = 3 if i == j == c else 4
            candidates = []
            fixed = 0
            for x in sites - {a, b}:
                e, f = edge(a, x), edge(b, x)
                if known.get(e, i) != i or known.get(f, j) != j:
                    continue
                candidates.append((e, f))
                fixed += e in known and f in known
            assert fixed <= cap <= len(candidates)
            for e, f in candidates:
                for k, bit, other in ((e, i, f), (f, j, e)):
                    if k in known:
                        continue
                    if len(candidates) == cap:
                        value = bit
                    elif fixed == cap and other in known:
                        value = not bit
                    else:
                        continue
                    assert new.setdefault(k, value) == value
    return new


def main():
    seed = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 2))
    g, rows = trace(seed)
    known = {e: next(iter(t.values())) for e, t in rows.items() if t}
    while new := step(g.live, known):
        print('new:', [(tuple(tuple(map(int, x)) for x in e), v) for e,v in new.items()]); known.update(new)
    print('defined:', len(known))
    target = edge((-2, 0), (1, 2))
    assert not rows[target] and known[target] and len(known) == 62
    for four in combinations(sorted(g.live), 4):
        six = list(combinations(four, 2))
        if all(e in known for e in six):
            assert len({known[e] for e in six}) == 2


if __name__ == '__main__':
    main()
