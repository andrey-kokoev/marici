"""Experimental final [4,5] chart from the inherited seed on a prepared prefix.
No compulsory/rare chart recognizer, test write, matrix of an endpoint,
source order, or desired output order selects the pivot or any role.
"""
from itertools import combinations
from check_companion_side_growth import constraints,reduce_units
from check_pivot_reservation_write import Chart,write_chart


def seed_chart(g,eight,seed,head,entry,growing_first):
    V=set(range(len(g))); outside=V-set(eight); n=len(g)
    # The two first neighbors of the head in the seed frame the finish
    # edge: p meets both and misses entry; q misses the whole closed fork.
    a,b=g[head]&seed
    p,=(outside-{entry})&g[a]&g[b]-g[entry]
    q,=(outside&g[p])-g[a]-g[b]-g[head]
    assert head not in g[q] and q!=head
    # For the two missed anchors, reserve one entrant per member of a
    # linked twin pair in the common miss set. Do not insert a pair if
    # this induced graph has none.
    H=V-{head,q}-g[head]-g[q]
    twins=[(i,j) for i,j in combinations(sorted(H),2) if j in g[i] and (g[i]&H)-{j}==(g[j]&H)-{i}]
    if len(twins)>1:raise ValueError('ambiguous pair of copies')
    copies=next(iter(twins),())
    # Four common contacts of a first edge must miss each other. Thus
    # every outside tag missing all the OLD common contacts needs a hit
    # from a seat if we fill the edge. Mark the tags linked to the entry
    # in the unchanged class. Name a q-missing seat tag first if present.
    common=g[p]&g[q]
    tags={s for s in outside-common-{entry,p,q} if not common&g[s] and (entry in g[s])!=growing_first}
    if len({s in g[q] for s in tags})!=len(tags):raise ValueError('unresolved seat names')
    cs=constraints(range(n+1),{e:e[1] in g[e[0]] for e in combinations(range(n),2)})
    covers=[]
    for s in sorted(tags,key=lambda s:s in g[q]):
        fixed={(i,n):True for i in (p,q,s)}
        assert reduce_units(cs,fixed)[0] is not None
        missed={i for i in V if reduce_units(cs,{**fixed,(i,n):True})[0] is None}
        unique=any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(missed,3))
        covers.append((s,unique))
    return Chart(p,q,head if copies else None,copies,tuple(covers))


def finish(g,eight,seed,head,entry,growing_first):
    return write_chart(g,seed_chart(g,eight,seed,head,entry,growing_first))
