"""Forward trial for [3,5] -> [4,5]: finish the inherited pentagon in one batch.
Input to write_batch: a fixed graph and inherited stage sets. No continuation input.
"""
from itertools import combinations
from check_live_contact_guard import next_row
from check_batch_contact_repairs import branch


def append(g,r):
    v=len(g);g.append(r.copy())
    for i in r:g[i].add(v)


def write_batch(g,seed,earlier,core):
    g=[r.copy() for r in g];V=set(range(len(g)))
    p,=set.intersection(*(g[s] for s in seed));N=g[p].copy();outside=V-N-{p}
    shape={frozenset(g[s]&seed):s for s in seed};assert len(seed)==len(shape)==5 and all(len(q)==2 for q in shape)
    slot={i:shape[frozenset(g[i]&seed)] for i in N}
    assert all((j in g[i])==(slot[j] in g[slot[i]]) for i,j in combinations(N,2))
    sizes={s:sum(i==s for i in slot.values()) for s in seed};assert set(sizes.values())<={1,2}
    missing={s for s in seed if sizes[s]==1}
    isolated,=[s for s in missing if not g[s]&missing];pair=missing-{isolated}
    assert len(pair)==2 and all(len(g[s]&pair)==1 for s in pair)
    # Place the isolated copy first. Name the two linked copies by their old
    # neighbor on the missing edge (names only, not a link choice).
    order=[isolated,*sorted(pair,key=lambda s:min(g[s]&pair))];born={};trace=[]
    for s in order:
        r={p}|{v for v in N if slot[v] in g[s]}
        if s==isolated:r.update(outside)
        else:
            # Among all blue fours still unhit, only old exterior contacts may
            # be added: the links to all template copies have already been set.
            r.update(born[t] for t in born if t in g[s]);need=[]
            for q in combinations(range(len(g)),4):
                if r.isdisjoint(q) and all(j not in g[i] for i,j in combinations(q,2)):
                    o=set(q)&outside;assert o;need.append(o)
            units={next(iter(o)) for o in need if len(o)==1};r.update(units)
            ties={frozenset(o) for o in need if not o&r}
            for o in ties:
                t,=o&(core-earlier);r.add(t)
            trace.append((s,units,ties))
        born[s]=len(g);append(g,r)
    assert all(len(g[v]&g[p])==4 for v in g[p])
    for k,c in [(4,True),(5,False)]:
        assert all(any((j in g[i])!=c for i,j in combinations(q,2)) for q in combinations(range(len(g)),k))
    return g,p,slot,born,trace


def build():
    g=branch(13);r,miss=next_row(g,len(g),True);assert miss is None;append(g,r)
    return write_batch(g,set(range(5)),set(range(8)),set(range(13)))

if __name__=='__main__':
    g,p,slot,born,trace=build();print('pivot',p,'inherited positions',slot,'new copies',born,'exterior obligations',trace)
    from check_parent_spoke_completion import build as previous
    assert g==previous()[0];print('same checked order-17 prefix')
