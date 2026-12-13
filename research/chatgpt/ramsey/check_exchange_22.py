"""Run with uv run --with python-sat python check_exchange_22.py."""
from collections import Counter
from copy import copy
from itertools import combinations
from check_signature_22 import Inventory
from check_color_masks_22 import ColorMasks


def projected_sixes(inv, f, vs):
    reduced = copy(inv)
    keep = [sum(1<<i for i,t in enumerate(ts) if not t&f) for ts in inv.p.triangles]
    reduced.masks = {x:tuple(a&b for a,b in zip(inv.masks[x],keep)) for x in vs}
    test = ColorMasks(reduced)
    test.old &= ~f
    graph = [sum(1<<j for j,y in enumerate(vs) if reduced.pair(x,y)) for x in vs]
    assert not any(g>>i&1 for i,g in enumerate(graph))

    def search(xs,pool):
        if len(xs)==6:
            yield xs
            return
        while len(xs)+pool.bit_count()>=6:
            low = pool&-pool
            pool ^= low
            i = low.bit_length()-1
            nxt = pool&graph[i]
            if len(xs)+1+nxt.bit_count()<6:
                continue
            trial = xs+(vs[i],)
            if len(trial)<3 or test.legal(trial):
                yield from search(trial,nxt)
    yield from search((),(1<<len(vs))-1)


def audit():
    inv = Inventory()
    p = inv.p
    full = ColorMasks(inv)
    def bit(i):
        return 1<<p.old.index(i)
    common = bit(13)|bit(22)|bit(24)
    a,b = common|bit(7),common|bit(16)
    def domain(f):
        counts = Counter(x&~f for x in inv.masks)
        return {x for x in inv.masks if counts[x&~f]==16}
    A,B = domain(a),domain(b)
    faces = {}
    for y in sorted(B):
        faces.setdefault(y&~b,[]).append(y)
    assert (len(A),len(B),len(A&B))==(1728,3424,920)
    overlap = {x:[y for y in ys if y in A] for x,ys in faces.items()}
    assert Counter(map(len,overlap.values()))=={0:145,8:23,16:46}
    sixes = list(projected_sixes(inv,b,sorted(faces)))
    assert len(sixes)==2203
    # Every six uses one of two faces. Both faces lie outside A.
    cut = {364646,493906}
    assert all(not overlap[x] for x in cut)
    counts = Counter(len(cut.intersection(xs)) for xs in sixes)
    assert counts=={1:1945,2:258}
    print('Projected sixes by number of cut faces',counts)

    # Three full witnesses suffice to rule out any single-face cut.
    witnesses = [(102758,3797102,1148472,257208,3246187,493906),
                 (49912,232504,372838,3788910,3254347,500082),
                 (33528,364646,2605426,1248818,1827896,1149003)]
    for ys in witnesses:
        assert B.issuperset(ys) and full.legal(ys)
    assert not set.intersection(*[{y&~b for y in ys} for ys in witnesses])
    remaining = [y for y in witnesses[0] if y&~b not in cut]
    assert len(remaining)==5 and full.legal(remaining)

    # Test if five rows in the intersection can join one outside row.
    # The mandatory cut already uses the one outside row.
    def lift(xs,chosen=()):
        if not xs:
            return True
        x = xs[0]
        for y in (faces[x] if x in cut else overlap[x]):
            if (not chosen or full.legal(chosen+(y,))) and lift(xs[1:],chosen+(y,)):
                return True
        return False
    candidates = [xs for xs in sixes if sum(not overlap[x] for x in xs)==1]
    assert len(candidates)==10 and not any(lift(xs) for xs in candidates)
    assert len(set(witnesses[0])-A)==2
    print('Minimum number of rows outside the intersection: 2')

    # A fixed Y triangle adjacent to 7 prevents free variation at 7.
    blockers = {}
    for q in combinations([i for i in p.old if not bit(i)&b and i!=7],3):
        if not all(p.old.index(i) in p.g[p.old.index(j)] for i,j in combinations(q+(7,),2)):
            continue
        m = sum(bit(i) for i in q)
        blocked = {x for x in faces if x&m==m}
        if all(blocked.intersection(xs) for xs in sixes):
            assert all(not x&bit(7) and not overlap[x] for x in blocked)
            blockers[q] = len(blocked)
    assert blockers=={(1,4,8):12,(1,4,18):81,(1,4,21):18}
    print('Universal Y triangles and blocked face counts',blockers)
    # The second cut face need not force 7 directly: A also frees 13.
    assert all(p.old.index(i) in p.g[p.old.index(j)] for i,j in combinations((2,7,13,21),2))
    assert 364646 & (bit(2)|bit(21)) == bit(2)|bit(21)


if __name__=='__main__':
    audit()
