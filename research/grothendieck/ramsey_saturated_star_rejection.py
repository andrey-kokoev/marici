"""Predict saturated-root rejections on 2a+1 parent labels from star boards.
The catalogue audit is used only for comparison after prediction.
"""
from collections import Counter
from csv import DictReader
from functools import lru_cache
from math import comb
from pathlib import Path

from ramsey_saturated_first_rejection import matchable


@lru_cache(None)
def extend(state, neighbors):
    """Reachable used row sets after matching one more labeled column."""
    following = set()
    for used in state:
        available = neighbors & ~used
        while available:
            bit = available & -available
            following.add(used | bit)
            available ^= bit
    return frozenset(following)


def append_column(states, allowed):
    following = Counter()
    for state, multiplicity in states.items():
        neighbors = allowed
        while neighbors:
            new = extend(state, neighbors)
            if new:
                following[new] += multiplicity
            neighbors = (neighbors-1) & allowed
    return following


def prediction(a):
    full = (1 << a)-1
    # Summarize the boards on the i isolated columns, for each possible i.
    initial = Counter({frozenset({0}): 1})
    isolates = [initial]
    for i in range(a-1):
        isolates.append(append_column(isolates[-1], full))
    rows = []
    for k in range(1, a+1):
        i = a-k
        # Single-edge stars have no distinguished center; fix one endpoint
        # by its label to count boards, but choose the unordered edge only once.
        shapes = comb(a+1, 2) if k == 1 else (a+1)*comb(a, k)
        boards = 0
        for r in range(1, i+1):
            center = (1 << r)-1
            # Match I+c in some way; count the I board, not that matching.
            # Keep the original I state: the leaf test may use another matching.
            states = {s:n for s,n in isolates[i].items() if extend(s, center)}
            for _ in range(k):
                states = append_column(states, full ^ center)
            boards += comb(a,r)*sum(states.values())
        rows.append((k, shapes, boards, shapes*boards))
    return rows


if __name__ == '__main__':
    with Path(__file__).with_name('ramsey_saturated_degree.csv').open(newline='') as f:
        audit = {(int(r['labels']),int(r['alpha'])):int(r['rejected']) for r in DictReader(f)}
    for a in (3,4,5):
        rows = prediction(a)
        total = sum(r[-1] for r in rows)
        assert total == audit[2*a+2,a]
        assert rows[-1][2] == 0
        assert rows[-2][2] == a*((1 << (a-1))-1)*matchable(a-1)
        print(f'a={a}: (leaves, star placements, boards, contribution) = {rows}; total {total}')
