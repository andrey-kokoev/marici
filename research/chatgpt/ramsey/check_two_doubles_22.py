"""Test two double classes or one triple class at order 22.
Run with uv run --with python-sat python check_two_doubles_22.py.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from check_catalogue_bound import rejection_depth
from check_continuation import rows
from search_slot_bound import Parent, host_graph


def audit():
    p = Parent(host_graph(0), 22)
    anchors = dict(zip(p.omitted, p.anchors))
    xs = rows(p.g)
    sig = {x: tuple(sum(1 << i for i, t in enumerate(p.triangles[c]) if z & t == t)
                    for c, z in enumerate((~x, x))) for x in xs}
    def pair(x, y):
        a, b = sig[x]
        c, d = sig[y]
        return not (a & c and b & d)
    @lru_cache(maxsize=300000)
    def triple(x, y, z):
        return (pair(x,y) and pair(y,z) and pair(x,z) and
                rejection_depth(p, (x,y,z), (0,1,2)) is None)
    def fits(x, group):
        return not any(triple(x,y,z) for y,z in combinations(group, 2))
    repeats = [x for x in xs if pair(x,x)]
    assert repeats == [2349434,2611578,3928221]
    domains = {x: frozenset(j for j,a in anchors.items() if not pair(x,a)) for x in xs}
    small = [x for x in xs if x not in repeats and x not in p.anchors and len(domains[x])<=5]
    @lru_cache(maxsize=250000)
    def four(a, b, c, d):
        q = (a,b,c,d)
        return (all(triple(*t) for t in combinations(q,3)) and
                rejection_depth(p, q, (0,1,2,3)) is None)
    def test_three(abc):
        base = [anchors[i] for i in abc] + repeats
        forced = [x for x in small if domains[x].issubset(abc)]
        group = base+forced
        # Only repeatable rows need duplicate occurrences. No three of
        # these rows can coexist (including three distinct values).
        assert not any(triple(*q) for q in combinations_with_replacement(repeats,3))
        group += repeats
        if any(four(*q) for q in combinations(group,4)):
            return False
        singles = {j:[] for j in anchors if j not in abc}
        for x in small:
            free = domains[x].difference(abc)
            if len(free) != 1:
                continue
            if any(four(x,*q) for q in combinations(group,3)):
                bucket = singles[next(iter(free))]
                if any(pair(x,y) for y in bucket):
                    return False
                bucket.append(x)
        return True
    blocks = {}
    for ab in combinations(anchors, 2):
        for mask in range(8):
            group = [anchors[i] for i in ab] + [r for i,r in enumerate(repeats) if mask>>i&1]*3
            if not any(triple(*q) for q in combinations(group,3)):
                blocks[ab,mask] = group
    def viable(ab, cd, l, r):
        # Assign rows with no independent option first, then rows with one.
        reserved = set(ab+cd)
        parts = [l[:], r[:]] + [[a] for j,a in anchors.items() if j not in reserved]
        ids = {j:k for k,j in enumerate((i for i in anchors if i not in reserved),2)}
        todo = [(x,[ids[j] for j in domains[x]-reserved]) for x in small if len(domains[x]-reserved)<=1]
        while True:
            more = []
            for x, singles in todo:
                opts = [k for k in singles if all(not pair(x,y) for y in parts[k])]
                opts += [k for k in (0,1) if fits(x,parts[k])]
                if not opts:
                    return False
                if len(opts)==1:
                    parts[opts[0]].append(x)
                else:
                    more.append((x,singles))
            if len(more)==len(todo):
                return True
            todo = more
    tested = 0
    kept = []
    for (ab,m), l in blocks.items():
        for cd in combinations(anchors,2):
            if ab >= cd or set(ab)&set(cd) or (cd,7-m) not in blocks:
                continue
            tested += 1
            if viable(ab,cd,l,blocks[cd,7-m]):
                kept.append((ab,cd,m))
    print('two doubles: initial', tested, 'remaining', len(kept), kept[:10], flush=True)
    triples = [abc for abc in combinations(anchors,3) if test_three(abc)]
    print('one triple: remaining', len(triples), triples[:10])


if __name__ == '__main__':
    audit()
