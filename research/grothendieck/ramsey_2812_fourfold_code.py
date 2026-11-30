"""Explicit 703 x 4 code for the six-label Exactly 3 cell, with root 6.

The pentagon on 1..5 and the ordinary label order are part of the code.
A record is generated from local path, matching or attachment data, not by
sorting all fillings and taking groups of four. Each record is decoded four
ways and compared with a separate exhaustive enumeration of all pair marks.
"""
from collections import Counter
from itertools import combinations, product

REST = tuple(range(1, 6))
ROOT = 6


def edge(i, j):
    return (min(i, j), max(i, j))


def matchings(B):
    a, *others = B
    for b in others:
        yield ((a, b), tuple(x for x in others if x != b))


def selected(mask, labels):
    return [x for i, x in enumerate(labels) if mask >> i & 1]


def attaches(v, mask, labels):
    return {edge(v, u) for u in selected(mask, labels)}


def path(matching, bits):
    (a, b), (c, d) = matching
    i, j = divmod(bits, 2)
    left, right = (a, b), (c, d)
    # Order the path from the endpoint in the first matching edge.
    return left[1-i], left[i], right[j], right[1-j]


def path_edges(p):
    return {edge(a, b) for a, b in zip(p, p[1:])}


def pentagon_pair(u, bit):
    return u, 1 + (u + bit) % 5  # clockwise step 1 or 2


PATH_MASKS = [mask for mask in range(16) if not mask & (mask >> 1)]


def degree_two_records():
    # Local B = (p, q, z): either pq an edge and z isolated, or z the middle.
    # Two unequal neighborhood rows are represented in increasing mask order.
    edge_masks = [0, 1, 2, 4, 5, 6]
    path_masks = [0, 1, 2, 3, 4]
    for x, y in combinations(edge_masks, 2):
        union = x | y
        if union & 4 or union & 3 == 3:
            yield ('swap', 0, x, y)
    for x, y in combinations(path_masks, 2):
        if (x | y) & 3:
            yield ('swap', 1, x, y)
    for tag in range(3):
        yield ('equal', tag)


def degree_three_records():
    # Two distinct columns of the A-by-B attachment matrix, in increasing order.
    for x, y in combinations(range(1, 8), 2):
        if not x & y:
            yield ('swap', 1, x, y)  # positive B pair
        if (x | y).bit_count() >= 2:
            yield ('swap', 0, x, y)  # negative B pair
    yield ('equal', 0)
    yield ('equal', 1)


def records():
    for M in matchings((2, 3, 4, 5)):
        yield (0, M)
    for u in REST:
        B = tuple(x for x in REST if x != u)
        for M in matchings(B):
            for mask in PATH_MASKS:
                yield (1, u, M, 'path', mask)
            for kind in ('matching-cross', 'matching-single', 'square-single', 'exception'):
                yield (1, u, M, kind, 0)
    for u in REST:
        for slot in range(3):
            for local in degree_two_records():
                yield (2, u, slot, local)
        for local in degree_three_records():
            yield (3, u, local)


def decode(rec, bits):
    degree = rec[0]
    if degree == 0:
        p = path(rec[1], bits)
        return frozenset(path_edges(p) | {edge(1, p[0]), edge(1, p[-1])})
    if degree == 1:
        _, u, M, kind, mask = rec
        B = tuple(sorted(x for pair in M for x in pair))
        cross = {edge(a, b) for a, b in product(*M)}
        if kind == 'path':
            p = path(M, bits)
            inside, hit = path_edges(p), selected(mask, p)
        elif kind == 'matching-cross':
            i, j = divmod(bits, 2)
            inside, hit = set(M), [M[0][i], M[1][j]]
        elif kind == 'matching-single':
            inside, hit = set(M), [B[bits]]
        elif kind == 'square-single':
            inside, hit = cross, [B[bits]]
        else:
            # Empty in the matching; empty in the square; either full side of the square.
            inside = set(M) if bits == 0 else cross
            hit = [] if bits < 2 else M[bits-2]
        return frozenset(inside | {edge(ROOT, u)} | {edge(u, x) for x in hit})
    pair_bit, local_bit = divmod(bits, 2)
    if degree == 2:
        _, u, slot, local = rec
        A = pentagon_pair(u, pair_bit)
        B = [x for x in REST if x not in A]
        z = B.pop(slot)
        p, q = B
        if local[0] == 'swap':
            _, shape, x, y = local
            if local_bit:
                x, y = y, x
        else:
            _, tag = local
            shape = local_bit
            x = y = ((4, 5, 6), (3, 1, 2))[shape][tag]
        inside = {edge(p, z), edge(q, z)} if shape else {edge(p, q)}
        edges = attaches(A[0], x, (p, q, z)) | attaches(A[1], y, (p, q, z))
        return frozenset(inside | edges | {edge(ROOT, v) for v in A})
    _, u, local = rec
    B = pentagon_pair(u, pair_bit)
    A = tuple(x for x in REST if x not in B)
    if local[0] == 'swap':
        _, positive, x, y = local
        if local_bit:
            x, y = y, x
    else:
        _, tag = local
        positive = 0
        x = y = ((7, 5), (6, 3))[tag][local_bit]
    inside = {edge(*B)} if positive else set()
    return frozenset(inside | attaches(B[0], x, A) | attaches(B[1], y, A)
                     | {edge(ROOT, v) for v in A})


def independent_census():
    V = (*REST, ROOT)
    pairs = list(combinations(V, 2))
    triangles = [set(combinations(t, 2)) for t in combinations(V, 3)]
    fours = [set(combinations(t, 2)) for t in combinations(V, 4)]
    for bits in product((False, True), repeat=len(pairs)):
        G = frozenset(e for e, on in zip(pairs, bits) if on)
        if all(not t <= G for t in triangles) and all(f & G for f in fours):
            yield G


if __name__ == '__main__':
    recs = list(records())
    counts = Counter(rec[0] for rec in recs)
    assert counts == {0: 3, 1: 180, 2: 375, 3: 145}
    filled = {decode(rec, bits) for rec in recs for bits in range(4)}
    assert len(recs) == 703 and len(filled) == 2812
    assert filled == set(independent_census())
    print('Records by root degree:', dict(counts))
    print('703 records x 4 choices = all 2812 labeled fillings, without duplicates.')
