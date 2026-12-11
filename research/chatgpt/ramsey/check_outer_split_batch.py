"""Experimental joint write after the transversal. No host or endpoint input.
Fill the rare side of the outer twin pair. Separate the latest copies where
possible; retain the older duplicated position in the companion pentagon.
"""
from check_cone_transversal import build as parent,append,combinations,check_boundaries
from check_nested_seed_copy import blue_pair_templates
from check_companion_side_growth import constraints,reduce_units


def split_batch(g,p,latest_pair,old_outer_twins):
    n=len(g);y,z=n,n+1;V=set(range(n));U=range(n+2);rare,=old_outer_twins-g[n-1];assert p not in g[rare]
    # In this [4,3] neighborhood, a red triangle and a red edge are disjoint
    # components. An entrant must meet both ends of the edge.
    local=V-{p,rare}-g[p]-g[rare];edge={i for i in local if len(g[i]&local)==1};tri=local-edge
    a,b=sorted(edge);assert b in g[a] and len(tri)==3 and all(j in g[i] for i,j in combinations(tri,2))
    forbidden=g[a]&g[b];assert len(forbidden)==3
    charts=blue_pair_templates(g)
    pair,=[e for e,(_,d) in charts.items() if set(e)<=forbidden and d==latest_pair]
    other,=[e for e,(_,d) in charts.items() if set(e)<=forbidden and d!=latest_pair]
    N,twins=charts[pair];oldblue=N-twins-set.union(*(g[i] for i in twins));assert len(oldblue)==2
    c,d=sorted(oldblue);assert d in g[c] and (g[c]|g[d]).isdisjoint(twins)
    # Under a two-entrant reservation each misses one twin, so each must hit
    # both old common-blue neighbors. They must therefore miss one another.
    f={e:e[1] in g[e[0]] for e in combinations(range(n),2)};cs=constraints(U,f)
    known={(i,j):False for j in (y,z) for i in {p,14,*pair}}
    known.update({(i,j):True for j in (y,z) for i in oldblue});known[y,z]=False
    known.update({(rare,y):False,(rare,z):True,**{(i,y):True for i in edge}})
    known.update({(i,y):False for i in forbidden})
    keep=charts[other][1];assert keep&forbidden
    known.update({(i,y):False for i in keep}) # preserve both older copies
    # A blue triple inside the [4,3] set is forbidden. Each new row and each
    # old twin must have exactly one first link across this two-by-two square.
    for endpoints in [[(i,j) for i in twins] for j in (y,z)]+[[(i,j) for j in (y,z)] for i in twins]:
        for color in (False,True):cs.append(([(e,color) for e in endpoints],('opposite contacts',)))
    v,proof=reduce_units(cs,known);assert v is not None
    open_y=V-{i for i in V if (i,y) in v};open_z=set(range(z))-{i for i in range(z) if (i,z) in v}
    ry={i for i in V if v.get((i,y))};append(g,ry) # default remaining Y links to second
    # When Y is a copy in a first neighborhood Z enters, keep old copies
    # identical there as well. Other neighborhoods need not keep them.
    transfers=[]
    for i in ry:
        N=g[i]
        if not v.get((i,z)) or not any((g[h]&N)==(g[y]&N) for h in N-{y}):continue
        for u,w in combinations(sorted(N),2):
            if g[u]&N!=g[w]&N:continue
            lu,lw=(u,z),(w,z)
            if lu in v and lw in v:assert v[lu]==v[lw]
            elif lu in v:v[lw]=v[lu];transfers.append((i,u,w,v[lu]))
            elif lw in v:v[lu]=v[lw];transfers.append((i,w,u,v[lw]))
    v.update({(i,y):False for i in open_y});v,_=reduce_units(cs,v);assert v is not None
    rz={i for i in range(z) if v.get((i,z))};append(g,rz)
    assert not constraints(U,{e:e[1] in g[e[0]] for e in combinations(U,2)})
    return (rare,edge,pair,other,open_y,open_z,transfers,len(proof))


def build():
    g,_=parent();check_boundaries(g)
    # Recover earlier copy roles from the first-class graph outside 13,
    # immediately before the transversal was added.
    p=13;H=set(range(len(g)-1))-g[p]-{p};twins=[(i,j) for i,j in combinations(sorted(H),2) if (g[i]&H)-{j}==(g[j]&H)-{i}]
    old,=[set(e) for e in twins if e[1] not in g[e[0]]];latest,=[set(e) for e in twins if e[1] in g[e[0]]]
    return g,split_batch(g,p,latest,old)

if __name__=='__main__':
    g,trace=build();print('split trace:',trace);print('first contacts:',sorted(g[-2]-{len(g)-1}),sorted(g[-1]))
