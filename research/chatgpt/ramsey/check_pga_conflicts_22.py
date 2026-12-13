"""Test three proposed descriptions of minimal assignment conflicts.
Run with uv run --with python-sat python check_pga_conflicts_22.py.
"""
from collections import Counter, defaultdict
from itertools import combinations
from check_signature_22 import Inventory
from check_catalogue_bound import cliques, rejection_depth


def audit():
    inv = Inventory()
    sig = {x:k for k,g in inv.groups.items() for x in g if 1<=len(k)<=2}
    active = sorted({z for _,x,y in inv.conflicts() for z in (x,y)})
    assert len(active)==38
    directions = {}
    for a in (31,36,38):
        side = [x for x in active if sig[x]==(a,)]
        for x in side:
            directions[x] = (a, int(inv.pair(side[0],x)))
        assert all(inv.pair(x,y)==(directions[x]!=directions[y]) for x,y in combinations(side,2))
    # Mixed grades in the exterior algebra of a 3-dimensional space.
    # One side uses e_i, the other its complementary bivector. Bit sets
    # specify basis blades; only the support of the top grade matters.
    blades = {}
    for x,(a,side) in directions.items():
        bit = 1 << (31,36,38).index(a)
        blades[x] = 7 ^ bit if side else bit
    predicted = {(x,y) for x,y in combinations(active,2)
                 if not blades[x]&blades[y] and blades[x]|blades[y]==7}
    assert predicted == {(x,y) for _,x,y in inv.conflicts()}
    print('vector-bivector top-grade contacts',len(predicted))
    def contact(x,y):
        n,t = inv.masks[x]
        m,u = inv.masks[y]
        return (not (n&m)) + 2*(not (t&u))
    profiles = {x:tuple(contact(x,y) for y in active) for x in sig}
    triples = set()
    for a,b in combinations(sorted(inv.host),2):
        xs = inv.groups[a,]+inv.groups[b,]+inv.groups.get((a,b),[])
        graph = [sum(1<<j for j,y in enumerate(xs) if inv.pair(x,y)) for x in xs]
        for q in cliques(graph,(1<<len(xs))-1,3):
            t = tuple(sorted(xs[i] for i in q))
            if all(len(set(sig[x]+sig[y]))==2 for x,y in combinations(t,2)):
                triples.add(t)
    assert len(triples)==5942
    print('number of active rows per triple',Counter(sum(x in directions for x in t) for t in triples))
    print('distinct rows',len({x for t in triples for x in t}))
    print('edge options and simultaneous legality', Counter((tuple(sorted(contact(x,y) for x,y in combinations(t,2))),rejection_depth(inv.p,t,(0,1,2)) is None) for t in triples))
    x,w,y,z = 93314,93330,107256,2136632
    assert sig[x]==sig[w]==(14,) and sig[y]==(14,36) and sig[z]==(36,)
    assert profiles[x]==profiles[w] and (x,y,z) in triples and (w,y,z) not in triples
    assert x^w==1<<inv.p.old.index(4)
    shared = inv.masks[w][1] & inv.masks[y][1]
    assert shared.bit_count()==1 and not inv.masks[x][1]&inv.masks[y][1]
    t = inv.p.triangles[1][shared.bit_length()-1]
    print('new Y triangle',tuple(v for j,v in enumerate(inv.p.old) if t>>j&1))
    # Replace one row, preserving its signature. The other two rows stay fixed.
    contexts = defaultdict(set)
    for t in triples:
        for x in t:
            contexts[x].add(tuple(y for y in t if y!=x))
    for name,feature in [('sign',directions.get),('profile',profiles.get)]:
        groups = defaultdict(list)
        for x,k in sig.items():
            groups[k,feature(x)].append(x)
        ambiguous = set()
        examples = []
        for g in groups.values():
            common = set.intersection(*(contexts[x] for x in g))
            for x in g:
                for yz in sorted(contexts[x]-common):
                    w = next((v for v in g if v not in yz and yz not in contexts[v]),None)
                    if w is not None:
                        ambiguous.add(tuple(sorted((x,*yz))))
                        examples.append((sig[x],x,w,yz))
        print(name,'ambiguous positive triples',len(ambiguous),'example',min(examples,default=None))
    # Triangular minor of the row vs. context incidence matrix. Choose a
    # column with a single remaining nonzero and remove that row.
    def minor(xs):
        columns = defaultdict(set)
        for x in xs:
            for yz in contexts[x]:
                columns[yz].add(x)
        result = []
        while columns:
            yz = min(columns,key=lambda k:(len(columns[k]),k))
            x = min(columns[yz])
            result.append((x,yz))
            for w in list(columns[yz]):
                for uv in contexts[w]:
                    if uv in columns:
                        columns[uv].discard(w)
                        if not columns[uv]:
                            del columns[uv]
        assert all(yz not in contexts[w] for i,(_,yz) in enumerate(result) for w,_ in result[i+1:])
        return result
    all_rows = minor(sorted(sig))
    local = max((minor(g) for k,g in inv.groups.items() if 1<=len(k)<=2), key=len)
    print('global minor',len(all_rows),'largest found within one signature',len(local),local[:10])
    assert len(local)>=9
    assert all(sig[x]==(36,) and all(x not in yz for _,yz in local) for x,_ in local)
    print('local incidence')
    for x,_ in local:
        print(x, ''.join(str(int(yz in contexts[x])) for _,yz in local))


if __name__=='__main__':
    audit()
