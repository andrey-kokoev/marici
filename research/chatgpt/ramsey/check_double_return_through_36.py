"""Full marked return with a separate exact incidence-search step at [3,6].
No target rows, PGA chart, or saved predecessor in the inverse. The last
writer is a finite search, NOT an extension of the proved square-frontier rule.
"""
from functools import lru_cache
from itertools import combinations
from pysat.solvers import Solver
from check_certified_frontier_chain import boundary, ceiling
from check_frontier_local_writes import write_step
from check_square_frontier_chain import inverse
from check_fixed_rotor_next_target import legal


def coords(g,mark,tag):
    # Order by signed-state invariants, not the vertex names. Require a
    # discrete partition; do not silently break an unresolved tie by name.
    c={i:(i==mark[0],i==mark[1],i==tag) for i in g}
    while True:
        keys={i:(c[i],tuple(sorted(c[j] for j in g[i]))) for i in g}
        ranks={s:t for t,s in enumerate(sorted(set(keys.values())))}
        if len(ranks)==len(g):return sorted(g,key=keys.get)
        if len(ranks)==len(set(c.values())):raise ValueError('ambiguous seed coordinates')
        c={i:ranks[keys[i]] for i in g}


@lru_cache(None)
def last_rows(old,k):
    m=len(old)
    for n in range(ceiling(m,k),m,-1):
        slots={e:i+1 for i,e in enumerate(e for e in combinations(range(n),2) if e[1]>=m)}
        with Solver(name='g4') as s:
            for size,sign in ((3,True),(k,False)):
                for q in combinations(range(n),size):
                    pairs=list(combinations(q,2))
                    if any((j in old[i])!=sign for i,j in pairs if j<m):continue
                    s.add_clause([(-1 if sign else 1)*slots[e] for e in pairs if e in slots])
            if not s.solve():continue
            # Least bit string across all slot permutations and all legal fills.
            # New indices are output slots only. A redundant first link would
            # admit a smaller bit string, so every new first link is necessary.
            edges=[]
            for e,v in slots.items():
                if s.solve(assumptions=[-v]):s.add_clause([-v])
                else:s.add_clause([v]);edges.append(e)
            return n,tuple(edges)
    raise ValueError('no extension')


def last_write(g,mark,tag,k):
    order=coords(g,mark,tag)
    old=tuple(frozenset(j for j,v in enumerate(order) if v in g[u]) for u in order)
    n,edges=last_rows(old,k); G={i:set(row) for i,row in g.items()}
    for v in range(n-len(g)):
        fresh=max(G)+1;G[fresh]=set();order.append(fresh)
    for i,j in edges:
        u,v=order[i],order[j];G[u].add(v);G[v].add(u)
    return G


def last_cuts(G,m,t,k,prev):
    # At the predecessor ceiling all first degrees equal k-2. Check actual
    # history as well: a regular induced subgraph alone is not a predecessor.
    V=set(G)
    for gone in combinations(V-set(m)-{t},len(V)-prev):
        kept=V-set(gone)
        if any(len(G[i]&kept)!=k-2 for i in kept):continue
        g={i:G[i]&kept for i in kept}
        if len(list(inverse(g,m,t,k-1,ceiling(5,4))))!=1:continue
        # Compare as an extension over the retained names, independent of
        # the order of removed names. Here all outside contact rows differ.
        def sig(X):
            rows={i:frozenset(X[i]&kept) for i in X.keys()-kept}
            if len(set(rows.values()))!=len(rows):raise ValueError('ambiguous outside rows')
            return set(rows.values()),{frozenset((rows[i],rows[j])) for i,j in combinations(rows,2) if j in X[i]}
        if sig(last_write(g,m,t,k))==sig(G):yield g,t


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}; sizes=set();ends=0
    for a in seed:
        for h in seed[a]:
            mark=a,h;g=seed;t=None;seen={}
            def visit():
                obs=(mark,t,frozenset((i,j,j in g[i]) for i in g for j in g if i!=j))
                assert seen.setdefault(len(g),obs)==obs
            visit()
            for _ in range(2):
                for k in (4,5):
                    n,z,two=boundary(g,k);assert not z and not two
                    G,stats=write_step(g,mark,t,k,n);assert not stats[-1]
                    if t is None:t=len(g)
                    g=G;visit()
                g=last_write(g,mark,t,6); legal(g);visit();sizes.add(len(g));ends+=1
                p4=ceiling(len(seed),4);p5=ceiling(p4,5)
                (g,t),=last_cuts(g,mark,t,6,p5);visit()
                for k,prev in ((5,p4),(4,len(seed))):
                    (g,t),=inverse(g,mark,t,k,prev);visit()
    assert sizes=={17} and ends==20
    print('5 -> 8 -> 13 -> 17 -> 13 -> 8 -> 5 twice for all ten directed marks; unique cuts, exact ordered signs, mark and tag.')

if __name__=='__main__':audit()
