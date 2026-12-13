"""Run with uv run --with python-sat python check_anchor_faces_22.py."""
from collections import Counter
from copy import copy
from itertools import combinations
from check_signature_22 import Inventory
from check_color_masks_22 import ColorMasks
from functools import reduce
from operator import and_
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2


def audit():
    inv = Inventory()
    p = inv.p
    def domain(labels):
        f = sum(1<<p.old.index(i) for i in labels)
        counts = Counter(x&~f for x in inv.masks)
        return f,{x for x in inv.masks if counts[x&~f]==16}
    _,A = domain((7,13,22,24))
    f,B = domain((13,16,22,24))
    vs = sorted({x&~f for x in B})
    faces = [[] for x in vs]
    index = {x:i for i,x in enumerate(vs)}
    for y in sorted(B):
        faces[index[y&~f]].append(y)
    H = {index[x&~f] for x in inv.host.values() if x in B}
    assert len(H)==2
    reduced = copy(inv)
    keep = [sum(1<<i for i,t in enumerate(ts) if not t&f) for ts in p.triangles]
    reduced.masks = {x:tuple(a&b for a,b in zip(inv.masks[x],keep)) for x in vs}
    proj = ColorMasks(reduced)
    proj.old &= ~f
    full = ColorMasks(inv)
    graph = [sum(1<<j for j,y in enumerate(vs) if reduced.pair(x,y)) for x in vs]
    assert not any(g>>i&1 for i,g in enumerate(graph))
    def lift(q,groups,chosen=()):
        if not q:
            return chosen
        for y in groups[q[0]]:
            if all(inv.pair(y,x) for x in chosen) and (len(chosen)<2 or full.legal(chosen+(y,))):
                if result:=lift(q[1:],groups,chosen+(y,)):
                    return result
    def search(k,groups):
        def traverse(q,pool):
            if len(q)==k:
                yield q
                return
            while pool.bit_count()+len(q)>=k:
                b = pool&-pool
                pool ^= b
                i = b.bit_length()-1
                nxt = pool&graph[i]
                if nxt.bit_count()+len(q)+1<k:
                    continue
                trial = q+(i,)
                if len(trial)<3 or proj.legal([vs[j] for j in trial]):
                    yield from traverse(trial,nxt)
        return traverse((),sum(1<<i for i,x in enumerate(groups) if x))
    common = [sorted(A.intersection(ys)) for ys in faces]
    projected = list(search(5,common))
    assert len(projected)==375 and not any(lift(q,common) for q in projected)
    witness = (102758,1148472,257208,3246187)
    assert all(y in A&B for y in witness) and full.legal(witness)
    print('Intersection',len(A&B),'capacity 4')
    forbidden = set()
    for i in range(len(vs)):
        if i not in H and lift(tuple(H)+(i,),faces):
            forbidden.add(i)
    print('forbidden',len(forbidden),flush=True)
    groups = [ys if i not in forbidden else [] for i,ys in enumerate(faces)]
    triples = list(search(3,groups))
    print('projected',len(triples),Counter(len(H.intersection(t)) for t in triples),flush=True)
    pairs = {tuple(sorted(set(t)-H)) for t in triples if H.intersection(t) and lift(t,groups)}
    print('pairs',len(pairs),flush=True)
    remaining = [t for t in triples if not H.intersection(t) and not any(q in pairs for q in combinations(t,2))]
    print('remaining',len(remaining),flush=True)
    w = WCNF()
    for i in range(len(vs)):
        if i in forbidden:
            w.append([-i-1])
        elif i in H:
            w.append([i+1])
        else:
            w.append([i+1],weight=1)
    for q in pairs:
        w.append([-i-1 for i in q])
    with RC2(w,adapt=True) as solver:
        while True:
            chosen = {i-1 for i in solver.compute() if 0<i<=len(vs)}
            print('upper',len(chosen),flush=True)
            bad = [q for q in remaining if chosen.issuperset(q) and lift(q,groups)]
            if not bad:
                break
            for q in bad:
                solver.add_clause([-i-1 for i in q])
        solver.add_clause([-i-1 for i in chosen])
        alt = solver.compute()
        print('next upper',sum(0<i<=len(vs) for i in alt))
    rows = {x for i in chosen for x in groups[i]}
    assert len(chosen)==103 and sum(0<i<=len(vs) for i in alt)<103
    assert not any(chosen.issuperset(t) for t in triples)
    def bit(i):
        return 1<<p.old.index(i)
    assert rows=={x for x in B if x&bit(23) and (x&bit(0) or x&bit(3) and x&bit(4))}
    blocks = []
    for z in (0,1):
        part = {x for x in rows if bool(x&bit(0))==z}
        masks = [reduce(and_,(inv.masks[x][k] for x in part)) for k in (0,1)]
        candidates = []
        for n in p.triangles[0]:
            if any(x&n for x in part):
                continue
            for y in p.triangles[1]:
                if all(x&y==y for x in part):
                    big = {x for x in inv.masks if not x&n and x&y==y}
                    candidates.append((len(big),n,y,big))
        size,n,y,big = max(candidates)
        assert all(masks) and part<=big
        print('block',len(part),size,[[i for i in p.old if t&bit(i)] for t in (n,y)],
              'anchors',[i for i,x in inv.host.items() if x in big])
        blocks.append(big)
    assert not blocks[0]&blocks[1] and len(set.union(*blocks))==9439
    # Bound the number of whole-face deletions for capacity at most four.
    qs = list(search(5,faces))
    all_qs = qs
    removed = set()
    while qs:
        i = Counter(i for q in qs for i in q if i not in H).most_common(1)[0][0]
        removed.add(i)
        qs = [q for q in qs if i not in q]
    kept = [ys if i not in removed else [] for i,ys in enumerate(faces)]
    assert not H&removed and not next(search(5,kept),None)
    four = next(ys for q in search(4,kept) if (ys:=lift(q,kept)))
    print('removed',[vs[i] for i in sorted(removed)],'witness',four,flush=True)
    # Disjoint outside the required anchors: each full witness needs
    # a different non-anchor face deletion.
    freq = Counter(i for q in all_qs for i in q if i not in H)
    used = set()
    packing = []
    for q in sorted(all_qs,key=lambda q:sum(freq[i] for i in q)):
        if used.isdisjoint(q) and lift(q,faces):
            used.update(set(q)-H)
            packing.append(q)
    assert len(packing)==13 and len(removed)==15
    print('Minimum deletions for capacity four: 13 to 15')


if __name__=='__main__':
    audit()
