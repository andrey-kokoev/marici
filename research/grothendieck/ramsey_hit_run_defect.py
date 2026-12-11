"""Check the odd-run formula against an exhaustive pairing recurrence."""
from functools import cache
from itertools import product


@cache
def unmatched(hits):
    if not hits:
        return 0
    best = 1 + unmatched(hits[1:])
    for j in range(1, len(hits)):
        if hits[j] == hits[0] + 1:
            best = min(best, unmatched(hits[1:j] + hits[j+1:]))
            break  # equal copies are interchangeable
    return best


def defect(m, tail):
    runs = ''.join(map(str, tail)).split('0')
    # First support run contains 0,1 and the leading occupied tail sites.
    return m - 2 + (1 + len(runs[0])) % 2 + sum(len(r) % 2 for r in runs[1:])


if __name__ == '__main__':
    for m, tail in product((2, 3), product((0, 1), repeat=10)):
        hits = (0,) + (1,) * m + tuple(i+2 for i, b in enumerate(tail) if b)
        assert defect(m, tail) == unmatched(hits)
    print('2048 signatures: run formula agrees with exhaustive pairing')
