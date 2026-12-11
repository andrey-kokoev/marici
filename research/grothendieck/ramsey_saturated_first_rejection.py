"""Count fixed-split matchable matrices by reachable column sets, not matchings."""
from collections import Counter
from csv import DictReader
from pathlib import Path


def matchable(a):
    # After i labeled rows, a state lists exactly the i-column sets that can
    # be matched to those rows. A matrix prefix belongs to just one state.
    states = {frozenset({0}): 1}
    for _ in range(a):
        following = Counter()
        for state, count in states.items():
            for row in range(1, 1 << a):
                possible = set()
                for used in state:
                    free = row & ~used
                    while free:
                        bit = free & -free
                        possible.add(used | bit)
                        free ^= bit
                if possible:
                    following[frozenset(possible)] += count
        states = following
    return states[frozenset({(1 << a) - 1})]


if __name__ == '__main__':
    with Path(__file__).with_name('ramsey_saturated_degree.csv').open(newline='') as f:
        audit = {(int(r['labels']), int(r['alpha'])): int(r['rejected']) for r in DictReader(f)}
    for a in (3, 4, 5):
        count = matchable(a)
        assert count == audit[2*a+1, a]
        print(f'a={a}: {count} rejected starts at L={2*a+1}')
