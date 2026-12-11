"""Experimental local objective on the order-15 [3,5] prefix. Fill every old
and new edge from pivot 13 to its common-red capacity. No host is an input.
Compare the result to an external witness separately, never to choose a row.
"""
from itertools import combinations
from check_seed_pivot_obligations import prefix


def two_rows(g,p,earlier,core):
    """Specified shape: a red neighborhood with six unit deficits on a tree.
    Each new vertex must hit W. Two such vertices have disjoint hits: a red
    pair cannot share a hit in the triangle-free neighborhood; a blue pair
    must cover both ends (each end forms a blue triple with the full twins),
    so the red edge between ends sends the two rows to opposite halves.
    Thus k <= 4. The six deficits give 4k = 6 + 2e. At k=3 this needs a
    triangle; at k=4 it needs five edges. Neither is triangle-free. Hence
    k=2, e=1, and the two independent old triples give the tree bipartition.
    """
    N=g[p];target=4
    D={i for i in N if len(g[i]&N)<target}
    assert len(D)==6 and all(len(g[i]&N)==target-1 for i in D)
    full=N-D;assert len(full)==2
    w,other=sorted(full);W=g[w]&N
    assert W==g[other]&N and len(W)==4
    ends=D-W;assert len(ends)==2
    u,v=sorted(ends);assert v in g[u] and all(x not in g[h] for x in ends for h in full)
    assert all(j not in g[i] for i,j in combinations(W,2))
    # The six deficient vertices must divide into two independent triples.
    part={u:0};todo=[u]
    while todo:
        x=todo.pop()
        for y in D&g[x]:
            if y not in part:part[y]=1-part[x];todo.append(y)
            assert part[y]!=part[x]
    assert part.keys()==D
    sides=[{x for x in D if part[x]==c} for c in (0,1)];assert all(len(s)==3 for s in sides)
    V=set(range(len(g)));blue4=[set(q) for q in combinations(sorted(V),4) if all(j not in g[i] for i,j in combinations(q,2))]
    rows=[];traces=[]
    for s in sides:
        R=s|{p};B=N-s
        obligations=[t-B for t in blue4 if not R&t];assert all(obligations)
        forced={next(iter(o)) for o in obligations if len(o)==1};R|=forced
        remaining={frozenset(o) for o in obligations if not R&o}
        # Trial policy for residual ties: take the unique contact in the most
        # recent inherited core increment. This is NOT a forced-contact claim.
        for o in remaining:
            late=o&(core-earlier);assert len(late)==1;R|=late
        rows.append(R);traces.append((s,forced,remaining))
    return rows,traces


def build():
    g=prefix(13);rows,traces=two_rows(g,13,set(range(8)),set(range(13)))
    for j,R in enumerate(rows):
        v=len(g);g.append(R.copy()|({v-1} if j else set()))
        for x in g[v]:g[x].add(v)
    assert all(len(g[i]&g[13])==4 for i in g[13])
    for k,c in [(4,True),(5,False)]:
        assert all(any((j in g[i])!=c for i,j in combinations(t,2)) for t in combinations(range(len(g)),k))
    return g,traces

if __name__=='__main__':
    g,traces=build();print('inside the neighborhood, forced beyond it, remaining obligation:',traces)
    for i in (15,16):print(i,sorted(g[i]&set(range(i))))
    print('common contacts on the ten edges from 13:',[len(g[i]&g[13]) for i in sorted(g[13])])
