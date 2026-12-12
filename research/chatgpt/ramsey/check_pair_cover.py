"""Compare elementary and exact pair capacities on the 22-site prefix."""
from collections import Counter
from pysat.solvers import Solver
from check_mixed_slots import candidates, maximal
from check_pair_capacity import capacities
from check_continuation import rows
from search_slot_bound import Parent, host_graph, bits


def improved(p, xs):
    full = (1 << len(xs))-1
    cols = [sum(1 << j for j, x in enumerate(xs) if x >> i & 1) for i in range(p.n)]
    for y, n, a, k in capacities(p):
        if k and len(a) == k:
            mask = full
            for i in bits(y | n):
                mask &= cols[i] if y >> i & 1 else ~cols[i]
            yield sum(1 << i for i in a), mask, ('pair', y, n)


def solve(p, xs, slots):
    m = len(xs)
    by_anchor = [[] for _ in p.anchors]
    planes = [0]*len(slots).bit_length()
    for j, (a, mask, _) in enumerate(slots, 1):
        for i in bits(a):
            by_anchor[i].append(j)
        for k, prev in enumerate(planes):
            planes[k] ^= mask
            mask &= prev
            if not mask:
                break
    counts = [sum(((r >> i) & 1) << k for k, r in enumerate(planes)) for i in range(m)]
    order = sorted(range(m), key=counts.__getitem__)
    with Solver(name='cadical195') as s:
        top = len(slots)
        for ids in by_anchor:
            s.add_clause(ids)
            prev = None
            for j in ids:
                top += 1
                s.add_clause([-j, top])
                if prev:
                    s.add_clause([-prev, top])
                    s.add_clause([-prev, -j])
                prev = top
        masks = [mask.to_bytes((m+7)//8, 'little') for _, mask, _ in slots]
        tested = 0
        while s.solve():
            chosen = [slots[j-1] for j in s.get_model() if 0 < j <= len(slots)]
            missing = (1 << m)-1
            for _, mask, _ in chosen:
                missing &= ~mask
            if not missing:
                return chosen
            batch = 0
            for i in order:
                if missing >> i & 1:
                    byte, flag = i//8, 1 << (i%8)
                    s.add_clause([j for j, r in enumerate(masks, 1) if r[byte] & flag])
                    tested += 1
                    batch += 1
                    if batch == 100:
                        break
            print('tested', tested, 'missing', missing.bit_count(), flush=True)
        return None


if __name__ == '__main__':
    p = Parent(host_graph(0), 22)
    xs = rows(p.g)
    slots = list(maximal(candidates(p, xs)))
    for mode in ('elementary', 'improved'):
        if mode == 'improved':
            slots = list(maximal(slots + list(improved(p, xs))))
        print(mode, Counter(a.bit_count() for a, _, _ in slots), flush=True)
        result = solve(p, xs, slots)
        print(mode, [t for _, _, t in result] if result else 'impossible', flush=True)
