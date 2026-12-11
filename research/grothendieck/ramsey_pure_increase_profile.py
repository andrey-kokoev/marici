"""Extend ledger 4386 from one increase to r consecutive increases.
A maximum set at the end must include every new label and one old maximum set.
For each old maximum M the allowed old supports form F_M; the event is F_M^r.
The new labels have no positive pairs between them. Intersect before taking powers.
"""
from collections import Counter
from itertools import combinations
from ramsey_singleton_destination_gate import collect, independent


def profile(g):
    rows = independent(g)
    a = max(map(int.bit_count, rows))
    families = [frozenset(s for s in rows if not s & m) for m in rows if m.bit_count() == a]
    coeff = Counter()
    for k in range(1, len(families)+1):
        for fs in combinations(families,k):
            coeff[len(frozenset.intersection(*fs))] += (-1)**(k-1)
    return {j:c for j,c in sorted(coeff.items()) if c}


if __name__ == '__main__':
    groups,_ = collect()
    known = {}
    for count in (256,260):
        for g,(source,_,_) in groups[count].items():
            c = profile(g)
            assert known.setdefault(source,c) == c
            D = [sum(v*j**r for j,v in c.items()) for r in (1,2,3)]
            assert D[:2] == [55, {'A':2213, 'B':2141}[source]]
            print(count,source,c,D)
