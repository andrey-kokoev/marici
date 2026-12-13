"""Run with uv run --with python-sat python check_coordinate_inventory_22.py."""
from collections import Counter
from itertools import combinations
from check_signature_22 import Inventory
from check_color_masks_22 import ColorMasks


def domains(pool, n, axes=(), start=0):
    # Store only the corner with zero entries on all free axes.
    if len(axes)==4:
        yield axes,pool
        return
    for j in range(start,n-3+len(axes)):
        b = 1<<j
        sub = {x for x in pool if not x&b and x|b in pool}
        yield from domains(sub,n,axes+(j,),j+1)


def audit():
    inv = Inventory()
    p = inv.p
    assert len(inv.host)==20 and len(set(inv.host.values()))==20
    counts = Counter()
    hits = Counter()
    feasible = Counter()
    tester = ColorMasks(inv)
    survivors = set()
    shapes = Counter()
    sizes = {}
    for axes,pool in domains(set(inv.masks),p.n):
        labels = tuple(p.old[i] for i in axes)
        f = sum(1<<i for i in axes)
        a = [x for x in inv.host.values() if x&~f in pool]
        counts[len(a),bool(pool)]+=1
        sizes[labels] = len(pool)*16
        if not pool:
            continue
        shape = tuple(sorted(len(p.g[i].intersection(axes)) for i in axes))
        shapes[shape]+=1
        offsets = [sum(1<<i for i in q) for k in range(5) for q in combinations(axes,k)]
        xs = [x|s for x in pool for s in offsets]
        assert all(x in inv.masks for x in xs)
        hits.update(xs)
        # If one more occurrence can join the anchor rows, the block is
        # not tight. For a single anchor pair compatibility is exact.
        if not a or any(all(inv.pair(x,b) for b in a) and tester.legal(a+[x]) for x in xs):
            continue
        if len(a)==1 and (any(inv.pair(x,x) for x in xs) or
                          any(inv.pair(x,y) for x,y in combinations(xs,2))):
            continue
        feasible[len(a)]+=1
        survivors.update(xs)
    assert len(sizes)==7315 and sizes[7,13,22,24]==1728
    assert len(hits)==41964 and sum(n==1 for n in hits.values())==60
    print('domains by anchor count and nonempty',counts,'survive first test',feasible)
    print('shapes',shapes,'largest',sorted(sizes.items(),key=lambda t:-t[1])[:5])
    print('covered',len(hits),'missing',len(inv.masks)-len(hits),'unique',sum(n==1 for n in hits.values()))
    print('surviving union',len(survivors),'anchors',[i for i,x in inv.host.items() if x in survivors])
    print('repeat hits',[(x,hits[x]) for x in inv.repeat])
    print('anchor hits',[(i,hits[x]) for i,x in inv.host.items()])


if __name__=='__main__':
    audit()
