"""Exploratory witness test, not a forward constructor. Fix every seed role.
Normalize its ordered red spoke pair to (0,1) in a reference completion.
"""
from itertools import combinations
from collections import Counter


def audit():
    sites = range(17)
    squares = {i*i % 17 for i in range(1, 17)}
    def red(i, j): return (i-j) % 17 in squares
    def clique(group, color):
        return all(red(i,j) == color for i,j in combinations(group,2))
    assert not any(clique(g,k) for g in combinations(sites,4) for k in (False,True))
    roles = 'n s N S E W e w'.split()  # lowercase spokes; uppercase corners
    def seed(i,j):
        if i.isupper() != j.isupper(): return i.lower() == j.lower()
        opposite = {i.lower(), j.lower()} in ({'n','s'}, {'e','w'})
        return not opposite if i.isupper() else opposite
    def extend(m):
        if len(m) == len(roles):
            yield m; return
        role = roles[len(m)]
        for v in sites:
            if v not in m.values() and all(red(v,w) == seed(role,r) for r,w in m.items()):
                yield from extend({**m, role:v})
    seen = Counter()
    for m in extend({'n':0,'s':1}):
        fresh = [v for v in sites if v not in m.values() and not red(v,m['n'])]
        x, = (v for v in fresh if not red(v,m['S']))
        mid, = (v for v in fresh if all(not red(v,w) for w in fresh if w != v))
        z, = set(fresh)-{mid,x}
        def contacts(v): return ''.join(r for r in 'EWewS' if not red(v,m[r]))
        seen[tuple(map(contacts,(x,mid,z)))] += 1
    print('blue rim contacts, in endpoint/middle/other endpoint order:',dict(seen))
    print('normalized embeddings:',sum(seen.values()))

if __name__ == '__main__': audit()
