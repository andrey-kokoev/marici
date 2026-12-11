"""Local capacity and a constructive finish for the fixed partial join.
The old square and inherited pentagon name roles, not a catalogue entry.
No solver, enumeration of rows, or previous order-24 graph supplies a write.
"""
from dataclasses import dataclass
from itertools import combinations
from check_companion_side_growth import constraints, reduce_units, implications
from check_pivot_pair_exclusion import blocked_split
from ramsey_batch_links import wire_footprints


@dataclass
class Roles:
    pole: int
    ends: tuple
    omit: set
    tags: tuple


def old_facts(g):return {e:e[1] in g[e[0]] for e in combinations(range(len(g)),2)}


def roles(g,square,frame,seed,edge):
    # Read the same role names used to serialize keep_seed_path and lift.
    # The last old row is the triangle pole. It misses the entire diagonal
    # source; its three contacts are exactly the retained arms.
    pole=len(g)-1; arms=g[pole]; path=seed&frame.corners
    owner={}
    for a in arms:
        c,=g[a]&frame.corners;owner[c]=a
    assert owner.keys()==path and all(not (g[a]&arms) for a in arms)
    tail,head=edge; mid,=square[tail]&path; far,=path-{tail,mid}
    ends=(owner[tail],owner[far]); diagonal=set(range(len(g)))-arms-{pole}
    assert len(diagonal)==17 and g[pole].isdisjoint(diagonal)
    # Each old end contact listed here has only one more common place
    # with the tail arm. They form an edge; use it for the omission mark.
    omit={i for i in diagonal&g[ends[0]] if len(g[i]&g[ends[0]])==3}
    a,b=omit; assert b in g[a]
    # The two naming tags come from the same middle corner: its old spoke
    # and the first neighbor of the diagonal pole that misses this corner.
    u,=square[mid]&frame.spokes
    diag_pole,=[v for v in diagonal-set(range(len(square))) if (g[v]&set(range(len(square))))==frame.spokes]
    p,=(g[diag_pole]&diagonal)-frame.spokes-g[mid]
    assert p not in g[u] and ({a,b}-g[p]-g[u])
    return Roles(pole,ends,omit,(u,p))


def compulsory(g,R):
    n=len(g);V=set(range(n));a,b=R.ends
    # Missing the triangle pole would put the entire diagonal source and
    # the new vertex inside a [4,4] neighborhood. Such a graph on 18 is
    # impossible: both color degrees there are <=8 by R(3,4)<=9.
    diagonal=V-{R.pole}-g[R.pole]
    assert len(diagonal)==17 and all(not all((j in g[i])==c for i,j in combinations(q,2))
                                    for q in combinations(diagonal,4) for c in (False,True))
    assert blocked_split(g,V-{a}-g[a])
    cs=constraints(range(n+1),old_facts(g));E=[(i,n) for i in V]
    assert implications(cs,E,{(a,n):True,(R.pole,n):True,(b,n):False}) is None
    assert a in g[R.pole]
    return {a,b,R.pole}  # all later vertices meet this old first edge, hence miss each other


def tight_tags(g,R,core):
    n=len(g);cs=constraints(range(n+1),old_facts(g));tags=R.omit|set(R.tags)
    assert len(tags)==4
    for t in tags:
        if any(t in g[p] and len(g[p]&g[t])==3 for p in core):continue
        # Alternatively all later vertices meeting t miss an old second
        # triple. Two such vertices cannot miss each other; but all must.
        known={(i,n):True for i in core|{t}}
        misses={i for i in range(n) if reduce_units(cs,{**known,(i,n):True})[0] is None}
        assert any(all(j not in g[i] for i,j in combinations(q,2)) for q in combinations(misses,3))
    return tags


def base(g,core,m):
    n=len(g);V=range(n+m);f=old_facts(g)
    f.update({(i,j):True for i in core for j in V[n:]})
    f.update({e:False for e in combinations(V[n:],2)})
    return V,f


def exclude_four(g,R):
    core=compulsory(g,R);tags=tight_tags(g,R,core);V,f=base(g,core,4);n=len(g)
    for i,j in combinations(tags,2):
        # If i,j miss, a shared sole owner leaves the other three rows
        # missing both, a second five. If they meet, a shared first
        # neighbor in core makes a first four with their owner.
        assert j not in g[i] or g[i]&g[j]&core
    # Four mutually missing rows cover each tag, at most once, and the
    # four owners are distinct. Nothing is assumed about any other link.
    for j,t in zip(V[n:],sorted(tags)):f.update({(i,j):i==t for i in tags})
    z,proof=reduce_units(constraints(V,f),{})
    assert z is None and proof[-1][0]=='conflict'
    return proof[-1][1]


def close(g,R):
    core=compulsory(g,R);tags=tight_tags(g,R,core)
    # Declare one row per tag except for a single shared omission in the
    # count: reserve the largest unhit first clique (edge at the tail).
    # Three second-linked rows allow this; they cannot leave an unhit
    # second pair. The two middle-corner tags both miss an omitted vertex
    # and miss one another. Thus they have distinct sole owners.
    n=len(g);V,f=base(g,core,len(tags)-1);new=V[n:]
    for j in new:f.update({(i,j):False for i in R.omit})
    for i,t in enumerate(R.tags):f.update({(t,j):j==new[i] for j in new})
    E=[e for e in combinations(V,2) if e not in f];cs=constraints(V,f)
    z=implications(cs,E,{});assert z is not None
    rest=set(E)-z.keys();pending=[]
    for q,_ in cs:
        if any(z.get(e)==v for e,v in q):continue
        pending.append(frozenset((e,v) for e,v in q if e not in z))
    # One positive coverage obligation remains. Take both permissible
    # contacts at once, rather than compare the two ways to hit it.
    only,=set(pending);assert only=={(e,True) for e in rest}
    matrix={**f,**z,**dict(only)}
    rows=[{i for i in range(n) if matrix[i,j]} for j in new]
    h,tr=wire_footprints(g,rows,(4,5))
    assert len(tr.forced)==3 and all(not h[j]&set(new) for j in new)
    return h,rest
