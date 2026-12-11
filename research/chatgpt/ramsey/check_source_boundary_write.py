"""Experimental [4,5] write from a regular source plus its first added row.
No branch/order input. When reflection exchanges the ends of the exterior
path, tip names one end. It is an inherited role, not a numerical tie-break.
"""
from itertools import combinations
from check_companion_side_growth import constraints, reduce_units
from check_pivot_preparation import pentagon_bags
from ramsey_batch_links import wire_footprints


def pivot(g):
    V=set(range(len(g)))
    p,=[p for p in V if len({len(g[v]-{p}) for v in V-{p}})==1]
    return p


def exterior_path(g,H):
    parts=pentagon_bags(g,H)
    if sorted(map(len,parts))!=[1,1,1,1,2]: raise ValueError('expected one doubled exterior position')
    path=set.union(*(b for b in parts if len(b)==1))
    assert sorted(len(g[v]&path) for v in path)==[1,1,2,2]
    return path


def inherited_tip(g,earlier):
    p=pivot(g); path=exterior_path(g,set(range(len(g)))-g[p]-{p})
    tip,=[v for v in path-earlier if len(g[v]&path)==1]
    return tip


def append_rows(g, rows):
    h=[r.copy() for r in g]
    for r in rows:
        v=len(h); h.append(set(r))
        for i in r: h[i].add(v)
    V=range(len(h))
    assert not constraints(V,{e:e[1] in h[e[0]] for e in combinations(V,2)})
    return h


def double_positions(g,p,parts,tip):
    n=len(g); N=g[p]; H=set(range(n))-N-{p}
    path=exterior_path(g,H)
    if tip not in path or len(path&g[tip])!=1: raise ValueError('supply one inherited exterior path end')
    preferred={tip}|(path&g[tip])
    single=set.union(*(b for b in parts if len(b)==1))
    iso,=[v for v in single if not g[v]&single]
    mates=single-{iso}; a,b=mates; assert b in g[a]
    # Derive each old footprint alone. No link between copies is an input.
    old={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    rows={}; owners=set()
    for s in mates:
        F={**old,(p,n):True,**{(i,n):i in g[s] for i in N}}
        cs=constraints(range(n+1),F); z,_=reduce_units(cs,{})
        assert z is not None
        if z.get((tip,n)) is True: owners.add(s)
        hits=set()
        for q,_ in cs:
            if any(z.get(e)==c for e,c in q): continue
            rem=[(e,c) for e,c in q if e not in z]
            if all(c for _,c in rem):
                e,=[e for e,_ in rem if e[0] in preferred]
                hits.add(e)
        rows[s]={i for i in range(n) if F.get((i,n),z.get((i,n),(i,n) in hits))}
    owner,=owners; other,=mates-owners
    contacts=[{p}|H|(N&g[iso]),rows[owner],rows[other]]
    return wire_footprints(g,contacts,(4,5))[0]


def path_position(g,p):
    N=g[p]; H=set(range(len(g)))-{p}-N
    # A carrier is an old first contact of p whose links across to H give
    # an induced four-vertex path and one isolated vertex. Retain the path.
    paths={}
    for s in N:
        W=g[s]&H
        if sorted(len(g[v]&W) for v in W)==[0,1,1,2,2]:
            paths[s]={v for v in W if g[v]&W}
    if len(paths)!=3: raise ValueError('expected three path carriers')
    selected=[]
    for s,W in paths.items():
        a,b=paths.keys()-{s}
        if b not in g[a] or len(g[a]&g[b])!=4: continue
        holes=W-g[a]-g[b]
        if len(holes)==1 and len(W&g[next(iter(holes))])==1: selected.append(W)
    W,=selected
    return append_rows(g,[W])


def source_step(g,tip=None,*,earlier=None):
    p=pivot(g); parts=pentagon_bags(g,g[p])
    if sorted(map(len,parts))==[1,1,1,2,2]:
        if earlier is not None:
            if tip is not None: raise ValueError('supply the earlier stage or its tip, not both')
            tip=inherited_tip(g,earlier)
        return double_positions(g,p,parts,tip)
    return path_position(g,p)
