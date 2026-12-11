"""Canonical forward chain: initial pair -> pentagon -> shared square eight.

Rows contain first-class neighbors in construction-label order. Later
transition-specific rules are implemented separately in the square route.
"""
from collections import deque

from ramsey_matrix_layout import by_label
from ramsey_batch_links import wire_footprints


SEED = (3, 2, 2)


def stage_count(l, k, c):
    """Distance from SEED for unit increments of l or k at fixed color count.

    Proof: at the seed the difference of coordinate sums is zero. Each
    allowed increment adds exactly one to that difference. Thus every path
    to (l,k,c) takes (l-l0)+(k-k0) stages, independent of their order.
    This counts target changes; availability of a graph rule is separate.
    """
    l0, k0, c0 = SEED
    if any(type(x) is not int for x in (l, k, c)):
        raise TypeError('target coordinates must be integers')
    if c != c0 or l < l0 or k < k0:
        raise ValueError(f'target must be reachable by unit increments from {SEED}')
    return (l - l0) + (k - k0)


def initial_pair():
    return [{1}, {0}]


def two_arm_step(g, start=0, *, layout=None):
    g = by_label(g, layout)
    queue = deque([start])
    seen = {start}
    contacts = [set(), set()]
    while queue:
        v = queue.popleft()
        for arm in contacts:
            if arm.isdisjoint(g[v]):
                arm.add(v)
                break
        for w in sorted(g[v] - seen):
            seen.add(w)
            queue.append(w)
    assert len(seen) == len(g)
    root = len(g)
    if root == 2 and g == initial_pair():
        out, _ = wire_footprints(g, [set(), *contacts], (3, 3))
        return out, contacts
    out = [set(row) for row in g] + [set(), set(), set()]
    for arm, old in enumerate(contacts, root + 1):
        out[arm] = {root} | old
        for v in out[arm]:
            out[v].add(arm)
    return out, contacts


def shared_square(g, edge, *, layout=None):
    """Extend the pentagon at its directed seed edge; return the corner and spoke roles."""
    g = by_label(g, layout)
    assert len(g) == 5 and all(len(r) == 2 for r in g)
    c0, u0 = edge
    assert u0 in g[c0]
    c1, = g[c0] - {u0}
    c2, = g[c1] - {c0}
    u2, = g[c2] - {c1}
    assert g[u0] == {c0, u2}
    u3, c3, u1 = range(len(g), len(g) + 3)
    h, _ = wire_footprints(g, [set(), {c0, c2}, {c1}], (3, 4))
    return h, (c0, c1, c2, c3), (u0, u1, u2, u3)


def forward_stages(l, k, c):
    """Yield seed and successive writes on the implemented maximum-witness branch."""
    n = stage_count(l, k, c)
    l0, k0, _ = SEED
    if l != l0 or k > 4:
        raise NotImplementedError(f'forward maximum-witness rule open for {(l, k, c)}')
    g = initial_pair()
    yield g
    if n >= 1:
        g, _contacts = two_arm_step(g)
        yield g
    if n >= 2:
        g, _corners, _spokes = shared_square(g, (0, 1))
        yield g
