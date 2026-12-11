"""Classify all cyclic quotients of the open doubled pentagon, without fixing order."""
from itertools import combinations


def classify():
    steps = tuple(2**i for i in range(4))
    signed = {s for d in steps for s in (d, -d)}
    q = [0]
    for d in steps:
        q.append(q[-1]+d)
    # The closing pair must be first, so m divides one of these nonzero integers.
    gaps = {abs(q[-1]-s) for s in signed}
    assert 0 not in gaps
    for m in range(5, max(gaps)+1):
        if all(g % m for g in gaps):
            continue
        D = {s % m for s in signed}
        first = lambda a,b: (a-b) % m in D
        if len({x % m for x in q}) < 5 or any(
            first(q[i],q[j]) != (j-i in (1,4)) for i,j in combinations(range(5),2)
        ):
            continue
        stable = {2*x % m for x in D} == D
        bad = next((t for t in combinations(range(m),4)
                    if len({first(a,b) for a,b in combinations(t,2)}) == 1), None)
        yield m, stable, bad


if __name__ == '__main__':
    rows = list(classify())
    print(rows)
    assert rows == [(17, True, None), (19, False, (0,3,6,9)), (23, False, (0,3,6,9))]
