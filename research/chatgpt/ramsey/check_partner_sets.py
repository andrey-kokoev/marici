"""Antichain update for two colors. Only the test harness enumerates proposal rows."""
from itertools import combinations

from check_partner_update import ORDERS, direct, maximal, summarize


def covered(x, family):
    return any(x & m == x for m in family)


def bounds(n, old, p, orders):
    apex = 1 << n
    mask = apex - 1
    result = {}
    for c, r in enumerate(orders):
        pc = p if c else mask ^ p
        if not covered(pc, old[c, 1]):
            return None
        for t in range(1, r - 1):
            base = old[c, t]
            higher = old[c, t + 1] if t < r - 2 else {0}
            with_apex = {apex | (m & ((mask ^ pc) | h)) for m in base for h in higher}
            result[c, t] = maximal(set(base) | with_apex)
    return result


def restrict(front, indices, family, width, peak, viable):
    # Bits (i * width + v) record contacts in the target color.
    out = set()
    mask = (1 << width) - 1
    for x in front:
        common = mask
        for i in indices:
            common &= x >> (i * width)
        if covered(common, family):
            out.add(x)
            continue
        for m in family:
            excess = common & ~m
            work = {x}
            while excess:
                bit = excess & -excess
                excess ^= bit
                work = {y for w in work for i in indices
                        if viable(y := w ^ (bit << (i * width)))}
                peak[0] = max(peak[0], len(work))
                if not work:
                    break
            out.update(work)
    peak[0] = max(peak[0], len(out))
    return maximal(out)


def set_update(n, old, p, orders=ORDERS):
    upper = bounds(n, old, p, orders)
    if upper is None:
        return None, 0
    width = n + 1
    full = (1 << width) - 1
    peak = [1]
    child = {}
    for (c, t) in upper:
        def viable(x):
            return all(covered(full & ~(x >> (i * width)), upper[1-c, 1]) for i in range(t))

        top = (1 << (width * t)) - 1
        front = {top} if viable(top) else set()
        for size in range(1, t + 1):
            for indices in combinations(range(t), size):
                front = restrict(front, indices, upper[c, size], width, peak, viable)
        results = set()
        for x in front:
            rows = [(x >> (i * width)) & full for i in range(t)]
            common = full
            for row in rows:
                common &= row
            results.add(common)
        child[c, t] = maximal(results)
    return child, peak[0]


def check():
    count = legal = peak = 0
    for g in [(0, 0, 3), (0, 0, 0, 1, 3), (0, 0, 0, 1, 7),
              (0, 0, 0, 6, 9, 4, 3), (0, 0, 0, 6, 9, 4, 35)]:
        n = len(g)
        oracle = direct(g, n-1)
        old = summarize(n, oracle)
        for p in range(1 << n):
            count += 1
            child, size = set_update(n, old, p)
            if not oracle((p,), (0,)):
                assert child is None
                continue
            legal += 1
            peak = max(peak, size)
            assert child == summarize(n+1, direct(g + (p,), n-1)), (g, p, child)
    print(f'{count} proposals; {legal} legal; largest split batch or pre-pruning family: {peak}')


if __name__ == '__main__':
    check()
