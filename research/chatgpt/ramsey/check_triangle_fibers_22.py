"""Local triangle tests. Run with uv run --with python-sat python check_triangle_fibers_22.py."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import and_, or_
from check_signature_22 import Inventory
from check_catalogue_bound import cliques, rejection_depth


def audit():
    inv = Inventory()
    p = inv.p
    def shared(xs,c):
        return reduce(and_,(inv.masks[x][c] for x in xs))
    def union(xs,c):
        return reduce(or_,(inv.masks[x][c] for x in xs))
    def label(c,t):
        return tuple(i for k,i in enumerate(p.old) if p.triangles[c][t]>>k&1)
    for a,c in [(31,0),(36,1),(38,1)]:
        active = sorted({v for i,x,y in inv.conflicts() if i==a for v in (x,y)})
        left = [x for x in active if not inv.pair(active[0],x)]
        right = [x for x in active if x not in left]
        if len(left)<len(right):
            left,right = right,left
        root = inv.host[a]
        common = shared(active,1-c)
        print('site',a,'root',root,'common triangles',common.bit_count(), 'also at root', (common&inv.masks[root][1-c]).bit_count())
        # Preserve every common triangle, not merely a chosen witness.
        def preserve(side,other):
            required = [shared(side,k) for k in (0,1)]
            avoid = union(other,c)
            raw = [x for x,m in inv.masks.items() if all(m[k]&required[k]==required[k] for k in (0,1))]
            return raw,[x for x in raw if not inv.masks[x][c]&avoid]
        (rawL,strictL),(rawR,strictR) = preserve(left,right),preserve(right,left)
        extra = union(rawL,c)&union(rawR,c)
        Ltypes,Rtypes = [{inv.masks[x][c]&extra for x in side} for side in (rawL,rawR)]
        hits = {u&v for u in Ltypes for v in Rtypes if u&v}
        print('raw',len(rawL),len(rawR),'overlap',len(set(rawL)&set(rawR)), 'triangles',extra.bit_count())
        tests = [t for t in range(extra.bit_length()) if extra>>t&1]
        for size in range(len(tests)+1):
            covers = [q for q in combinations(tests,size) if all(mask&sum(1<<t for t in q) for mask in hits)]
            if covers:
                print('minimum cross triangle sets',size,len(covers),[label(c,t) for t in covers[0]])
                break
        print('neighborhoods', [len({frozenset(v for v in other if not u&v) for u in side})
                                 for side,other in [(Ltypes,Rtypes),(Rtypes,Ltypes)]])
        failures = [(x,y) for x in strictL for y in strictR if not inv.pair(x,y)]
        print('all side witnesses',len(strictL),len(strictR),'failures',len(failures),failures[:1])
        if failures:
            blocked = Counter(shared(edge,c) for edge in failures)
            support = union(strictL,c)&union(strictR,c)
            print('cross triangles',[(label(c,t),blocked[1<<t]) for t in range(support.bit_length()) if support>>t&1])
            assert a==36 and len(failures)==2376
            bits = [1<<t for t in range(support.bit_length()) if support>>t&1]
            assert len(bits)==2
            blades = {}
            for k,side in enumerate((strictL,strictR)):
                for x in side:
                    blades[x] = (k<<2) | sum(1<<j for j,b in enumerate(bits) if inv.masks[x][c]&b)
                print('blade counts',Counter(blades[x] for x in side))
            assert len(blades)==280 and set(blades.values())==set(range(8))
            # e0 (bit 2) marks the right side. Project the wedge product
            # onto all monomials containing e0. The inputs are basis blades.
            for x,y in combinations(blades,2):
                u,v = blades[x],blades[y]
                assert inv.pair(x,y)==(not u&v and bool((u|v)&4))
            print('verified pairs',len(blades)*(len(blades)-1)//2)
        for t in range(len(p.triangles[1-c])):
            if not common>>t&1:
                continue
            fiber = [x for x,m in inv.masks.items() if m[1-c]>>t&1]
            pool = [x for x in fiber if not inv.pair(x,root)]
            # A new row on a side must be incompatible with that whole
            # side and compatible with the whole opposite side.
            def extend(L,R):
                blocked = union(R,c)
                return [x for x in pool if not inv.masks[x][c]&blocked and
                        all(not inv.pair(x,y) for y in L)]
            ll,rr = extend(left,right),extend(right,left)
            print('triangle',label(1-c,t),'fiber',len(fiber),'root-filtered',len(pool), 'individual side sizes',len(ll),len(rr))
            # Keep the original shared side triangles as well.
            lmask = shared(left,c)&inv.masks[root][c]
            rmask = shared(right,c)&inv.masks[root][c]
            print('root side witnesses',lmask.bit_count(),rmask.bit_count())
            if not lmask or not rmask:
                continue
            lbit,rbit = lmask&-lmask,rmask&-rmask
            L = [x for x in ll if inv.masks[x][c]&lbit]
            R = [x for x in rr if inv.masks[x][c]&rbit]
            bad = next(((x,y) for x in L for y in R if not inv.pair(x,y)),None)
            print('fixed',label(c,lbit.bit_length()-1),label(c,rbit.bit_length()-1),len(L),len(R),'cross failure',bad)
            if bad:
                x,y = bad
                path = (x,right[0],left[0],y)
                assert [inv.pair(u,v) for u,v in combinations(path,2)]==[True,False,False,True,False,True]
                print('induced path',path,'extra',label(c,(shared(bad,c)&-shared(bad,c)).bit_length()-1))
    counts = Counter()
    for a,b in combinations(sorted(inv.host),2):
        A,B = inv.groups[a,],inv.groups[b,]
        xs = A+B+inv.groups.get((a,b),[])
        graph = [sum(1<<j for j,y in enumerate(xs) if inv.pair(x,y)) for x in xs]
        for q in cliques(graph,(1<<len(xs))-1,3):
            if sum(i<len(A) for i in q)>1 or sum(len(A)<=i<len(A)+len(B) for i in q)>1:
                continue
            vals = [xs[i] for i in q]
            common = any(shared(vals,c) for c in (0,1))
            mono = any(all(shared(edge,c) for edge in combinations(vals,2)) for c in (0,1))
            legal = rejection_depth(p,xs,q) is None
            counts[common,mono,legal]+=1
    print('common triangle, forced mono, legal',counts)
    assert sum(counts.values())==5942


if __name__=='__main__':
    audit()
