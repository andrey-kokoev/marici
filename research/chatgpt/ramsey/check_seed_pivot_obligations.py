"""Local and external feasibility checks after the seed-scoped second write."""
from collections import Counter
from itertools import combinations,combinations_with_replacement
from check_seed_scoped_pivot import seed_pivot_row,trial,bad
from check_guard_row_pairs import row_masks


def prefix(n):
    full,_=trial(n);g=[r&set(range(n+1)) for r in full[:n+1]]
    old=(3,5) if n==13 else (4,4)
    red,_=seed_pivot_row(g,set(range(5)),old,(4,5));g.append(red)
    for i in red:g[i].add(n+1)
    assert bad(g,n+1) is None
    return g


def local_splits(g,vertices):
    # If a new blue neighbor of y exists, within N_blue(y) its red contacts
    # must hit each blue triple and contain no red triple ([4,4] target).
    tests=[[] for _ in vertices]
    for t in combinations(range(len(vertices)),3):
        colors={vertices[j] in g[vertices[i]] for i,j in combinations(t,2)}
        if len(colors)==1:tests[t[-1]].append((sum(1<<i for i in t),colors.pop()))
    def visit(i,m):
        if i==len(vertices):return 1
        return sum(visit(i+1,s) for s in (m,m|1<<i) if all((s&q!=q if red else bool(s&q)) for q,red in tests[i]))
    return visit(0,0)


def audit():
    for n in (13,17):
        g=prefix(n);q=n;y=n+1;rs=row_masks(g);print(n,'first-class patterns',Counter(r>>n for r in rs))
        if n==13:
            C=g[q]&g[y];assert C=={3,4,6,8} and all(j not in g[i] for i,j in combinations(C,2));continue
        T=set(range(n))-g[q]; S=g[y]&set(range(n)); hits={}
        for i,j in combinations(sorted(S),2):
            if j not in g[i]:continue
            for a,b in combinations(sorted(T-S),2):
                if b not in g[a] and not ({a,b} & (g[i]|g[j])):
                    hits[a,b]=(i,j)
        assert hits=={(2,5):(0,1),(2,7):(0,1),(6,7):(1,4)}
        assert all(all(r & ((1<<a)|(1<<b)) for a,b in hits) for r in rs if r>>n==2)
        B=sorted(set(range(y))-g[y]);assert local_splits(g,B)==0
        assert all(local_splits(g,[j for j in B if j!=i])>0 for i in B)
        from check_five_row_depth import clauses,IDS
        from pysat.solvers import Solver
        # Future labels can be permuted, so each count profile needs one ordering.
        assert all(r>>n in (2,3) for r in rs)
        with Solver(name='cadical195',bootstrap_with=[c for _,c in clauses(g)]) as s:
            passed=[]
            for roles in combinations_with_replacement((2,3),5):
                units=[(1 if role&b else -1)*IDS[i,j] for j,role in zip(range(19,24),roles) for i,b in ((q,1),(y,2))]
                if s.solve(assumptions=units):passed.append(roles)
            assert passed==[(2,3,3,3,3)];print('order 24 role counts',Counter(passed[0]))

if __name__=='__main__':audit()
