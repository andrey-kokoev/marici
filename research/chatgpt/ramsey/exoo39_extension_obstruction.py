"""Check two forced neighborhood hits. No search for an extension or an independent set."""
import csv
from pathlib import Path


def check():
    with Path(__file__).with_name('ramsey_3_10_witness_39.csv').open() as f:
        A = [list(map(int, row)) for row in csv.reader(f)]
    assert len(A) == 39 and all(len(row) == 39 for row in A)
    N = [{i for i, bit in enumerate(row) if bit} for row in A]
    assert all(v not in row and all(v in N[u] for u in row) for v, row in enumerate(N))
    D = {v for v, row in enumerate(N) if len(row) < 9}
    for v, options in [(36, {35}), (22, {37, 38})]:
        assert len(N[v]) == 9 and all(not (N[u] & N[v]) for u in N[v])
        assert N[v] & D == options
    assert {37, 38} <= N[35]
    print('Forced hit {35}; forced hit {37,38}; all cross edges present. No extension.')


if __name__ == '__main__':
    check()
