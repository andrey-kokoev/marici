"""Count legal fixed-start faces: uv run --no-project --with igraph python <this file>."""
import csv
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, factorial
from pathlib import Path

from ramsey_signed_shape_weights import census


def removal_counts(n, a, edges, root):
    """Count choices of free marks by size, from one all-positive free corner."""
    constraints = set()
    for vertices in combinations(range(n), a + 1):
        vertices = set(vertices)
        mask = 0
        for i, (u, v) in enumerate(edges):
            if u in vertices and v in vertices:
                if root in (u, v):
                    break  # This set always has a fixed positive edge.
                mask |= 1 << i
        else:
            assert mask
            constraints.add(mask)
    forced = 0
    for mask in constraints:
        if mask.bit_count() == 1:
            forced |= mask
    blockers = defaultdict(list)
    restricted = 0
    for mask in constraints:
        if not mask & forced:
            blockers[1 << (mask.bit_length() - 1)].append(mask)
            restricted |= mask
    free = sum(root not in edge for edge in edges) - (forced | restricted).bit_count()
    counts = Counter()

    def visit(selected, remaining, size):
        counts[size] += 1
        while remaining:
            bit = remaining & -remaining
            remaining ^= bit
            next_selected = selected | bit
            if not any(next_selected & block == block for block in blockers[bit]):
                visit(next_selected, remaining, size + 1)

    visit(0, restricted, 0)
    result = Counter()
    for size, count in counts.items():
        for i in range(free + 1):
            result[size + i] += count * comb(free, i)
    return result


if __name__ == '__main__':
    path = Path(__file__)
    with path.with_name('ramsey_signed_finish_counts.csv').open(newline='') as f:
        corners = {int(row['labels']): row for row in csv.DictReader(f)}
    totals = defaultdict(Counter)

    def accumulate(n, a, edges, root, d, symmetries):
        factor, remainder = divmod(factorial(d) * factorial(n - 1 - d), symmetries)
        assert remainder == 0
        # Each face has a unique upper corner. All labelings of this rooted
        # shape have the same removal counts for the fixed start.
        for k, count in removal_counts(n, a, edges, root).items():
            totals[n, d, a][k] += factor * count

    for _ in census(max(corners), visit_root=accumulate):
        pass
    assert totals[4, 1, 3] == {0: 4, 1: 4, 2: 1}
    assert all(n in corners and d < 6 for n, d, a in totals)
    rows = []
    for n, row in corners.items():
        for d in range(6):
            for a in (3, 4):
                counts = totals[n, d, a]
                assert counts[0] == int(row[f'd{d}_a{a}'])
                rows.append((n, d, a, ';'.join(str(counts[k]) for k in range(max(counts, default=0) + 1))))
    with path.with_suffix('.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(('labels', 'degree', 'alpha', 'faces_by_dimension'))
        writer.writerows(rows)
    print(f'Counted legal faces for {len(rows)} finish cells; largest face dimension: {max(k for c in totals.values() for k in c)}.')
