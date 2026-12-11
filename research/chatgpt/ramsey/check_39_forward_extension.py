"""Exact one-vertex extension check for the supplied 39-vertex graph (1=red)."""
import csv
from collections import Counter
from pathlib import Path


def main():
    with Path(__file__).with_name('ramsey_3_10_witness_39.csv').open() as f:
        rows = [list(map(int, row)) for row in csv.reader(f) if row]
    n = len(rows)
    assert n == 39 and all(len(row) == n for row in rows)
    assert all(rows[i][j] in (0, 1) and rows[i][j] == rows[j][i]
               for i in range(n) for j in range(n))
    assert all(not rows[i][i] for i in range(n))
    adj = [sum(v << j for j, v in enumerate(row)) for row in rows]
    assert not any(rows[i][j] and adj[i] & adj[j] for i in range(n) for j in range(i))
    full = (1 << n) - 1
    counts = Counter()
    maxima = []
    nines = []

    def visit(red, eligible, available):
        size = red.bit_count()
        counts[size] += 1
        if size == 9:
            nines.append(red)
        if not available:
            maxima.append(red)
        while eligible:
            b = eligible & -eligible
            eligible ^= b
            keep = ~(b | adj[b.bit_length()-1])
            visit(red | b, eligible & keep, available & keep)

    visit(0, full, full)
    assert max(counts) == 9
    # Hitting all old blue nines prevents blue tens. Growing an independent
    # red neighborhood can only help, so maximal neighborhoods suffice.
    best = min((sum(not (red & nine) for nine in nines), red) for red in maxima)
    print('independent neighborhoods:', sum(counts.values()), 'maximal:', len(maxima),
          'blue nines:', len(nines), 'minimum missed nines:', best[0])
    print('best red neighborhood (zero-based):', [i for i in range(n) if best[1] >> i & 1])


if __name__ == '__main__':
    main()
