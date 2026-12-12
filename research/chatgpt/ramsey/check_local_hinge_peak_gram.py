"""Proof-side only: test a necessary square determinant for a 17-site extension.

The move never invokes this module. Read the eight verified adjacency masks
from the Agda signature; do not choose a target coloring or iterate extensions.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import re


def hinge_rows():
    path = Path(__file__).with_name('PGALocalHingePeakSignature.agda')
    line, = (s for s in path.read_text(encoding='utf8').splitlines() if s.startswith('masks = '))
    return tuple(map(int, re.findall(r'\d+', line)))


def gram(rows):
    assert len(rows) == 8 and all(0 <= x < 256 for x in rows)
    for i, x in enumerate(rows):
        assert not (x >> i & 1)
        assert all((x >> j & 1) == (y >> i & 1) for j, y in enumerate(rows))
    degrees = [8 - x.bit_count() for x in rows]
    # First vector: the all-ones row on the nine outside sites. Remaining
    # vectors: incidence rows from each retained site to those nine sites.
    g = [[9, *degrees]]
    for i, x in enumerate(rows):
        g.append([degrees[i], *(degrees[i] if i == j else
                 4 - (x >> j & 1) - (x & y).bit_count() for j, y in enumerate(rows))])
    return g


def det(g):
    # Exact rationals; row addition leaves the determinant unchanged.
    a = [list(map(Fraction, row)) for row in g]
    product = Fraction(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            product = -product
        product *= a[i][i]
        for j in range(i + 1, len(a)):
            factor = a[j][i] / a[i][i]
            a[j] = [u - factor * v for u, v in zip(a[j], a[i])]
    assert product.denominator == 1
    return product.numerator


def main():
    d = det(gram(hinge_rows()))
    assert d == 1216 and isqrt(d) ** 2 != d
    # Positive control from a known graph, not an input to gram(). Its
    # eight red neighbors of zero really do extend by nine vertices.
    residues = {v * v % 17 for v in range(1, 17)}
    bank = sorted(residues)
    outside = sorted(set(range(17)) - residues)
    control = [sum(1 << j for j, y in enumerate(bank) if (x-y) % 17 in residues) for x in bank]
    x = [[1] * len(outside)] + [[int((u-v) % 17 in residues) for v in outside] for u in bank]
    assert gram(control) == [[sum(i*j for i, j in zip(a, b)) for b in x] for a in x]
    assert det(gram(control)) == det(x) ** 2
    print(f'Observed hinge: determinant {d}, between 34² and 35². Control: {det(x)}².')


if __name__ == '__main__':
    main()
