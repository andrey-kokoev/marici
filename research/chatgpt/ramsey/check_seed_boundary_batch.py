"""First batch AFTER entry to [4,5], on either square-lift source.
One seed row and two proposed edge-end copies. No test of source order,
path-carrier count, pivot bags, or previously constructed continuation.
"""
from itertools import combinations
from check_companion_side_growth import constraints,reduce_units
from ramsey_batch_links import wire_footprints


def boundary_rows(g,p,seed,edge,frame,roles,growing_first):
    V=set(range(len(g))); S=set(seed); N=g[p]; tail,head=edge
    mid,=g[tail]&S&frame.corners; far,=(S&frame.corners)-{tail,mid}
    # The seed minus the far corner is a first path; the directed edge
    # is its middle edge. Take first on its ends and unchanged on its
    # interior. Only the entry vertex is marked outside this path.
    path=S-{far};ends={i for i in path if len(g[i]&path)==1}
    assert len(ends)==2 and path-ends=={tail,head}
    old={e:e[1] in g[e[0]] for e in combinations(sorted(V),2)};new=len(g)
    fixed={**old,(p,new):growing_first,**{(i,new):i in ends or not growing_first for i in path}}
    z,_=reduce_units(constraints(range(new+1),fixed),{})
    if z is None:raise ValueError('seed path obligations conflict')
    primary={i for i in V if fixed.get((i,new),z.get((i,new),growing_first))}
    rows={'seed':primary};blocked={}
    outer,=frame.corners-S; reserve={roles['pole',],roles['copy',outer]}
    for s in edge:
        copied=N&g[s]
        # A copy meets p and copies s on N. A first edge in the copied
        # contacts would give a first four with p and the copy.
        edges={e for e in combinations(sorted(copied),2) if e[1] in g[e[0]]}
        if edges:
            blocked[s]=edges;continue
        fixed={**old,(p,new):True,**{(i,new):i in copied for i in N}}
        cs=constraints(range(new+1),fixed);z,_=reduce_units(cs,{})
        if z is None:raise ValueError('copy obligations conflict')
        hits=set()
        for clause,_ in cs:
            if any(z.get(e)==c for e,c in clause):continue
            rem=[(e,c) for e,c in clause if e not in z]
            if all(c for _,c in rem):
                hit,=[e for e,_ in rem if e[0] in reserve];hits.add(hit)
        rows[s]={i for i in V if fixed.get((i,new),z.get((i,new),(i,new) in hits))}
    return rows,blocked


def boundary_batch(*args):
    rows,blocked=boundary_rows(*args)
    graph,trace=wire_footprints(args[0],list(rows.values()),(4,5))
    return graph,tuple(rows),blocked,trace
