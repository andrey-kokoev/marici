"""Check the limit of the five-premise rule. No reference completion."""
from itertools import combinations
from check_mark_view_trace import trace


def close(initial, fours):
    known = initial.copy()
    while True:
        before = len(known)
        for six in fours:
            bits = {known[e] for e in six if e in known}
            if len(bits) != 1:
                continue
            missing = [e for e in six if e not in known]
            if not missing:
                raise ValueError(('uniform four', six))
            if len(missing) == 1:
                known[missing[0]] = not bits.pop()
        if before == len(known):
            return known


def main():
    seed = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 2))
    g, rows = trace(seed)
    peak = {e: next(iter(t.values())) for e, t in rows.items() if t}
    fours = [list(combinations(v, 2)) for v in combinations(sorted(g.live), 4)]
    assert len(peak) == 61 and close(peak, fours) == peak
    for e, expected in [(((0, 2), (1, 3)), (0, 3)), (((-1, 2), (1, 3)), (0, 1))]:
        assert e not in peak
        for value, count in zip((False, True), expected):
            start = {**peak, e: value}
            end = close(start, fours)
            assert len(end) - len(start) == count
            print(e, value, 'additional pairs:', count)


if __name__ == '__main__':
    main()
