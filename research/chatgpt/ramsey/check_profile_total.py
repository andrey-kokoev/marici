"""Check the balanced construction and the four-string lower-bound certificate."""
from itertools import combinations

from check_profile_parity import check


def certificate(m):
    strings = [s for s in range(1 << m) if s.bit_count() % 2 == 0]
    size = len(strings)
    # On the first three coordinates use all four even triples. Repeat
    # coordinate 0 in pairs to obtain odd length m without changing parity.
    base = [s | (sum(1 << i for i in range(3, m)) if s & 1 else 0) for s in (0, 3, 5, 6)]
    assert set(base) <= set(strings)
    assert all(sum(s >> i & 1 for s in base) == 2 for i in range(m))
    frequency = dict.fromkeys(strings, 0)
    for shift in strings:
        for t in base:
            frequency[shift ^ t] += 1
    assert max(frequency.values()) * (size // m) < size
    # For a distance-two pair, the partial class selection is disjoint
    # from precisely those two string rows' rejected sets, not the special set.
    x = (1 << size)-1
    rejected = [(1 << j) | sum(1 << (size+2*i+((s >> i) & 1)) for i in range(m))
                for j, s in enumerate(strings)]
    for j, k in combinations(range(size), 2):
        diff = strings[j] ^ strings[k]
        if diff.bit_count() != 2:
            continue
        fixed = [i for i in range(m) if not diff >> i & 1]
        matches = [t for t, s in enumerate(strings) if all((s ^ strings[j]) >> i & 1 for i in fixed)]
        assert len(matches) == 2
        selected = sum(1 << t for t in matches) | sum(
            1 << (size+2*i+1-((strings[j] >> i) & 1)) for i in fixed)
        assert selected & x and selected & ~x
        assert [t for t, r in enumerate(rejected) if not selected & r] == [j, k]
    print(f'm={m}: checked all distance-two pairs and balanced translates')


if __name__ == '__main__':
    for m in (5, 7, 9):
        certificate(m)
        check(m, balanced=True, compress=True)
