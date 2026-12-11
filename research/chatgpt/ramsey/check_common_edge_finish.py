"""Experimental common finish for two fixed prefixes; no endpoint input.
Indices in chart() are old vertices, old edges, or forbidden-clique witnesses.
Only after the chart is unique do we introduce the vertices to be written.
"""
from itertools import combinations
from check_companion_side_growth import constraints,implications,reduce_units
from check_pivot_pair_exclusion import blocked_split


def compulsory_edge_charts(g,p):
    n=len(g);V=set(range(n))
    f={e:e[1] in g[e[0]] for e in combinations(range(n),2)};cs=constraints(range(n+1),f)
    charts=[]
    for q in g[p]:
        old=g[p]&g[q];places=4-len(old)
        if places<2:continue
        tags={}
        # A tag misses all old common neighbors. If a common entrant meets
        # the tag, it must miss a blue triple. Thus two common entrants
        # cannot both meet this tag: they already miss each other.
        for v in V-{p,q}-old:
            if g[v]&old:continue
            known={(i,n):True for i in (p,q,v)}
            if reduce_units(cs,known)[0] is None:continue
            B={i for i in V if reduce_units(cs,{**known,(i,n):True})[0] is None}
            triples={t for t in combinations(sorted(B),3) if all(j not in g[i] for i,j in combinations(t,2))}
            if triples:tags[v]=triples
        if len(tags)!=2:continue
        a,b=sorted(tags,key=lambda v:v in g[q])
        if a in g[q] or b not in g[q] or {a,b}&g[p]:continue
        if b not in g[a] or len(g[a]&g[b])!=4:continue
        # Saturated tag edge: an entrant cannot meet both tags.
        charts.append((p,q,a,b,places,tags))
    return charts


def chart(g):
    V=set(range(len(g)));p,=[i for i in V if blocked_split(g,V-{i}-g[i])]
    result,=compulsory_edge_charts(g,p);return result


def finish(g):
    p,q,a,b,k,tags=chart(g);n=len(g);slots=range(n,n+k);x=n+k;V=range(x+1)
    f={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    f.update({(p,j):True for j in V[n:]});f.update({(q,j):j!=x for j in V[n:]})
    f.update({e:False for e in combinations(slots,2)})
    for j in slots:
        for i in g[p]&g[q]:f[i,j]=False
        for l,v in enumerate((a,b)):f[v,j]=(j==n+l)
    E=[e for e in combinations(V,2) if e not in f];z=implications(constraints(V,f),E,{})
    assert z is not None
    h={**f,**{e:z.get(e,False) for e in E}};assert not constraints(V,h)
    return (p,q),(a,b),k,sorted(set(E)-z.keys()),len(V)


if __name__=='__main__':
    from check_frontier_capacity import state
    from check_outer_split_batch import build
    for g in (state(),build()[0]):print('edge, tags, places, free links, order:',finish(g))
