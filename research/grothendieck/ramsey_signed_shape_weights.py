"""Generate rooted symmetry weights: uv run --no-project --with igraph python <this file>."""
import csv
from collections import Counter, defaultdict
from math import factorial
from pathlib import Path

import igraph as ig


base = Path(__file__).parent


def census(cap, visit_root=None):
    level = {()}
    for n in range(cap + 1):
        weights = defaultdict(Counter)
        following = set()
        for edges in level:
            graph = ig.Graph(n, edges)
            independent = [0]
            degrees = graph.degree()
            for i in range(n):
                neighbors = sum(1 << j for j in graph.neighbors(i))
                independent += [s | (1 << i) for s in independent if not s & neighbors]
            a = max(s.bit_count() for s in independent)
            if a > 4:
                continue
            if n >= 3 and a >= 3:
                # One representative for each vertex orbit gives one rooted shape.
                generators = graph.automorphism_group()
                remaining = set(range(n))
                while remaining:
                    root = min(remaining)
                    orbit = {root}
                    queue = [root]
                    for i in queue:
                        for p in generators:
                            if p[i] not in orbit:
                                orbit.add(p[i])
                                queue.append(p[i])
                    remaining.difference_update(orbit)
                    symmetries = graph.count_automorphisms(color=[int(j == root) for j in range(n)])
                    weights[degrees[root], a][symmetries] += 1
                    if visit_root is not None:
                        visit_root(n, a, edges, root, degrees[root], symmetries)
            if n < cap:
                for s in independent:
                    child = ig.Graph(n + 1, (*edges, *((i, n) for i in range(n) if s >> i & 1)))
                    canonical = child.permute_vertices(child.canonical_permutation())
                    following.add(tuple(sorted(canonical.get_edgelist())))
        yield n, weights
        level = following


if __name__ == '__main__':
    with (base / 'ramsey_signed_finish_counts.csv').open(newline='') as f:
        counts = {int(row['labels']): row for row in csv.DictReader(f)}
    rows = []
    for n, weights in census(max(counts)):
        if n not in counts:
            continue
        assert all(d < 6 for d, a in weights)
        for d in range(6):
            for a in (3, 4):
                histogram = weights[d, a]
                count = int(counts[n][f'd{d}_a{a}'])
                factor = factorial(d) * factorial(n - 1 - d) if d < n else 0
                assert all(factor % s == 0 for s in histogram)
                assert sum(k * (factor // s) for s, k in histogram.items()) == count
                if histogram:
                    rows.append((n, d, a, ';'.join(f'{s}:{k}' for s, k in sorted(histogram.items()))))
    with Path(__file__).with_suffix('.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(('labels', 'degree', 'alpha', 'symmetries:multiplicity'))
        writer.writerows(rows)
    print(f'Verified rooted weights against signed finish counts through {max(counts)} labels.')
