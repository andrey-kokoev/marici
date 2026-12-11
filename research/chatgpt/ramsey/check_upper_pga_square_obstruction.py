"""Exact obstruction to extending the planar common-length sign rule.
Construct each carrier from the live seed. Do not load a target edge list.
"""
from fractions import Fraction
from itertools import combinations

from check_certified_frontier_chain import boundary
from check_frontier_local_writes import write_step


def square_rows(g):
    vertices = tuple(sorted(g))
    for i, j in combinations(vertices, 2):
        for a, b in combinations(sorted(g[i] & g[j]), 2):
            if (i, j) > (a, b):  # visit one of the two diagonals only
                continue
            yield [int(v in (i, j)) - int(v in (a, b)) for v in vertices]


def rank(rows):
    pivots = {}
    for row in rows:
        r = list(map(Fraction, row))
        for col in sorted(pivots):
            q = r[col]
            r = [x - q*y for x, y in zip(r, pivots[col])]
        if any(r):
            col = next(i for i, x in enumerate(r) if x)
            pivots[col] = [x/r[col] for x in r]
    return len(pivots)


def audit():
    seed = {i: {(i-1) % 5, (i+1) % 5} for i in range(5)}
    for a in seed:
        for h in seed[a]:
            g, tag = seed, None
            for k in (4, 5):
                n, zero, two = boundary(g, k)
                assert not zero and not two
                out, stats = write_step(g, (a, h), tag, k, n)
                assert stats[-1] == 0
                rows = list(square_rows(out))
                assert all(sum(r) == 0 for r in rows)  # translations survive
                result = len(rows), rank(rows), n-rank(rows)
                if k == 4:
                    assert result == (1, 1, 7)
                    tag = len(g)
                else:
                    assert result == (13, 12, 1)
                g = out
    print('All ten marks: order 8 (1 square, rank 1); order 13 (13 squares, rank 12, kernel = constants).')


if __name__ == '__main__':
    audit()
