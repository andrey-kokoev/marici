"""Enumerate projected seed rows modulo permutations of the four nonempty slots."""
from itertools import combinations,permutations
from collections import Counter
from pysat.solvers import Solver
from ramsey_forward_constructor import forward_stages


def audit():
    g=list(forward_stages(3,4,2))[-1];E={e:k for k,e in enumerate(combinations(range(13),2),1)};profiles=[]
    with Solver(name='g3') as s:
        for (i,j),v in E.items():
            if j<8:s.add_clause([v if j in g[i] else -v])
            if j==8:s.add_clause([-v])
        for n,sign in ((3,-1),(5,1)):
            for q in combinations(range(13),n):s.add_clause([sign*E[e] for e in combinations(q,2)])
        while s.solve():
            M=set(s.get_model());R=tuple(sorted(tuple(i for i in range(8) if E[i,j] in M) for j in range(9,13)));profiles.append(R)
            for perm in set(permutations(R)):
                s.add_clause([(-1 if i in r else 1)*E[i,j] for j,r in enumerate(perm,9) for i in range(8)])
    # Test whether a selector can be invariant under renaming the marked seed.
    a,h=0,1;centre,=[v for v in range(6) if not g[v]&set(range(6))]
    marked=[p for p in permutations(range(8)) if (p[a],p[h])==(a,h) and all({p[j] for j in r}==g[p[i]] for i,r in enumerate(g))]
    tailrows={r for R in profiles for r in R if a in r}
    assert all(sum(a in r for r in R)==1 for R in profiles)
    allrows={r for R in profiles for r in R}
    fixed=[r for r in allrows if all({p[i] for i in r}==set(r) for p in marked)]
    assert len(marked)==2 and not fixed and len(tailrows)==2
    assert len([r for r in tailrows if centre in r])==1
    print('marked symmetries',marked,'fixed rows',fixed,'tail rows',sorted(tailrows),'prior centre',centre)
    # Canonical names are used only to count completions modulo slot order.
    owners=Counter(row for R in profiles for row in R)
    print('profiles per nonempty row',Counter(owners.values()))
    internal=list(combinations(range(8,13),2))
    for R in profiles:
        cross={(i,j) for j,row in enumerate(R,9) for i in row};old={(i,j) for i,j in combinations(range(8),2) if j in g[i]}
        base=old|cross;forbidden=[]
        for size,first in ((3,True),(5,False)):
            for q in combinations(range(13),size):
                edges=set(combinations(q,2));fixed=edges-set(internal)
                if (fixed<=base if first else fixed.isdisjoint(base)):
                    forbidden.append((edges-fixed,first))
        wins=[]
        for mask in range(1<<len(internal)):
            chosen={e for i,e in enumerate(internal) if mask>>i&1}
            if not any((q<=chosen if first else q.isdisjoint(chosen)) for q,first in forbidden):wins.append(chosen)
        assert wins==[{(8,j) for j in range(9,13)}]
    assert len(owners)==8 and all(n==1 for n in owners.values())
    print('unique internal fill for each profile: first-sign star at empty-row slot')
    print('profiles',len(profiles));print('one profile',profiles[0]);print('row sizes',Counter(tuple(sorted(map(len,r))) for r in profiles));print('column totals',Counter(tuple(sum(i in row for row in r) for i in range(8)) for r in profiles));print('pair intersections',Counter(tuple(sorted(len(set(a)&set(b)) for a,b in combinations(r,2))) for r in profiles));print('all profiles',profiles[:8]);print('seed',g)

if __name__=='__main__':audit()
