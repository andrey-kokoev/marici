"""Sharp [5,5] triangle ambiguity witness. No host catalogue required."""
from itertools import combinations


# Old positions 0..16 and 17..33 form two Paley blocks. Position 34 is
# the last old site. Position 35 is the new site. True means Y.
RESIDUES = {i * i % 17 for i in range(1, 17)}


def color(i, j, bit):
    if not 0 <= i < j <= 35:
        raise ValueError((i, j))
    if i == 34:
        return bit
    if j == 35:
        return i >= 17
    if j == 34:
        return i < 17
    return ((j - i) % 17 in RESIDUES) != (i < 17 <= j)


def check(bit):
    edges = {e: color(*e, bit) for e in combinations(range(36), 2)}
    triangles = set()
    for k in (3, 5):
        for q in combinations(range(36), k):
            c = edges[q[:2]]
            if all(edges[e] == c for e in combinations(q, 2)):
                if k == 5:
                    raise AssertionError((bit, c, q))
                triangles.add((q, c))
    return edges, triangles


if __name__ == '__main__':
    a, ta = check(False)
    b, tb = check(True)
    if {e for e in a if a[e] != b[e]} != {(34, 35)} or ta != tb:
        raise AssertionError('Expected one changed contact and identical triangles')
    print('35 old sites; both children legal; only (34,35) changes')
    print('Identical labeled monochromatic triangles:', len(ta))
