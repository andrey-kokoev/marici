"""Check the half-label family formula against explicit multiplier orbits."""
from collections import Counter
from itertools import combinations
from math import gcd


def family_counts(n):
    def fold(x, q=n):
        return min(x % q, -x % q)

    group = frozenset(fold(x) for x in range(n) if gcd(x, n) == 1)
    subgroups = [frozenset({1})]
    for H in subgroups:
        for g in group - H:
            J = H
            while True:
                larger = J | {fold(g*x) for x in J}
                if larger == J:
                    break
                J = larger
            if J not in subgroups:
                subgroups.append(J)

    m = n // (n & -n)
    powers = [1 << j for j in range((n & -n).bit_length() - 1)]
    orders = [[n // (power*b) for b in range(1, m+1) if m % b == 0]
              for power in powers]
    fixed = {}
    exact = {}
    predicted = Counter()
    for H in sorted(subgroups, key=len, reverse=True):
        def orbit_count(q):
            size = len({fold(x, q) for x in range(q) if gcd(x, q) == 1})
            image_size = len({fold(h, q) for h in H})
            assert size % image_size == 0
            return size // image_size
        fixed[H] = sum(2**sum(map(orbit_count, group_orders))-1 for group_orders in orders)
        exact[H] = fixed[H] - sum(e for J, e in exact.items() if H < J)
        k = len(group) // len(H)
        assert exact[H] >= 0 and exact[H] % k == 0
        predicted[k] += exact[H] // k
    if len({len(H) for H in subgroups}) == len(subgroups):
        for H in subgroups:
            k = len(group) // len(H)
            cyclic = sum(2**sum(gcd(k, len({fold(x,q) for x in range(q) if gcd(x,q)==1}))
                                for q in group_orders)-1 for group_orders in orders)
            assert fixed[H] == cyclic

    distances = [[d for d in range(1, n//2+1) if (d & -d) == power] for power in powers]
    left = {p for ds in distances for k in range(1, len(ds)+1) for p in combinations(ds, k)}
    direct = Counter()
    while left:
        p = next(iter(left))
        orbit = {tuple(sorted(fold(a*d) for d in p)) for a in group}
        assert orbit <= left
        left -= orbit
        direct[len(orbit)] += 1
    assert direct == predicted
    if n == 24:
        assert {next(iter(H-{1})): f for H, f in fixed.items() if len(H)==2} == {5:13,7:21,11:17}
        assert direct == {1:9, 2:12, 4:10}
    return dict(sorted(direct.items()))


if __name__ == '__main__':
    for n in range(2, 25, 2):
        print(n, family_counts(n))
