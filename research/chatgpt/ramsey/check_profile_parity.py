"""Check parity contact graphs. Optional search compression verifies all twin blocks first."""
from itertools import combinations
from math import gcd, prod

from check_profile_copies import inspect
from check_profile_fano import overlap, transpose
from check_profile_reconstruction import bits, verify_words


def maximal_independent(adj):
    """Bron-Kerbosch on the complement; choose a pivot with few branches."""
    full = (1 << len(adj)) - 1
    blocked = [a | (1 << i) for i, a in enumerate(adj)]

    def visit(chosen, possible, excluded):
        if not possible:
            if not excluded:
                yield chosen
            return
        pivot = min(bits(possible | excluded), key=lambda i: (blocked[i] & possible).bit_count())
        branches = possible & blocked[pivot]
        while branches:
            bit = branches & -branches
            branches ^= bit
            keep = ~blocked[bit.bit_length()-1]
            yield from visit(chosen | bit, possible & keep, excluded & keep)
            possible ^= bit
            excluded |= bit

    yield from visit(0, full, 0)


def check(m, balanced=False, compress=False):
    assert m >= 3 and m % 2
    strings = [s for s in range(1 << m) if not s.bit_count() % 2]
    size = len(strings)
    divisor = gcd(m, size-1)
    a, b = m // divisor, (size-1) // divisor
    weights = [b]*m
    if balanced:
        a = 1
        low, extra = divmod(size-1, m)
        weights = [low + int(i < extra) for i in range(m)]
    labels = [j for j, w in enumerate([a]*size + [w for w in weights for _ in range(2)])
              for _ in range(w)]
    n = len(labels)
    q = size + 2*m
    blocks = [sum(1 << i for i, label in enumerate(labels) if label == j) for j in range(q)]
    adj = [0]*n

    def join(j, k):
        for i in bits(blocks[j]):
            adj[i] |= blocks[k]
        for i in bits(blocks[k]):
            adj[i] |= blocks[j]

    for i in range(m):
        join(size+2*i, size+2*i+1)
        for j, s in enumerate(strings):
            join(j, size+2*i+1-((s >> i) & 1))
    assert all(not adj[u] & adj[v] for u, v in combinations(range(n), 2) if adj[u] >> v & 1)
    if compress:
        # Every maximal set takes either a whole independent twin block or none.
        quotient = []
        for block in blocks:
            neighbours = {adj[i] for i in bits(block)}
            assert len(neighbours) == 1
            row = neighbours.pop()
            assert not row & block
            mask = sum(1 << j for j, other in enumerate(blocks) if row & other)
            assert row == sum(blocks[j] for j in bits(mask))
            quotient.append(mask)
        maximal = [sum(blocks[j] for j in bits(t)) for t in maximal_independent(quotient)]
    else:
        maximal = list(maximal_independent(adj))
    assert len(set(maximal)) == len(maximal)
    h = max(map(int.bit_count, maximal))
    largest = {t for t in maximal if t.bit_count() == h}
    # A transversal extends to a maximal independent transversal. Check all
    # such extensions, then test necessity of each block in each extension.
    hits = {t for t in maximal if all(t & s for s in largest)}
    assert hits == largest and h == a*size
    if balanced:
        assert n == 3*size-2 and sum(weights) == size-1
    full = (1 << q)-1
    rejected = [(1 << size)-1] + [
        (1 << j) | sum(1 << (size+2*i+((s >> i) & 1)) for i in range(m))
        for j, s in enumerate(strings)]
    assert largest == {sum(blocks[j] for j in bits(r)) for r in rejected}
    cores = 0
    for r in rejected:
        t = sum(blocks[j] for j in bits(r))
        for j in bits(r):
            assert any(s & t == blocks[j] for s in largest)
            assert len({adj[i] for i in bits(blocks[j])}) == 1
        cores += prod(blocks[j].bit_count() for j in bits(r))
        # One representative per block has the same neighbours as any choice.
        outside = 0
        for j in bits(r):
            outside |= adj[bits(blocks[j])[0]]
        assert outside == ((1 << n)-1) ^ t
    rows = [full ^ r for r in rejected]
    cols = transpose(rows, q)
    assert len(set(rows)) == size+1 and len(cols) == q
    assert overlap(rows) and overlap(cols) and (1 << len(rows))-1 not in cols
    assert all(r & t for r, t in combinations(rejected, 2))  # transpose has no permitted edge
    if m == 3:
        _, _, _, small_cores, _, _ = inspect(adj)
        assert len(small_cores) == cores
        assert verify_words(rows, (labels, adj, h, small_cores)) == 30
    lower = (size + 2*m-1) // (2*m)
    print(f'm={m}: {n} sites, h={h}, {len(maximal)} maximal, {len(largest)} maximum, '
          f'{cores} cores, {len(rows)} x {q}, {lower} <= mu <= {max(weights)}')


if __name__ == '__main__':
    for length in (3, 5, 7):
        check(length)
