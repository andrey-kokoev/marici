"""Sharp covers by a triangle and an opposite clique of size 0..3.
Run with uv run --with python-sat python check_mixed_slots.py.
"""
from collections import Counter
from pysat.solvers import Solver
from check_continuation import groups, rows
from search_slot_bound import COLORS, Parent, bits, host_graph


def candidates(p, xs):
    # Each slot of capacity b must contain exactly b omitted host sites.
    # Otherwise the total capacity would exceed the known extension size.
    full = (1 << len(xs))-1
    cols = [sum(1 << j for j, x in enumerate(xs) if x >> i & 1) for i in range(p.n)]
    anchor_ids = [xs.index(x) for x in p.anchors]
    seen = set()
    # All mutual edges must avoid c because of the common c triangle.
    # With k common opposite sites, 5-k new sites are already too many.
    for c in COLORS:
        def extent(t, color):
            s = full
            for i in bits(t):
                s &= cols[i] if color else ~cols[i]
            return s

        tris = [(t, extent(t, c)) for t in p.triangles[c]]
        for k in range(3-c, -1, -1):  # triangle/triangle needs only one orientation
            qs = [q for d, q in groups(p.g, k) if d != c] if k >= 2 else (
                [1 << i for i in range(p.n)] if k else [0])
            for q in qs:
                r = extent(q, 1-c)
                for t, s in tris:
                    mask = s & r
                    if not mask or mask in seen:
                        continue
                    anchors = sum(1 << i for i, j in enumerate(anchor_ids) if mask >> j & 1)
                    if anchors.bit_count() == 4-k:
                        seen.add(mask)
                        yield anchors, mask, (c, t, q)


def maximal(slots):
    kept = {}
    for a, m, t in sorted(slots, key=lambda item: -item[1].bit_count()):
        family = kept.setdefault(a, [])
        if not any(m & r == m for r in family):
            family.append(m)
            yield a, m, t


def solve(p, xs, slots):
    # Enforce disjointness on host occurrences, not on distinct row values.
    # Add a coverage clause for each uncovered row until none remain.
    by_anchor = [[] for _ in p.anchors]
    with Solver(name='cadical195') as s:
        top = len(slots)
        for j, (a, _, _) in enumerate(slots, 1):
            for i in bits(a):
                by_anchor[i].append(j)
        for ids in by_anchor:
            s.add_clause(ids)
            prev = None
            for j in ids:
                top += 1
                s.add_clause([-j, top])
                if prev:
                    s.add_clause([-prev, top])
                    s.add_clause([-prev, -j])
                prev = top
        while s.solve():
            chosen = [slots[j-1] for j in s.get_model() if 0 < j <= len(slots)]
            missing = (1 << len(xs))-1
            for _, mask, _ in chosen:
                missing &= ~mask
            if not missing:
                return chosen
            for _ in range(min(20, missing.bit_count())):
                i = (missing & -missing).bit_length()-1
                s.add_clause([j for j, (_, mask, _) in enumerate(slots, 1) if mask >> i & 1])
                missing &= missing-1
    return None


def audit(index, n):
    p = Parent(host_graph(index), n)
    xs = rows(p.g)
    slots = list(maximal(candidates(p, xs)))
    print(index, n, len(xs), Counter(a.bit_count() for a, _, _ in slots), flush=True)
    result = solve(p, xs, slots)
    if result is None:
        print('no sharp mixed cover', flush=True)
        return
    for a, _, (c, t, q) in result:
        print(a.bit_count(), c, tuple(p.old[j] for j in bits(t)), tuple(p.old[j] for j in bits(q)))


def repeat_audit():
    p = Parent(host_graph(0), 22)
    xs = rows(p.g)
    repeat = [(x, c) for x in xs for c in COLORS
              if not any(t & (x if c else ~x) == t for t in p.triangles[c])]
    assert len(repeat) == 3 and all(c == 0 for _, c in repeat)
    t = sum(1 << p.old.index(i) for i in (12, 16, 18))
    q = sum(1 << p.old.index(i) for i in (9, 10))
    assert t in p.triangles[1] and (0, q) in groups(p.g, 2)
    members = [x for x in xs if x & (t | q) == t]
    assert all(x in members for x, _ in repeat)
    assert sum(x & (t | q) == t for x in p.anchors) == 2
    print('22 sites:', len(xs), 'repeatable:', repeat, 'capacity-two class:', len(members))


if __name__ == '__main__':
    for case in [(39, 32), (254, 32)]:
        audit(*case)
    repeat_audit()
