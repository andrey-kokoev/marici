"""Test the local degree gate on the complete 16-label (3,6) catalogue.
Run from the repository root: uv run --offline --with igraph python
    research/grothendieck/ramsey_16_degree_gate.py
Counts are weighted by 16!/|Aut|. Exact survivors come from vertex deletions
in the complete 17-label catalogue, not from the gate.
"""
from collections import Counter
import gzip
from math import factorial
from pathlib import Path

import igraph as ig

ROOT = Path(__file__).resolve().parents[1] / 'chatgpt' / 'ramsey'


def decode(line, n):
    assert ord(line[0]) - 63 == n
    bits = ''.join(f'{ord(c)-63:06b}' for c in line.strip()[1:])
    return ig.Graph(n, [(i, j) for j in range(n) for i in range(j)
                       if bits[j*(j-1)//2+i] == '1'])


def key(g):
    return tuple(sorted(g.permute_vertices(g.canonical_permutation()).get_edgelist()))


def run():
    children = ROOT / 'pauli-realization-catalogues' / 'r36_17.g6'
    survivors = set()
    for line in children.read_text().splitlines():
        g = decode(line, 17)
        for v in range(17):
            h = g.copy()
            h.delete_vertices(v)
            survivors.add(key(h))

    shapes, labeled = Counter(), Counter()
    with gzip.open(ROOT / 'r36_16.g6.gz', 'rt') as parents:
        for line in parents:
            g = decode(line, 16)
            deg = g.degree()
            assert min(deg) >= 2 and max(deg) <= 5
            must = {v for v, d in enumerate(deg) if d == 2}
            cannot = {v for v, d in enumerate(deg) if d == 5}
            neighbors = {w for v in must for w in g.neighbors(v)}
            extends = key(g) in survivors
            if must & neighbors:
                result = 'adjacent required labels'
            else:
                allowed = set(range(16)) - cannot - neighbors
                if any(allowed.isdisjoint(s) for s in g.independent_vertex_sets(min=5, max=5)):
                    result = 'missed negative five-set'
                elif extends:
                    result = 'extends'
                else:
                    result = 'passes both tests but blocked'
            assert not extends or result == 'extends'
            shapes[result] += 1
            labeled[result] += factorial(16) // g.count_automorphisms()

    assert sum(shapes.values()) == 2576 and shapes['extends'] == len(survivors)
    assert sum(labeled.values()) == 47275926432134400
    assert labeled['extends'] == 1017370658304000
    for name in shapes:
        print(name, shapes[name], labeled[name], sep='\t')


if __name__ == '__main__':
    run()
