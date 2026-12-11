"""Refine the two 136-placement occurrences by i(G); test unnamed singleton moves."""
from collections import Counter, defaultdict
from itertools import product

from ramsey_weighted_destination_gate import PARENTS, canonical, extend, independent, minimal


def graph_code(g, parts=None):
    """Exact shape with optional ordered color classes; refine and individualize ties."""
    def visit(parts):
        while True:
            masks = [sum(1 << v for v in part) for part in parts]
            refined = []
            for part in parts:
                cells = defaultdict(list)
                for v in part:
                    cells[tuple((g[v] & mask).bit_count() for mask in masks)].append(v)
                refined.extend(cells[k] for k in sorted(cells))
            if len(refined) == len(parts):
                break
            parts = refined
        for i, part in enumerate(parts):
            if len(part) > 1:
                return min(visit(parts[:i] + [[v], [u for u in part if u != v]] + parts[i+1:]) for v in part)
        order = [p[0] for p in parts]
        return tuple(sum(1 << j for j,u in enumerate(order) if g[v] >> u & 1) for v in order)
    return visit(parts if parts is not None else [list(range(len(g)))])


def collect():
    groups = defaultdict(dict)
    occurrences = Counter()
    shared_type = []
    for name,g,(x,y,s) in zip('AB', PARENTS, [(28,20,9),(69,68,17)]):
        I = independent(g)
        D = 255 ^ (x | y)
        sig = minimal(t & D for t in I if t.bit_count() == 4 or (t.bit_count() == 3 and not t & s))
        shared_type.append((canonical(g,D,sig,()),s.bit_count()))
        for arms in product([t for t in I if not t & ~D], repeat=3):
            if not all(sum(bool(t & z) for t in arms) >= 2 for z in sig):
                continue
            h = extend(g,s)
            for t in arms:
                h = extend(h,t)
            L = independent(h)
            count = len(L)
            occurrences[name,count] += 1
            shape = graph_code(h)
            if shape in groups[count]:
                continue  # Singleton histograms are invariant under graph isomorphism.
            alpha = max(map(int.bit_count,L))
            hist = Counter()
            for v in range(len(h)):
                missed = [t for t in L if not t & (1 << v)]
                dest = (int(any(t.bit_count() == alpha for t in missed)), count + len(missed))
                raw = independent(extend(h,1 << v))
                assert dest == (max(map(int.bit_count,raw))-alpha,len(raw))
                hist[dest] += 1
            groups[count][shape] = (name,arms,hist)
    assert shared_type[0] == shared_type[1]
    assert [sum(n for (src,_),n in occurrences.items() if src == name) for name in 'AB'] == [136,136]
    assert [occurrences[name,202] for name in 'AB'] == [0,3]
    return groups, occurrences


def check():
    groups, occurrences = collect()
    splits=[]
    for count,shapes in sorted(groups.items()):
        profiles = {tuple(sorted(hist.items())) for _,_,hist in shapes.values()}
        if len(shapes)>1:
            print('i, A/B placements, shapes, profiles:',count,occurrences['A',count],occurrences['B',count],len(shapes),len(profiles))
        if len(profiles)>1:
            splits.append(count)
    print('bins, shapes, merged bins, split bins:',len(groups),sum(map(len,groups.values())),sum(len(s)>1 for s in groups.values()),len(splits))
    for count in splits:
        reps=list(groups[count].values())
        for a in reps:
            for b in reps:
                if a[0]!=b[0] and a[2]!=b[2]:
                    k=next(k for k in sorted(a[2]|b[2]) if a[2][k]!=b[2][k]); print('cross witness',count,a[:2],b[:2],k,a[2][k],b[2][k]);return
    if splits:
        reps=list(groups[splits[0]].values());a=reps[0];b=next(r for r in reps if r[2]!=a[2]);k=next(k for k in sorted(a[2]|b[2]) if a[2][k]!=b[2][k]);print('witness',splits[0],a[:2],b[:2],k,a[2][k],b[2][k])

if __name__ == '__main__':
    check()
