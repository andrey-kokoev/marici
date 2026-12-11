"""Forward trial after the seed-scoped pivot. Read the actual 5 -> 8 boundary.
An endpoint comparison motivated this trial. The write routine takes no host.
"""
from itertools import combinations
from check_seed_pivot_obligations import prefix
from check_live_contact_guard import bad


def frontier_row(g,seed,eight,old,target,*,include_uncovered=True):
    delta=[b-a for a,b in zip(old,target)]
    if delta not in ([1,0],[0,1]):raise ValueError(delta)
    d=delta[0]==1; kd=target[0 if d else 1];ku=target[1 if d else 0]
    q=len(g)-2;y=q+1;V=set(range(q))
    same=lambda i,j,col: (j in g[i])==col
    def mono(t,col):return all(same(i,j,col) for i,j in combinations(t,2))
    # Frontier is precisely the new part of the eight and seed vertices
    # incident to it in the growth graph's first class.
    added=eight-seed;scope=added|{i for i in seed if g[i]&added}
    T={i for i in V if same(i,q,d)}
    groups=[set(t) for t in combinations(sorted(T),kd-2) if mono(t,d)]
    if include_uncovered:
        missing=[w for w in groups if w.isdisjoint(scope)]
        scope=scope.union(*missing)
    needs=[w&scope for w in groups]
    if any(not w for w in needs):return None,('uncovered',scope)
    # The new row takes D to q and U to y. Work on its U contacts.
    S={y};initial=[]
    def fits(v):return not any(mono((*a,v),not d) for a in combinations(sorted(S),ku-2))
    while any(not w&S for w in needs):
        residual=sorted((sorted(i for i in w if fits(i)) for w in needs if not w&S),key=lambda t:(len(t),t))
        if not residual[0]:return None,('blocked',S)
        v=residual[0][0];initial.append((v,len(residual[0])));S.add(v)
    outside=[]
    for v in sorted(V-T):
        if fits(v):S.add(v);outside.append(v)
    red=set(range(y+1))-S if d else S
    return red,(scope,initial,outside)

if __name__=='__main__':
    for n,old in [(13,(3,5)),(17,(4,4))]:
        g=prefix(n); r,trace=frontier_row(g,set(range(5)),set(range(8)),old,(4,5));print(n,trace,r)
        if r is None:continue
        v=len(g);g.append(r)
        for i in r:g[i].add(v)
        assert bad(g,v) is None
