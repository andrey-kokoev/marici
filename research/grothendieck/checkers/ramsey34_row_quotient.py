"""Generate all (3,k)-avoiding colorings by rows, modulo vertex renaming."""
import argparse
from itertools import combinations


def children(g, k):
    n = len(g)
    blockers = [sum(1 << i for i in t) for t in combinations(range(n), k-1)
               if all(not (g[i] >> j & 1) for i, j in combinations(t, 2))]
    for s in range(1 << n):  # red neighbors of the new vertex
        if any(g[i] & s for i in range(n) if s >> i & 1):
            continue
        if any(not (t & s) for t in blockers):
            continue
        yield tuple(v | ((s >> i & 1) << n) for i, v in enumerate(g)) + (s,)


def isomorphic(g, h):
    choices = [[j for j, w in enumerate(h) if v.bit_count() == w.bit_count()]
               for v in g]
    order = sorted(range(len(g)), key=lambda i: len(choices[i]))
    image = {}

    def visit(k, used):
        if k == len(order):
            return True
        i = order[k]
        for j in choices[i]:
            if j in used or any((g[i] >> p & 1) != (h[j] >> q & 1)
                                for p, q in image.items()):
                continue
            image[i] = j
            if visit(k + 1, used | {j}):
                return True
            del image[i]
        return False

    return visit(0, set())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('k', type=int, choices=(4, 5), default=4, nargs='?')
    k = parser.parse_args().k
    layer = [()]
    print('vertices legal_rows_from_parent_reps classes')
    print('0 - 1')
    while layer:
        n = len(layer[0]) + 1
        buckets = {}
        rows = 0
        for parent in layer:
            for g in children(parent, k):
                rows += 1
                key = tuple(sorted(v.bit_count() for v in g))
                reps = buckets.setdefault(key, [])
                if not any(isomorphic(g, h) for h in reps):
                    reps.append(g)
        layer = [g for reps in buckets.values() for g in reps]
        print(n, rows, len(layer))


if __name__ == '__main__':
    main()
