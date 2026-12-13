"""Combine forced assignments across host partitions. Requires python-sat."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from check_color_masks_22 import ColorMasks
from check_signature_22 import Inventory


def shapes(e, top=5):
    if not e:
        yield ()
    for b in range(min(top,e+1),1,-1):
        for tail in shapes(e-b+1,b):
            yield (b,)+tail


def audit(excesses=range(4), selected=None):
    inv = Inventory()
    sites = sorted(inv.host)
    conflicts = inv.conflicts()
    singles = [((a,),x) for a in sites for x in inv.groups[a,] if x != inv.host[a]]
    pairs = [(k,x) for k,g in inv.groups.items() if len(k)==2 for x in g]
    tester = ColorMasks(inv)
    @lru_cache(maxsize=400000)
    def legal(q):
        if len(q)==2:
            return inv.pair(*q)
        if not all(inv.pair(x,y) for x,y in combinations(q,2)):
            return False
        return tester.legal(q)

    assert not any(legal(tuple(sorted(q))) for q in combinations(inv.repeat*3,3))
    def fits(b, group, x):
        neighbors = [y for y in group if inv.pair(x,y)]
        return not any(legal(tuple(sorted((*q,x)))) for q in combinations(neighbors,b))

    @lru_cache(None)
    def initial(block,mask):
        group = [inv.host[i] for i in block]
        for k,x in enumerate(inv.repeat):
            if mask >> k & 1:
                for _ in range(2):
                    if not fits(len(block),group,x):
                        return None
                    group.append(x)
        return tuple(group)

    @lru_cache(None)
    def candidates(b,m):
        return [(block,sum(1<<a for a in block)) for block in combinations(sites,b)
                if initial(block,m) is not None]

    def partitions(shape, used=0, mask=7, prev=()):
        # First place the block of the least remaining repeatable value.
        # Sort blocks without repeats to eliminate the remaining symmetry.
        if not shape:
            if not mask:
                yield ()
            return
        for b in (sorted(set(shape)) if mask else shape[:1]):
            rest = list(shape)
            rest.remove(b)
            for m in (range(mask+1) if rest else (mask,)):
                if m & ~mask or (mask and not (m & (mask & -mask))):
                    continue
                for block,bits in candidates(b,m):
                    if bits & used or (len(prev)==b and block<=prev):
                        continue
                    for tail in partitions(rest,used|bits,mask^m,() if m else block):
                        yield ((block,m),)+tail

    @lru_cache(None)
    def allowed(block,m,x):
        return fits(len(block),initial(block,m),x)

    @lru_cache(None)
    def covered(b,m):
        return sum(1<<i for i,(_,x,y) in enumerate(conflicts) if allowed(b,m,x) or allowed(b,m,y))

    def test(parts):
        if max(len(b) for b,m in parts)<=3:
            mask = 0
            for b,m in parts:
                mask |= covered(b,m)
            if mask.bit_count()!=len(conflicts):
                return 'pair'
        else:
            for a,x,y in conflicts:
                if not any(allowed(b,m,x) or allowed(b,m,y) for b,m in parts):
                    return 'pair'
        groups = [list(initial(b,m)) for b,m in parts]
        reserved = {i for b,m in parts for i in b}
        independent = {i:[] for i in sites if i not in reserved}
        todo = []
        for name, extra in [('forced',singles), ('two',pairs)]:
            todo.extend(extra)
            while True:
                rest = []
                for key,x in todo:
                    one = [a for a in key if a in independent and not any(inv.pair(x,y) for y in independent[a])]
                    opts = []
                    for j,(b,m) in enumerate(parts):
                        if len(opts)+len(one)>1:
                            break
                        if allowed(b,m,x) and fits(len(b),groups[j],x):
                            opts.append(j)
                    if len(opts)+len(one)>1:
                        rest.append((key,x))
                    elif one:
                        independent[one[0]].append(x)
                    elif opts:
                        groups[opts[0]].append(x)
                    else:
                        return name
                if len(rest)==len(todo):
                    break
                todo = rest
        return 'open'

    for e in excesses:
        for shape in shapes(e):
            if selected and shape not in selected:
                continue
            counts = Counter()
            for num,parts in enumerate(partitions(shape),1):
                if e==4 and num in (100,1000,10000,100000,1000000):
                    print('progress',shape,num,counts,flush=True)
                result = test(parts)
                counts[result] += 1
                if result=='open' and counts[result]==1:
                    print('first',parts,flush=True)
            print(e,shape,counts,flush=True)


if __name__=='__main__':
    import sys
    if sys.argv[1:]:
        selected = {tuple(map(int,s)) for s in sys.argv[1:]}
        assert selected <= set(shapes(4))
        audit([4], selected)
    else:
        audit()
