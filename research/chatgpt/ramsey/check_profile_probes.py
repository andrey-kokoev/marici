"""Minimum and inclusion-minimal distinguishing families on reduced cuts."""
from functools import cache
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, prod

from check_profile_joint import columns, incidence, sweep
from check_profile_counts import advance, rules
from check_profile_future import bounds, brute, covered


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def minimal(sets):
    keep = []
    for x in sorted(sets, key=int.bit_count):
        if not any(x & y == y for y in keep):
            keep.append(x)
    return frozenset(keep)


def solve(r, cols, *, all_minimal=False, one=False):
    """Include the rejecting sentinel. A solution is a bit set of column indices."""
    if all_minimal and one:
        raise ValueError('choose one optimum or all minimal families')
    masks = tuple(cols)
    assert all(0 < m < 1 << r for m in masks)
    rows = [sum(1 << j for j, m in enumerate(masks) if m >> i & 1) for i in range(r+1)]
    if len(set(rows)) != r+1:
        raise ValueError('the columns do not distinguish all rows from each other and rejection')
    # Erase one coordinate at a time. A collision makes that coordinate mandatory.
    forced = sum(1 << j for j in range(len(masks))
                 if len({row & ~(1 << j) for row in rows}) <= r)
    groups = {}
    for i, row in enumerate(rows):
        groups[row & forced] = groups.get(row & forced, 0) | (1 << i)
    def active(parts):
        return tuple(sorted(b for b in parts if b.bit_count() > 1))

    @cache
    def complete(blocks):
        if not blocks:
            return frozenset({0})
        # One unresolved pair is sufficient. Do not build the difference hypergraph.
        b = min(blocks, key=int.bit_count)
        x = b & -b
        y = (b ^ x) & -(b ^ x)
        choices = rows[x.bit_length()-1] ^ rows[y.bit_length()-1]
        answers = set()
        for bit in bits(choices):
            mask = masks[bit.bit_length()-1]
            child = active(part for group in blocks for part in (group & mask, group & ~mask))
            answers.update(bit | rest for rest in complete(child))
        if all_minimal:
            return minimal(answers)
        if one:
            return frozenset({min(answers, key=lambda x: (x.bit_count(), x))})
        optimum = min(map(int.bit_count, answers))
        return frozenset(x for x in answers if x.bit_count() == optimum)

    answers = complete(active(groups.values()))
    return forced, frozenset(forced | x for x in answers)


def realize(n, cores, h, state, order, pos, cut, answer):
    """Recover one actual sparse suffix per selected mask, even for skipped probes."""
    masks = tuple(cut.cols)
    missing = {masks[b.bit_length()-1] for b in bits(answer)}
    found = {}
    if missing:
        past = sum(1 << i for i in order[:pos])
        for mask, _, suffix in columns(n, incidence(n, cores, state), h, past,
                                       [s for s, _ in cut.rows], order[pos:]):
            if mask in missing:
                found[mask] = suffix
                missing.remove(mask)
                if not missing:
                    break
    assert not missing
    return found


def concrete_count(cols, answers):
    weights = tuple(cols.values())
    return sum(prod(weights[b.bit_length()-1] for b in bits(x)) for x in answers)


def oracle(r, cols):
    # Independent deletion search. Test projected signatures, not pair differences.
    masks = tuple(cols)
    @cache
    def separates(x):
        selected = [masks[b.bit_length()-1] for b in bits(x)]
        return len({tuple(m >> i & 1 for m in selected) for i in range(r+1)}) == r+1
    @cache
    def delete(x):
        smaller = [x ^ b for b in bits(x) if separates(x ^ b)]
        return frozenset().union(*(delete(y) for y in smaller)) if smaller else frozenset({x})
    return delete((1 << len(masks))-1)


def verify(cut):
    r = len(cut.rows)
    expected = oracle(r, cut.cols)
    forced, answers = solve(r, cut.cols)
    assert solve(r, cut.cols, all_minimal=True)[1] == expected
    assert solve(r, cut.cols, one=True)[1] == {min(answers)}
    k = min(map(int.bit_count, expected))
    assert answers == {x for x in expected if x.bit_count() == k}
    assert forced == sum(b for b in bits((1 << len(cut.cols))-1) if all(x & b for x in expected))
    assert r.bit_length() <= k <= len(cut.probes)
    return forced.bit_count(), k, answers, len(expected)


def crown(n):
    # Cut after all demand bits. Count column weights directly from core multisets.
    a = (1 << n)-1
    b = a << n
    cores = [a, b] + [(a | b) ^ ((1 << i) | (1 << (n+i))) for i in range(n)]
    actual = Counter()
    for seq in combinations_with_replacement(cores, n):
        common = a | b
        for k in seq:
            common &= k
        x, y = a & ~common, b & ~common
        actual[(x, y) if x and y else (0, 0)] += 1
    expected = Counter({(0, 0): 2, (a, b): 1+comb(2*n-1, n-2)})
    # Weight of all two-edge choices, and of the choices that leave one hub
    # isolated or incident only to a single leaf.
    total = isolated = 1
    leaf = 0
    for s in range(1, a):
        outer, middle = comb(n-1, s.bit_count()), comb(n-1, s.bit_count()-1)
        expected[s, b] = expected[a, s << n] = outer
        expected[s, s << n] = middle
        total *= outer*outer + 2*outer*middle
        leaf = leaf*outer*middle + isolated*outer*outer
        isolated *= outer*middle
    assert actual == expected
    k = a-1
    return 2*k+1, 3**k-2*(k+1), 3**k, 2*(total-2*(isolated+leaf))


def packing(r, masks):
    # A path need not be induced. A triangle contains a three-vertex path.
    adj = [0]*r
    for m in masks:
        if m.bit_count() == 1:
            continue
        assert m.bit_count() == 2
        for bit in bits(m):
            adj[bit.bit_length()-1] |= m ^ bit
    @cache
    def best(vertices):
        result = 0
        for center in bits(vertices):
            neighbors = vertices & adj[center.bit_length()-1]
            for u in bits(neighbors):
                for v in bits(neighbors & ~(2*u-1)):
                    result = max(result, 1 + best(vertices ^ (center | u | v)))
        return result
    return best((1 << r)-1)


def check_packing():
    checked = 0
    for r in range(6):
        masks = [x for x in range(1, 1 << r) if x.bit_count() <= 2]
        rows = [sum(1 << j for j, m in enumerate(masks) if m >> i & 1) for i in range(r+1)]
        # Subset DP: best separating subfamily in each available family.
        optimum = []
        for family in range(1 << len(masks)):
            if len({row & family for row in rows}) != r+1:
                optimum.append(r+1)
                continue
            k = min([family.bit_count()] + [optimum[family ^ b] for b in bits(family)])
            optimum.append(k)
            available = [masks[b.bit_length()-1] for b in bits(family)]
            assert k == r-packing(r, available)
            checked += 1
    print('distinguishable systems with probe sizes <= 2:', checked)


def check():
    check_packing()
    stats = [0, 0, 0]
    for orders in [(4, 4), (5, 3), (6, 3)]:
        for edge in (0, 1):
            old = brute((0, edge), orders)
            for p, c in product(range(4), range(2)):
                upper = bounds(2, old, p, orders)
                if upper is None:
                    continue
                cores = sorted(7 ^ a for a in upper[1-c, 1] if covered(7 ^ a, upper[c, 1]))
                h = orders[c]-2
                def walk(state, left):
                    stats[0] += 1
                    order = tuple(range(3+len(cores)))
                    for perm in (order, order[::-1], order[::2]+order[1::2]):
                        for cut in sweep(3, cores, left, state, perm):
                            _, k, _, _ = verify(cut)
                            stats[1] += 1
                            stats[2] += k < len(cut.probes)
                    if left:
                        for core in cores:
                            walk(advance(state, core, left-1), left-1)
                walk(rules(7, upper, c, h), h)
    print('histories, cuts, strict improvements:', *stats)
    for n in range(3, 8):
        result = crown(n)
        print('crown n, minimum, optimal families:', n, *result[:2])
    cores = [7, 56, 54, 45, 27]
    state = {(0, 7, 3), (0, 56, 3)}
    for order in (tuple(range(11)), (6, 7, 0, 3, 8, 1, 4, 9, 2, 5, 10)):
        print('cut rows cols retained forced minimum optimal minimal concrete')
        for pos, cut in enumerate(sweep(6, cores, 3, state, order)):
            forced, k, answers, count = verify(cut)
            witnesses = realize(6, cores, 3, state, order, pos, cut, min(answers))
            assert len(witnesses) == k
            if order == tuple(range(11)) and pos == 6:
                assert (k, len(answers), count, concrete_count(cut.cols, answers)) == crown(3)
                for mask, suffix in witnesses.items():
                    assert sum(suffix.values()) == 3
                    common = 63
                    for i, v in suffix.items():
                        if v:
                            common &= cores[i-6]
                    x, y = 7 & ~common, 56 & ~common
                    assert mask.bit_count() == (2 if x and y else 1)
            print(pos, len(cut.rows), len(cut.cols), len(cut.probes), forced, k,
                  len(answers), count, concrete_count(cut.cols, answers))


if __name__ == '__main__':
    check()
