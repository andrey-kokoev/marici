"""Local capacity and attainment for the fixed order-21 split frontier.
No order, host, or candidate continuation is passed in by a comparator.
"""
from check_outer_split_batch import build as split,combinations,append
from check_companion_side_growth import constraints,implications,reduce_units
from check_pivot_pair_exclusion import blocked_split


def compulsory_contacts(g):
    n=len(g);V=set(range(n));F={e:e[1] in g[e[0]] for e in combinations(range(n),2)};cs=constraints(range(n+1),F)
    # Sealed neighborhoods from the preceding writes force 13,14 second.
    # To miss 9 requires a common first contact at 10--18 (old chart proof).
    assert len(g[10]&g[18])==4 and 18 in g[10]
    assert blocked_split(g,V-{1}-g[1]) is not None
    known={(1,n):True,(9,n):True,(13,n):False,(14,n):False}
    # Missing 12 forces contact 5 in the sealed cone. This gives opposite
    # classes on a link. And edge 9--15 has no common first place left.
    assert reduce_units(cs,{**known,(12,n):False,(5,n):True})[0] is None
    assert 15 in g[9] and len(g[9]&g[15])==4
    known.update({(12,n):True,(15,n):False})
    return {i:c for (i,_),c in known.items()}


def capacity_audit(g):
    n=len(g);F={e:e[1] in g[e[0]] for e in combinations(range(n),2)};cs=constraints(range(n+1),F)
    outs={(i,n):c for i,c in compulsory_contacts(g).items()};outs[7,n]=False
    for i,c in [(19,False),(6,True)]:
        assert reduce_units(cs,{**outs,(i,n):not c})[0] is None;outs[i,n]=c
    # Two outsiders cannot meet (6,12) and cannot miss (7,13,19).
    assert 12 in g[6] and all(j not in g[i] for i,j in combinations((7,13,19),2))
    # All remaining vertices meet 12; those also meeting 7 occupy at most two places.
    assert 12 in g[7] and g[7]&g[12]=={14,17}
    return 2+1


def close_frontier(g):
    fixed=compulsory_contacts(g);n=len(g)
    # Write the two unfilled common places of the edge and a single outsider.
    # No output of capacity_audit is used as a write count or stopping signal.
    seats=4-len(g[7]&g[12]);V=range(n+seats+1);a,x,b=V[n:]
    F={e:e[1] in g[e[0]] for e in combinations(range(n),2)};E=[e for e in combinations(V,2) if e not in F];cs=constraints(V,F)
    known={(i,j):c for j in V[n:] for i,c in fixed.items()}
    known.update({(7,j):j!=x for j in V[n:]});known[a,b]=False
    # The outsider's two links to the reserved rows cannot both have one class.
    # The two old roles of a,b are identical so their names can now be fixed.
    for c in (False,True):assert implications(cs,E,{**known,(a,x):c,(x,b):c}) is None
    known[a,x]=True;known[x,b]=False
    values=implications(cs,E,known);assert values is not None
    residual=set(E)-values.keys();assert len(residual)==1
    for j in V[n:]:append(g,{i for i in range(j) if values.get((i,j),False)})
    matrix={e:e[1] in g[e[0]] for e in combinations(V,2)};assert not constraints(V,matrix)
    # Independent slack check; neither value of the residual edge is forbidden.
    e,=residual;assert not constraints(V,{**matrix,e:True})
    return e,len(values),len(E)

if __name__=='__main__':
    g,_=split();prefix=[r.copy() for r in g];trace=close_frontier(g)
    assert capacity_audit(prefix)==len(g)-len(prefix)
    print('legal order',len(g),'residual link and implication counts',trace)
    for j in range(19,len(g)):print(j,sorted(g[j]&set(range(j))))
