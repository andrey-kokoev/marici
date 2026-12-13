"""Check independent savings and the reverse crown cut. Run with assertions."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb

from check_profile_joint import sweep
from check_profile_probes import bits, solve


def patterns(r, selected):
    return {sum(1 << j for j, m in enumerate(selected) if m >> i & 1)
            for i in range(r)} - {0}


def packing(r, cols):
    # For each support keep the best connected gain on that support.
    gains = {}
    families = (group for k in range(2, min(r, len(cols)+1)) for group in combinations(cols, k))
    for probes in families:
        support = probes[0]
        for _ in probes:
            for m in probes:
                if m & support:
                    support |= m
        if any(m & ~support for m in probes):
            continue
        gain = len(patterns(r, probes)) - len(probes)
        if gain > gains.get(support, 0):
            gains[support] = gain
    best = {0: 0}
    for support, gain in gains.items():
        for used, score in list(best.items()):
            if not used & support:
                best[used | support] = max(best.get(used | support, 0), score + gain)
    return max(best.values())


def check_small():
    # Exhaust all reduced column sets through four rows. Subset DP gives
    # an optimum independently of the connected packing calculation.
    checked = 0
    for r in range(5):
        cols = list(range(1, 1 << r))
        rows = [sum(1 << j for j, m in enumerate(cols) if m >> i & 1) for i in range(r+1)]
        opt = []
        for family in range(1 << len(cols)):
            if len({s & family for s in rows}) != r+1:
                opt.append(r+1)
                continue
            k = min([family.bit_count()] + [opt[family ^ b] for b in bits(family)])
            opt.append(k)
            chosen = [cols[b.bit_length()-1] for b in bits(family)]
            assert k == r-packing(r, chosen)
            checked += 1
    # Two disjoint connected gains, with one other column linking the parts.
    cols = [7, 10, 20, 96, 192, 255]
    assert packing(8, cols) == 3
    assert next(iter(solve(8, cols, one=True)[1])).bit_count() == 5
    # Three probes of size three: private rows and one shared row per pair.
    cycle = [25, 42, 52]
    assert len(patterns(6, cycle)) == 6 and packing(6, cycle) == 3
    print('separable systems through four rows:', checked)


def crown(n):
    a = (1 << n)-1
    b = a << n
    cores = [a, b] + [(a | b) ^ ((1 << i) | (1 << (n+i))) for i in range(n)]
    # Enumerate actual minimal words by the two grade-n demand rules, not
    # by the predicted signatures. The count vector is part of the prefix.
    counts = Counter()
    for seq in combinations_with_replacement(cores, n):
        common = a | b
        for core in seq:
            common &= core
        x, y = a & ~common, b & ~common
        counts[(x, y) if x and y else (0,)] += 1
    assert sum(len(pair)*w for pair, w in counts.items()) == 2*comb(2*n+1, n)-2
    for t in range(1, n):
        unread = a | (((1 << t)-1) << n)
        signatures = Counter()
        for pair, w in counts.items():
            grouped = {}
            for d in pair:
                grouped.setdefault(d & ~unread, set()).add(d & unread)
            for group in grouped.values():
                signatures[frozenset(group)] += w
        expected = {frozenset([s]) for s in range(a+1)}
        for s in range(1, 1 << t):
            expected.update((frozenset([s << n]), frozenset([s, s << n]),
                             frozenset([a, s << n])))
        assert set(signatures) == expected
        r, p = 2**n + 3*(2**t-1), 2**n + 2**t-1
        assert len(signatures) == r
        if n == 3:
            order = tuple(reversed(range(3*n+2)))
            cut = list(sweep(2*n, cores, n, {(0, a, n), (0, b, n)}, order))[2*n+2-t]
            assert sorted(w for _, w in cut.rows) == sorted(signatures.values())
            assert len(cut.cols) == p
            assert Counter(m.bit_count() for m in cut.cols) == Counter(
                sum(d in sig for sig in signatures) for d in set().union(*signatures))
            forced, answers = solve(r, cut.cols)
            assert forced == (1 << p)-1 and answers == {forced}
            assert packing(r, list(cut.cols)) == r-p
    print('n, cuts, largest saving:', n, n-1, 2**n-2)


if __name__ == '__main__':
    check_small()
    for n in range(3, 9):
        crown(n)
