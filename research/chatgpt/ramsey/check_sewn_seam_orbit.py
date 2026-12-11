"""Classify seams with both copies and all pole edges fixed; no degree assumptions."""
from itertools import combinations, product
from collections import Counter

# Vertices are corner N,E,S,W then spoke N,E,S,W in each copy; pole last.
def known(x, y):
    if y == 16:
        return (x % 8) >= 4
    a, b = x % 8, y % 8
    d = (b-a) % 4
    if x//8 != y//8:
        return None
    if a < 4 and b < 4:
        return d in (1, 3)
    if a >= 4 and b >= 4:
        return d == 2
    return d == 0


def constraints():
    clauses = set()
    for q in combinations(range(17), 4):
        edges = list(combinations(q, 2))
        for k in (False, True):
            if any(known(x,y) not in (None,k) for x,y in edges):
                continue
            mask = sum(1 << (8*x+y-8) for x,y in edges if known(x,y) is None)
            clauses.add((mask,k))  # not all bits in mask can be k
    return clauses


def solutions(clauses):
    # Forbid blue cliques by positive clauses and red ones by negative clauses.
    def visit(pos, neg, free, reds):
        while True:
            if 0 in pos or 0 in neg:
                return
            r = b = 0
            for m in pos:
                if m & (m-1) == 0: r |= m
            for m in neg:
                if m & (m-1) == 0: b |= m
            if r & b: return
            if not (r or b): break
            pos = {m & ~b for m in pos if not m & r}
            neg = {m & ~r for m in neg if not m & b}
            reds |= r
            free &= ~(r | b)
        if not free:
            yield reds
            return
        # Branch on a literal of a shortest remaining clause (or a free bit).
        m = min(pos | neg, key=lambda v:(v.bit_count(),v), default=free)
        bit = m & -m
        yield from visit(pos | {bit}, neg, free, reds)
        yield from visit(pos, neg | {bit}, free, reds)
    yield from visit({m for m,k in clauses if not k}, {m for m,k in clauses if k}, (1<<64)-1, 0)


def supplied(i,j):
    d = (j-i)%4
    return d in (((0,3),(0,1,2)),((1,2,3),(1,2)))[i//4][j//4]


def actions():
    for sign,shift in product((1,-1),range(4)):
        yield tuple(4*(i//4)+(sign*i+shift)%4 for i in range(8))


def orbit():
    for a,b,swap in product(actions(),actions(),(False,True)):
        yield sum(1<<(8*i+j) for i,j in product(range(8),repeat=2)
                  if (supplied(b[j],a[i]) if swap else supplied(a[i],b[j])))

if __name__ == '__main__':
    cs = constraints()
    want = set(orbit())
    found = set(solutions(cs))
    print('clauses:',len(cs),'legal:',len(found),'orbit:',len(want),'outside:',len(found-want),'illegal orbit:',len(want-found))
    assert found == want
