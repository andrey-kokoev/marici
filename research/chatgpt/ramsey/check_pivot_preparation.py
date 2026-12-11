"""Experimental one-row preparation of the [4,5] pivot charts.
Input: one old first-class matrix. Recognizers inspect old subgraphs only.
Neither a proposed next row nor the output of the final batch is inspected
when selecting a mark. No fallback after a failed or ambiguous write.
"""
from dataclasses import dataclass
from itertools import combinations
from check_companion_side_growth import constraints, reduce_units
from check_pivot_pair_exclusion import blocked_split
from check_cone_transversal import cones
from check_nested_seed_copy import blue_pair_templates


@dataclass(frozen=True)
class Mark:
    kind: str
    source: int                 # default row for unforced contacts
    meet: frozenset
    miss: frozenset
    witness: frozenset


def pentagon_bags(g,W):
    # Classes of vertices with identical first neighborhoods in W. Each
    # class must see exactly two whole classes (a pentagon quotient).
    bags = {frozenset(g[v]&W) for v in W}
    parts = [{v for v in W if g[v]&W==key} for key in bags]
    if len(parts)!=5 or not all(sum(s<=k for s in parts)==2 and
                                all(s<=k or not s&k for s in parts) for k in bags):
        return []
    return parts


def outer_copy_marks(g,p,N,H):
    inner,outer = pentagon_bags(g,N),pentagon_bags(g,H)
    if sorted(map(len,inner))!=[2]*5 or sorted(map(len,outer))!=[1,1,1,1,2]:
        return
    twins, = [s for s in outer if len(s)==2]
    chart = blue_pair_templates(g).get(tuple(sorted(twins)))
    if chart is None:
        return
    W,double = chart
    if p not in double:
        return
    ends = W-double-g[p]
    if len(ends)!=2:
        return
    a,b = ends
    if b not in g[a]:
        return
    blocked = g[a]&g[b]
    # Distinguish members of an inner copy pair by exterior degree only
    # when the degrees differ. No age or input list of births is used.
    heavy = set()
    for bag in inner:
        u,v = sorted(bag,key=lambda i:len(g[i]&H))
        if len(g[u]&H)<len(g[v]&H): heavy.add(v)
    for source in ends:
        R = {source}|(g[source]-blocked)
        if any(j in g[i] for i,j in combinations(R-{source},2)):
            continue
        B = twins|blocked|(W-R)
        if R&B: continue
        # Each still-unhit blue four needs a first contact. Read every
        # obligation against the same mask, before applying any write.
        ties = [(set(t)-B)&heavy for t in combinations(set(range(len(g)))-R,4)
                if all(j not in g[i] for i,j in combinations(t,2))]
        if all(len(t)==1 for t in ties):
            yield Mark('outer copy',source,frozenset(R.union(*ties)),
                       frozenset(B),frozenset(twins))


def marks(g):
    V = set(range(len(g)))
    for p in V:
        N = g[p]
        H = V-{p}-N
        # Compulsory pivot: extend the red path in its red neighborhood
        # at an end, not at an interior vertex. Degrees [1,1,2,2] on
        # four vertices characterize a path in a simple graph.
        if sorted(len(g[v]&N) for v in N)==[1,1,2,2] and blocked_split(g,H):
            for s in H:
                if g[s]&N:
                    continue
                for a,b in combinations(g[s],2):
                    if b not in g[a] or len(g[a]&g[b])!=4:
                        continue
                    # Both tags must miss the old common neighbor of p
                    # and the new row. Their only shared miss on the path
                    # must be an end. Neither tag is the new vertex.
                    holes = N-g[a]-g[b]
                    if len(holes)!=1:
                        continue
                    h, = holes
                    if len(g[h]&N)==1:
                        yield Mark('path',s,frozenset({p,h}),
                                   frozenset({s}|(N-{h})),frozenset({a,b}))

        # Sealed pivot: a new vertex meeting p would miss N, including a
        # blue four. In H find a linked pair of copies. Their two common
        # contacts identify the base of a cone. Take one rim member from
        # each of the five neighborhood classes at p.
        if not N or not all(len(g[v]&N)==4 for v in N):
            continue
        if not any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(N,4)):
            continue
        yield from outer_copy_marks(g,p,N,H)
        rims = cones(g,p)
        for a,b in combinations(sorted(H),2):
            if b not in g[a] or (g[a]&H)-{b}!=(g[b]&H)-{a}:
                continue
            base = tuple(sorted(g[a]&g[b]&H))
            if base not in rims:
                continue
            rim = rims[base]
            classes = {frozenset(g[v]&N) for v in N}
            if len(classes)==5 and {frozenset(g[v]&N) for v in rim}==classes:
                yield Mark('rim',p,frozenset(rim),frozenset({p,*base}|(N-rim)),
                           frozenset({a,b}))


def prepare(g):
    found = list(marks(g))
    if len(found)!=1:
        raise ValueError(f'expected one preparation mark, got {len(found)}')
    m, = found
    n = len(g)
    V = range(n+1)
    old = {e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    assert not m.meet&m.miss
    fixed = {(v,n):v in m.meet for v in m.meet|m.miss}
    cs = constraints(V,old)
    if m.kind=='outer copy':
        # Construction policy: when the row misses both anchors of an
        # existing doubled pentagon, do not split its copies in that row.
        for anchors,(_,pair) in blue_pair_templates(g).items():
            a,b = pair
            for c in (False,True):
                cs.append(( [((v,n),True) for v in anchors]+[((a,n),c),((b,n),not c)], anchors))
    z,_ = reduce_units(cs,fixed)
    assert z is not None
    free = {v for v in range(n) if (v,n) not in z}
    # Copy the source on every remaining link at once. This is a write
    # rule, not a deduction that the other class would be illegal.
    row = {v for v in range(n) if z.get((v,n),v in g[m.source])}
    assert all(any((i in row)==c for (i,_),c in clause) for clause,_ in cs)
    assert not constraints(V,{**old,**{(v,n):v in row for v in range(n)}})
    return m,row,free


if __name__=='__main__':
    from check_seed_copy_batch import build
    from check_seed_pivot_obligations import prefix
    from check_seed_copy_batch import append
    from check_pivot_reservation_write import write_batch
    for g in (build()[0],prefix(17)):
        while list(marks(g)):
            m,row,free = prepare(g)
            print(m.kind,'source',m.source,'witness',sorted(m.witness),'defaults',sorted(free),'row',sorted(row))
            append(g,row)
        _,matrix,_ = write_batch(g)
        print('final order',1+max(j for _,j in matrix))
