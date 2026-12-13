"""Run with uv run --with python-sat python check_capacity_transfer_22.py."""
from collections import Counter
from itertools import combinations
from check_coordinate_inventory_22 import domains
from check_signature_22 import Inventory
from check_color_masks_22 import ColorMasks
from copy import copy


def classify(inv,axes,pool):
    p = inv.p
    f = sum(1<<i for i in axes)
    vs = sorted(pool)
    keep = [sum(1<<i for i,t in enumerate(ts) if not t&f) for ts in p.triangles]
    masks = [tuple(a&b for a,b in zip(inv.masks[x],keep)) for x in vs]
    repeat = any(not a or not b for a,b in masks)
    graph = []
    forced = []
    for a,b in masks:
        graph.append(sum(1<<j for j,(c,d) in enumerate(masks) if not (a&c and b&d)))
        forced.append(sum(1<<j for j,(c,d) in enumerate(masks) if a&c and not b&d))
    full = (1<<len(vs))-1
    def incident(v):
        return sum(1<<j for j,x in enumerate(vs) if x>>p.old.index(v)&1)
    e = incident(10)&incident(18)
    h = incident(10)&incident(23)
    def possible(n,avail,chosen,first,second):
        # Remove third vertices that would complete a forced Y triangle
        # on either selected old edge. Order candidates to avoid duplicates.
        while avail.bit_count()>=n:
            if n==1:
                return True
            i = avail.bit_length()-1
            b = 1<<i
            avail ^= b
            nxt = avail&graph[i]
            relevant = (first if first&b else 0)|(second if second&b else 0)
            prev = chosen&forced[i]&relevant
            while prev and nxt.bit_count()>=n-1:
                low = prev&-prev
                prev ^= low
                pair = (first if first&b and first&low else 0) | (second if second&b and second&low else 0)
                nxt &= ~(forced[i]&forced[low.bit_length()-1]&pair)
            if possible(n-1,nxt,chosen|b,first,second):
                return True
        return False
    if not repeat and not possible(6,full,0,0,0):
        return 'pair'
    if repeat or possible(6,full,0,e,h):
        projected = copy(inv)
        projected.masks = dict(zip(vs,masks))
        reduced = ColorMasks(projected)
        reduced.old &= ~f
        tester = ColorMasks(inv)
        def lift(xs,chosen):
            if not xs:
                return chosen
            s = f
            while True:
                trial = chosen+[xs[0]|s]
                if not chosen or tester.legal(trial):
                    result = lift(xs[1:],trial)
                    if result:
                        return result
                if not s:
                    break
                s = (s-1)&f
        def search(xs,pool,target=6):
            if len(xs)==target:
                if target==7:
                    return xs
                return lift(xs,[])
            while pool and (repeat or len(xs)+pool.bit_count()>=target):
                b = pool&-pool
                pool ^= b
                i = b.bit_length()-1
                # Keep i if a second occurrence is possible after projection.
                nxt = (pool|b)&graph[i]
                if not repeat and len(xs)+1+nxt.bit_count()<target:
                    continue
                trial = xs+[vs[i]]
                if len(trial)==7:
                    if not all(reduced.legal(t) for t in combinations(trial,6)):
                        continue
                elif len(trial)>=3 and not reduced.legal(trial):
                    continue
                if result:=search(trial,nxt,target):
                    return result
        result = search([],full)
        if result:
            assert tester.legal(result)
            print('six verified',result,flush=True)
            assert search([],full,7) is None
        print('full test',tuple(p.old[i] for i in axes),repeat,result,flush=True)
        return 'six' if result else 'full test'
    if not possible(6,full,0,e,0):
        return '18'
    if not possible(6,full,0,0,h):
        return '23'
    return 'both'


def audit():
    inv = Inventory()
    p = inv.p
    root = {7,13,22,24}
    tally = Counter()
    cases = []
    for axes,pool in domains(set(inv.masks),p.n):
        labels = tuple(p.old[i] for i in axes)
        near = len(root.intersection(labels))>=3
        same = sum(j in p.g[i] for i,j in combinations(axes,2))==1
        if not (near or same or labels in [(5,22,23,24),(16,22,23,24)]) or not pool:
            continue
        result = classify(inv,axes,pool)
        tally[near,same,result]+=1
        if result=='both' or near and result in ('18','23','six') or not (near or same):
            cases.append((labels,len(pool),result,same))
    assert sum(n for (_,same,_),n in tally.items() if same)==489
    assert sum(n for (near,_,_),n in tally.items() if near)==72
    assert {labels for labels,_,result,_ in cases if result=='six'}=={
        (5,22,23,24),(13,16,22,24),(16,22,23,24)}
    assert not any(same and result=='six' for _,same,result in tally)
    print(tally)
    for row in cases:
        print(*row)


if __name__=='__main__':
    audit()
