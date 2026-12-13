"""Check the Fano obstruction on small active [alpha+1,3] cuts."""
from collections import Counter
from itertools import combinations


def transpose(rows, q):
    return {sum(1 << i for i, x in enumerate(rows) if x >> j & 1) for j in range(q)} - {0}


def overlap(rows):
    return all(x & y for x, y in combinations(rows, 2))


def two_cover(rows, q):
    full = (1 << q)-1
    return full in rows or any(x | y == full for x, y in combinations(rows, 2))


def reduce_cut(words, past):
    groups = {}
    for word in words:
        suffix = word & ~past
        groups.setdefault(word & past, set()).add(suffix)
    names = {x: i for i, x in enumerate(set().union(*groups.values()))}
    raw = {sum(1 << names[x] for x in group) for group in groups.values()}
    cols = transpose(raw, len(names))
    rows = transpose(cols, len(raw))
    return rows, cols


def check_graph(n, independent):
    # Choose the active Y order from the independence number. Enumerate
    # legal one-site extensions and then minimize their N neighbourhoods.
    full = (1 << n)-1
    alpha = max(map(int.bit_count, independent))
    large = [s for s in independent if s.bit_count() == alpha]
    legal = {s for s in independent if all(s & y for y in large)}
    cores = [s for s in legal if not any(t != s and t & s == t for t in legal)]
    if not cores:
        return Counter(no_core=1)
    words = set()
    for i, k in enumerate(cores):
        failed = {d for d in range(full+1) if d | k not in independent}
        words.update(d | (1 << (n+i)) for d in failed
                     if not any(d != e and d & e == e for e in failed))
    if not words:
        return Counter(no_words=1)
    result = Counter()
    # Through five sites include every placement of every count bit. At
    # six sites check all demand cuts with counts together on the left.
    all_counts = (1 << len(cores))-1
    for counts in range(all_counts+1) if n <= 5 else [all_counts]:
        for past in range(full+1):
            rows, cols = reduce_cut(words, past | (counts << n))
            if not (overlap(rows) and overlap(cols)):
                result['disjoint'] += 1
                continue
            assert counts in (0, all_counts)
            if not counts:
                rows, cols = cols, rows
            assert two_cover(cols, len(rows))
            result['covered'] += 1
    return result


def check():
    lines = {sum(1 << ((i+j) % 7) for j in (0, 1, 3)) for i in range(7)}
    points = transpose(lines, 7)
    for side in (lines, points):
        assert len(side) == 7 and all(x.bit_count() == 3 for x in side)
        assert all((x & y).bit_count() == 1 for x, y in combinations(side, 2))
        assert not two_cover(side, 7)
    print('Fano table: obstruction in both orientations')
    for n in range(1, 7):
        pairs = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
        triples = [sum(1 << i for i in s) for s in combinations(range(n), 3)]
        graphs, totals = 0, Counter()
        for mask in range(1 << len(pairs)):
            edges = [e for j, e in enumerate(pairs) if mask >> j & 1]
            if any(sum(e & t == e for e in edges) == 3 for t in triples):
                continue
            graphs += 1
            independent = {s for s in range(1 << n) if not any(s & e == e for e in edges)}
            totals.update(check_graph(n, independent))
        print(n, 'sites:', graphs, 'graphs;', dict(totals))


if __name__ == '__main__':
    check()
