"""Check the edge-marked split correction through six labels. Standard library only."""
from collections import Counter
from itertools import combinations, permutations
from math import comb


def fixed_split(n):
    matchings = [sum(1 << (i*n+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    return Counter(m.bit_count() for m in range(1 << (n*n)) if any(m & k == k for k in matchings))


def distinct(n):
    # Enumerate matchable fillings on each split, then forget the split by set union.
    edges = list(combinations(range(2*n), 2))
    graphs = set()
    for left in combinations(range(2*n), n):
        right = sorted(set(range(2*n)) - set(left))
        bits = [1 << edges.index(tuple(sorted((u, v)))) for u in left for v in right]
        matchings = [sum(bits[i*n+j] for i,j in enumerate(p)) for p in permutations(range(n))]
        masks = [0]
        for bit in bits:
            masks += [m | bit for m in masks]
        graphs.update(m for m in masks if any(m & k == k for k in matchings))
    return Counter(m.bit_count() for m in graphs)


if __name__ == '__main__':
    B = [Counter({0: 1})]
    for n in range(1, 4):
        # Compare coefficients in B(z,t)^2=M(z,t), clearing (2n)!.
        twice = Counter({e: comb(2*n, n)*c for e,c in fixed_split(n).items()})
        for i in range(1, n):
            for e,c in B[i].items():
                for f,k in B[n-i].items():
                    twice[e+f] -= comb(2*n, 2*i)*c*k
        assert all(c >= 0 and c % 2 == 0 for c in twice.values())
        B.append(Counter({e:c//2 for e,c in twice.items() if c}))
        assert B[n] == distinct(n)
    result = [B[3][e] for e in range(3, 10)]
    assert result == [15, 180, 765, 780, 360, 90, 10]
    print(f'Edges 3 through 9: {result}; total {sum(result)}.')
