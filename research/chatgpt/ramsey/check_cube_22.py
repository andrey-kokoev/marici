"""Run with uv run --with python-sat python check_cube_22.py."""
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import and_
from check_signature_22 import Inventory
from check_continuation import groups


def exchange(cubes,bases,f,labels,graph):
    # Strip the four common directions. At a specified background each
    # remaining direction set defines at most one cube through that point.
    facets = [(x,frozenset(labels(g&~f)),g) for x,g in cubes]
    def violation(family):
        for a in sorted(family,key=sorted):
            for b in sorted(family,key=sorted):
                for u in sorted(a-b):
                    if not any((a-{u})|{v} in family for v in b-a):
                        return sorted(a),sorted(b),u
    def check(family):
        return violation(family) is None
    directions = {a for x,a,g in facets}
    maximal = {a for a in directions if not any(a<b for b in directions)}
    assert len(directions)==38 and not check(maximal)
    fours = list(groups(graph,4))
    def components(family):
        rest = set(family)
        sizes = []
        while rest:
            seen = {rest.pop()}
            while extra := {a for a in rest if any(len(a-b)==len(b-a)==1 for b in seen)}:
                rest -= extra
                seen |= extra
            sizes.append(len(seen))
        return sorted(sizes)
    swaps = Counter()
    for (x,a,g),(y,b,h) in combinations(facets,2):
        if not (x^y)&~(g|h) and len(a-b)==len(b-a)==1:
            swaps[tuple(sorted(a^b))]+=1
    print('intersecting exchanges',sum(swaps.values()),swaps)
    print('maximal directions',Counter(map(len,maximal)),violation(maximal))
    for size in (2,3):
        fam = {a for a in directions if len(a)==size}
        print('layer',size,len(fam),violation(fam),'components',components(fam))
    types = Counter()
    disconnected = []
    stalled = []
    triples = []
    rings = {}
    for z in sorted(bases):
        local = {a for x,a,g in facets if z&~g==x}
        assert not any(a<b for a in local for b in local)
        ground = sorted(set.union(set(),*local))
        missing = []
        for k in range(2,5):
            for q in combinations(ground,k):
                if not any(set(q)<=a for a in local) and not any(b<=set(q) for b in missing):
                    missing.append(set(q))
        typ = (check(local),tuple(sorted(map(len,local))),tuple(sorted(map(len,missing))))
        types[typ]+=1
        rings[z] = frozenset(local)
        # Freeing every wrong-color entry of an old four-clique permits
        # a forbidden fifth vertex. Keep only minimal such direction sets.
        blocks = {frozenset(labels(q & ~f & (~z if c else z))) for c,q in fours}
        minimal = {a for a in blocks if not any(b<a for b in blocks)}
        assert all(minimal) and {a for a in minimal if len(a)>1}==set(map(frozenset,missing))
        assert set(ground)==set(labels(~f))-{next(iter(a)) for a in minimal if len(a)==1}
        if any(len(a)>2 for a in missing):
            triples.append(z)
        if z in (249400,1146982,1147512):
            print('local',z,sorted(map(sorted,local)),violation(local),missing)
        # Can we always take a step toward a specified target, if we
        # choose which element to remove rather than prescribe it?
        for a in local:
            for b in local:
                if a!=b and len(a)==len(b) and not any((a-{u})|{v} in local for u in a-b for v in b-a):
                    stalled.append((z,sorted(a),sorted(b)))
        for size in set(map(len,local)):
            if len(components({a for a in local if len(a)==size}))>1:
                disconnected.append((z,size))
    totals = Counter()
    for (passed,sizes,blocks),n in types.items():
        totals[passed,len(set(sizes))==1]+=n
    assert totals=={(True,True):83,(False,False):17,(False,True):8}
    assert triples==[1147512] and sum(swaps.values())==43
    assert not disconnected and not stalled and swaps[4,16]==12
    print('exchange and equal size',totals,'disconnected layers',disconnected,'stalled',stalled)
    return rings


def ring_contacts(rings,faces,inv):
    # Coefficients of the reduced Hilbert polynomial. The four common
    # generators supply a separate factor (1+t)^4.
    grades = {}
    for z,family in rings.items():
        grades[z] = tuple(len({q for a in family for q in combinations(sorted(a),k)})
                          for k in range(4))
        assert 16*sum(grades[z]) == len({r for w in faces if rings[w]&family
                                            for r in faces[w]})
    print('grades',sorted(Counter(grades.values()).items()))
    print('labeled families',len(set(rings.values())))
    counts = Counter()
    profiles = {}
    labeled = {}
    stars = Counter()
    for x,y in combinations(sorted(faces),2):
        n = sum(inv.pair(a,b) for a in faces[x] for b in faces[y])
        status = 'none' if not n else 'all' if n==256 else 'mixed'
        counts[status]+=1
        labeled.setdefault(frozenset((rings[x],rings[y])),{}).setdefault(status,(x,y,n))
        key = tuple(sorted((grades[x],grades[y])))
        profiles.setdefault(key,{}).setdefault(status,(x,y,n))
    print('contacts',counts,'ambiguous grades',sum(len(d)>1 for d in profiles.values()),len(profiles))
    for key,d in profiles.items():
        if len(d)==3:
            print('grade example',key,d)
            break
    print('ambiguous labeled',sum(len(d)>1 for d in labeled.values()),len(labeled))
    assert rings[102502]==rings[103526]
    example = labeled[frozenset((rings[102502],rings[1152568]))]
    print('labeled example',example)
    assert example=={'mixed':(102502,1152568,192),'none':(103526,1152568,0)}
    for z,family in rings.items():
        xs = [r for w in faces if rings[w]&family for r in faces[w]]
        stars[any(inv.pair(a,b) for a,b in combinations(xs,2))]+=1
    print('stars with contact',stars)
    assert counts=={'mixed':2462,'none':2432,'all':884}
    return grades


def audit():
    inv = Inventory()
    p = inv.p
    def mask(*vs):
        return sum(1<<p.old.index(v) for v in vs)
    def labels(q):
        return tuple(v for j,v in enumerate(p.old) if q>>j&1)
    def vertices(x,f):
        s = f
        while True:
            yield x|s
            if not s:
                break
            s = (s-1)&f
    axes = (7,13,22,24)
    f = mask(*axes)
    root = 249400
    print('Y edges',[(a,b) for a,b in combinations(axes,2) if p.old.index(b) in p.g[p.old.index(a)]])
    legal = set(inv.masks)
    bases = {x for x in legal if not x&f and all(y in legal for y in vertices(x,f))}
    assert root in bases
    def maximal(pool,free,start):
        # Each new free bit joins two complete parallel faces. Check all
        # directions for maximality, but grow in increasing order only.
        rest = pool.copy()
        for j in range(len(p.old)):
            bit = 1<<j
            if free&bit:
                continue
            adj = {x for x in pool if x^bit in pool}
            rest -= adj
            if j>=start and adj:
                yield from maximal({x for x in adj if not x&bit},free|bit,j+1)
        for x in rest:
            yield x,free
    cubes = list(maximal(bases,f,0))
    assert len(bases)==108 and Counter(g.bit_count() for x,g in cubes)=={7:23,6:15}
    assert {y for x,g in cubes for y in vertices(x,g&~f)}==bases
    assert all(not all(y in legal for y in vertices(x&~bit,g|bit))
               for x,g in cubes for bit in map(mask,p.old) if not bit&g)
    print('bases',len(bases),'maximal',len(cubes),Counter(g.bit_count() for x,g in cubes))
    print('through root',[(x,labels(g)) for x,g in cubes if root&~g==x])
    rings = exchange(cubes,bases,f,labels,p.g)
    def shared(xs):
        return tuple(reduce(and_,(inv.masks[x][b] for x in xs)) for b in (0,1))
    def anchors(xs):
        return tuple(a for a,y in inv.host.items() if all(not inv.pair(x,y) for x in xs))
    def fits(xs):
        return tuple(a for a in anchors(xs) if all(not inv.pair(x,y) for x in xs for y in inv.groups[a,]))
    print('shared colors',Counter(tuple(map(bool,shared(list(vertices(x,g))))) for x,g in cubes))
    print('common anchor counts',Counter(len(anchors(list(vertices(x,g)))) for x,g in cubes))
    for x,g in [(root,f)]+[(x,g) for x,g in cubes if root&~g==x]:
        xs = list(vertices(x,g))
        print('cube',x,labels(g),'common anchors',anchors(xs),'fits',fits(xs))
        n,y = shared(xs)
        print('triangles',[[labels(t) for j,t in enumerate(p.triangles[c]) if z>>j&1] for c,z in enumerate((n,y))])
    combined = {y for x,g in cubes if root&~g==x for y in vertices(x,g)}
    assert len(combined)==192 and 15 in fits(combined)
    group = combined.union(inv.groups[15,])
    assert all(not inv.pair(x,y) for x in group for y in group)
    print('anchor 15 class size',len(group))
    def swap(x):
        a,b = mask(7),mask(22)
        return x^(a|b) if bool(x&a)!=bool(x&b) else x
    print('swap losses',sum(swap(x) not in legal for x in legal))
    faces = {x:list(vertices(x,f)) for x in bases}
    grades = ring_contacts(rings,faces,inv)
    masks = {x:shared(xs) for x,xs in faces.items()}
    print('union common',tuple(reduce(and_,(m[b] for m in masks.values())).bit_count() for b in (0,1)))
    print('options',Counter(fits(xs) for xs in faces.values()))
    for a in inv.host:
        group = [x for x,xs in faces.items() if a in fits(xs)]
        if group:
            print('anchor',a,len(group),'conflicts',sum(not all(masks[x][c]&masks[y][c] for c in (0,1)) for x,y in combinations(group,2)))
    print('maximal fits',Counter(fits(list(vertices(x,g))) for x,g in cubes))
    print('swap witness',min(x for x in legal if swap(x) not in legal))
    print('unassigned individual rows',sum(not fits([y]) for xs in faces.values() for y in xs))
    from check_catalogue_bound import cliques
    vs = sorted(bases)
    def compatible(x,y):
        return not all(masks[x][c]&masks[y][c] for c in (0,1))
    graph = [sum(1<<j for j,y in enumerate(vs) if compatible(x,y)) for x in vs]
    from check_color_masks_22 import ColorMasks
    tester = ColorMasks(inv)
    def extend(q,chosen):
        if not q:
            return chosen
        for y in faces[vs[q[0]]]:
            new = chosen+[y]
            if chosen and not tester.legal(new):
                continue
            result = extend(q[1:],new)
            if result:
                return result
    all_bits = (1<<len(vs))-1
    assert next(cliques(graph,all_bits,7),None) is None
    # Delete the four free sites. A full extension restricts to one on
    # these 18 old sites. The fixed triangle masks are exactly the ones
    # common to the 16 rows of each face.
    from copy import copy
    projected = copy(inv)
    projected.masks = masks
    reduced = ColorMasks(projected)
    reduced.old &= ~f
    for x in (102502,103526):
        print('fixed shared',x,[[labels(t) for i,t in enumerate(p.triangles[c])
                                 if masks[x][c]&masks[1152568][c]&(1<<i)] for c in (0,1)])
    local_caps = Counter()
    by_grade = {}
    by_ring = {}
    for z,family in rings.items():
        pool = sum(1<<i for i,w in enumerate(vs) if rings[w]&family)
        for k in range(min(6,len(family)),1,-1):
            if any(reduced.legal([vs[i] for i in q]) and extend(q,[])
                   for q in cliques(graph,pool,k)):
                break
        else:
            k = 1
        local_caps[k]+=1
        by_grade.setdefault(grades[z],{}).setdefault(k,z)
        by_ring.setdefault(family,{}).setdefault(k,z)
        if z==1147512:
            print('special star',k)
    assert local_caps=={1:89,2:19}
    print('star capacities',local_caps,'ambiguous grades',[(a,b) for a,b in by_grade.items() if len(b)>1])
    print('ambiguous local rings',sum(len(v)>1 for v in by_ring.values()))
    special = vs.index(1147512)
    print('special neighbors',graph[special].bit_count())
    for k in (5,4,3,2):
        for q in cliques(graph,graph[special],k-1):
            trial = (special,)+q
            if reduced.legal([vs[i] for i in trial]) and (result:=extend(trial,[])):
                assert k==4 and tester.legal(result)
                print('special witness',result)
                break
        else:
            print('special excluded',k)
            continue
        break
    for k in (6,5,4):
        for j,q in enumerate(cliques(graph,all_bits,k)):
            if not reduced.legal([vs[i] for i in q]):
                continue
            witness = extend(q,[])
            if witness:
                assert k==5 and tester.legal(witness)
                print('capacity',k,witness,'prior cliques',j)
                print('witness grades',[(y&~f,grades[y&~f]) for y in witness])
                return
        print('excluded',k,'cliques',j+1)
    raise AssertionError('expected a five-row witness')


if __name__=='__main__':
    audit()
