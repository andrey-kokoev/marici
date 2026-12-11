"""Order-18 trial: carry the five positions across a [4,3] common second
neighborhood as a transversal. No host or total order is a write input.
"""
from check_nested_seed_copy import grow,append,combinations


def cones(g,p):
    V=set(range(len(g)));H=V-g[p]-{p};out={}
    for i,j in combinations(sorted(H),2):
        if j in g[i]:continue
        C=V-{i,j}-g[i]-g[j];rim=C-{p}
        if len(rim)!=5 or not rim<=g[p]:continue
        if all(len(g[v]&rim)==2 for v in rim):out[i,j]=rim
    return out


def transversal_row(g,p,base,rim):
    # Copy the center's five rim contacts, one in EACH class. Do not
    # add the other representative outside the rim: this is a policy.
    bags={frozenset(g[v]&g[p]) for v in g[p]}
    assert len(bags)==5 and {frozenset(g[v]&g[p]) for v in rim}==bags
    V=set(range(len(g)));R=rim.copy();B=(g[p]-R)|set(base)|{p};trace=[]
    while True:
        before=len(R|B)
        for v in sorted(V-R-B):
            e=next((q for q in combinations(sorted(g[v]&R),2) if q[1] in g[q[0]]),None)
            if e:B.add(v);trace.append((v,False,e))
        for q in combinations(sorted(V-R),4):
            if any(j in g[i] for i,j in combinations(q,2)):continue
            opts=set(q)-B;assert opts
            if len(opts)==1:
                v,=opts
                if v not in R:R.add(v);trace.append((v,True,q))
        if len(R|B)==before:break
    assert all(any(j not in g[i] for i,j in combinations(q,2)) for q in combinations(R,3))
    assert all(any(j in g[i] for i,j in combinations(q,2)) for q in combinations(V-R,4))
    return R,trace


def build():
    g,previous=grow();p=13;H=set(range(len(g)))-g[p]-{p};v=len(g)-1
    # Use the LAST copy edge in H, not an endpoint-specified pair.
    u=previous[5];assert u in g[v] and (g[u]&H)-{v}==(g[v]&H)-{u}
    base=tuple(sorted(g[u]&g[v]&H));assert len(base)==2
    rim=cones(g,p)[base];R,trace=transversal_row(g,p,base,rim);append(g,R)
    return g,(base,rim,trace)

def check_boundaries(g):
    V=set(range(len(g)));blue=lambda a,b:V-{a,b}-g[a]-g[b]
    # The cone now has two nonadjacent centers. Each entrant has to meet at
    # least three pentagon vertices (its misses form a red clique there).
    # Hence it cannot meet either center, which would make a red four;
    # missing both centers would make a blue triangle in this [4,3] set.
    N=blue(5,12);rim=N-{13,18};assert 12 not in g[5] and 18 not in g[13]
    assert len(rim)==5 and all(len(g[i]&rim)==2 for i in rim) and rim<=g[13]&g[18]
    # All later vertices hit 5 or 12, so cannot hit 14: both red edges are full.
    assert {5,12}<=g[14] and all(len(g[14]&g[v])==4 for v in (5,12))
    # In the blue chart (1,11), pair (7,17) already has two common contacts
    # in each class. No entrant can meet both; each has just one blue place left.
    N=blue(1,11);assert 11 not in g[1] and N=={2,3,5,6,7,17}
    assert 17 in g[7] and N&g[7]&g[17]=={3,5} and N&blue(7,17)=={2,6}
    assert 5 not in g[3] and 6 in g[2]
    # At most one later vertex can miss 9. Inside the blue chart (9,13)
    # it must hit the isolated red edge 10--18 at both ends, or hit all
    # of the disjoint red triangle, impossible. One red seat remains on 10--18.
    N=blue(9,13);edge={10,18};tri={7,12,17};assert 13 not in g[9] and N==edge|tri
    assert all(j in g[i] for W in (edge,tri) for i,j in combinations(W,2))
    assert all(g[i].isdisjoint(tri) for i in edge) and g[10]&g[18]=={1,3,11}

if __name__=='__main__':
    g,trace=build();check_boundaries(g);print('base, rim, deductions',trace);print('new row',sorted(g[-1]))
