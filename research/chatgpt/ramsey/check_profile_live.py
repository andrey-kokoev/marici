"""Verify the fixed-contact certificate in profile_live.md. Standard library only."""
from itertools import combinations

# Record 246831 (zero-based) of pauli-realization-catalogues/r38_27.g6.gz.
RECORD = b'Z@?[MaGWad[_IQ?[RA??FXGDa?OCHOHcLg@A_ACWQ_C_`K`CHCI?_aDb?g_G'
SITES = tuple(i for i in range(27) if i != 4)
HIDDEN = {(3, 24), (7, 13), (10, 23)}
GATES = {(5, 20), (22, 26)}
ROW = {5, 12, 14, 20, 22, 26}
SIX = {0, 1, 2, 13, 18, 24}


def independent(sites, edges):
    """Enumerate every independent set once, by its least element."""
    yield frozenset()
    for k, i in enumerate(sites):
        tail = [j for j in sites[k + 1:] if (i, j) not in edges]
        for rest in independent(tail, edges):
            yield rest | {i}


def check():
    assert RECORD[0] == 63 + 27 and len(RECORD) == 60
    bits = ((b - 63) >> k & 1 for b in RECORD[1:] for k in reversed(range(6)))
    order = ((i, j) for j in range(27) for i in range(j))
    original = {p for p, bit in zip(order, bits) if bit and 4 not in p}
    pairs = set(combinations(SITES, 2))
    free = HIDDEN | GATES
    assert free <= pairs and original & free == HIDDEN
    fixed_n = original - free
    fixed_y = pairs - fixed_n - free

    # Worst cases for a forbidden Y eight and a forbidden N triangle.
    possible_y = list(independent(SITES, fixed_n))
    certain_y = list(independent(SITES, fixed_n | free))
    assert max(map(len, possible_y)) == 7
    assert max(map(len, independent(SITES, fixed_y))) == 2

    # Every other contact has a blocking clique of fixed contacts only.
    adj = {i: {j for j in SITES if tuple(sorted((i, j))) in fixed_n} for i in SITES}
    assert all(adj[i] & adj[j] for i, j in fixed_y)
    sixes = [q for q in certain_y if len(q) == 6]
    for i, j in fixed_n:
        common = {k for k in SITES if tuple(sorted((i, k))) in fixed_y
                  and tuple(sorted((j, k))) in fixed_y}
        assert any(q <= common for q in sixes), (i, j)
    print(f'{len(fixed_n)} fixed N, {len(fixed_y)} fixed Y, {len(free)} free pairs')

    # Necessary conditions uniform in all five bits, then sufficiency.
    sevens = [q for q in certain_y if len(q) == 7]
    candidates = {x for x in possible_y if all(x & q for q in sevens)}
    assert candidates == {frozenset(ROW), frozenset(ROW | {8})}
    assert all(ROW & q for q in possible_y if len(q) == 7)
    for x in candidates:
        assert {p for p in free if set(p) <= x} == GATES
    print(f'{len(possible_y)} possible N sets before hitting {len(sevens)} fixed Y sevens')
    print('Rows when both gates are Y:', sorted(sorted(x) for x in candidates))

    # Two sites with any of the candidate rows fail in either mutual color.
    assert 5 in ROW and SIX in sixes and SIX.isdisjoint(ROW | {8})
    print('No two-site plan; 8 live and 24 stopped assignments')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: the certificate uses assertions')
    check()
