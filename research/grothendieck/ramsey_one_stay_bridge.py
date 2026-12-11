"""I-S-I on the four pure-run benchmarks. Count on the old graph only.
Slot 3's old support is a bit in a bitset; flags record positive new-new pairs.
Compare with independent direct extension of the first two labeled slots.
"""
from collections import Counter
from ramsey_singleton_destination_gate import collect, extend, independent, graph_code


def bridge(g):
    rows = independent(g); a = max(map(int.bit_count, rows)); allrows = (1 << len(rows))-1
    avoid = {s:sum(1<<i for i,z in enumerate(rows) if not s&z) for s in rows}
    M,N = ([t for t in rows if t.bit_count()==d] for d in (a,a-1))
    def union(xs):
        u=0
        for t in xs: u |= avoid[t]
        return u
    top = {s:union(t for t in M if not t&s) for s in rows}
    by = Counter()
    orbits = {}
    for x in rows:
        if not top[x]: continue
        parts = [[v for v in range(len(g)) if (x>>v)&1 == bit] for bit in (0,1)]
        key = x.bit_count(),graph_code(g,[p for p in parts if p])
        orbits.setdefault(key,[]).append(x)
    for orbit in orbits.values():
        x=orbit[0]; weight=len(orbit)
        near = [t for t in N if not t&x]
        for i,y in enumerate(rows):
            # h is the sign of pair 12. Reject a triangle or a second increase.
            for h in (0,1):
                if (h and x&y) or (not h and top[x]>>i&1): continue
                three = 0 if h else union(t for t in near if not t&y)
                for b,c in ((0,0),(0,1),(1,0),(1,1)): # signs of 13,23
                    if h and b and c: continue
                    legal = (avoid[x] if b else allrows) & (avoid[y] if c else allrows)
                    # Pair 12 cannot be the two new labels in a final witness: prefix stayed.
                    pairs = (0 if b else top[x]) | (0 if c else top[y])
                    triple = 0 if b or c else three
                    by['old maximum'] += weight*(legal & pairs).bit_count()
                    by['near only'] += weight*(legal & triple & ~pairs).bit_count()
    return by


def direct(g):
    I=independent(g); a=max(map(int.bit_count,I)); total=0
    for x in I:
        h=extend(g,x); J=independent(h); M=[t for t in J if t.bit_count()==a+1]
        if not M: continue
        for y in J:
            if any(not t&y for t in M): continue
            K=independent(extend(h,y)); outside=(1<<(len(g)+2))-1
            # Enumerate all submasks outside a current maximum. Intersect with legal supports.
            candidates=set()
            for t in K:
                if t.bit_count()!=a+1: continue
                mask=outside^t; z=mask
                while z:
                    candidates.add(z); z=(z-1)&mask
                candidates.add(0)
            total+=len(candidates.intersection(K))
    return total

if __name__=='__main__':
    groups,_=collect()
    for count in (256,260):
        for g,(name,_,_) in sorted(groups[count].items()):
            terms=bridge(g); total=direct(g); assert total==sum(terms.values()); print(count,name,dict(terms),total,flush=True)
