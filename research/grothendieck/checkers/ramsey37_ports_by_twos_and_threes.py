"""Seven labelled ports: distinguish pair readings, selections and moves."""
from collections import Counter, defaultdict
from itertools import combinations

A, B = {1, 2, 3}, {4, 5, 6}
V = A | B | {7}


def matchings(ports):
    if not ports:
        yield ()
        return
    u = min(ports)
    for v in sorted(ports - {u}):
        for rest in matchings(ports - {u, v}):
            yield ((u, v),) + rest


def choices(m):
    return {s for s in combinations(sorted(V), 3) if A.intersection(s) and B.intersection(s)
            and all(len(set(s).intersection(e)) == 1 for e in m)}


def insert(m, h):
    return tuple(tuple(7 if x == h else x for x in p) for p in m)


if __name__ == '__main__':
    table = Counter(); freq = Counter(); trans = defaultdict(Counter)
    for m in matchings(V - {7}):
        old = choices(m)
        for h in (7,1,2,3,4,5,6):
            new = insert(m, h); cs = choices(new)
            table[h != 7, len(cs)] += 1
            freq.update(cs)
            if h != 7:
                transported = {tuple(sorted(7 if x == h else x for x in s)) for s in old}
                assert cs <= transported
                trans[len(old)][len(cs)] += 1
    assert sum(table.values()) == 105
    print('readings by (displaced, admissible count)',table)
    print('moves per old count',dict(trans))
    print('multiplicities across readings',Counter(freq.values()),'witnesses',sum(freq.values()))
    p=choices(((1,2),(3,4),(5,6)));q=choices(((1,4),(2,5),(3,7)))
    print('8 and 5 overlap',sorted(p&q),'union',len(p|q))
