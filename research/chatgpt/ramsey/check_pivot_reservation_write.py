"""Experimental [4,5] batch writer. Input: a live first-class matrix only.
Recognize a compulsory pivot or a pivot with a certified one-place miss.
Reserve places from the old chart, not from a requested number of new rows.
If the chart is not unique or the write fails, do not try another write.
"""
from dataclasses import dataclass
from itertools import combinations
from check_common_edge_finish import compulsory_edge_charts
from check_companion_side_growth import constraints, implications
from check_nested_seed_copy import blue_pair_templates
from check_pivot_pair_exclusion import blocked_split
from ramsey_batch_links import wire_footprints


@dataclass(frozen=True)
class Chart:
    p: int
    q: int
    # An optional common-blue chart (q,r) and its doubled position.
    r: int | None
    copies: tuple
    # Each listed old vertex must be met by a common seat. The flag says
    # whether the chart also proves that no second seat can meet it.
    covers: tuple


def rare_marks(g):
    V = set(range(len(g)))
    for s in V:
        # Meeting s would miss its entire star, including a blue four.
        if not all(len(g[v]&g[s]) == 4 for v in g[s]):
            continue
        if not any(all(j not in g[i] for i,j in combinations(t,2))
                   for t in combinations(g[s],4)):
            continue
        for p in V-{s}-g[s]:
            H = V-{s,p}-g[s]-g[p]
            if len(H) != 5:
                continue
            edge = {i for i in H if len(g[i]&H) == 1}
            tri = H-edge
            if len(edge)!=2 or not all(j in g[i] for W in (edge,tri) for i,j in combinations(W,2)):
                continue
            # In this common-blue set a missed edge end forces the entire
            # triangle first. Therefore missing p requires both edge ends.
            i,j = edge
            if len(g[i]&g[j]) == 3:
                yield p, edge, g[i]&g[j]


def charts(g):
    # Each index names an old vertex or a subgraph of the old matrix. No
    # candidate batch is filled to find out whether its chart will work.
    V = set(range(len(g)))
    for p in V:
        if blocked_split(g,V-{p}-g[p]):
            for _,q,a,b,_,_ in compulsory_edge_charts(g,p):
                yield Chart(p,q,None,(),((a,True),(b,True)))

    for p,edge,forbidden in rare_marks(g):
        # The rare miss must enter each doubled-pentagon chart whose anchors
        # it must miss. Keep charts with an anchor on each side of p. The
        # first-side anchor also gives the red edge for the common seats.
        for anchors,(_,copies) in blue_pair_templates(g).items():
            if not set(anchors)<=forbidden or len(set(anchors)&g[p])!=1:
                continue
            q, = set(anchors)&g[p]
            r, = set(anchors)-{q}
            i,j = copies
            if j not in g[i] or len(g[i]&g[j])!=4:
                continue
            old = g[p]&g[q]
            # Filling the edge makes its common neighbors a blue four. Name
            # a seat that covers the distinguished rare-edge end missed by
            # all old common neighbors. The seat need not be unique yet.
            covers = [v for v in edge-old if not g[v]&old]
            if len(old)<4 and len(covers)==1:
                yield Chart(p,q,r,tuple(sorted(copies)),((covers[0],False),))


def select(g):
    found = list(charts(g))
    if len(found)!=1:
        raise ValueError(f'expected one complete pivot chart, got {len(found)}')
    return found[0]


def write_batch(g):
    return write_chart(g,select(g))


def chart_pins(g,chart):
    p,q,r = chart.p,chart.q,chart.r
    n = len(g)
    entrants = range(n,n+len(chart.copies))  # one role per missed copy
    old = g[p]&g[q]
    common = range(entrants.stop,entrants.stop+4-len(old))
    x = common.stop  # one nonentrant outside the red edge
    V = range(x+1)
    f = {e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    if entrants:
        H = set(range(n))-{q,r}-g[q]-g[r]
        i,j = chart.copies
        shared = H-{i,j}-g[i]-g[j]
        assert len(shared)==2 and all(b in g[a] for a,b in combinations(shared,2))
        for v,miss in zip(entrants,chart.copies):
            for h in (q,r): f[h,v]=False
            for h in chart.copies: f[h,v]=(h!=miss)
            for h in shared: f[h,v]=True
        f[r,x] = True
    for v in (*common,x):
        f[p,v]=True; f[q,v]=(v!=x)
    for v in common:
        for h in old: f[h,v]=False
    assert len(chart.covers)<=len(common)
    for chosen,(h,unique) in zip(common,chart.covers):
        f[h,chosen]=True
        if unique:
            for v in common:
                if v!=chosen: f[h,v]=False
    return V,f


def write_chart(g,chart):
    V,f=chart_pins(g,chart); n=len(g)
    E = [e for e in combinations(V,2) if e not in f]
    z = implications(constraints(V,f),E,{})
    assert z is not None
    # Joint role deductions can constrain multiple rows, but prescribe no
    # internal link. Pass only the resulting old contacts to the writer.
    contacts=[{i for i in range(n) if f.get((i,j),z.get((i,j),False))} for j in V[n:]]
    wired,_=wire_footprints(g,contacts,(4,5))
    matrix={e:e[1] in wired[e[0]] for e in combinations(V,2)}
    assert all(matrix[e]==c for e,c in z.items())
    return chart, matrix, set(E)-z.keys()


if __name__=='__main__':
    from check_cone_transversal import build
    from check_frontier_capacity import state
    for g in (build()[0],state()):
        c,h,free = write_batch(g)
        print('chart:',c,'order:',1+max(j for _,j in h),'free:',free)
