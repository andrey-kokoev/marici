"""Detect required inherited rows before choosing any guest-guest colors."""
from itertools import combinations
from check_birth_orbit_repair import X, edge, exchange


def check():
    def fixed(i, j):
        return edge(i, j) ^ ((i,j) in {(3,5), (3,6)})
    triangles = [(sum(1 << x for x in t), fixed(*t[:2])) for t in combinations(X,3)
                 if len({fixed(*p) for p in combinations(t,2)}) == 1]
    rows = [m for m in range(1 << len(X)) if not any(m&t == (t if k else 0) for t,k in triangles)]
    edges = [[(1<<i)|(1<<j) for i,j in combinations(X,2) if fixed(i,j)==k] for k in (0,1)]
    def compatible(a,b):
        return any(not any(s&e == e for e in edges[k]) for k,s in enumerate((~(a|b),a&b)))
    assert not any(compatible(a,a) for a in rows)
    later = {a:{b for b in rows if b>a and compatible(a,b)} for a in rows}
    faces = [(a,b,c,d) for a in rows for b in later[a] for c in later[a]&later[b]
             for d in later[a]&later[b]&later[c]]
    anchors = set.intersection(*map(set,faces))
    swap = lambda m: sum(1<<exchange(x) for x in X if m & (1<<x))
    assert anchors == {302,345} and swap(302)==345
    print(len(faces), sorted(anchors))

if __name__ == '__main__':
    check()
