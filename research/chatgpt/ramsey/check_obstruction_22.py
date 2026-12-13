"""Run with uv run --with python-sat python check_obstruction_22.py."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from check_catalogue_bound import cliques
from check_color_masks_22 import ColorMasks
from check_signature_22 import Inventory


def audit():
    inv = Inventory()
    p = inv.p
    f = sum(1<<p.old.index(i) for i in (7,13,22,24))
    vs = sorted(x for x,n in Counter(x&~f for x in inv.masks).items() if n==16)
    assert len(vs)==108
    keep = [sum(1<<i for i,t in enumerate(ts) if not t&f) for ts in p.triangles]
    inv.masks = {x:tuple(a&b for a,b in zip(inv.masks[x],keep)) for x in vs}
    assert all(not inv.pair(x,x) for x in vs)
    graph = [sum(1<<j for j,y in enumerate(vs) if inv.pair(x,y)) for x in vs]
    edges = [(p.old[i],p.old[j],(1<<i)|(1<<j)) for i,j in combinations(range(p.n),2)
             if j in p.g[i] and not f&((1<<i)|(1<<j))]
    test = ColorMasks(inv)

    @lru_cache(None)
    def witnesses(t):
        # Each shared N triangle forces the corresponding new edge to Y.
        a,b,c = t
        if all(inv.masks[x][1]&inv.masks[y][1] for x,y in combinations(t,2)):
            assert not test.has_edge(~(a|b|c|f)&test.old,0)
        if not all(inv.masks[x][0]&inv.masks[y][0] for x,y in combinations(t,2)):
            return 0
        return sum(1<<i for i,(_,_,m) in enumerate(edges) if a&b&c&m==m)

    support = Counter()
    used = set()
    for q in cliques(graph,(1<<len(vs))-1,6):
        mask = 0
        for t in combinations(tuple(vs[i] for i in q),3):
            w = witnesses(t)
            if w:
                used.add(t)
                mask |= w
        assert mask
        support[mask]+=1
    assert sum(support.values())==102840 and len(used)==3579
    # Each bit of cover[i] denotes a support set hit by old edge i.
    cover = [sum(1<<j for j,s in enumerate(support) if s>>i&1) for i in range(len(edges))]
    full = (1<<len(support))-1
    assert full not in cover
    solutions = [(edges[i][:2],edges[j][:2]) for i,j in combinations(range(len(edges)),2)
                 if cover[i]|cover[j]==full]
    assert solutions==[((10,18),(10,23))]
    print('six-cliques',sum(support.values()),'forced triples',len(used),'minimum',solutions)
    a,b = [1<<i for i,e in enumerate(edges) if e[:2] in solutions[0]]
    counts = Counter()
    for mask,n in support.items():
        counts[bool(a&mask),bool(b&mask)]+=n
    print('edge availability',counts)


if __name__=='__main__':
    audit()
