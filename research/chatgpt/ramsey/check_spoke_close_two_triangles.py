"""Keep the second closing links at 27. Identify least edits admitting 33,
and test what EVERY continuation at this edit distance passes back to 27.
No future batch signs prescribed. Future row order is immaterial."""
from check_spoke_27_exit import setup,K,CardEnc

g,s,v,hi=setup();O=set(range(24));B={24,25,26};later=range(28,33);base=[-v[i,27] for i in B];triangles=({11,17,19},{4,8,23});assert all(all(j in g[i] for i,j in K(sorted(t),2)) for t in triangles);assert {17,19}==O-set.union(*(g[i]&O for i in B))
s.append_formula(CardEnc.atmost([-v[i,27] for i in O],2,top_id=hi).clauses)
with s:
    # Determine universal contacts of the one future row that meets 27.
    assert not s.solve(assumptions=base+[-v[27,j] for j in later]);assert all(not s.solve(assumptions=base+[v[27,i],v[27,j]]) for i,j in K(later,2))
    for t in triangles:
        for i in t:
            assert all(not s.solve(assumptions=base+[v[27,j],-v[i,j]]) for j in later),(t,i)
    masks=[]
    while s.solve(assumptions=base):
        m=set(s.get_model());D={i for i in O if v[i,27] not in m};masks.append(tuple(sorted(D)));h=[r.copy() for r in g]
        for j in range(27,33):
            r={i for i in range(j) if v[i,j] in m};h.append(r)
            for i in r:h[i].add(j)
        assert all(len({j in h[i] for i,j in K(q,2)})==2 for q in K(range(33),5));s.add_clause([v[i,27] for i in D])
    print('all two-edit exits',sorted(masks));assert set(masks)=={(4,11),(8,11),(11,23)}
